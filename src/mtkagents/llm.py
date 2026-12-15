"""LLM 後端：Groq -> OpenRouter -> Mistral -> Gemini 依序自動切換 + Mock。

Agent 以「工具迴圈」運作：可多次呼叫 run_ngspice / python_calc，最後必須呼叫 submit_* 工具交付
結構化結果（以 JSON Schema 驗證，不合格會把錯誤回給模型重做）。
"""
from __future__ import annotations

import copy
import json
import os
import re
import time
from dataclasses import dataclass, field
from typing import Any

from jsonschema import Draft202012Validator

from .schemas import FINAL_TOOLS
from .tools import HANDLERS, TOOL_DEFS

DEFAULT_MODEL = os.environ.get("MTK_MODEL", "openai/gpt-oss-120b")
DEFAULT_OPENROUTER_MODEL = os.environ.get("MTK_OPENROUTER_MODEL", "openrouter/free")
DEFAULT_MISTRAL_MODEL = os.environ.get("MTK_MISTRAL_MODEL", "mistral-small-latest")
DEFAULT_GEMINI_MODEL = os.environ.get("MTK_GEMINI_MODEL", "gemini-2.5-flash")

OPENROUTER_BASE_URL = os.environ.get("MTK_OPENROUTER_BASE_URL", "https://openrouter.ai/api/v1")
MISTRAL_BASE_URL = os.environ.get("MTK_MISTRAL_BASE_URL", "https://api.mistral.ai/v1")
GEMINI_BASE_URL = os.environ.get(
    "MTK_GEMINI_BASE_URL",
    "https://generativelanguage.googleapis.com/v1beta/openai/",
)


@dataclass
class AgentResult:
    payload: dict
    tool_log: list[dict] = field(default_factory=list)
    usage: dict = field(default_factory=dict)
    turns: int = 0


_CJK = re.compile(r"[\u3000-\u9fff\uff00-\uffef]")


def est_tokens(text: str) -> int:
    """粗估 token（中文約 1 字 ≈ 1 token；其他約 3.2 字元 ≈ 1 token；偏保守）。"""
    cjk = len(_CJK.findall(text))
    return int(cjk + (len(text) - cjk) / 3.2) + 1


def _strip_desc(o):
    """預算模式：移除 schema 內的 description 以省 token。"""
    if isinstance(o, dict):
        return {k: _strip_desc(v) for k, v in o.items() if k != "description" or not isinstance(v, str)}
    if isinstance(o, list):
        return [_strip_desc(x) for x in o]
    return o


COMPACT_TOOL_DESC = {
    "run_ngspice": "執行 ngspice batch（無 PDK，理想/behavioral first-order sanity）。用 .meas 或 echo 輸出 `name = value`；結果可標 provenance=ngspice。",
    "python_calc": "執行 Python（numpy/scipy/math，無網路）做公式/預算計算，用 print 輸出；結果可標 provenance=calc。",
}


def _final_tool_def(name: str) -> dict:
    desc, schema = FINAL_TOOLS[name]
    return {"name": name, "description": desc, "input_schema": schema}


def _clip(obj: Any, n: int = 6000) -> str:
    s = json.dumps(obj, ensure_ascii=False) if not isinstance(obj, str) else obj
    return s if len(s) <= n else s[:n] + f"...[截斷 {len(s) - n} 字]"


def _is_quota_or_rate_error(exc: Exception) -> bool:
    """判斷是否屬於額度用盡、TPD/TPM 上限或 429 速率限制。"""
    status = getattr(exc, "status_code", None)
    if status in (429, 503):
        return True
    msg = str(exc).lower()
    markers = (
        "429",
        "rate limit",
        "rate_limit",
        "quota",
        "insufficient_quota",
        "tokens per day",
        "tokens per minute",
        "resource_exhausted",
        "too many requests",
        "exceeded",
    )
    return any(m in msg for m in markers)


class GroqLLM:
    """依序支援 groq -> openrouter -> mistral -> gemini 自動切換的 Agent 執行器。"""

    def __init__(self, model: str = DEFAULT_MODEL, max_tokens: int = 16000):
        self.model = model
        self.max_tokens = max_tokens
        self.reasoning = os.environ.get("MTK_REASONING", "medium")
        self.tpm = int(os.environ.get("MTK_TPM_LIMIT", "0") or 0)  # >0 啟用預算模式與節流
        self.window: list[tuple[float, int]] = []
        if self.tpm:
            self.reasoning = os.environ.get("MTK_REASONING", "low")

        from openai import OpenAI

        self.providers: list[dict[str, Any]] = []
        self.client: Any = None

        groq_key = os.environ.get("GROQ_API_KEY", "").strip()
        if groq_key:
            from groq import Groq
            groq_client = Groq(api_key=groq_key, max_retries=3, timeout=300.0)
            self.client = groq_client
            self.providers.append({
                "name": "groq",
                "model": self.model,
                "client": groq_client,
                "exhausted": False,
                "supports_reasoning_effort": True,
            })

        openrouter_key = os.environ.get("OPENROUTER_API_KEY", "").strip()
        if openrouter_key:
            self.providers.append({
                "name": "openrouter",
                "model": DEFAULT_OPENROUTER_MODEL,
                "client": OpenAI(
                    api_key=openrouter_key,
                    base_url=OPENROUTER_BASE_URL,
                    max_retries=2,
                    timeout=300.0,
                ),
                "exhausted": False,
                "supports_reasoning_effort": False,
            })

        mistral_key = os.environ.get("MISTRAL_API_KEY", "").strip()
        if mistral_key:
            self.providers.append({
                "name": "mistral",
                "model": DEFAULT_MISTRAL_MODEL,
                "client": OpenAI(
                    api_key=mistral_key,
                    base_url=MISTRAL_BASE_URL,
                    max_retries=2,
                    timeout=300.0,
                ),
                "exhausted": False,
                "supports_reasoning_effort": False,
            })

        gemini_key = os.environ.get("GEMINI_API_KEY", "").strip()
        if gemini_key:
            self.providers.append({
                "name": "gemini",
                "model": DEFAULT_GEMINI_MODEL,
                "client": OpenAI(
                    api_key=gemini_key,
                    base_url=GEMINI_BASE_URL,
                    max_retries=2,
                    timeout=300.0,
                ),
                "exhausted": False,
                "supports_reasoning_effort": False,
            })

        if not self.providers:
            raise RuntimeError(
                "未設定任何可用的 API Key（GROQ_API_KEY / OPENROUTER_API_KEY / MISTRAL_API_KEY / GEMINI_API_KEY）。"
            )

    def _ensure_providers(self) -> list[dict[str, Any]]:
        """相容以 __new__ 繞過 __init__ 並直接注入 self.client 的測試物件。"""
        provs = getattr(self, "providers", None)
        if provs:
            return provs
        stub_client = getattr(self, "client", None)
        if stub_client is not None:
            self.providers = [{
                "name": "groq",
                "model": getattr(self, "model", DEFAULT_MODEL),
                "client": stub_client,
                "exhausted": False,
                "supports_reasoning_effort": True,
            }]
            return self.providers
        self.providers = []
        return self.providers

    @property
    def active_provider(self) -> dict[str, Any] | None:
        for p in self._ensure_providers():
            if not p["exhausted"]:
                return p
        return None

    def _tools(self, defs: list[dict]) -> list[dict]:
        out = []
        for d in defs:
            desc, params = d["description"], d["input_schema"]
            if self.tpm:
                desc = COMPACT_TOOL_DESC.get(d["name"], desc[:60])
                params = _strip_desc(copy.deepcopy(params))
            out.append({
                "type": "function",
                "function": {
                    "name": d["name"],
                    "description": desc,
                    "parameters": params,
                },
            })
        return out

    def _pace(self, need: int) -> None:
        """滑動視窗節流：確保 60 秒內（已用 + 本次預估）不超過 TPM 上限。"""
        limit = int(self.tpm * 0.92)
        while True:
            now = time.time()
            self.window = [(t, n) for t, n in self.window if now - t < 60]
            used = sum(n for _, n in self.window)
            if used + need <= limit or not self.window:
                return
            wait = 60 - (now - self.window[0][0]) + 1 if self.window else 1
            print(f"[pace] TPM {used}+{need}>{limit}，等待 {wait:.0f}s", flush=True)
            time.sleep(max(wait, 1))

    def _build_kwargs(
        self,
        *,
        provider_cfg: dict[str, Any],
        messages: list[dict],
        tools: list[dict],
        max_out: int,
        final: str,
        turn: int,
        max_turns: int,
        over_cap: bool,
        effort: str | None,
    ) -> dict[str, Any]:
        target_model = provider_cfg["model"]
        kwargs: dict[str, Any] = {
            "model": target_model,
            "messages": messages,
            "tools": tools,
            "max_completion_tokens": max_out,
            "temperature": 0.6,
        }
        kwargs["tool_choice"] = (
            {"type": "function", "function": {"name": final}}
            if (turn == max_turns or over_cap)
            else "auto"
        )
        if over_cap:
            kwargs["tools"] = [t for t in tools if t["function"]["name"] == final]

        eff = effort or self.reasoning
        if (
            provider_cfg.get("supports_reasoning_effort")
            and target_model.startswith(("openai/gpt-oss", "qwen/"))
            and eff
        ):
            kwargs["reasoning_effort"] = eff
        return kwargs

    def _call_chain(
        self,
        *,
        role: str,
        messages: list[dict],
        tools: list[dict],
        max_out: int,
        final: str,
        turn: int,
        max_turns: int,
        over_cap: bool,
        effort: str | None,
    ) -> tuple[Any, str]:
        """依序嘗試 groq -> openrouter -> mistral -> gemini；遇到額度/限流則切下一個。"""
        last_exc: Exception | None = None

        for p in self._ensure_providers():
            if p["exhausted"]:
                continue

            kwargs = self._build_kwargs(
                provider_cfg=p,
                messages=messages,
                tools=tools,
                max_out=max_out,
                final=final,
                turn=turn,
                max_turns=max_turns,
                over_cap=over_cap,
                effort=effort,
            )
            try:
                resp = p["client"].chat.completions.create(**kwargs)
                return resp, p["name"]
            except Exception as exc:
                last_exc = exc
                if _is_quota_or_rate_error(exc):
                    p["exhausted"] = True
                    next_p = self.active_provider
                    next_desc = f"{next_p['name']} ({next_p['model']})" if next_p else "無剩餘可用後端"
                    print(
                        f"[fallback] {role}: {p['name']} ({p['model']}) 觸發限流/額度限制（{type(exc).__name__}），"
                        f"切換至 -> {next_desc}",
                        flush=True,
                    )
                    continue
                raise

        if last_exc is not None:
            raise RuntimeError(f"{role}: 所有已設定後端皆額度/頻率受限或失敗：{last_exc}") from last_exc
        raise RuntimeError(f"{role}: 沒有可用的 LLM 後端。")

    def run(
        self,
        *,
        role: str,
        system: str,
        user: str,
        final: str,
        use_tools: bool,
        max_turns: int = 12,
        context: dict | None = None,
        effort: str | None = None,
        token_cap: int | None = None,
    ) -> AgentResult:
        defs = (TOOL_DEFS if use_tools else []) + [_final_tool_def(final)]
        tools = self._tools(defs)
        validator = Draft202012Validator(FINAL_TOOLS[final][1])
        messages: list[dict] = [{"role": "system", "content": system}, {"role": "user", "content": user}]
        log: list[dict] = []
        usage = {"input": 0, "output": 0, "cache_read": 0, "providers": []}

        for turn in range(1, max_turns + 1):
            max_out = self.max_tokens
            need = 0
            cur = self.active_provider
            use_groq_pacing = bool(cur and cur["name"] == "groq" and self.tpm)
            if use_groq_pacing:
                prompt_est = est_tokens(json.dumps(messages, ensure_ascii=False)) + est_tokens(json.dumps(tools, ensure_ascii=False))
                max_out = min(self.max_tokens, 4500, int(self.tpm * 0.92) - prompt_est - 100)
                if max_out < 1200:
                    raise RuntimeError(
                        f"{role}: 預估 prompt {prompt_est} tokens，扣掉輸出後超過 TPM={self.tpm}。"
                        "請升級方案（調高 MTK_TPM_LIMIT）或精簡 prompts。"
                    )
                need = prompt_est + max_out
                self._pace(need)

            over_cap = token_cap is not None and (usage["input"] + usage["output"]) >= token_cap * 0.6
            resp, provider_name = self._call_chain(
                role=role,
                messages=messages,
                tools=tools,
                max_out=max_out,
                final=final,
                turn=turn,
                max_turns=max_turns,
                over_cap=over_cap,
                effort=effort,
            )
            if provider_name not in usage["providers"]:
                usage["providers"].append(provider_name)

            u = getattr(resp, "usage", None)
            if provider_name == "groq" and self.tpm:
                self.window.append((time.time(), getattr(u, "total_tokens", None) or need))
            if u:
                usage["input"] += getattr(u, "prompt_tokens", 0) or 0
                usage["output"] += getattr(u, "completion_tokens", 0) or 0

            msg = resp.choices[0].message
            calls = list(getattr(msg, "tool_calls", None) or [])
            amsg: dict[str, Any] = {"role": "assistant", "content": msg.content or ""}
            if calls:
                amsg["tool_calls"] = [
                    {
                        "id": c.id,
                        "type": "function",
                        "function": {"name": c.function.name, "arguments": c.function.arguments or "{}"},
                    }
                    for c in calls
                ]
            messages.append(amsg)

            if not calls:
                messages.append({"role": "user", "content": f"請呼叫 {final} 工具交付結果（不要只用文字回覆）。"})
                continue

            done_payload = None
            for c in calls:
                name = c.function.name
                try:
                    args = json.loads(c.function.arguments or "{}")
                except json.JSONDecodeError as e:
                    messages.append({"role": "tool", "tool_call_id": c.id, "content": f"參數不是合法 JSON：{e}。請重新呼叫。"})
                    continue
                if name == final:
                    errs = sorted(validator.iter_errors(args), key=lambda e: list(e.path))
                    if errs:
                        txt = "Schema 驗證失敗，請修正後重新呼叫：\n" + "\n".join(
                            f"- {'/'.join(map(str, e.path)) or '(root)'}: {e.message[:200]}" for e in errs[:10]
                        )
                        messages.append({"role": "tool", "tool_call_id": c.id, "content": txt})
                    else:
                        done_payload = args
                        messages.append({"role": "tool", "tool_call_id": c.id, "content": "received"})
                elif name in HANDLERS:
                    try:
                        out = HANDLERS[name](args)
                    except Exception as e:  # noqa: BLE001
                        out = {"ok": False, "error": f"{type(e).__name__}: {e}"}
                    log.append({"tool": name, "input": args, "output": out})
                    messages.append({"role": "tool", "tool_call_id": c.id, "content": _clip(out, 800 if self.tpm else 6000)})
                else:
                    messages.append({"role": "tool", "tool_call_id": c.id, "content": f"未知工具 {name}"})
            if done_payload is not None:
                return AgentResult(done_payload, log, usage, turn)
        raise RuntimeError(f"{role}: 超過 {max_turns} 回合仍未取得合法的 {final}")


def get_llm(mock: bool | None = None):
    """明確指定 mock 或 MTK_MOCK=1 才使用 mock；否則需至少設定一組 API Key。"""
    if mock is None:
        mock = os.environ.get("MTK_MOCK") == "1"
    if mock:
        from .mock import MockLLM
        return MockLLM()
    keys = (
        os.environ.get("GROQ_API_KEY", "").strip(),
        os.environ.get("OPENROUTER_API_KEY", "").strip(),
        os.environ.get("MISTRAL_API_KEY", "").strip(),
        os.environ.get("GEMINI_API_KEY", "").strip(),
    )
    if not any(keys):
        raise SystemExit(
            "缺少任何 LLM API Key（GROQ_API_KEY / OPENROUTER_API_KEY / MISTRAL_API_KEY / GEMINI_API_KEY），"
            "或加 --mock 做 dry-run。"
        )
    return GroqLLM()

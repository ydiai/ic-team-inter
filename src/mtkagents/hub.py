"""共同協作資料中心：任務狀態、工程規格、模擬證據、問題追蹤、決策紀錄、API 預算。

  state/tasks.json       任務狀態 + 工程規格（spec）+ 最新量測
  evidence/<date>/<prj>/ 模擬證據（netlist/腳本/工具輸出/metrics.csv/artifacts）
  state/issues.json      問題追蹤（由工程師 blocker 自動建立；主管裁決）
  state/decisions.jsonl  決策紀錄（派工、退件、變更請求裁決、問題處置、下一輪任務、預算）
  state/budget.json      API token 使用量（每日、每 agent）
"""
from __future__ import annotations

import csv
import datetime as dt
import io
import json
import re
from pathlib import Path

from .state import ROOT, STATE, _spec, read_json, write_json

EVIDENCE = ROOT / "evidence"
EFFORT_WEIGHT = {"low": 0.5, "medium": 1.0, "high": 1.6}


# ----------------------------------------------------------------- issues
def load_issues() -> dict:
    return read_json(STATE / "issues.json", {}) or {}


def save_issues(i: dict) -> None:
    write_json(STATE / "issues.json", i)


def _norm(s: str) -> str:
    return re.sub(r"\W+", "", s.lower())


def open_issues(issues: dict, pid: str) -> list[dict]:
    return [i for i in issues.get(pid, []) if i["status"] not in ("closed", "resolved")]


def ingest_engineer(issues: dict, rep: dict, date: dt.date) -> None:
    """blocker → issue；resolved ids → resolved；change_requests 配 CR id（會寫回 rep）。"""
    pid = rep["project_id"]
    suffix = pid.split("-")[1]
    lst = issues.setdefault(pid, [])
    for b in rep.get("blockers", []):
        ex = next((i for i in lst if i["id"] == b.get("issue_id")), None) or next(
            (i for i in lst if i["status"] != "closed" and _norm(i["title"]) == _norm(b["title"])), None)
        if ex:
            ex.update(last_seen=date.isoformat(), impact=b["impact"], needs_from=b["needs_from"],
                      workaround=b.get("workaround", ""), needed_by=b.get("needed_by", ""))
            if ex["status"] == "resolved":
                ex["status"] = "open"
            b["issue_id"] = ex["id"]
        else:
            iid = f"I-{suffix}-{len(lst) + 1:02d}"
            lst.append({"id": iid, "title": b["title"], "impact": b["impact"], "needs_from": b["needs_from"],
                        "workaround": b.get("workaround", ""), "needed_by": b.get("needed_by", ""),
                        "status": "open", "opened": date.isoformat(), "last_seen": date.isoformat(), "notes": []})
            b["issue_id"] = iid
    for rid in rep.get("resolved_issue_ids", []):
        for i in lst:
            if i["id"] == rid and i["status"] != "closed":
                i["status"] = "resolved"
                i["resolved"] = date.isoformat()
    for k, cr in enumerate(rep.get("change_requests", []), 1):
        cr["cr_id"] = f"CR-{date:%Y%m%d}-{suffix}-{k}"
        cr["status"] = "pending"


# -------------------------------------------------------------- decisions
def log_decision(date: dt.date, kind: str, pid: str, summary: str, detail=None) -> None:
    p = STATE / "decisions.jsonl"
    p.parent.mkdir(parents=True, exist_ok=True)
    rec = {"date": date.isoformat(), "kind": kind, "project_id": pid, "summary": summary}
    if detail:
        rec["detail"] = detail
    with p.open("a", encoding="utf-8") as f:
        f.write(json.dumps(rec, ensure_ascii=False) + "\n")


def recent_decisions(n: int = 12) -> list[dict]:
    p = STATE / "decisions.jsonl"
    if not p.exists():
        return []
    return [json.loads(l) for l in p.read_text(encoding="utf-8").splitlines()[-n:] if l.strip()]


def apply_review_hub(state: dict, issues: dict, review: dict, reports: dict, assignment: dict | None, date: dt.date) -> list[str]:
    notes: list[str] = []
    for pr in review["projects"]:
        pid = pr["project_id"]
        crs = {c["cr_id"]: c for c in (reports.get(pid) or {}).get("change_requests", [])}
        for d in pr.get("change_request_decisions", []):
            cr = crs.get(d["cr_id"])
            if not cr:
                notes.append(f"{pid}: 找不到變更請求 {d['cr_id']}")
                continue
            cr["status"] = d["decision"]
            cr["decision_reason"] = d["reason"]
            if d["decision"] == "approve" and cr["type"] == "spec_change" and cr.get("spec_change") and cr.get("task_id"):
                t = state["projects"][pid]["tasks"].get(cr["task_id"])
                sc = cr["spec_change"]
                if t:
                    for s in t["specs"]:
                        if s["name"] == sc["name"]:
                            old = f"{s['op']} {s['target']}"
                            s.update(_spec([sc["name"], sc.get("op", s["op"]), sc["target"], sc.get("unit", s["unit"]), s["cond"]]))
                            notes.append(f"{cr['task_id']} spec {sc['name']} 依變更請求 {cr['cr_id']} 由 {old} 改為 {s['op']} {s['target']}")
            log_decision(date, "change_request", pid, f"{d['cr_id']} {d['decision']}：{cr['title']}", d["reason"])
        for a in pr.get("issue_actions", []):
            iss = next((i for i in issues.get(pid, []) if i["id"] == a["issue_id"]), None)
            if not iss:
                continue
            iss["status"] = {"close": "closed", "escalate": "escalated", "keep": iss["status"],
                             "assign": "open"}.get(a["action"], iss["status"])
            iss["notes"].append(f"{date.isoformat()} {a['action']}: {a.get('note', '')}")
            log_decision(date, "issue", pid, f"{a['issue_id']} → {a['action']}", a.get("note", ""))
        for tv in pr.get("task_verdicts", []):
            if tv["verdict"] in ("rework", "hold"):
                log_decision(date, "task_verdict", pid, f"{tv['task_id']} {tv['verdict']}", tv["reason"])
        for nr in pr.get("next_round", []):
            log_decision(date, "next_round", pid, f"{nr.get('task_id', '')} {nr['priority']}：{nr['goal']}")
    for pr in (assignment or {}).get("projects", []):
        ba = pr.get("budget_allocation")
        if ba:
            log_decision(date, "budget", pr["project_id"], f"effort={ba['effort']}", ba.get("reason", ""))
    return notes


# --------------------------------------------------------------- evidence
def _safe(name: str) -> str:
    return re.sub(r"[^\w.\-]", "_", Path(name).name)[:80] or "file.txt"


def save_evidence(date: dt.date, rep: dict, tool_log: list) -> list[str]:
    pid = rep["project_id"]
    base = EVIDENCE / date.isoformat() / pid
    base.mkdir(parents=True, exist_ok=True)
    written: list[str] = []
    for tu in rep["task_updates"]:
        d = base / tu["task_id"]
        d.mkdir(exist_ok=True)
        buf = io.StringIO()
        w = csv.writer(buf)
        w.writerow(["name", "value", "unit", "condition", "provenance", "run_id", "log_path"])
        for m in tu.get("metrics", []):
            w.writerow([m["name"], m["value"], m["unit"], m["condition"], m["provenance"], m.get("run_id", ""), m.get("log_path", "")])
        (d / "metrics.csv").write_text(buf.getvalue(), encoding="utf-8")
        written.append(str((d / "metrics.csv").relative_to(ROOT)))
        for a in tu.get("artifacts", []):
            p = d / _safe(a["filename"])
            p.write_text(a["content"].rstrip() + "\n", encoding="utf-8")
            written.append(str(p.relative_to(ROOT)))
    for i, x in enumerate(tool_log, 1):
        ext = "cir" if x["tool"] == "run_ngspice" else "py"
        body = x["input"].get("netlist") or x["input"].get("code") or ""
        (base / f"tool{i}_{x['tool']}.{ext}").write_text(body, encoding="utf-8")
        out = x["output"]
        (base / f"tool{i}_{x['tool']}.out.txt").write_text(
            json.dumps({k: v for k, v in out.items() if k != "log_tail"}, ensure_ascii=False, indent=1)
            + "\n\n" + str(out.get("log_tail", "")), encoding="utf-8")
        written += [str((base / f"tool{i}_{x['tool']}.{ext}").relative_to(ROOT)),
                    str((base / f"tool{i}_{x['tool']}.out.txt").relative_to(ROOT))]
    return written


# ----------------------------------------------------------------- budget
def load_budget() -> dict:
    return read_json(STATE / "budget.json", {"days": {}}) or {"days": {}}


def _tot(u: dict | None) -> int:
    if not u:
        return 0
    if "input" in u:
        return int(u.get("input", 0)) + int(u.get("output", 0))
    return sum(_tot(v) for v in u.values() if isinstance(v, dict))


def record_usage(date: dt.date, agent: str, usage: dict | None) -> None:
    b = load_budget()
    day = b["days"].setdefault(date.isoformat(), {})
    day[agent] = day.get(agent, 0) + _tot(usage)
    write_json(STATE / "budget.json", b)


def budget_summary(cfg: dict, date: dt.date) -> dict:
    cap = int((cfg["org"].get("api_budget") or {}).get("daily_tokens", 0) or 0)
    b = load_budget()["days"]
    today = sum(b.get(date.isoformat(), {}).values())
    prev = sorted(k for k in b if k < date.isoformat())[-7:]
    avg = int(sum(sum(b[k].values()) for k in prev) / len(prev)) if prev else 0
    yday = sum(b[prev[-1]].values()) if prev else 0
    return {"cap": cap, "used_today": today, "yesterday": yday, "avg_7d": avg,
            "remaining": (cap - today) if cap else None,
            "by_agent_yesterday": b.get(prev[-1], {}) if prev else {}}


def engineer_token_cap(cfg: dict, date: dt.date, assignment: dict | None, pid: str) -> tuple[int | None, str]:
    """依主管的 budget_allocation 與當日剩餘額度，算出該工程師本次可用 token 上限。"""
    bs = budget_summary(cfg, date)
    if not bs["cap"]:
        return None, "medium"
    share = float((cfg["org"].get("api_budget") or {}).get("engineer_share", 0.6))
    pool = max(bs["remaining"], 0) * 1.0 if bs["remaining"] is not None else 0
    pool = min(pool, bs["cap"] * share)
    weights = {}
    for p in cfg["projects"]:
        e = "medium"
        pr = next((x for x in (assignment or {}).get("projects", []) if x["project_id"] == p["id"]), None)
        if pr and pr.get("budget_allocation"):
            e = pr["budget_allocation"]["effort"]
        weights[p["id"]] = (e, EFFORT_WEIGHT.get(e, 1.0))
    total = sum(w for _, w in weights.values()) or 1
    effort, w = weights[pid]
    return int(pool * w / total), effort

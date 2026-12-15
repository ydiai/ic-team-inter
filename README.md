# MTK-style 設計處：主管 Agent × 工程師 Agent（GitHub Actions）

> 虛構情境：仿台灣 IC 設計公司第一線流程（Analog / Digital / PMIC / ASIC / RFIC），使用公開的業界流程與商用 EDA 工具名稱。人名、專案、數值皆為虛構，**非任何公司內部資料**。

## 每天發生什麼（週一~週五，台北時間 09:00 起，一條流水線 `daily.yml`）
| 步驟 | Job | 角色 | 產出 |
|---|---|---|---|
| 1 | `assign` | **主管 agent** 讀專案狀態/排程餘裕/昨日回報 → 派工，commit 後開當日 Issue | `reports/<date>/01_manager_assignment.md` |
| 2 | `engineers`（matrix，每專案一個實例） | 派工 commit 完**立刻**觸發：**工程師 agent** 收到派工後開工，呼叫 ngspice/Python，產出 EOD 回報 | artifact `eng_<PRJ>.json` |
| 3 | `review` | 套用進度（程式把關）→ **主管審閱**（退件/風險/給處長簡訊）；週五加**週報**；發佈到 Issue | `10_eng_*.md`、`20_manager_review.md`、`00_DAILY_SUMMARY.md`、`reports/DASHBOARD.md` |

報告內的工作時間戳是模擬整個工作日（09:30~19:00）的紀錄；實際上整條流程在 09:00 後連續跑完。

狀態（`state/tasks.json`、`state/risks.json`、`state/daily/*.json`）每天 commit 回 repo，隔天主管/工程師從這裡接續。

## 部署
```bash
export GROQ_API_KEY=gsk_...
./scripts/deploy.sh my-mtk-team          # 需要 gh CLI 已登入；預設 private repo
```
或手動：建立 repo → push → Settings→Secrets 新增 `GROQ_API_KEY` → Settings→Actions→General 把 Workflow permissions 設為 *Read and write*。
- 後端為 **Groq**（OpenAI 相容 function calling）。模型預設 `openai/gpt-oss-120b`；要換用 repo variable `MTK_MODEL`（例：`qwen/qwen3.8-27b`、`llama-3.3-70b-versatile`），推理強度用 `MTK_REASONING`（low/medium/high）。
- 手動測試：Actions → 選 workflow → Run workflow，可填 `date`、勾 `mock`（不花錢）或 `force`（假日也跑）。
- 本機：`pip install -r requirements.txt && PYTHONPATH=src python -m mtkagents run-day --date 2026-12-15 --mock`。

## 架構（Manager ⇄ Engineer ⇄ 共同協作資料中心）
```
Manager Agent（決策中心）                    Engineer Agent（技術執行中心，×5 領域實例）
 · 專案進度與風險分析（程式帳+LLM 判斷）  ──派發任務/設計規格──▶  · 五大 IC 領域工程分析
 · 任務分配與優先級（P0/P1/P2）                                   · SPICE(ngspice)/PVT/EDA(推估) 執行
 · 工程資源及 API 預算管理（budget_allocation）                   · 指標解析及規格驗證（spec PASS/FAIL）
 · 審核交付成果（退件/裁決變更請求/處置 issue）◀─結果/風險/變更請求─ · 問題定位與改善建議
 · 決定下一輪工程任務（next_round）                               · 提交工程證據及狀態
                    ▲                         ▲
                    └──── 共同協作資料中心 ────┘
   state/tasks.json（任務狀態+工程規格）｜evidence/（模擬證據）｜state/issues.json（問題追蹤）
   state/decisions.jsonl（決策紀錄）｜state/budget.json（API 預算）｜reports/（人類可讀報告與 Dashboard）
```
- **API 預算**：`config/projects.yaml → org.api_budget.daily_tokens`。主管看到昨日/近 7 日用量與剩餘額度後，為每個專案分配 effort（low/medium/high）；程式依此換算每位工程師的 token 上限，用到 60% 即強制收斂交付。
- **變更請求**：工程師可提 spec_change/schedule/resource/design；主管裁決 approve/reject/defer，核准的 spec 變更由程式改寫 spec 並記入決策紀錄。
- **問題追蹤**：工程師 blocker 自動登錄成 `I-xxx-NN`，主管用 `issue_actions` 處置（close/escalate/assign/keep）。
- **決策紀錄**：派工、預算分配、退件、變更請求、問題處置、下一輪任務全部寫入 `state/decisions.jsonl`，隔天主管派工會承接「昨晚決定的下一輪任務」。

## 這個設計如何避免「AI 編故事」
1. **數字帳由程式管**：進度不能倒退、單日有上限、`done` 需 100% 且所有 spec PASS；排程餘裕（EDF 負載 + 清單外工作占比）由程式算。工程師虛報會被截斷並記錄在報告。
2. **來源標示**：🧪 = 真的跑了 `ngspice`/Python；🎭 = 角色扮演的推估（模擬 Spectre/PrimeTime/Calibre…，不是真 EDA 輸出）。沙盒沒有 foundry PDK，ngspice 只做 behavioral sanity check。
3. **主管會審**：TT-only、缺 corner/MC、缺 run ID、數字不自洽、artifact（netlist/SDC/UPF）錯誤 → 退件並壓回進度。

## 客製
- 專案、人設、spec、里程碑：`config/projects.yaml`（新增專案 = 新增一段，matrix 自動多一個工程師）。
- 假日：`config/holidays.yaml`（**2027 春節日期為估計，請依人事行事曆校正**）。
- 主管/工程師行為：`prompts/manager.md`、`prompts/engineer.md`；領域技術細節：`prompts/domain/*.md`。
- Few-shot 範例：`prompts/examples/`（`engineer_report_<domain>.json` 會自動載入該領域工程師）。

## Groq 免費層（TPM 8000）預算模式
Groq 的 TPM 是「每次請求的 prompt + 輸出上限」都要小於上限，否則直接 413。預設 `MTK_TPM_LIMIT=8000` 會自動啟用預算模式：
- 主管派工/審閱改成**每專案一次呼叫**（morning 5 次、review 5 次）；工程師本來就一專案一次；
- 使用 `prompts/compact/*` 精簡 prompt、只帶相關領域卡與精簡事實區塊，移除 schema 描述與 few-shot；
- LLM 層以滑動視窗節流（超過就等待），工程師 matrix 一次只跑 1 個。整個流程約 30~40 分鐘，細節會比完整模式少。
- 升級 Developer tier 後，在 Settings→Variables 把 `MTK_TPM_LIMIT` 設為 `0`，即回到完整模式（跨專案一次看全部、含 few-shot、輸出更詳細）。
- 免費層還有每日 token 上限（TPD），若出現每日額度 429，請隔天再跑或升級。

## 成本與限制
- 每天約 7 次 LLM 呼叫（派工 1、工程師 5、審閱 1，週五 +1），工程師含工具來回；每次 prompt 約 1.5~3 萬 tokens。**Groq 有每分鐘 token（TPM）限制，免費層可能不夠**，建議用 Developer 方案；429 會自動退避重試，matrix 已限制同時 2 個。若遇到單次請求超過 TPM（413），可換更高額度的模型或精簡 `prompts/domain/*.md`。
- 排程為 UTC cron，GitHub 可能延遲數分鐘；排程 workflow 只在預設分支執行。
- 工程師可執行 LLM 產生的 ngspice/Python：已限制關鍵字、清空環境變數（拿不到 API key/token）、逾時；但仍建議用 private repo。
- 範例報告：`examples/`（手寫，展示細節程度）。

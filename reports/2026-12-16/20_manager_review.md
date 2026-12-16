# 🔍 主管晚間審閱 — 2026-12-16（週三）
**林建宏 (Jason Lin)**

## 總評
【PRJ-A1】工程師未交付 TT/SS/-40C/Monte Carlo 數據，且僅提供 25°C TT 結果，違反 TT-only 不接受政策。需立即補齊所有 corner 與 MC run ID，並上傳至 Confluence/Jira。

【PRJ-D1】STA results show WNS meets target across all corners, but TT corner TNS at -0.73ns is close to the -1ns budget and may require further optimization. CDC waiver sign‑offs are complete with zero violations. License queue remains a blocker for additional corner runs.

【PRJ-P1】2026-12-16 PRJ-P1 無任何 EOD 回報（job 失敗/逾時），無 run ID、Bode、corner 數字與 evidence 路徑，無法驗收，不接受 TT-only 或口頭『應該沒問題』。程式帳維持 52.7%，餘裕僅 +3.4 人天、燈號 Y，T-20 工作天至 2027-01-15 Post-layout loop & transient signoff，今日零產出已實質侵蝕餘裕。I-P1-01 license 排隊 needed_by 明日，必須 escalate 至 CAD，並要求 Eric 明日 09:30 前補齊完整回報與重跑計畫。

【PRJ-S1】PRJ-S1 週三晚間審閱：工程師黃柏翰遺失 2026-12-16 每日回報（job 失敗/逾時），導致進度燈號 R 維持不確定性。已追蹤並要求明 morning 前補提遺失回報。I-S1-01 授權排隊需要 CAD 資源明天，已標記 escalate。風險 R-A1-01 維持開放，密切監控整體進度與 tape-out 截止 2027-01-15。

【PRJ-R1】test

---
## PRJ-A1 · 張志豪 (Kevin Chang) — ❌ REWORK
餘裕 **+2.9** 人天｜整體進度 43.7%｜系統燈號 🟡
### 審閱意見
| 嚴重度 | Task | 意見 | 明天要補 |
|---|---|---|---|
| ⛔ blocker | T-A1-01 | 缺少 SS/-40C 0.81V corner 的 post-layout SNDR/ENOB 數據，無法驗證 spec。 | 立即在 LSF 上提交相應 run，完成後上傳 log 至 /proj/PRJ-A1/analog/postlayout/run_20261216_ADC_SSneg40C_01.log。 |
| 🔶 major | T-A1-02 | Monte Carlo runs 未提供，σ、3σ 未報告，違反風險 R-A1-02 的對策。 | 在兩個 LSF 節點平行跑 100 runs，完成後上傳結果至 /proj/PRJ-A1/analog/mc/comp_offset/run_20261216_MC_Comp_01.csv。 |
| ⛔ blocker | T-A1-01 | 未提交任何 run ID 與 log，Evidence 不足。 | 所有測試必須以 run_<YYYYMMDD>_<task>_<tag> 命名，並在 Confluence 中建立對應頁面。 |

### Task 判定
- **T-A1-01** → `rework`（進度壓回 ≤30%）：缺失關鍵 corner 與 Monte Carlo 數據，需補齊。
- **T-A1-02** → `rework`（進度壓回 ≤20%）：Monte Carlo 未完成，影響風險 R-A1-02。

### 問題追蹤處置
- **I-A1-01** → `escalate`：PDK PTAT resistor model 延遲，已通知 Foundry FAE，加速提供。
- **I-A1-02** → `assign`：License 排隊屬 blocker，指派 CAD admin 立即釋放 2 份 Spectre license。

### 🔁 下一輪工程任務
- **P0 · T-A1-01**：完成 post-layout SS/-40C 0.81V corner SNDR ≥ 62 dB，ENOB ≥ 9.9 bits，並提供 run ID run_20261216_ADC_SSneg40C_01
- **P1 · T-A1-02**：Monte Carlo 100 runs for comparator offset, report σ ≤ 0.5 mV, 3σ ≤ 1.5 mV, run ID run_20261216_MC_Comp_01

### 排程預測
因缺少 SS/-40C 與 MC 數據，預計延遲 2 個工作日至 2026-12-20 完成 post-layout signoff，仍可在 T-15 前完成最終 signoff。

### Risk register 更新
| ID | 風險 | 機率 | 衝擊 | 對策 | Owner | 狀態 |
|---|---|---|---|---|---|---|
| R-A1-02 | Bandgap TC >25 ppm at -40C | M | H | 加速 Monte Carlo，確保 100 runs 完成於 2026-12-20 前。 | Kevin Chang | open |
| R-A1-01 | 排程餘裕不足 | M | M | 若 License 排隊持續超過 4 小時，立即申請臨時額外 license。 | Kevin Chang | open |

### 明日重點
- Kevin 完成 post-layout SS/-40C 0.81V corner 的 ADC SNDR/ENOB 測試並產出 run ID。
- 完成 Monte Carlo 100 runs，統計 σ 與 3σ，並上傳至 Confluence。

**Coaching**：強調所有 corner 必須在同一天完成回報，並確保 run ID 與 log 路徑完整上傳。
---
## PRJ-D1 · 吳宜庭 (Ting Wu) — ❌ REWORK
餘裕 **+21.1** 人天｜整體進度 49.5%｜系統燈號 🟢
### 審閱意見
| 嚴重度 | Task | 意見 | 明天要補 |
|---|---|---|---|
| 🔶 major | STA-20261216 | TT corner TNS = -0.73ns (budget -1ns). Needs additional hold analysis and netlist optimization to increase timing slack. | Run hold analysis for TT corner and explore netlist optimizations on the longest paths. |
| ⛔ blocker | STA-20261216 | STA license queue may delay further corner runs. | Coordinate with CAD team to prioritize PrimeTime license allocation or secure additional fallback licenses. |
| 🔹 minor | CDC-20261216 | CDC waiver tracker updated, but ensure owner sign‑off documentation is archived for tape‑out audit. | Prepare CDC sign‑off matrix and attach to Confluence page. |

### Task 判定
- **STA-20261216** → `rework`（進度壓回 ≤5%）：TT corner TNS close to budget and license queue blocker.
- **CDC-20261216** → `accept`：CDC waiver sign‑off completed with zero violations.

### 問題追蹤處置
- **I-D1-01** → `keep`：License queue still open; monitor until resolved.

### 🔁 下一輪工程任務
- **P1 · STA-20261217**：Complete TT corner hold analysis and achieve TNS <= -0.9ns.
- **P2 · CDC-20261217**：Archive CDC waiver sign‑off matrix and link in Confluence.

### 排程預測
Assuming license issue resolved by 2026-12-18, TT hold analysis and netlist tweaks will require ~1.5 days. Overall timing closure remains on track for 2027-01-29 deadline.

### Risk register 更新
| ID | 風險 | 機率 | 衝擊 | 對策 | Owner | 狀態 |
|---|---|---|---|---|---|---|
| R-D1-01 | Schedule margin insufficient for remaining timing closure | M | M | Add one additional RTL engineer for timing closure support. | Ting Wu | open |

### 明日重點
- STA-20261217: Hold analysis for TT corner and netlist optimization.
- CDC-20261217: Finalize CDC sign‑off matrix for manager review.
---
## PRJ-P1 · 陳冠宇 (Eric Chen) — 🚨 ESCALATE
餘裕 **+3.4** 人天｜整體進度 52.7%｜系統燈號 🟡
### 審閱意見
| 嚴重度 | Task | 意見 | 明天要補 |
|---|---|---|---|
| ⛔ blocker | PRJ-P1-EOD-20261216 | 今日無 EOD 回報：無實際工時、bsub/ngspice run ID、log 路徑、corner/溫度/電壓、pre-/post-layout 標示，進度不得調升，程式 52.7% 維持不變。 | Eric Chen 本人於 2026-12-17 09:30 前補送完整 EOD，附 job 失敗 error log、今日實際執行指令與重跑計畫、run ID 與 /proj/P1/… log 路徑；若為 license 阻擋，列出排隊時間與 bsub job id。needed_by 2026-12-17 09:30，owner Eric Chen。 |
| 🔶 major | PRJ-P1-POSTLAYOUT-LOOP | T-20 signoff 前仍缺 post-layout 閉迴路證據：SS/-40C/VIN=2.5V 與 FF/150C/VIN=5.5V 兩端 Bode 的 PM/GM/fc、VOUT=0.5~1.1V DVS transient 皆未提交，TT-only 不接受。 | 補齊兩端 corner post-layout Bode 與 load transient，逐項標明 corner/溫度/電壓/pre- or post-layout/run ID，驗收門檻 PM≥55°、GM≥10dB、fc=fsw/6~fsw/10；未達標須附補償調整與重跑 run ID，不得只報 TT 數字。 |
| 🔶 major | PRJ-P1-FMEA | 保護機制 FMEA 無今日證據：OCP 精度、SCP hiccup、UVLO hysteresis、OVP、OTP 150°C trim 的觸發/延遲/恢復/誤觸發 case 未回報。 | 明日回報逐 case 列觸發條件、延遲、恢復方式與 pass/fail，OCP ±8% 須在 FF/SS 兩端corner驗證並附 run ID/log 路徑，缺 case 明列為 open issue 與 needed_by。 |

### Task 判定
- **PRJ-P1-EOD-20261216** → `rework`（進度壓回 ≤52.7%）：無 EOD 回報、無 evidence，證據不足，進度 cap 在程式帳 52.7%，不得上調。
- **PRJ-P1-POSTLAYOUT-LOOP** → `hold`（進度壓回 ≤52.7%）：缺 SS/-40C/VIN=2.5V 與 FF/150C/VIN=5.5V post-layout Bode/transient run ID，T-20 signoff 前暫停驗收，待明日補件。
- **PRJ-P1-FMEA** → `hold`（進度壓回 ≤52.7%）：OCP/SCP/UVLO/OVP/OTP FMEA 無今日結果與 run ID，待明日逐 case 補證據後再驗收。

### 問題追蹤處置
- **I-P1-01** → `escalate`：license 排隊 needed_by 明天 2026-12-17，仍未解且今日無回報證實阻擋 post-layout ngspice 驗證。請 CAD 主管明日 09:30 前優先 PMIC-BUCK2P license 並回覆排隊時間；未解直接 escalate 陳處長，評估對 T-20 signoff 衝擊。

### 🔁 下一輪工程任務
- **P0 · PRJ-P1-POSTLAYOUT-LOOP**：補齊 post-layout Bode/transient 兩端 corner：SS/-40C/VIN=2.5V/VOUT=1.1V/8A 與 FF/150C/VIN=5.5V，標明 PM/GM/fc 與 run ID/log 路徑，門檻 PM≥55°、GM≥10dB。
- **P1 · PRJ-P1-FMEA**：提交保護 FMEA 逐 case 證據：OCP ±8%（FF/SS）、SCP hiccup、UVLO hysteresis、OVP、OTP 150°C trim，含觸發/延遲/恢復/誤觸發與 run ID。

### 排程預測
依程式帳：整體 52.7%，清單內剩餘 18.9 人天 + 清單外 27.2 人天 = 46.1 人天，vs tape-out 容量 49.5 人天（33 工作日×FTE×focus），餘裕 +3.4 人天、燈號 Y，僅約容量 6.9%。里程碑 Post-layout signoff 2027-01-15（T-20）、Layout freeze 2027-01-22（T-25）、Tape-out 2027-02-03（T-33）。今日零回報若再延續 2-3 天即吃掉全部餘裕，forecast 為黃燈偏紅，須保 critical path、不得樂觀上調。

### Risk register 更新
| ID | 風險 | 機率 | 衝擊 | 對策 | Owner | 狀態 |
|---|---|---|---|---|---|---|
| R-A1-01 | Post-layout loop verification delay due to missing simulation data | H | M | Enforce daily report compliance; Eric 明日 09:30 前補 EOD 與失敗 log；每日追蹤 license queue 與 bsub ngspice runs；缺 SS/-40C 與 FF/150C 兩端 corner 不得 signoff。 | Eric Chen | mitigating |
| R-P1-01 | [mock] 排程餘裕不足 | H | H | [mock] 加人力之外，優先保 Post-layout loop & transient signoff critical path；向陳處長申請 CAD license 優先與必要 FTE 支援；每日 EOD 追蹤，餘裕 +3.4 人天跌破 0 即升級。 | 陳冠宇 (Eric Chen) | mitigating |
| R-P1-02 | EOD report missing / evidence not submitted 2026-12-16 | H | M | 明日 09:30 前補齊含 run ID、log 路徑、corner 條件之回報；若 job 失敗附 error log 與重跑排程；未補齊即 escalate 至陳處長並凍結進度上調。 | Eric Chen | mitigating |

### 明日重點
- 09:30 前補齊 2026-12-16 EOD、失敗 log、重跑計畫與 license 排隊紀錄
- 追蹤 I-P1-01 CAD license，確保 post-layout ngspice 可跑
- 補 SS/-40C/VIN=2.5V 與 FF/150C/VIN=5.5V post-layout Bode PM/GM/fc
- 補保護 FMEA OCP/SCP/UVLO/OVP/OTP 逐 case 結果

**Coaching**：Eric 習慣穩健看 corner 是優點，但文件與 evidence 路徑不能再缺：沒有 run ID/log 就等於沒跑。明日回報請先列 run ID、路徑、corner 條件再談結論；job 失敗要主動附 log 與重跑時間，不要等主管追。
---
## PRJ-S1 · 黃柏翰 (Brian Huang) — ✅ ACCEPT（附意見）
餘裕 **-1.6** 人天｜整體進度 61.7%｜系統燈號 🔴
### 審閱意見
| 嚴重度 | Task | 意見 | 明天要補 |
|---|---|---|---|
| 🔶 major | PRJ-S1-DAILY-REPORT | 工程師黃柏翰未在 2026-12-16 提交每日回報（job 失敗/逾時），導致進度燈號 R 的不確定性並阻礙每日風險監控。 | 工程師必須在 2026-12-17 前補提遺失的每日回報，並說明當天活動與 blocking issue（特別是 licence 排隊 I-S1-01）。 |

### Task 判定
- **PRJ-S1-OVERALL** → `rework`（進度壓回 ≤100%）：Missing daily report requires补提 to maintain schedule visibility

### 問題追蹤處置
- **I-S1-01** → `escalate`：License 排隊需要 CAD 資源，needed_by 2026-12-17。需要協調與 CAD 團隊確保明天可用。

### 🔁 下一輪工程任務
- **P0 · PRJ-S1-DAILY-REPORT-COMPLETE**：補提遺失的 2026-12-16 每日回報，說明當天活動與 licence 狀態
- **P1 · PRJ-S1-LICENSE-CAD-COORDINATE**：協調與 CAD 團隊確保 license 資源明天可用，支援 I-S1-01 解決方案

### 排程預測
Red light maintained until daily report补提 by 2026-12-17. Potential 1-2 day schedule slip if report not补提, but overall tape-out timeline still achievable with immediate补提.

### Risk register 更新
| ID | 風險 | 機率 | 衝擊 | 對策 | Owner | 狀態 |
|---|---|---|---|---|---|---|
| R-A1-01 | Missing daily report causing schedule uncertainty | M | H | Enforce daily report compliance; assign backup engineer for critical path tasks. 工程師已通知補提遺失的回報並協調 CAD 資源。 | Jason Lin | mitigating |

### 明日重點
- 補提遺失的每日回報 (PRJ-S1-DAILY-REPORT)
- 協調 licence CAD 資源 (I-S1-01)
- 追蹤 NPU4 進度以盡量減少滯後
---
## PRJ-R1 · 劉雅婷 (Tina Liu) — ✅ ACCEPT
餘裕 **+3.8** 人天｜整體進度 41.6%｜系統燈號 🟡
### 審閱意見
| 嚴重度 | Task | 意見 | 明天要補 |
|---|---|---|---|

### 排程預測
test
---
⚠️ 未收到回報的專案：PRJ-A1, PRJ-P1, PRJ-S1

## 🚨 Escalations
- Kevin Chang 未於 2026-12-16 提交 post-layout 驗證回報，影響進度追蹤與風險評估。
- I-P1-01 license 排隊 needed_by 2026-12-17，owner CAD，阻擋 PRJ-P1 post-layout ngspice 驗證，請 CAD 主管優先處理
- Eric Chen 2026-12-16 EOD 缺交，T-20 signoff 風險升至 H，請陳處長知悉並支援明日追蹤
- I-S1-01 license CAD resource needed by 2026-12-17

## 📨 給處長的簡訊
> 【PRJ-A1】Kevin 未交付關鍵 SS/-40C 與 Monte Carlo 數據，風險 R-A1-02 可能導致 Bandgap TC 超規，需即時介入資源與 license，預計延遲 2 天。
> 【PRJ-D1】STA passes WNS but TT TNS margin is tight; license queue remains a blocker. CDC waivers cleared. Recommend immediate TT hold analysis and license resolution to stay on schedule.
> 【PRJ-P1】陳處長，PRJ-P1 今日無 EOD 回報，程式進度 52.7%、餘裕僅 +3.4 人天（燈號 Y），T-20 至 2027-01-15 post-layout signoff 風險升高。I-P1-01 license 排隊 needed_by 明日已 escalate CAD，請處長協助優先 license；明日 09:30 未補齊回報將再升級。
> 【PRJ-S1】PRJ-S1: 工程師黃柏翰今日遺失每日回報（job 失敗/逾時），導致進度燈號 R 維持不確定性。已追蹤並要求明 morning 前補提遺失回報。I-S1-01 授權排隊需要 CAD 資源明天，已標記 escalate。風險 R-A1-01 維持開放，密切監控整體進度與 tape-out 截止 2027-01-15。
> 【PRJ-R1】test

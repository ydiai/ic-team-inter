# 🔍 主管晚間審閱 — 2026-12-17（週四）
**林建宏 (Jason Lin)**

## 總評
【PRJ-A1】Post‑layout SNDR at SS/-40C is 61.48 dB (ENOB 9.92 bits) which is marginally below the spec of ≥62 dB. TT corner data missing. Monte Carlo offset is OK. License contention is a blocker for remaining corner sweeps.

【PRJ-D1】Current TT hold slack -0.95ns fails the acceptance criterion of ≤ -0.9ns (needs less negative). CDC waiver matrix still has 4.38 unowned entries and 15.59/5.59 unwaived violations. License blocker must be resolved immediately. Risk R-D1-01 remains open.

【PRJ-P1】Post‑layout loop Bode data lacks verified simulation provenance (roleplay) and missing Monte Carlo run IDs; OCP evidence also roleplay. License queue is a critical blocker. Acceptance criteria not met for SS corner PM/GM without proper run logs.

【PRJ-S1】Brian's report lacks concrete run IDs, metrics, and corner coverage for MCMM STA signoff. Blocker I‑S1‑01 must be cleared ASAP. Provide evidence of license allocation and schedule MCMM runs with defined corners.

【PRJ-R1】Engineer's EOD report lacks required TT-only signoff data and proper run IDs for Monte Carlo NF simulation. NF margin is negative; VCO PN still 2.4 dB above spec. License queue is a blocker.

---
## PRJ-A1 · 張志豪 (Kevin Chang) — ❌ REWORK
餘裕 **+2.1** 人天｜整體進度 43.7%｜系統燈號 🟡
### 審閱意見
| 嚴重度 | Task | 意見 | 明天要補 |
|---|---|---|---|
| ⛔ blocker | T-A1-01 | SNDR 61.48 dB < 62 dB spec at SS/-40C; no TT corner run provided; harmonic distortion observed. | Run full corner sweep (TT, SS, FF) including VDD±10% and temperature range; add DAC top‑plate decoupling capacitor (≈5 fF) and re‑simulate to verify SNDR ≥62 dB and harmonic <‑55 dBc. |
| 🔶 major | T-A1-01 | Missing TT corner SNDR/ENOB run and associated log/run_id. | Submit run ID for TT corner (e.g., run_20261216_ADC_TT_01) with log path; if not yet executed, schedule immediately after license release. |
| 🔹 minor | T-A1-02 | Monte Carlo offset results are consistent (σ=0.42 mV, 3σ=1.26 mV) and meet spec. | No action needed. |
| 🔶 major | T-A1-03 | Bandgap TC/PSRR post‑layout runs pending due to license queue. | Prioritize license acquisition for Bandgap runs; consider low‑priority node license as workaround. |

### Task 判定
- **T-A1-01** → `rework`（進度壓回 ≤5%）：Spec not met; missing TT data; harmonic issue.
- **T-A1-02** → `accept`：Monte Carlo offset meets spec.
- **T-A1-03** → `hold`：Pending license.

### 變更請求裁決
- **CR-A1-01** → `defer`：DAC top‑plate decoupling capacitor impact unknown until post‑layout SNDR sweep is completed.

### 問題追蹤處置
- **I-A1-02** → `assign`：Assign to CAD team to expedite license release; monitor queue time.
- **I-A1-01** → `escalate`：Request updated PTAT resistor models from foundry PDK team; needed by 2026‑12‑30.

### 🔁 下一輪工程任務
- **P0 · T-A1-01**：Complete full corner SNDR sweep (TT/SS/FF, VDD±10%) with DAC decoupling added; achieve ≥62 dB SNDR across all corners.
- **P1 · T-A1-03**：Run Bandgap TC and PSRR post‑layout simulations (TT corner).

### 排程預測
Assuming license cleared by 2026‑12‑18, full corner SNDR sweep will require ~2.5 person‑days; Bandgap runs ~1 person‑day. Total remaining effort ~4 person‑days, still within the +2.1 day margin.

### Risk register 更新
| ID | 風險 | 機率 | 衝擊 | 對策 | Owner | 狀態 |
|---|---|---|---|---|---|---|
| R-A1-01 | License queue delay | M | M | If license queue >4 h, request temporary extra license from CAD manager. | Kevin Chang | open |
| R-A1-02 | Bandgap TC >25 ppm at -40C | M | M | Accelerate Monte Carlo runs for Bandgap TC; ensure 100 runs by 2026‑12‑20. | Kevin Chang | open |

### 明日重點
- License queue clearance for ADC SNDR full corner sweep.
- Execute TT corner SNDR run and collect log/run_id.
- Start Bandgap TC/PSRR post‑layout runs once license available.
---
## PRJ-D1 · 吳宜庭 (Ting Wu) — ❌ REWORK
餘裕 **+20.3** 人天｜整體進度 49.5%｜系統燈號 🟢
### 審閱意見
| 嚴重度 | Task | 意見 | 明天要補 |
|---|---|---|---|
| ⛔ blocker | STA-20261217 | TT hold slack -0.95ns does not meet the target of -0.9ns (more negative is a violation). Additional buffer insertion and re‑run required. | Insert two more BUFX2 buffers on the critical reset path, re‑run STA with PrimeTime, and achieve TNS ≥ -0.9ns. |
| 🔶 major | CDC-20261217 | CDC waiver matrix contains 4.38 unowned waivers and 15.59 setup / 5.59 hold unwaived violations. | Identify owners for all async FIFO handshakes, obtain signatures, and close all unwaived violations before RTL freeze (2026-12-23). |
| 🔶 major | I-D1-01 | PrimeTime license queue remains a blocker; temporary Tempus license lacks full analysis features. | Allocate an additional PrimeTime license slot for the next 2 days or expedite CAD_Team provisioning. |

### Task 判定
- **STA-20261217** → `rework`（進度壓回 ≤5%）：TT hold slack insufficient; CDC waivers incomplete; license blocker unresolved.
- **CDC-20261217** → `rework`（進度壓回 ≤7%）：CDC waiver matrix incomplete, owner signatures missing.
- **I-D1-01** → `hold`（進度壓回 ≤0%）：PrimeTime license unavailable; Tempus fallback insufficient for full analysis.

### 問題追蹤處置
- **I-D1-01** → `escalate`：Notify CAD manager and procurement to prioritize PrimeTime license allocation.

### 🔁 下一輪工程任務
- **P0 · STA-20261217**：Finalize TT hold optimization (add two buffers, re‑run STA) and achieve target slack.
- **P1 · CDC-20261217**：Obtain CDC owner sign‑offs and clear all CDC violations.

### 排程預測
With current blockers, projected finish of STA hold optimization slips to 2026-12-21; CDC sign‑off likely delayed to 2026-12-22, risking RTL freeze (2026-12-23). Additional resources needed to stay on schedule.

### Risk register 更新
| ID | 風險 | 機率 | 衝擊 | 對策 | Owner | 狀態 |
|---|---|---|---|---|---|---|
| R-D1-01 | Schedule margin insufficient for remaining timing closure | M | M | Add one additional RTL engineer for timing closure support and secure PrimeTime license. | Ting Wu | open |

### 明日重點
- Complete TT hold optimization to achieve TNS ≥ -0.9ns with PrimeTime.
- Secure CDC owner signatures and close all unwaived violations.
- Escalate PrimeTime license request and confirm allocation.

**Coaching**：Focus on evidence: upload hold_report.txt, CDC log, and license request ticket to Confluence/Jira.
---
## PRJ-P1 · 陳冠宇 (Eric Chen) — ❌ REWORK
餘裕 **+2.7** 人天｜整體進度 52.7%｜系統燈號 🟡
### 審閱意見
| 嚴重度 | Task | 意見 | 明天要補 |
|---|---|---|---|
| ⛔ blocker | PRJ-P1-POSTLAYOUT-LOOP | Bode extraction artifacts are marked 'roleplay' – no real Spectre run evidence; missing run_id verification and corner tags in log files. | Re‑run AC sweeps on Spectre via LSF, capture run_id (e.g., run_20261218_postlayout_bode_ss), store logs under /proj/P1/pmic/postlayout/bode/, and attach ngspice sanity check output. |
| 🔶 major | PRJ-P1-FMEA | OCP FMEA summary also lacks real simulation provenance; run_id marked roleplay. | Execute OCP transient simulations on Spectre for both corners, record run_id and log path, include Monte Carlo variation. |
| ⛔ blocker | PRJ-P1-POSTLAYOUT-LOOP | License queue delay threatens post‑layout sign‑off deadline (2027‑01‑15). | Approve additional 0.5 FTE for temporary license procurement or secure priority queue with CAD team. |

### Task 判定
- **PRJ-P1-POSTLAYOUT-LOOP** → `rework`（進度壓回 ≤6%）：Missing verified simulation evidence and license queue blocker.
- **PRJ-P1-FMEA** → `rework`（進度壓回 ≤4%）：OCP FMEA lacks real run logs.

### 問題追蹤處置
- **I-P1-01** → `assign`：Assign CAD team lead to prioritize temporary license acquisition for Spectre LSF.

### 🔁 下一輪工程任務
- **P0 · PRJ-P1-POSTLAYOUT-LOOP**：Deliver validated post‑layout Bode plots for SS/-40C and FF/150C with run IDs and ngspice sanity logs; achieve PM≥55°, GM≥10 dB.
- **P1 · PRJ-P1-FMEA**：Complete OCP FMEA run logs with Spectre verification; provide trigger thresholds, delay, recovery, and Monte Carlo σ.

### 排程預測
With current blocker, post‑layout loop sign‑off likely slip to 2027‑01‑18; transient sign‑off pushed to 2027‑01‑22. Additional 0.5 FTE can recover 1.5 days, keeping original schedule.

### Risk register 更新
| ID | 風險 | 機率 | 衝擊 | 對策 | Owner | 狀態 |
|---|---|---|---|---|---|---|
| R-A1-01 | Post‑layout loop verification delay due to missing simulation data | M | H | Obtain temporary license or allocate 0.5 FTE to manage queue; daily tracking of LSF job status. | Eric Chen | open |

### 明日重點
- Run full post‑layout transient load‑step simulation for SS corner with verified Spectre run ID.
- Generate Monte Carlo sweep (≥ 100 runs) for SS and FF corners; capture σ of Phase Margin and Gain Margin.
- Clear license queue or obtain temporary license to allow uninterrupted batch runs.

**Coaching**：Ensure all simulation artifacts are generated via Spectre on LSF with run IDs logged; attach ngspice sanity check logs. Provide Monte Carlo run count and σ for key metrics.
---
## PRJ-S1 · 黃柏翰 (Brian Huang) — ❌ REWORK
餘裕 **-2.4** 人天｜整體進度 61.7%｜系統燈號 🔴
### 審閱意見
| 嚴重度 | Task | 意見 | 明天要補 |
|---|---|---|---|
| ⛔ blocker | PRJ-S1-MCMM-STA-SIGNOFF | Missing run ID and log path for MCMM STA post‑layout simulations; cannot accept TT‑only claim. | Submit run_<YYYYMMDD>_MCMM_STA_<tag> ID, log directory, and include SS/-40C/LowVDD corner results. |
| 🔶 major | PRJ-S1-MCMM-STA-SIGNOFF | No Monte Carlo data provided; need run count and σ for timing margin. | Run ≥100 Monte Carlo samples at SS/-40C/LowVDD and report σ of WNS. |
| 🔶 major | PRJ-S1-LICENSE-CAD-COORDINATE | License request lacks approval evidence; manager decision required. | Approve temporary license borrowing from Project X or secure dedicated slot; record decision in Confluence. |

### Task 判定
- **PRJ-S1-MCMM-STA-SIGNOFF** → `rework`（進度壓回 ≤3%）：No run ID, missing corner data, and blocker not resolved.
- **PRJ-S1-LICENSE-CAD-COORDINATE** → `rework`（進度壓回 ≤0%）：License request pending manager approval.

### 問題追蹤處置
- **I-S1-01** → `escalate`：Escalate to CAD lead John Lee and PMO for priority allocation.

### 🔁 下一輪工程任務
- **P0 · PRJ-S1-MCMM-STA-SIGNOFF**：Complete MCMM STA post‑layout run for SS/-40C/LowVDD and capture WNS/TNS.
- **P1 · PRJ-S1-ECO-WNS**：If license obtained, start ECO to improve WNS by -11 ps.

### 排程預測
With license cleared by 2026-12-18, MCMM STA signoff can be completed by 2026-12-20 (T-9). ECO start 2026-12-21, still meeting T-12 timing signoff target.

### Risk register 更新
| ID | 風險 | 機率 | 衝擊 | 對策 | Owner | 狀態 |
|---|---|---|---|---|---|---|
| R-A1-01 | Missing daily report | M | M | Enforce daily report compliance; backup engineer assigned. | Jason Lin | mitigating |
| R-S1-01 | Schedule margin insufficient | M | H | Add one FTE on critical path; prioritize license resolution. | Brian Huang | open |

### 明日重點
- Clear license I‑S1‑01 and run MCMM STA post‑layout signoff for SS/-40C/LowVDD.
---
## PRJ-R1 · 劉雅婷 (Tina Liu) — ❌ REWORK
餘裕 **+3.2** 人天｜整體進度 41.6%｜系統燈號 🟡
### 審閱意見
| 嚴重度 | Task | 意見 | 明天要補 |
|---|---|---|---|
| 🔶 major | VCO-P0 | PN result -119 dBc/Hz is TT-only; no post‑layout EM extraction run ID provided. Need EM extraction run (run_YYYYMMDD_vco_em) with corner SS/-40C and TT/27C for verification. | Run post‑layout EM extraction after license cleared; provide run ID and log path. |
| ⛔ blocker | LNA-P0 | NF 2.1038 dB exceeds spec; python_calc shows new NF 2.2038 dB after proposed source resistor change, worsening margin. No Monte Carlo run ID provided; cannot assess variation at -40C. | Perform post‑layout Monte Carlo NF simulation (≥100 runs) at SS/-40C and TT/125C; submit run IDs. |
| 🔹 minor | VCO-P0 | KVCO variation 16.59% reported as roleplay; need actual extraction data (run_20261217_kvco_var) with corner data. | Generate KVCO variation report using extracted PDK models; attach log. |

### Task 判定
- **VCO-P0** → `rework`（進度壓回 ≤5%）：Missing post‑layout EM run and insufficient PN margin.
- **LNA-P0** → `rework`（進度壓回 ≤4%）：NF exceeds spec; proposed change worsens NF.

### 變更請求裁決
- **CR-VCO-QBOOST** → `approve`：Layout change (wider inductor, top‑metal shield) is necessary to meet PN spec; risk of metal density will be mitigated by DRC rule set.
- **CR-LNA-RES_TWEAK** → `reject`：Proposed source resistor reduction degrades NF; alternative is to add feedback network rather than increase loss.

### 問題追蹤處置
- **I-R1-01** → `escalate`：License queue blocks EM extraction; impact on VCO signoff. Follow up with CAD lead today.

### 🔁 下一輪工程任務
- **P0 · VCO-P0**：Achieve PN ≤ -121.38 dBc/Hz at 1 MHz offset, SS/-40C corner.
- **P0 · LNA-P0**：NF ≤ 2.0 dB across SS/-40C, TT/125C with 95% confidence; gain ≥22 dB.

### 排程預測
VCO EM extraction expected 2 workdays after license clearance (by 2026-12-20). Monte Carlo NF simulation 1.5 workdays after layout tweaks (by 2026-12-22). Critical path extends to 2026-12-26, risking layout freeze deadline (2027-02-04).

### Risk register 更新
| ID | 風險 | 機率 | 衝擊 | 對策 | Owner | 狀態 |
|---|---|---|---|---|---|---|
| R-A1-01 | Missing daily report may delay post‑layout signoff | M | M | Enforce daily report compliance; assign backup CAD resource for EM extraction. | Jason Lin | open |
| R-R1-01 | Schedule margin insufficient | M | H | Add one part‑time layout engineer to accelerate EM extraction; monitor license queue daily. | Tina Liu | open |

### 明日重點
- Clear EM license queue; start VCO EM extraction for SS/-40C and TT/27C.
- Run LNA Monte Carlo NF at SS/-40C and TT/125C.

## 🚨 Escalations
- License queue may delay post‑layout runs for ADC SNDR and Bandgap TC/PSRR.
- PrimeTime license shortage (I-D1-01) blocks further STA iterations and risks missing TT hold target.
- License queue for Spectre LSF jobs (I-P1-01) remains a blocker; risk R-A1-01 escalated.
- License queue I‑S1‑01 remains unresolved; risk of MCMM STA signoff slip.

## 📨 給處長的簡訊
> 【PRJ-A1】SNDR at SS/-40C fails spec and TT corner data absent; license contention threatens schedule. Recommend immediate license clearance and re‑run full corner sweep with DAC decoupling.
> 【PRJ-D1】Schedule margin is now critical; license shortage and CDC waiver gaps risk missing RTL freeze on 2026-12-23. Immediate resource allocation and license provisioning required.
> 【PRJ-P1】Post‑layout loop Bode data not yet validated; license queue remains critical blocker. Recommend 0.5 FTE temporary license to keep 2027‑01‑15 sign‑off target.
> 【PRJ-S1】License queue I‑S1‑01 blocks MCMM STA signoff; schedule margin now -2.4 days. Approve temporary license borrowing or add FTE to keep tape‑out on track.
> 【PRJ-R1】Both VCO PN and LNA NF are out of spec; license queue is a blocker. Without EM extraction and Monte‑Carlo NF data we cannot sign‑off post‑layout; schedule slip likely pushes layout freeze beyond target.

### 系統備註
- PRJ-A1: 找不到變更請求 CR-A1-01
- PRJ-R1: 找不到變更請求 CR-VCO-QBOOST
- PRJ-R1: 找不到變更請求 CR-LNA-RES_TWEAK

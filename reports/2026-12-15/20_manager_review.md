# 🔍 主管晚間審閱 — 2026-12-15（週二）
**林建宏 (Jason Lin)**

## 總評
【PRJ-A1】Bandgap TC and PSRR still out of spec; SNDR/ENOB marginal. Need MC runs for TC and SNDR corners (SS/-40C, TT/25C, and 0.81V). No run IDs for Monte Carlo provided. TT-only results insufficient for tape-out signoff.

【PRJ-D1】Missing daily report hampers visibility on timing closure progress and CDC waiver status. Risk of missing RTL freeze deadline if not addressed.

【PRJ-P1】Missing evidence hampers verification signoff. Require immediate report with Bode plots, run IDs, and corner data.

【PRJ-S1】Missing daily report blocks visibility on ECO signoff progress. Risk of schedule slip increases.

【PRJ-R1】No EOD report submitted; cannot verify post-layout EM co-sim progress. Immediate follow‑up required.

---
## PRJ-A1 · 張志豪 (Kevin Chang) — ❌ REWORK
餘裕 **+2.7** 人天｜整體進度 40.3%｜系統燈號 🟡
### 審閱意見
| 嚴重度 | Task | 意見 | 明天要補 |
|---|---|---|---|
| ⛔ blocker | A-103 | TC measurement only reported for SS/-40C~125C corner with run_id run_20261215_bandgap_tc_Rcurv (ngspice). Missing Monte Carlo statistical data (run count, σ) and no data for low VDD (0.81V) corner. | Run Monte Carlo (≥500 runs) for TC across SS/-40C, TT/25C, and 0.81V VDD. Provide σ and 3σ values in log and update Confluence. |
| 🔶 major | A-103 | PSRR_1MHz reported from deterministic calc (run_20261215_psrr_calc). No post-layout corner sweep or Monte Carlo; spec requires >=50 dB at TT and SS corners. | Extract post-layout RC parasitics for SS and low‑VDD corners, rerun Spectre transient, and provide PSRR logs. |
| 🔶 major | A-101 | SNDR/ENOB values (65.4 dB, 10.55 bits) are from a simplified RC model (run_20261215_cdac_sndr_rc). No full post‑layout Spectre transient with actual extracted netlist, nor Monte Carlo for INL/DNL. | Perform full post‑layout Spectre transient simulation on extracted netlist for TT, SS, and 0.81V corners. Run Monte Carlo 500 runs to verify INL/DNL and ENOB. |
| 🔹 minor | A-103 | Reference settle time 4.6 ns reported but no waveform or measurement log attached. | Provide transient waveform (e.g., .tr0) and meas log for settle time at SS/125C corner. |

### Task 判定
- **A-103** → `rework`（進度壓回 ≤42%）：Missing MC data and low‑VDD corner; spec not met.
- **A-101** → `rework`（進度壓回 ≤57%）：Model‑only SNDR; need full post‑layout extraction and MC.

### 變更請求裁決
- **CR-20261215-A1-1** → `reject`：Spec relaxation to 28 ppm compromises reference accuracy at -40°C; alternative curvature techniques exist. Require engineering solution before spec change.

### 問題追蹤處置
- **I-A1-01** → `assign`：Assign to layout team lead to coordinate with foundry PDK contact; target acquisition by 2026-12-28.

### 🔁 下一輪工程任務
- **P0 · A-103**：Achieve Bandgap TC <=25 ppm (3σ) and PSRR >=50 dB at TT and SS corners.
- **P0 · A-101**：Reach SNDR >=66 dB and ENOB >=10.6 bits post‑layout across all corners.

### 排程預測
With added Monte Carlo workload, remaining effort ~7.5 person‑days. Current slack of 2.7 days will be consumed; projected post‑layout signoff slip to 2027-01-12 (T-10 work days).

### Risk register 更新
| ID | 風險 | 機率 | 衝擊 | 對策 | Owner | 狀態 |
|---|---|---|---|---|---|---|
| R-A1-02 | Bandgap TC >25 ppm at -40C | M | H | Accelerate Monte Carlo runs by reserving additional LSF licenses; parallelize across two nodes. | Kevin Chang | open |

### 明日重點
- Monte Carlo TC sweep for Bandgap (SS/-40C, TT/25C, 0.81V) – task A-103
- Full post‑layout Spectre transient for C‑DAC SNDR/ENOB across corners – task A-101
---
## PRJ-D1 · 吳宜庭 (Ting Wu) — ❌ REWORK
餘裕 **+19.6** 人天｜整體進度 44.7%｜系統燈號 🟢
### 審閱意見
| 嚴重度 | Task | 意見 | 明天要補 |
|---|---|---|---|
| ⛔ blocker | daily_report_20261215 | No run ID or log path provided for today's timing analysis or CDC waiver verification. | Ting Wu must submit run ID, tool (e.g., PrimeTime), corner details (SS/TT/FF, -40C/25C/125C, 0.75V), and log files to Confluence/Jira by EOD tomorrow. |

### Task 判定
- **daily_report_20261215** → `rework`：Report missing; cannot verify progress.

### 問題追蹤處置
- **IR-20261215-MissingReport** → `assign`：Assign to Ting Wu; deadline EOD 2026-12-16.

### 🔁 下一輪工程任務
- **P0 · STA-20261216**：Run post‑layout STA for SS, TT, FF corners at -40C/25C/125C, capture WNS and TNS.
- **P1 · CDC-20261216**：Finalize CDC waiver owner sign‑off and update CDC tracker.

### 排程預測
Assuming report is delivered by 2026-12-16, timing closure remains on track. If delayed >2 days, RTL freeze risk increases to medium.

### Risk register 更新
| ID | 風險 | 機率 | 衝擊 | 對策 | Owner | 狀態 |
|---|---|---|---|---|---|---|
| R-D1-01 | Missing daily reports causing schedule blind spot | M | H | Enforce daily reporting compliance; if repeat, re‑allocate resources from layout team to assist timing closure. | Jason Lin | open |

### 明日重點
- Obtain and upload today's timing analysis run (run_20261215_timing_ss_tt) with full corner coverage.
- Provide CDC waiver documentation: owner sign‑off, root‑cause analysis, and synchronization evidence.
---
## PRJ-P1 · 陳冠宇 (Eric Chen) — ❌ REWORK
餘裕 **+3.0** 人天｜整體進度 50.2%｜系統燈號 🟡
### 審閱意見
| 嚴重度 | Task | 意見 | 明天要補 |
|---|---|---|---|
| ⛔ blocker | T-POSTLAYOUT-LOOP | No daily report submitted; lacking post-layout loop simulation results for SS/-40C and FF/150C corners. | Engineer must submit run IDs, log paths, and Bode plots for both corners by next morning EOD. |

### Task 判定
- **T-POSTLAYOUT-LOOP** → `rework`：Missing deliverables; cannot accept current status.

### 問題追蹤處置
- **ISSUE-MISSING-REPORT-2026-12-15** → `assign`：Assign to Eric Chen; due 2026-12-16 09:30.

### 🔁 下一輪工程任務
- **P0 · T-POSTLAYOUT-LOOP**：Run post-layout closed-loop transient simulation for SS/-40C (VIN=2.5V, VOUT=0.5V, 8A) and FF/150C (VIN=5.5V, VOUT=1.1V, 8A).

### 排程預測
Projected delay of 1 workday if report not received by 2026-12-16; otherwise schedule remains on track.

### Risk register 更新
| ID | 風險 | 機率 | 衝擊 | 對策 | Owner | 狀態 |
|---|---|---|---|---|---|---|
| R-A1-01 | Post-layout loop verification delay due to missing simulation data | M | M | Enforce daily report compliance; monitor license queue for ngspice runs. | Eric Chen | open |

### 明日重點
- Obtain post-layout loop simulation results for SS/-40C and FF/150C corners.
---
## PRJ-S1 · 黃柏翰 (Brian Huang) — ❌ REWORK
餘裕 **-2.5** 人天｜整體進度 58.1%｜系統燈號 🔴
### 審閱意見
| 嚴重度 | Task | 意見 | 明天要補 |
|---|---|---|---|
| ⛔ blocker | T-EC-20261215 | No run ID, log path, or any data submitted for today's tasks. Cannot verify any progress on MCMM timing signoff. | Engineer must submit detailed report including run IDs, tool logs, and any encountered blockers by end of day tomorrow. |

### Task 判定
- **T-EC-20261215** → `rework`：Report missing; need evidence before acceptance.

### 問題追蹤處置
- **ISSUE-MISSING-REPORT-20261215** → `escalate`：Escalate to PM and resource manager to ensure report submission.

### 🔁 下一輪工程任務
- **P0 · TASK-MCMM-ANALYSIS-20261216**：Submit run IDs for MCMM timing analysis (pre/post-layout) covering SS, -40C, low VDD corners; include Monte Carlo runs (≥1000 runs, σ report).

### 排程預測
Potential 1-2 day slip on MCMM timing signoff if report not received by 2026-12-16.

### Risk register 更新
| ID | 風險 | 機率 | 衝擊 | 對策 | Owner | 狀態 |
|---|---|---|---|---|---|---|
| R-A1-01 | Missing daily report causing schedule uncertainty | M | H | Enforce daily report compliance; assign backup engineer for critical path tasks. | Jason Lin | open |

### 明日重點
- Obtain Brian's missing report with concrete run IDs for ECO signoff tasks.
---
## PRJ-R1 · 劉雅婷 (Tina Liu) — ❌ REWORK
餘裕 **+2.8** 人天｜整體進度 37.7%｜系統燈號 🟡
### 審閱意見
| 嚴重度 | Task | 意見 | 明天要補 |
|---|---|---|---|
| ⛔ blocker | task_emco_signoff | Missing run ID, log path, and corner data for post‑layout EM co‑simulation (LNA, VCO, PLL). | Tina must submit run_<20261215>_postlayout_emco_sim_<tag> with logs in /proj/PRJ-R1/rf/emco/ and include SS/-40C and TT/27C corners, Monte Carlo runs (>=1000, σ reported). |

### Task 判定
- **task_emco_signoff** → `rework`：No evidence submitted; cannot accept progress.

### 問題追蹤處置
- **ISSUE-2026-12-15-MISS-REPORT** → `assign`：Assign to Tina Liu; due by next morning 09:30.

### 🔁 下一輪工程任務
- **P0 · task_emco_signoff**：Run post‑layout EM co‑simulation for LNA/VCO/PLL across SS/-40C, TT/27C, and High‑Temp corners; collect NF, PN, and EVM contributions.

### 排程預測
If report is received by 2026-12-16 09:30, schedule remains on track. Otherwise, post‑layout EM signoff slips by 2‑3 work days.

### Risk register 更新
| ID | 風險 | 機率 | 衝擊 | 對策 | Owner | 狀態 |
|---|---|---|---|---|---|---|
| R-A1-01 | Missing daily report may delay post‑layout signoff | M | H | Escalate missing data to manager; enforce daily reporting compliance; allocate backup resource if delay >1 day. | Jason Lin | open |

### 明日重點
- Obtain missing post‑layout EM co‑simulation run ID and logs.
- Validate LNA NF (SS/-40C) and VCO phase noise (TT/27C) against spec.
---
⚠️ 未收到回報的專案：PRJ-D1, PRJ-P1, PRJ-S1, PRJ-R1

## 🚨 Escalations
- Engineer Ting Wu missed daily report deadline (09:30-19:00). Immediate follow-up required.
- Engineer Eric Chen missed daily report for 2026-12-15; potential blocker for post-layout loop verification.
- Engineer Brian Huang did not submit any daily report for 2026-12-15. Immediate follow-up required.
- Engineer Tina Liu missed daily report for 2026-12-15; potential schedule risk.

## 📨 給處長的簡訊
> 【PRJ-A1】Bandgap TC and PSRR still out of spec; SNDR/ENOB marginal. Require Monte Carlo across SS/-40C and low‑VDD corners plus full post‑layout extraction. Reject spec relaxation request. Expect schedule slip to early Jan.
> 【PRJ-D1】Engineer missed daily report; risk to RTL freeze if not corrected. Immediate corrective action assigned; monitoring risk R-D1-01.
> 【PRJ-P1】Engineer missed report; risk of 1‑day delay on post‑layout loop signoff. Require immediate submission of simulation evidence.
> 【PRJ-S1】Brian missed today's report, creating a blocker for ECO signoff. Immediate follow‑up and risk mitigation required.
> 【PRJ-R1】Tina Liu missed today's report; risk of 2‑3 day slip on post‑layout EM signoff unless corrected by tomorrow morning.

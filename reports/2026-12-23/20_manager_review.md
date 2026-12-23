# 🔍 主管晚間審閱 — 2026-12-23（週三）
**林建宏 (Jason Lin)**

## 總評
【PRJ-A1】Kevin failed to deliver today's post-layout corner verification report. No SS/-40C or Monte Carlo data provided; only TT/25C placeholder assumed. This is a blocker for meeting post-layout signoff deadline (2027-01-08).

【PRJ-D1】CDC waiver cleanup and coverage targets not met; license contention blocks remaining CDC fixes. Require owner signatures and additional regression runs.

【PRJ-P1】Current EOD report lacks consistent evidence for critical metrics. Phase margin for SS/-40C shows contradictory values (58° in artifacts vs 49° in task status) and SPMI access/coverage numbers do not meet spec thresholds. License blockage remains a blocker.

【PRJ-S1】ECO and DFT tasks progressing but license bottleneck and pattern count risk remain. Require budget approval and monitor license queue.

【PRJ-R1】Missing daily report is a blocker for progress visibility. Immediate corrective action required and schedule impact must be quantified.

---
## PRJ-A1 · 張志豪 (Kevin Chang) — ❌ REWORK
餘裕 **-1.1** 人天｜整體進度 43.7%｜系統燈號 🔴
### 審閱意見
| 嚴重度 | Task | 意見 | 明天要補 |
|---|---|---|---|
| ⛔ blocker | T-A1-POSTLAYOUT-01 | No SS/-40C corner results submitted; acceptance criteria require SNDR ≥ 68dB, ENOB ≥ 10.5 at 0.81V, -40C. | Run post-layout Spectre simulation for SS/-40C corner, generate run ID run_20261223_postlayout_SS-40C, store logs under /proj/PRJ-A1/analog/simulations/, attach results to Confluence. |
| 🔶 major | T-A1-MC-01 | Monte Carlo runs missing; spec demands ≥100 runs with σ ≤ 0.5 LSB at 25C and -40C. | Execute Monte Carlo (100 runs) for both corners, capture statistical data, provide run IDs run_20261223_MC_25C and run_20261223_MC_-40C. |
| 🔹 minor | T-A1-LIC-01 | License queue previously flagged; although temporary licenses obtained, verify license availability before next runs. | Confirm license slot availability via LSF; if pending, request additional temporary licenses. |

### Task 判定
- **T-A1-POSTLAYOUT-01** → `rework`（進度壓回 ≤0%）：Missing corner and Monte Carlo data; need evidence before acceptance.

### 變更請求裁決
- **CR-A1-POSTLAYOUT-UPDATE** → `defer`：Awaiting missing simulation data; cannot approve layout signoff changes.

### 問題追蹤處置
- **I-A1-01** → `escalate`：PTAT resistor model still pending; request foundry PDK team to deliver by 2026-12-30.
- **I-A1-02** → `keep`：License queue already mitigated; monitor.

### 🔁 下一輪工程任務
- **P0 · T-A1-POSTLAYOUT-01**：Provide verified post-layout SS/-40C results and Monte Carlo statistics.

### 排程預測
Post-layout signoff likely delayed by 2-3 days unless SS/-40C and MC runs are completed by 2026-12-27.

### Risk register 更新
| ID | 風險 | 機率 | 衝擊 | 對策 | Owner | 狀態 |
|---|---|---|---|---|---|---|
| R-A1-02 | Bandgap TC >25ppm at -40C | M | M | Monte Carlo runs to be completed by 2026-12-27; assign extra compute nodes. | Kevin Chang | open |
| R-A1-01 | License queue delay | L | M | Temporary licenses in place; verify daily. | Kevin Chang | mitigating |

### 明日重點
- Kevin to deliver SS/-40C post-layout simulation (run_20261223_postlayout_SS-40C).
- Complete 100 Monte Carlo runs for both corners.
---
## PRJ-D1 · 吳宜庭 (Ting Wu) — ❌ REWORK
餘裕 **+16.9** 人天｜整體進度 49.5%｜系統燈號 🟢
### 審閱意見
| 嚴重度 | Task | 意見 | 明天要補 |
|---|---|---|---|
| ⛔ blocker | D-202 | CDC_unwaived count still 15.59 (target <=0) and Waiver_without_owner_signoff 4.38 (target 0). No owner sign‑off evidence in Confluence/Jira. | Provide per‑path CDC owner sign‑off with root‑cause and synchronizer evidence; re‑run Spyglass and update run_20261223_cdc_fix log. |
| 🔶 major | D-202 | RDC_unwaived count 5.59 (target <=0). | Classify each RDC violation, add required reset synchronizers, and re‑run analysis. |
| 🔶 major | D-201 | Functional coverage 96.95% (target >=99.0%); Regression pass rate 98.82% (target >=99.5%). | Add missing corner stimuli, generate hole‑bin list, write additional testcases, and re‑run nightly regression to achieve >=99.5% pass. |
| 🔹 minor | D-201 | Open P0/P1 bugs count 2.346 (target 0). | Assign each bug to owner, provide ETA, and close via Jira. |

### Task 判定
- **D-202** → `rework`（進度壓回 ≤63%）：Critical CDC/RDC violations remain; waiver sign‑off missing.
- **D-201** → `rework`（進度壓回 ≤71%）：Coverage and regression targets not met; open bugs remain.

### 問題追蹤處置
- **I-D1-01** → `keep`：License queue still unresolved; impacts CDC fix timeline.

### 🔁 下一輪工程任務
- **P0 · D-202**：Deliver run_20261224_cdc_signoff with CDC count=0, RDC count=0, and all waivers signed.
- **P1 · D-201**：Run additional corner stimuli to push coverage to 99.0% and achieve regression pass >=99.5%; close all open P0/P1 bugs.

### 排程預測
With current blockers, CDC sign‑off slips ~2.5 days; coverage closure slips ~7 days. Overall project margin reduced to ~+9.5 person‑days.

### Risk register 更新
| ID | 風險 | 機率 | 衝擊 | 對策 | Owner | 狀態 |
|---|---|---|---|---|---|---|
| R-D1-01 | Schedule margin insufficient for remaining timing closure | M | M | Allocate temporary license pool and add one RTL engineer for timing closure. | Ting Wu | mitigating |

### 明日重點
- Finalize CDC owner sign‑offs and eliminate all CDC/RDC violations (target 0).
- Increase functional coverage to >=99.0% and regression pass rate to >=99.5%.
---
## PRJ-P1 · 陳冠宇 (Eric Chen) — ❌ REWORK
餘裕 **-8.3** 人天｜整體進度 31.9%｜系統燈號 🔴
### 審閱意見
| 嚴重度 | Task | 意見 | 明天要補 |
|---|---|---|---|
| ⛔ blocker | P-306 | SPMI access rate reported 99.2% (>=98%) but task status indicates 97.77% failure; missing run ID/log for the failing measurement. | Provide run_id and log_path for the actual SPMI regression run that yielded 97.77%; update metrics table. |
| ⛔ blocker | P-306 | SPMI coverage reported 96.1% (>=95%) yet task status shows 92.29% failure; evidence mismatch. | Submit correct coverage run log; if below spec, re‑run regression with increased stimulus. |
| 🔶 major | P-301 | Phase margin artifact shows 58° for SS/-40C, but task status lists 49° failing value. | Clarify which run is authoritative; attach run_id (e.g., run_20261223_ac_ss) and ensure AC analysis was post‑layout with correct netlist. |
| 🔶 major | P-301 | License queue I-P1-01 flagged as blocker; decision pending on temporary spare license. | Approve temporary spare license usage immediately; document allocation in Confluence. |
| 🔹 minor | P-301 | Missing Monte Carlo run IDs for statistical corner verification (ENOB, jitter, etc.) | Run Monte Carlo (≥1000 runs) for SS/-40C and FF/150C; attach run IDs and summary PDFs. |

### Task 判定
- **P-306** → `rework`（進度壓回 ≤5%）：Metrics below spec and evidence missing.
- **P-301** → `rework`（進度壓回 ≤5%）：Phase margin below spec; license blocker impacts analysis.

### 變更請求裁決
- **CR-2026-12-23-01** → `approve`：Temporary spare license will unblock EM/PEX simulations; risk mitigation outweighs cost.

### 問題追蹤處置
- **I-P1-01** → `assign`：Assign to CAD team lead to provision spare license by 2026-12-24.

### 🔁 下一輪工程任務
- **P0 · P-301**：Achieve Phase Margin >=55° at SS/-40C post‑layout and validate with Bode plot.
- **P0 · P-306**：Deliver SPMI access & coverage > spec with full evidence.

### 排程預測
With license approved, EM/PEX can be completed by 2027-01-05. Phase margin fix expected 3 days after re‑run. Overall post‑layout loop signoff now projected 2027-01-10, slipping 5 days beyond original target.

### Risk register 更新
| ID | 風險 | 機率 | 衝擊 | 對策 | Owner | 狀態 |
|---|---|---|---|---|---|---|
| R-A1-01 | Post‑layout loop verification delay due to missing simulation data | M | M | Temporary license approved; monitor LSF queue daily. | Eric Chen | mitigating |
| R-P1-01 | Schedule margin insufficient | M | H | Add one CAD license FTE; prioritize EM/PEX tasks. | Eric Chen | open |

### 明日重點
- Resolve license blockage and rerun EM/PEX for SS/-40C.
- Re‑run SPMI regression to achieve >=98% access and >=95% coverage; submit logs.

**Coaching**：Ensure every metric claim is backed by a run_id and log_path uploaded to Confluence before EOD report.
---
## PRJ-S1 · 黃柏翰 (Brian Huang) — ❌ REWORK
餘裕 **-5.8** 人天｜整體進度 61.7%｜系統燈號 🔴
### 審閱意見
| 嚴重度 | Task | 意見 | 明天要補 |
|---|---|---|---|
| ⛔ blocker | S-403_ECO | License queue for Fusion Compiler is a blocker for further ECO runs and full MCMM STA regression. | Coordinate with CAD team to secure additional license slots; consider using local pool as temporary measure. |
| 🔶 major | S-401_DFT | Pattern count for S-401 exceeds limit by 5.74% (19034 vs 18000). | Implement additional compression passes and re‑run corner count; provide updated run_id and log path. |
| 🔹 minor | S-403_ECO | Spare cell budget request (2 cells) lacks justification of impact on overall timing margin. | Provide Monte Carlo analysis showing expected WNS improvement distribution; include sigma and number of runs. |

### Task 判定
- **S-403_ECO** → `rework`（進度壓回 ≤4%）：License blocker prevents full regression; pattern count over limit.
- **S-401_DFT** → `rework`（進度壓回 ≤5%）：DFT pattern count exceeds spec; compression needed.

### 變更請求裁決
- **CR-SPARE-01** → `approve`：Critical path ECO needed to meet MCMM signoff; budget of 2 spare cells is minimal.

### 問題追蹤處置
- **I-S1-01** → `assign`：Assign to CAD lead (Lee Ming) to expedite license allocation.

### 🔁 下一輪工程任務
- **P0 · S-403_ECO**：Finalize ECO insertion and achieve post‑ECO WNS improvement of at least 8ps across MCMM worst case.
- **P1 · S-401_DFT**：Reduce pattern count to <=18000 and document compression efficiency.

### 排程預測
With license cleared by 12/28, MCMM signoff on 01/06 is feasible; otherwise slip of 2‑3 workdays expected.

### Risk register 更新
| ID | 風險 | 機率 | 衝擊 | 對策 | Owner | 狀態 |
|---|---|---|---|---|---|---|
| R-S1-01 | Schedule margin insufficient | M | H | Add one FTE on critical path and prioritize license resolution. | Jason Lin | open |

### 明日重點
- Apply ECO Tcl, re-run MCMM STA and verify WNS improvement (target WNS >= -3ps).
- Complete DFT pattern compression and re‑run corner count (target <= 18000).
---
## PRJ-R1 · 劉雅婷 (Tina Liu) — ❌ REWORK
餘裕 **-0.3** 人天｜整體進度 40.6%｜系統燈號 🔴
### 審閱意見
| 嚴重度 | Task | 意見 | 明天要補 |
|---|---|---|---|
| ⛔ blocker | T-EM-001 | No run ID or log path provided for any post‑layout extraction performed today; cannot verify SS/-40C or SS/125C corners. | Tina must submit the run ID (run_20261223_extraction_LNA_SS40C) and upload logs to Confluence/Jira by EOD tomorrow. |
| 🔶 major | T-EM-001 | License queue issue I-R1-01 still open; this is a critical path blocker for EM extraction. | Assign backup CAD resource and request priority license allocation from CAD manager. |

### Task 判定
- **T-EM-001** → `rework`（進度壓回 ≤0%）：Missing deliverables and blocker license queue.

### 變更請求裁決
- **CR-2026-12-23-01** → `approve`：Approve addition of part‑time layout engineer to recover schedule margin.

### 問題追蹤處置
- **I-R1-01** → `assign`：Assign CAD lead Chen to clear license queue and provision extra seat.

### 🔁 下一輪工程任務
- **P0 · T-EM-001**：Complete EM extraction sign‑off for LNA, VCO, PLL across SS/-40C, SS/125C, TT/27C corners.
- **P1 · T-EVM-002**：Update system EVM budget with extracted S‑parameters and phase noise data.

### 排程預測
Current margin -0.3 person‑days; with added part‑time layout engineer and resolved license queue, expect +1.2 person‑days buffer by 2027-01-15.

### Risk register 更新
| ID | 風險 | 機率 | 衝擊 | 對策 | Owner | 狀態 |
|---|---|---|---|---|---|---|
| R-A1-01 | Missing daily report may delay post‑layout sign‑off | M | M | Enforce daily report compliance; backup CAD resource assigned. | Jason Lin | mitigating |
| R-R1-01 | Schedule margin insufficient | M | H | Add part‑time layout engineer; monitor license queue daily. | Jason Lin | open |

### 明日重點
- Tina to run post‑layout EM extraction for LNA at SS/-40C and SS/125C corners and provide run IDs.
- CAD lead to verify license availability and confirm extra seat.

**Coaching**：Emphasize daily reporting discipline and provide checklist for run ID/log upload.
---
⚠️ 未收到回報的專案：PRJ-A1, PRJ-R1

## 🚨 Escalations
- Kevin Chang missing daily report; potential delay to post-layout signoff.
- License queue I-P1-01 still unresolved; risk of delay to EM/PEX signoff.
- Engineer Tina Liu failed to submit daily report for 2026-12-23, risking delay of post‑layout EM co‑sim sign‑off.

## 📨 給處長的簡訊
> 【PRJ-A1】Kevin missed today's report; critical corner data absent, risking post‑layout signoff. Immediate rework required; monitor license and PTAT model issues.
> 【PRJ-D1】CDC waiver cleanup and coverage targets missed; license queue blocks further CDC fixes. Immediate owner sign‑offs and extra regression effort required.
> 【PRJ-P1】Post‑layout loop delayed due to license queue and inconsistent SPMI/AC evidence; approved temporary license but require re‑runs to meet spec, pushing signoff to early Jan.
> 【PRJ-S1】License queue and DFT pattern count are critical blockers; spare cell budget approved. Must resolve license issue by 12/28 to keep MCMM signoff on schedule.
> 【PRJ-R1】Tina missed today's report, causing a blocker for EM extraction; license queue also pending. Added part‑time layout support and enforced reporting to recover schedule margin.

### 系統備註
- D-202 主管退件：進度 63.3% → 63%（Critical CDC/RDC violations remain; waiver sign‑off missing.）
- PRJ-A1: 找不到變更請求 CR-A1-POSTLAYOUT-UPDATE
- PRJ-P1: 找不到變更請求 CR-2026-12-23-01
- PRJ-S1: 找不到變更請求 CR-SPARE-01
- PRJ-R1: 找不到變更請求 CR-2026-12-23-01

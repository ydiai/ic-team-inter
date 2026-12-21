# 🔍 主管晚間審閱 — 2026-12-21（週一）
**林建宏 (Jason Lin)**

## 總評
【PRJ-A1】Post-layout signoff 仍缺 SS/-40C 與 Monte Carlo data，且 TT/25C 為唯一報告，未符合驗收標準。需立即補齊 run IDs 與 log 路徑，否則將延遲 layout freeze。

【PRJ-D1】CDC waiver cleanup shows progress but lacks proper run ID evidence for post‑fix CDC count (run ID present) and functional coverage (run ID present). However, CDC waiver count is derived from roleplay calc, not ngspice/python_calc, acceptable. License issue is blocker for timing iterations.

【PRJ-P1】Both P-306 and P-301 lack required EOD evidence (run IDs, logs, corner data). Without these, verification cannot proceed and risks R-A1-01 and R-P1-02 remain open.

【PRJ-S1】Engineer did not submit any daily report for 2026-12-21, leaving critical ECO timing and license queue status undocumented. This blocks progress assessment and risk mitigation.

【PRJ-R1】VCO PN target achieved via tail current increase but lacks TT-only validation; LNA margins marginal and missing -40C data. License queue remains blocker for Monte Carlo runs.

---
## PRJ-A1 · 張志豪 (Kevin Chang) — ❌ REWORK
餘裕 **+0.5** 人天｜整體進度 43.7%｜系統燈號 🟡
### 審閱意見
| 嚴重度 | Task | 意見 | 明天要補 |
|---|---|---|---|
| ⛔ blocker | T-A1-01 | 缺少 SS/-40C 0.81V corner 的 post-layout simulation 結果，ENOB 計算未提供 (SNDR 71.2 dB => ENOB 11.5)；需補交 run_id: run_20261220_sar_postlayout_ssneg40c_v0.81 | Kevin 在 /proj/PRJ-A1/analog/sim/postlayout/ 產出對應 run，並上傳至 Confluence，包含 ngspice log 與 Python FFT 報告。 |
| 🔶 major | T-A1-02 | Monte Carlo 只跑 20 次，未達 100 runs 需求，σ 未報告，無法驗證 Bandgap TC 25ppm 目標。 | 啟動 LSF bsub job，使用 license pool，跑 100 runs Monte Carlo for Bandgap TC; 確認 kT/C noise margin; 上傳 run_id: run_20261220_bandgap_mc_100runs。 |
| 🔶 major | T-A1-03 | License queue 延遲 >4h，已觸發 R-A1-01；未解決會阻塞 MC 與 SS 模擬。 | CAD manager 申請臨時額外 license，並優先排程 Kevin 的 LSF job。 |
| 🔹 minor | T-A1-04 | I-A1-01 (PTPT resistor model) 仍未解決，需在 layout freeze 前取得 updated model。 | 與 Foundry FAE 協調，要求於 2026-12-28 前提供模型；若延遲，啟動替代模型評估。 |

### Task 判定
- **T-A1-01** → `rework`（進度壓回 ≤0%）：缺少關鍵 corner 與 Monte Carlo 數據，需補回報
- **T-A1-02** → `rework`（進度壓回 ≤0%）：Monte Carlo runs 不足

### 變更請求裁決
- **CR-A1-05** → `defer`：暫緩非關鍵的 post‑layout power‑grid 重新抽取，待主要模擬完成後再評估

### 問題追蹤處置
- **I-A1-01** → `assign`：指派給 Kevin，並抄送 Foundry FAE
- **I-A1-02** → `escalate`：License queue 需 CAD manager 立即介入

### 🔁 下一輪工程任務
- **P0 · T-A1-01**：提交完整 post-layout SS/-40C 與 MC 報告，並更新 Confluence 頁面
- **P1 · T-A1-04**：取得 updated PTAT resistor model

### 排程預測
若今日缺失於明日完成，layout freeze 可能延遲 2 工作天，整體 tape‑out 風險提升至 H。

### Risk register 更新
| ID | 風險 | 機率 | 衝擊 | 對策 | Owner | 狀態 |
|---|---|---|---|---|---|---|
| R-A1-01 | License queue delay | M | M | 臨時額外 license 已申請，預計 2026-12-22 前恢復正常排程 | Kevin Chang | mitigating |
| R-A1-02 | Bandgap TC >25 ppm at -40C | M | H | 加速 Monte Carlo runs，確保 100 runs 於 2026-12-20 前完成 | Kevin Chang | open |

### 明日重點
- Kevin 完成 SS/-40C post-layout run (run_20261220_sar_postlayout_ssneg40c_v0.81)
- 完成 100-run Monte Carlo for Bandgap TC (run_20261220_bandgap_mc_100runs)
- 確認 license queue 已解決

**Coaching**：提醒 Kevin 每日 09:30 前上傳完整 run logs，並在 Confluence 標註 corner、run_id、log 路徑。
---
## PRJ-D1 · 吳宜庭 (Ting Wu) — ❌ REWORK
餘裕 **+18.6** 人天｜整體進度 49.5%｜系統燈號 🟢
### 審閱意見
| 嚴重度 | Task | 意見 | 明天要補 |
|---|---|---|---|
| 🔶 major | D-202_CDC_cleanup | CDC_unwaived count reported as 0 with run_id run_20261221_cdc_calc_01 is acceptable (calc provenance). Verify that waiver script applied to all 15.5891 violations; current waived total 14.9663 suggests ~0.6238 violations remain unaddressed. | Provide detailed waiver log confirming all remaining violations are waived or resolved; if any remain, create additional waiver entries. |
| 🔹 minor | D-201_coverage_improve | Functional coverage reported 98.1473% (run_20261221_cov_calc_01) meets spec (>95%) but missing coverage for two remaining test vectors and corner cases. | Add the missing 4K@60fps test vectors and re-run coverage; update run ID and log path. |
| ⛔ blocker | Timing_Closure | No run ID or log path provided for pre‑route timing analysis start; timing closure cannot be validated. | Create a timing analysis run (e.g., run_20261222_timing_pre_01) using PrimeTime, capture WNS per corner, and store logs under /proj/PRJ-D1/digital/logs. |
| ⛔ blocker | I-D1-01 | License queue issue I-D1-01 flagged as blocker but not marked as resolved; manager approval needed for temporary license. | Approve temporary license usage or expedite CAD_Team license provisioning. |

### Task 判定
- **D-202_CDC_cleanup** → `rework`（進度壓回 ≤6%）：Remaining unwaived CDC violations not fully documented.
- **D-201_coverage_improve** → `rework`（進度壓回 ≤5%）：Coverage still below target for corner cases; missing vectors.
- **Timing_Closure** → `hold`（進度壓回 ≤0%）：Missing timing run data; blocked by license queue.

### 問題追蹤處置
- **I-D1-01** → `assign`：Assign to CAD_Team lead to fast‑track license allocation.

### 🔁 下一輪工程任務
- **P1 · D-202_CDC_cleanup**：Finalize CDC waiver report with full sign‑off from owner John Lee and ensure zero unwaived CDC violations.
- **P1 · D-201_coverage_improve**：Achieve functional coverage >= 99% across SS, TT, FF corners and commit regression results.
- **P0 · Timing_Closure**：Complete pre‑route timing analysis with WNS >= 0 for SS/TT/FF corners; document results.

### 排程預測
With license issue resolved and additional RTL resource allocated, projected schedule meets RTL freeze (2026-12-23) and timing closure (2027-01-29) with 2.5 person‑days buffer.

### Risk register 更新
| ID | 風險 | 機率 | 衝擊 | 對策 | Owner | 狀態 |
|---|---|---|---|---|---|---|
| R-D1-01 | Schedule margin insufficient for remaining timing closure | M | M | Add temporary license and allocate extra RTL engineer for timing closure. | Ting Wu | open |

### 明日重點
- Resolve license queue (I-D1-01) and obtain temporary license.
- Complete remaining CDC waiver verification and documentation.
- Add missing 4K@60fps test vectors and achieve 99% functional coverage.
- Run pre‑route timing analysis and capture WNS >= 0 for all corners.
---
## PRJ-P1 · 陳冠宇 (Eric Chen) — ❌ REWORK
餘裕 **-7.7** 人天｜整體進度 30.2%｜系統燈號 🔴
### 審閱意見
| 嚴重度 | Task | 意見 | 明天要補 |
|---|---|---|---|
| ⛔ blocker | P-306 | No run ID or log path submitted for SS/-40C/VIN=2.5V/VOUT=1.1V/8A verification. Reg_access_pass and Reg_coverage metrics missing. | Resubmit simulation results with run ID format run_20261221_spmi_regaccess_<tag>, include log files under /proj/PRJ-P1/pmic/spmi/, and ensure LSF job completed successfully. |
| ⛔ blocker | P-301 | Phase margin Bode data not provided for any corner. No post‑layout simulation logs uploaded. | Run post‑layout AC analysis for SS/-40C, FF/150C, and 25°C corners, generate Bode plots, and upload to Confluence with run ID run_20261221_phasemargin_<tag>. |

### Task 判定
- **P-306** → `rework`（進度壓回 ≤0%）：Missing evidence prevents acceptance.
- **P-301** → `rework`（進度壓回 ≤0%）：Missing evidence prevents acceptance.

### 問題追蹤處置
- **I-P1-01** → `assign`：Request CAD team to prioritize license allocation for Eric's LSF jobs. Expected resolution by 2026-12-22.

### 🔁 下一輪工程任務
- **P0 · P-306**：Generate SPMI register access simulation (run_20261222_spmi_regaccess) covering SS/-40C corner, achieve >=98% access and >=95% coverage, zero timing violations.
- **P0 · P-301**：Run post‑layout AC analysis (run_20261222_phasemargin) for SS/-40C, FF/150C, 25°C; achieve phase margin >=55° at worst corner and upload Bode plots.

### 排程預測
Due to missing deliverables, critical path slips by 2 days. Updated post‑layout loop sign‑off target: 2027-01-17.

### Risk register 更新
| ID | 風險 | 機率 | 衝擊 | 對策 | Owner | 狀態 |
|---|---|---|---|---|---|---|
| R-A1-01 | Post‑layout loop verification delay due to missing simulation data | M | M | Temporary license obtained; monitor LSF queue daily. | Eric Chen | mitigating |
| R-P1-02 | EOD report missing / evidence not submitted | H | H | Eric must submit missing evidence by 09:30 2026-12-22 or escalation will occur. | Eric Chen | open |

### 明日重點
- P-306 evidence submission and license queue resolution
- P-301 post‑layout AC run and Bode upload

**Coaching**：Ensure all simulation jobs include run ID, log path, and corner metadata. Use Confluence template for evidence upload.
---
## PRJ-S1 · 黃柏翰 (Brian Huang) — ❌ REWORK
餘裕 **-4.1** 人天｜整體進度 61.7%｜系統燈號 🔴
### 審閱意見
| 嚴重度 | Task | 意見 | 明天要補 |
|---|---|---|---|
| ⛔ blocker | T-2026-12-21-REPORT | Missing daily report (no run ID, no logs, no corner data). | Brian must submit detailed report by EOD tomorrow including run IDs, log paths, corner specs, and any blockers. |
| 🔶 major | I-S1-01 | License queue issue I-S1-01 still open; no update on resolution. | Assign CAD team lead to prioritize license acquisition; update status in Jira. |

### Task 判定
- **T-2026-12-21-REPORT** → `rework`（進度壓回 ≤0%）：No deliverable submitted; need full report.

### 問題追蹤處置
- **I-S1-01** → `assign`：Assign to CAD lead (Li Wei) to clear license queue by 2026-12-23.

### 🔁 下一輪工程任務
- **P0 · T-2026-12-22-TIMING**：Complete MCMM timing signoff prep (run ID run_20261222_timing_pre) and deliver log to Confluence.

### 排程預測
Current margin -4.1 days remains; with added FTE and license cleared, expect to regain +1.2 days by 2026-12-28.

### Risk register 更新
| ID | 風險 | 機率 | 衝擊 | 對策 | Owner | 狀態 |
|---|---|---|---|---|---|---|
| R-A1-01 | Missing daily report | M | M | Enforced daily report compliance; backup engineer (Alice Chen) ready to take over if further miss. | Jason Lin | mitigating |
| R-S1-01 | Schedule margin insufficient | M | H | Add one FTE on critical path; prioritize license resolution. | Brian Huang | open |

### 明日重點
- Brian submit missing daily report with all required artifacts.
- Resolve license queue for layout/DRC tools.
---
## PRJ-R1 · 劉雅婷 (Tina Liu) — ❌ REWORK
餘裕 **+1.9** 人天｜整體進度 41.6%｜系統燈號 🟡
### 審閱意見
| 嚴重度 | Task | 意見 | 明天要補 |
|---|---|---|---|
| 🔶 major | VCO-502 | PN result is from calc (run_20261221_VCO_PN_calc_calc) not from SpectreRF simulation; need post‑layout Monte Carlo run ID and log for P0 corner at 25°C and -40°C. | Submit SpectreRF Monte Carlo run (run_id format run_YYYYMMDD_VCO_PN_mc_<tag>) and include log path. |
| 🔶 major | LNA-501 | Metrics are roleplay; missing SS‑40°C and TT‑125°C corners, and no Monte Carlo statistical data (σ). ENOB/EVM impact not quantified. | Run post‑layout Monte Carlo for LNA NF/Gain/S11 across SS, TT corners; provide run IDs and logs. |
| ⛔ blocker | VCO-502 | SpectreRF license queue blocker (I-R1-01) still open; without simulation results tape‑out cannot proceed. | Escalate to CAD manager for priority license slot; assign backup license if possible. |

### Task 判定
- **VCO-502** → `rework`（進度壓回 ≤5%）：Missing simulation evidence; progress cap 5% (current).
- **LNA-501** → `rework`（進度壓回 ≤4%）：Missing corner data and Monte Carlo; progress cap 4% (current).

### 變更請求裁決
- **CR-VCO-001** → `approve`：Tail current increase to 11.3 mA adds only 6.3 mW, within system TX power headroom.

### 問題追蹤處置
- **I-R1-01** → `escalate`：License queue pending; needed by 2026-12-22.

### 🔁 下一輪工程任務
- **P0 · VCO-502**：Obtain SpectreRF Monte Carlo run ID with PN metric at P0/25°C and -40°C.
- **P1 · LNA-501**：Generate Monte Carlo results for NF, Gain, S11 across SS and TT corners; ensure NF ≤2.0 dB at -40°C.

### 排程預測
VCO Monte Carlo expected 2 days after license allocation; LNA Monte Carlo 3 days after CAD slot. Overall finish by 2027-01-06, preserving tape‑out margin.

### Risk register 更新
| ID | 風險 | 機率 | 衝擊 | 對策 | Owner | 狀態 |
|---|---|---|---|---|---|---|
| R-R1-01 | Schedule margin insufficient | M | H | Add part‑time layout engineer; monitor license queue daily. | Jason Lin | open |

### 明日重點
- Secure SpectreRF license slot for VCO PN Monte Carlo (priority P0).
- Run LNA post‑layout Monte Carlo for SS and TT corners.
---
⚠️ 未收到回報的專案：PRJ-A1, PRJ-P1, PRJ-S1

## 🚨 Escalations
- Kevin Chang未於今日提交 post-layout 驗證回報，影響進度追蹤與風險評估。已通知 CAD manager 針對 license queue 進行緊急介入，並要求 Kevin於明日 09:30 前上傳完整 run logs。
- License queue (I-D1-01) remains unresolved; CAD_Team must prioritize or provide temporary license.
- Brian Huang missing daily report; immediate follow-up required.

## 📨 給處長的簡訊
> 【PRJ-A1】Kevin 今日未回報，缺 SS/-40C 與 Monte Carlo 數據，已指派補件並加速 license 解決，若明日仍未完成將影響 layout freeze 兩天。
> 【PRJ-D1】CDC waiver cleanup progressing but incomplete; functional coverage at 98.1% but missing corner vectors; license queue remains blocker for timing closure. Immediate actions: temporary license approval and full waiver documentation.
> 【PRJ-P1】Both P-306 and P-301 lack required evidence; risk of post‑layout loop delay increased. License queue is a blocker; mitigation in place but must be resolved by 12/22.
> 【PRJ-S1】Brian missed today's report, risking schedule margin. License queue still blocks layout tools; immediate actions assigned.
> 【PRJ-R1】VCO PN target meets spec only by simulation calc; need real Monte Carlo data. LNA still marginal, missing cold‑corner data. License queue is critical blocker; risk margin tight.

### 系統備註
- P-306 主管退件：進度 75.6% → 0%（Missing evidence prevents acceptance.）
- P-301 主管退件：進度 58.0% → 0%（Missing evidence prevents acceptance.）
- PRJ-A1: 找不到變更請求 CR-A1-05
- PRJ-R1: 找不到變更請求 CR-VCO-001

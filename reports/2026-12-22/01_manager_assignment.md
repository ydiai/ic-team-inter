# ☀️ 晨間派工 — 2026-12-22（週二）
**主管：林建宏 (Jason Lin)**　資深經理，設計處（Analog / Digital / PMIC / ASIC / RF 專案群）

> 數字來源圖例：🧪 = 本次真的執行了 ngspice / Python（可信、可重現；ngspice 為無 PDK 的 behavioral sanity check）｜🎭 = 工程師角色扮演的合理推估（模擬 Spectre/PrimeTime/Calibre 等結果，**非真實 EDA 輸出**）｜📎 = kickoff 基準值

## 晨會開場
【PRJ-A1】Bandgap TC/PSRR未達標，需立即完成 MC 與 SS/-40C post-layout驗證。

【PRJ-D1】PRJ-D1 route-stage timing closure risk high due to license queue and CDC waiver pending.

【PRJ-P1】Post‑layout loop signoff is at risk due to missing simulation evidence; focus on SPMI reg‑access and phase‑margin AC runs.

【PRJ-S1】Focus on MCMM timing signoff prep (P0) and closing MBIST coverage gap (P2) to recover schedule margin.

【PRJ-R1】Post‑layout EMX co‑sim sign‑off approaching; VCO PN and LNA NF margins tight, need Monte‑Carlo data for SS/-40°C and TT/25°C.

---
## 🔴 PRJ-A1 · SAR-ADC12 — 感測器資料擷取 12-bit 100MS/s SAR ADC + Bandgap/Ref Buffer IP
**工程師**：張志豪 (Kevin Chang)（Analog/Mixed-signal Design Engineer（5 年））｜**製程**：TSMC N6（核心 0.9V / IO 1.8V，MoM cap，PDK v1.2a）｜**階段**：Layout 第 2 版 / Post-layout 驗證
**里程碑倒數（上班日）**：Post-layout 模擬 signoff **T-11**（2027-01-08）｜Layout freeze（DRC/LVS clean） **T-16**（2027-01-15）｜Tape-out（MPW shuttle） **T-21**（2027-01-22）
**程式計算排程**：整體進度 43.7%｜清單內剩餘 17.5 + 清單外 8.1 人天 / 容量 25.2 人天 → 餘裕 **-0.3** 人天（系統燈號 🔴）
**主管判斷燈號**：🔴 餘裕 -0.3 人天，Bandgap TC 超標，需加速 MC。
**API 預算分配**：effort = `high`（Critical path: Bandgap TC & PSRR 直接影響 Tape-out signoff.）

### 對昨日回報的回饋
Kevin 未於 2026-12-21 提交 post-layout SS/-40C 與 Monte Carlo 報告，缺少 run_id: run_20261220_bandgap_mc_100runs 及相應 ngspice/log。

### 今日會議
| 時間 | 會議 | 與會 | 議程 |
|---|---|---|---|
| 09:30-09:45 | Cross‑team License & Model Sync | Kevin Chang、CAD Manager、Foundry FAE 張偉、PM | License queue status, PTAT model delivery, MC job scheduling |

### 主管自己要處理
- 在 09:30 召開 15 分鐘跨部門 sync，確認 license pool 狀態與 PTAT 模型交付進度。
- 若 license 延遲，指示 CAD team 採用臨時 license 方案，並在 Confluence 記錄排程變更。

---
## 🟢 PRJ-D1 · VPU-CORE — 視訊編解碼子系統（H.265/AV1，hard macro hardening）
**工程師**：吳宜庭 (Ting Wu)（Digital Design / Implementation Engineer（RTL-to-GDS，6 年））｜**製程**：TSMC N4P（0.75V，SVT/LVT/ULVT 混用，12T 標準元件庫）｜**階段**：Route 階段 timing 收斂 + RTL 後期 bug fix
**里程碑倒數（上班日）**：RTL freeze（之後僅 ECO） **T-1**（2026-12-23）｜Route-stage timing closure（WNS>=0） **T-26**（2027-01-29）｜Physical signoff（DRC/LVS/IR/EM clean） **T-41**（2027-02-26）｜Tape-out（full mask） **T-50**（2027-03-12）
**程式計算排程**：整體進度 49.5%｜清單內剩餘 24.2 + 清單外 63.0 人天 / 容量 105.0 人天 → 餘裕 **+17.8** 人天（系統燈號 🟢）
**主管判斷燈號**：🟢 Overall schedule margin positive, but timing closure and CDC waiver are critical.
**API 預算分配**：effort = `high`（P0 timing closure and CDC waiver sign‑off are on critical path.）

### 對昨日回報的回饋
Rework on D-202 CDC cleanup, D-201 coverage improve, and create timing analysis run; license queue blocker.

### 今日會議
| 時間 | 會議 | 與會 | 議程 |
|---|---|---|---|
| 09:45 | License Queue Sync | Ting Wu、CAD_Team Lead、John Lee | Confirm temporary license allocation for Spyglass and PrimeTime. |
| 14:30 | CDC Waiver Review | Ting Wu、John Lee、IP Vendor Lead | Review remaining CDC violations and owner sign‑off status. |

### 主管自己要處理
- Approve temporary license request I-D1-01.
- Monitor CDC waiver sign‑off progress; if not completed by EOD, schedule 30‑min sync with John Lee.

---
## 🔴 PRJ-P1 · PMIC-BUCK2P — SoC 核心電源 2-phase 8A Buck（VOUT 0.5~1.1V DVS，SPMI 介面）
**工程師**：陳冠宇 (Eric Chen)（PMIC Design Engineer（電源管理，7 年））｜**製程**：TSMC BCD 0.13um（5V LDMOS，OTP trim）｜**階段**：Post-layout 閉迴路驗證 / 保護機制 FMEA
**里程碑倒數（上班日）**：Post-layout loop & transient signoff **T-16**（2027-01-15）｜Layout freeze（EM/ESD/SOA signoff） **T-21**（2027-01-22）｜Tape-out（過年前交版） **T-29**（2027-02-03）
**程式計算排程**：整體進度 30.2%｜清單內剩餘 27.9 + 清單外 23.9 人天 / 容量 43.5 人天 → 餘裕 **-8.3** 人天（系統燈號 🔴）
**主管判斷燈號**：🔴 Remaining effort exceeds capacity; critical path tasks missing evidence.
**API 預算分配**：effort = `high`（Critical path; missing data causing schedule slip.）

### 對昨日回報的回饋
P-306 and P-301 flagged as blockers: need run IDs and LSF logs uploaded to Confluence.

### P0 · P-306 SPMI slave / DVS controller / OTP trim readback 驗證（SV+UVM-lite）
- **今日目標**：Generate SPMI register access simulation covering SS/-40C corner, achieve >=98% access and >=95% coverage, zero timing violations.
- **目前**：進度 0%｜剩餘 5.0 人天｜due 2026-12-24
- **驗收標準**：
  - Run ID format: run_20261222_spmi_regaccess_<tag> present.
  - LSF job completed successfully; log at /proj/PRJ-P1/pmic/spmi/run_20261222_spmi_regaccess_<tag>/log.txt.
  - Reg_access_pass >= 98.0% and Reg_coverage >= 95.0% in result file.
  - DVS_step_timing_violations = 0.
- **技術指引**：
  - Use Cadence Virtuoso XL for post‑layout simulation; include extracted parasitics.
  - Submit job via LSF: bsub -q postlayout -R "rusage[mem=8192]" -o /proj/PRJ-P1/pmic/spmi/run_20261222_spmi_regaccess_<tag>/lsf.out ./run_spmi_regaccess.sh SS_-40C
  - Ensure license for Spectre is available; if queue > 30 min, request temporary license from CAD team.
  - Upload results and plots to Confluence page 'PRJ-P1/SPMI Verification' under section 'Run 20261222'.
- **交付物**：
  - run_20261222_spmi_regaccess_<tag> directory under /proj/PRJ-P1/pmic/spmi/
  - Confluence link: https://confluence.company.com/display/PRJ-P1/SPMI+Verification+20261222
- **EOD checkpoint**：Evidence uploaded (run ID folder, LSF log, summary PDF) by 19:00.
- **支援**：CAD team for license queue monitoring；Layout team for parasitic extraction files
- **若 slip**：Post‑layout loop signoff delayed; may push tape‑out beyond 2027‑02‑03.

<details><summary>Spec 現況（程式判定）</summary>

| 狀態 | Spec | 目標 | 目前值 | 來源 | 條件 |
|---|---|---|---|---|---|
| ❌ | Reg_access_tests_pass | >= 98.0 % | 97.7667 % | 🎭 2026-12-16 | SPMI R/W/ext-R/W/ARB |
| ❌ | Reg_coverage | >= 95 % | 92.291 % | 🎭 2026-12-16 | uvm_reg |
| ❌ | DVS_step_timing_violations | <= 0 count | 0.8477 count | 🎭 2026-12-16 | 6.25mV/step, 10mV/us slew config |

</details>

### P0 · P-301 Peak-current-mode 迴路：compensation + slope comp，跨 PVT 穩定度
- **今日目標**：Run post‑layout AC analysis for SS/-40C, FF/150C, and 25°C corners; generate Bode plots and achieve phase margin >=55° at worst corner.
- **目前**：進度 0%｜剩餘 9.0 人天｜due 2026-12-26
- **驗收標準**：
  - Run ID format: run_20261222_phasemargin_<tag> present.
  - LSF job completed; logs at /proj/PRJ-P1/pmic/loop/run_20261222_phasemargin_<tag>/log.txt.
  - Phase margin >= 55° at SS/-40C (VIN=2.5V, VOUT=1.1V, 8A, fsw=2.4MHz).
  - Bode plots for all three corners uploaded.
- **技術指引**：
  - Use SpectreRF with extracted post‑layout netlist; set corner files for SS, FF, and typical.
  - bsub command: bsub -q postlayout -R "rusage[mem=12288]" -o /proj/PRJ-P1/pmic/loop/run_20261222_phasemargin_<tag>/lsf.out ./run_phasemargin.sh
  - Include compensation network sweep to meet PM >=55°; verify GM >=10 dB at 1 MHz.
  - If Spectre license queue > 20 min, request priority slot from CAD manager.
- **交付物**：
  - run_20261222_phasemargin_<tag> folder under /proj/PRJ-P1/pmic/loop/
  - Confluence page: https://confluence.company.com/display/PRJ-P1/Loop+Verification+20261222
- **EOD checkpoint**：All plots and summary PDF uploaded by 19:00.
- **支援**：Analog team for compensation values；CAD license admin
- **若 slip**：Phase‑margin failure forces redesign, impacting loop signoff and downstream transient verification.

<details><summary>Spec 現況（程式判定）</summary>

| 狀態 | Spec | 目標 | 目前值 | 來源 | 條件 |
|---|---|---|---|---|---|
| ❌ | Phase_margin_worst | >= 55 deg | 49 deg | 📎 2026-12-12 | SS/-40C/VIN=2.5V/VOUT=1.1V/8A, fsw=2.4MHz |
| ✅ | Gain_margin_worst | >= 10 dB | 12.4 dB | 📎 2026-12-12 | 同上 |
| ✅ | Crossover_fc | 300 ~ 450 kHz | 372 kHz | 📎 2026-12-12 | fsw/8~fsw/5.3 |
| ✅ | Subharmonic_oscillation | <= 0 count | 0 count | 📎 2026-12-12 | D>50% 條件 (VIN=2.5V,VOUT=1.1V...) |

</details>

### 今日會議
| 時間 | 會議 | 與會 | 議程 |
|---|---|---|---|
| 15:00 | Post‑layout Sync | Eric Chen、Lin Jian‑hong (Jason)、CAD License Owner、Layout Lead | Review SPMI reg‑access and phase‑margin simulation status; address license queue issues. |

### 主管自己要處理
- Escalate CAD license queue to CAD manager if not cleared by 12:00.
- Ensure Eric uploads evidence to Confluence before EOD.

---
## 🔴 PRJ-S1 · ASIC-NPU4 — 客戶 ASIC：邊緣推論加速器（INT8 3.2 TOPS，482 個 memory instance）
**工程師**：黃柏翰 (Brian Huang)（ASIC Physical Design / DFT Engineer（8 年））｜**製程**：TSMC N5（0.75V，MCMM 14 scenarios，flip-chip BGA）｜**階段**：Signoff ECO / Tapeout 衝刺（T-31 天）
**里程碑倒數（上班日）**：MCMM timing signoff **T-9**（2027-01-06）｜Physical signoff（DRC/LVS/ERC） **T-13**（2027-01-12）｜Tape-out（GDS release to foundry） **T-16**（2027-01-15）
**程式計算排程**：整體進度 61.7%｜清單內剩餘 18.4 + 清單外 25.0 人天 / 容量 38.4 人天 → 餘裕 **-5.0** 人天（系統燈號 🔴）
**主管判斷燈號**：🔴 Schedule margin -5.0 days, critical path overload.
**API 預算分配**：effort = `high`（Critical path: MCMM timing (T-9) and MBIST coverage (risk of ECO).）

### 對昨日回報的回饋
Brian missed daily report; missing run IDs/logs for S-403 timing prep and S-402 MBIST gaps.

### 今日會議
| 時間 | 會議 | 與會 | 議程 |
|---|---|---|---|
| 09:30 | Timing Sync | Jason Lin、Brian Huang、CAD Lead | Review MCMM STA run status, discuss any WNS violations. |
| 14:00 | MBIST Review | Jason Lin、Brian Huang、DFT Lead | Assess coverage gaps, plan additional vectors. |

### 主管自己要處理
- Escalate CAD license queue (I-S1-01) to CAD lead; ensure license by EOD.
- Monitor LSF queue for run failures.

---
## 🟡 PRJ-R1 · NR-TRX-N77 — Sub-6GHz 5G NR 收發機（n77/n78: 3.3–4.2GHz）RX Front-end + Fractional-N PLL + TX
**工程師**：劉雅婷 (Tina Liu)（RFIC Design Engineer（4 年））｜**製程**：TSMC N6RF（RF-MOM、thick top metal，EMX 擷取）｜**階段**：Post-layout（EMX）共模擬 + 系統 EVM budget
**里程碑倒數（上班日）**：Post-layout EM co-sim signoff（LNA/VCO/PLL） **T-26**（2027-01-29）｜Layout freeze **T-29**（2027-02-04）｜Tape-out（年後第一週） **T-41**（2027-02-26）
**程式計算排程**：整體進度 40.6%｜清單內剩餘 25.5 + 清單外 35.7 人天 / 容量 61.5 人天 → 餘裕 **+0.3** 人天（系統燈號 🟡）
**主管判斷燈號**：🟡 Remaining effort within margin but license queue blocker for Monte‑Carlo runs.
**API 預算分配**：effort = `high`（P0 VCO Monte‑Carlo and P1 LNA Monte‑Carlo are critical path; license slot required immediately.）

### 對昨日回報的回饋
R-502 VCO PN -117.85 dBc/Hz (target -121.38 dBc/Hz) and KVCO variation 16.6% fail; Monte‑Carlo run missing for PN @ -40°C. R-501 LNA NF 2.104 dB (target ≤2.0 dB) and Gain 21.71 dB (target ≥22 dB) fail; Monte‑Carlo run missing for NF/Gain/S11 @ SS/-40°C and TT/25°C. License queue still blocker.

### 今日會議
| 時間 | 會議 | 與會 | 議程 |
|---|---|---|---|
| 09:30 | License Queue Escalation | Jason Lin、CAD Manager、Tina Liu | Request high‑priority SpectreRF license slot for VCO and LNA Monte‑Carlo runs. |
| 15:00 | Post‑layout Sign‑off Sync | Jason Lin、Tina Liu、RF System Lead | Review Monte‑Carlo progress and impact on EM co‑sim sign‑off. |

### 新增任務
- **Update EMX extraction for VCO‑LNA coupling**（1 人天，due 2027-01-05）：Isolation target not met; need refined extraction before final sign‑off.

---
### 系統備註
- PRJ-A1: 丟棄不存在的 task ['T-A1-01', 'T-A1-04']
- PRJ-D1: 丟棄不存在的 task ['D-202_CDC_cleanup_P1', 'Timing_Closure_P0']
- PRJ-S1: 丟棄不存在的 task ['T-20261222_TIMING_P0', 'T-20261222_MBIST_P2']
- PRJ-R1: 丟棄不存在的 task ['A-001-VCO-MC', 'A-002-LNA-MC']
- PRJ-R1 新增任務 R-507：Update EMX extraction for VCO‑LNA coupling

# ☀️ 晨間派工 — 2026-12-21（週一）
**主管：林建宏 (Jason Lin)**　資深經理，設計處（Analog / Digital / PMIC / ASIC / RF 專案群）

> 數字來源圖例：🧪 = 本次真的執行了 ngspice / Python（可信、可重現；ngspice 為無 PDK 的 behavioral sanity check）｜🎭 = 工程師角色扮演的合理推估（模擬 Spectre/PrimeTime/Calibre 等結果，**非真實 EDA 輸出**）｜📎 = kickoff 基準值

## 晨會開場
【PRJ-A1】Post‑layout sign‑off deadline tight; risk of missing TT/SS/-40C specs for Bandgap and C‑DAC.

【PRJ-D1】VPU-CORE route timing closure risk high due to CDC waiver backlog.

【PRJ-P1】Post-layout loop & transient signoff is critical; ensure SS/-40C corner meets PM/GM specs.

【PRJ-S1】MCMM STA signoff margin negative; DFT coverage & pattern count failing; need immediate remediation.

【PRJ-R1】Post‑layout signoff deadline approaching; VCO PN and LNA NF margins tight.

---
## 🟡 PRJ-A1 · SAR-ADC12 — 感測器資料擷取 12-bit 100MS/s SAR ADC + Bandgap/Ref Buffer IP
**工程師**：張志豪 (Kevin Chang)（Analog/Mixed-signal Design Engineer（5 年））｜**製程**：TSMC N6（核心 0.9V / IO 1.8V，MoM cap，PDK v1.2a）｜**階段**：Layout 第 2 版 / Post-layout 驗證
**里程碑倒數（上班日）**：Post-layout 模擬 signoff **T-12**（2027-01-08）｜Layout freeze（DRC/LVS clean） **T-17**（2027-01-15）｜Tape-out（MPW shuttle） **T-22**（2027-01-22）
**程式計算排程**：整體進度 43.7%｜清單內剩餘 17.5 + 清單外 8.4 人天 / 容量 26.4 人天 → 餘裕 **+0.5** 人天（系統燈號 🟡）
**主管判斷燈號**：🟡 Small positive float (0.5 person‑day) but two critical P0/P1 tasks pending.
**API 預算分配**：effort = `high`（Both tasks are on the critical path to post‑layout sign‑off (T‑12).）

### 對昨日回報的回饋
A-103 still FAIL on TC, PSRR, and settle; MC runs only 60 samples, missing SS/-40C corners. A-101 SNDR/ENOB below target, only TT data available, no SS/-40C runs. License queue >4 h still open.

### 今日會議
| 時間 | 會議 | 與會 | 議程 |
|---|---|---|---|
| 13:30 | Cross‑dept Sync | Kevin Chang、CAD Manager、Foundry FAE | Discuss license queue status and PTAT model availability. |

### 主管自己要處理
- Escalate I‑A1‑01 to Foundry PDK lead; monitor license queue every 2 h.

---
## 🟢 PRJ-D1 · VPU-CORE — 視訊編解碼子系統（H.265/AV1，hard macro hardening）
**工程師**：吳宜庭 (Ting Wu)（Digital Design / Implementation Engineer（RTL-to-GDS，6 年））｜**製程**：TSMC N4P（0.75V，SVT/LVT/ULVT 混用，12T 標準元件庫）｜**階段**：Route 階段 timing 收斂 + RTL 後期 bug fix
**里程碑倒數（上班日）**：RTL freeze（之後僅 ECO） **T-2**（2026-12-23）｜Route-stage timing closure（WNS>=0） **T-27**（2027-01-29）｜Physical signoff（DRC/LVS/IR/EM clean） **T-42**（2027-02-26）｜Tape-out（full mask） **T-51**（2027-03-12）
**程式計算排程**：整體進度 49.5%｜清單內剩餘 24.2 + 清單外 64.3 人天 / 容量 107.1 人天 → 餘裕 **+18.6** 人天（系統燈號 🟢）
**主管判斷燈號**：🟢 Overall schedule margin positive (+18.6 man-days).
**API 預算分配**：effort = `high`（P0 CDC waiver cleanup critical for RTL freeze; P1 coverage needed for verification gate.）

### 對昨日回報的回饋
D-202 CDC/RDC sign-off still at 15.5891 CDC and 5.5889 RDC unwaived; waiver without owner sign-off 4.3772. D-201 coverage at 96.9473% and regression pass 98.8228% with 2.346 open bugs. Need interim targets met today.

### 今日會議
| 時間 | 會議 | 與會 | 議程 |
|---|---|---|---|
| 15:00 | CDC Waiver Review | Ting Wu、CDC Owner Team、CAD_Team Lead | Review remaining CDC/RDC items, assign owners, confirm sign-offs. |
| 11:00 | UVM Coverage Sync | Ting Wu、Test_Team Lead | Discuss uncovered bins and regression pass trends. |

### 主管自己要處理
- Monitor license queue; if >2 days wait, request priority slot from CAD_Team.

---
## 🟡 PRJ-P1 · PMIC-BUCK2P — SoC 核心電源 2-phase 8A Buck（VOUT 0.5~1.1V DVS，SPMI 介面）
**工程師**：陳冠宇 (Eric Chen)（PMIC Design Engineer（電源管理，7 年））｜**製程**：TSMC BCD 0.13um（5V LDMOS，OTP trim）｜**階段**：Post-layout 閉迴路驗證 / 保護機制 FMEA
**里程碑倒數（上班日）**：Post-layout loop & transient signoff **T-17**（2027-01-15）｜Layout freeze（EM/ESD/SOA signoff） **T-22**（2027-01-22）｜Tape-out（過年前交版） **T-30**（2027-02-03）
**程式計算排程**：整體進度 52.7%｜清單內剩餘 18.9 + 清單外 24.8 人天 / 容量 45.0 人天 → 餘裕 **+1.3** 人天（系統燈號 🟡）
**主管判斷燈號**：🟡 Overall schedule margin +1.3 days but P0 tasks slipping.
**API 預算分配**：effort = `high`（Both P0 tasks on critical path; license queue risk; need extra FTE for LSF jobs.）

### 對昨日回報的回饋
P-306 reg_access 97.77% (target >=98%), reg_coverage 92.29% (target >=95%), DVS_step_timing violations 0.8477 (target 0). P-301 phase margin 49° (target >=55°) at SS/-40C/VIN=2.5V/VOUT=1.1V/8A. Evidence logs missing for runs on 2026-12-16.

### P0 · P-306 SPMI slave / DVS controller / OTP trim readback 驗證（SV+UVM-lite）
- **今日目標**：Raise SPMI register access & coverage to spec and eliminate DVS step timing violations.
- **目前**：進度 76%｜剩餘 1.22 人天｜due 2026-12-24
- **驗收標準**：
  - Reg_access_pass >= 98.0% @ SS/-40C/VIN=2.5V/VOUT=1.1V/8A
  - Reg_coverage >= 95.0% @ same corner
  - DVS_step_timing_violations == 0 @ 6.25mV/step, 10mV/us slew
- **技術指引**：
  - Run UVM regression with full register map on LSF (bsub -q cad -R "rusage[mem=16GB]" run_spmi_reg_test.sh).
  - Add missing corner vectors: SS/-40C, FF/150C for OTP trim readback.
  - If license queue > 20 jobs, request temporary high‑priority license from CAD team.
- **交付物**：
  - run_20261221_spmi_reg_pass.log @ /proj/PRJ-P1/PMIC/spmi/run_20261221_spmi_reg_pass.log
  - run_20261221_spmi_cov.log @ /proj/PRJ-P1/PMIC/spmi/run_20261221_spmi_cov.log
  - run_20261221_dvs_timing.log @ /proj/PRJ-P1/PMIC/dvs/run_20261221_dvs_timing.log
- **EOD checkpoint**：All three logs uploaded to Confluence with pass criteria met; Jira ticket P-306 updated with run IDs.
- **支援**：CAD license coordinator；FAE for OTP trim readback
- **若 slip**：Post‑layout loop signoff delayed → tape‑out slip (R-A1-01 escalates).

<details><summary>Spec 現況（程式判定）</summary>

| 狀態 | Spec | 目標 | 目前值 | 來源 | 條件 |
|---|---|---|---|---|---|
| ❌ | Reg_access_tests_pass | >= 98.0 % | 97.7667 % | 🎭 2026-12-16 | SPMI R/W/ext-R/W/ARB |
| ❌ | Reg_coverage | >= 95 % | 92.291 % | 🎭 2026-12-16 | uvm_reg |
| ❌ | DVS_step_timing_violations | <= 0 count | 0.8477 count | 🎭 2026-12-16 | 6.25mV/step, 10mV/us slew config |

</details>

### P0 · P-301 Peak-current-mode 迴路：compensation + slope comp，跨 PVT 穩定度
- **今日目標**：Improve phase margin to >=55° at worst SS/-40C corner and verify across PVT.
- **目前**：進度 58%｜剩餘 3.78 人天｜due 2026-12-26
- **驗收標準**：
  - Phase_margin_worst >= 55° @ SS/-40C/VIN=2.5V/VOUT=1.1V/8A, fsw=2.4MHz
  - Bode plot data for SS, FF, and 25°C corners uploaded
- **技術指引**：
  - Update compensation network values (Rz, Cz) per latest Monte‑Carlo sweep.
  - Run ngspice corner sweep: bsub -q sim -R "rusage[mem=8GB]" run_p301_phase.sh -corner SS_-40C -fsw 2.4e6.
  - Perform 200 Monte‑Carlo runs; collect σ of PM and GM.
- **交付物**：
  - run_20261221_p301_phase_SS.log @ /proj/PRJ-P1/PMIC/loop/run_20261221_p301_phase_SS.log
  - run_20261221_p301_mc_stats.csv @ /proj/PRJ-P1/PMIC/loop/run_20261221_p301_mc_stats.csv
- **EOD checkpoint**：Phase margin >=55° confirmed; Monte‑Carlo stats uploaded; Jira P-301 marked PASS.
- **支援**：Analog layout team for parasitic extraction；DFT engineer for Monte‑Carlo script
- **若 slip**：Loop stability risk → fail post‑layout signoff (R-A1-01).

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
| 09:45 | Cross‑dept sync | Eric Chen、Layout Lead、CAD License Owner、FAE | License queue status, post‑layout loop progress, risk R‑A1‑01 update |

### 主管自己要處理
- Escalate CAD license priority to high; monitor LSF queue hourly.

---
## 🔴 PRJ-S1 · ASIC-NPU4 — 客戶 ASIC：邊緣推論加速器（INT8 3.2 TOPS，482 個 memory instance）
**工程師**：黃柏翰 (Brian Huang)（ASIC Physical Design / DFT Engineer（8 年））｜**製程**：TSMC N5（0.75V，MCMM 14 scenarios，flip-chip BGA）｜**階段**：Signoff ECO / Tapeout 衝刺（T-31 天）
**里程碑倒數（上班日）**：MCMM timing signoff **T-10**（2027-01-06）｜Physical signoff（DRC/LVS/ERC） **T-14**（2027-01-12）｜Tape-out（GDS release to foundry） **T-17**（2027-01-15）
**程式計算排程**：整體進度 61.7%｜清單內剩餘 18.4 + 清單外 26.5 人天 / 容量 40.8 人天 → 餘裕 **-4.1** 人天（系統燈號 🔴）
**主管判斷燈號**：🔴 Schedule margin -4.1 person-days, critical path blockers (license queue, MCMM STA WNS).
**API 預算分配**：effort = `high`（Critical path (MCMM STA P0) and DFT P1 require extra license slots and CAD resources.）

### 對昨日回報的回饋
S-403 MCMM STA WNS -11.191ps / -6.267ps hold, DRV 4.1151 violations; S-401 DFT TDF coverage 96.996% (<97.5%), pattern count 19034 (>18000), compression 58.79x (<60); S-402 MBIST coverage 99.6% (<100%) and GLS 92% (<100%). No run IDs or logs provided for these failures.

### 今日會議
| 時間 | 會議 | 與會 | 議程 |
|---|---|---|---|
| 10:00-10:30 | MCMM STA & DFT urgent sync | Jason Lin、Brian Huang、PD Lead、Layout Lead、Foundry FAE | review WNS/DRV status, DFT coverage gaps, license queue mitigation. |

### 主管自己要處理
- 要求 Brian Huang 在 09:30 前提交 license queue screenshot (path: /proj/PRJ-S1/logs/license_queue_20261221.png).
- 安排 10:00 內部 sync (title: MCMM STA & DFT urgent) with PD, Layout, and Foundry FAE.

---
## 🟡 PRJ-R1 · NR-TRX-N77 — Sub-6GHz 5G NR 收發機（n77/n78: 3.3–4.2GHz）RX Front-end + Fractional-N PLL + TX
**工程師**：劉雅婷 (Tina Liu)（RFIC Design Engineer（4 年））｜**製程**：TSMC N6RF（RF-MOM、thick top metal，EMX 擷取）｜**階段**：Post-layout（EMX）共模擬 + 系統 EVM budget
**里程碑倒數（上班日）**：Post-layout EM co-sim signoff（LNA/VCO/PLL） **T-27**（2027-01-29）｜Layout freeze **T-30**（2027-02-04）｜Tape-out（年後第一週） **T-42**（2027-02-26）
**程式計算排程**：整體進度 41.6%｜清單內剩餘 24.5 + 清單外 36.5 人天 / 容量 63.0 人天 → 餘裕 **+1.9** 人天（系統燈號 🟡）
**主管判斷燈號**：🟡 Schedule margin +1.9 person‑days but VCO and LNA specs still failing.
**API 預算分配**：effort = `high`（P0 VCO PN improvement is on critical path for PLL jitter budget.）

### 對昨日回報的回饋
R-502 VCO PN @‑117.85 dBc/Hz (target ≤‑121.38), Tuning_range 25.45 % (target ≥26 %), KVCO_variation 16.59 % (target ≤15 %). R-501 LNA NF 2.1038 dB (target ≤2.0 dB), Gain 21.71 dB (target ≥22 dB), S11 ‑9.25 dB (target ≤‑10 dB). Missing SS/‑40 °C corner data for both blocks. License queue still pending for SpectreRF runs.

### 今日會議
| 時間 | 會議 | 與會 | 議程 |
|---|---|---|---|
| 15:00 | Cross‑team sync – PLL & VCO | Tina Liu、PLL Lead、Foundry FAE | Review VCO PN results, discuss PLL jitter impact. |

### 主管自己要處理
- Escalate license queue to CAD lead today.
- Schedule 30‑min sync with PLL team at 15:00 to align jitter budget.

---
### 系統備註
- PRJ-A1: 丟棄不存在的 task ['A-103-01', 'A-101-01']
- PRJ-D1: 丟棄不存在的 task ['D-202-T1', 'D-201-T1']
- PRJ-S1: 丟棄不存在的 task ['A-001', 'A-002']
- PRJ-R1: 丟棄不存在的 task ['A-001', 'A-002']

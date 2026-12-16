# ☀️ 晨間派工 — 2026-12-16（週三）
**主管：林建宏 (Jason Lin)**　資深經理，設計處（Analog / Digital / PMIC / ASIC / RF 專案群）

> 數字來源圖例：🧪 = 本次真的執行了 ngspice / Python（可信、可重現；ngspice 為無 PDK 的 behavioral sanity check）｜🎭 = 工程師角色扮演的合理推估（模擬 Spectre/PrimeTime/Calibre 等結果，**非真實 EDA 輸出**）｜📎 = kickoff 基準值

## 晨會開場
【PRJ-A1】Bandgap TC and PSRR still failing spec; C-DAC SNDR marginal. Critical path on Monte Carlo runs and RC extraction.

【PRJ-D1】Focus on closing CDC waiver owner sign‑off and completing post‑layout STA for critical corners to meet RTL‑freeze deadline.

【PRJ-P1】Post-layout loop data缺失，需立即完成 SS/-40C 與 FF/150C Bode 與 transient run。

【PRJ-S1】PRJ-S1 MCMM timing signoff is critical; risk of -1.6 person-days left.

【PRJ-R1】Post‑layout EM co‑simulation sign‑off is critical; missing yesterday's report is a blocker.

---
## 🟡 PRJ-A1 · SAR-ADC12 — 感測器資料擷取 12-bit 100MS/s SAR ADC + Bandgap/Ref Buffer IP
**工程師**：張志豪 (Kevin Chang)（Analog/Mixed-signal Design Engineer（5 年））｜**製程**：TSMC N6（核心 0.9V / IO 1.8V，MoM cap，PDK v1.2a）｜**階段**：Layout 第 2 版 / Post-layout 驗證
**里程碑倒數（上班日）**：Post-layout 模擬 signoff **T-15**（2027-01-08）｜Layout freeze（DRC/LVS clean） **T-20**（2027-01-15）｜Tape-out（MPW shuttle） **T-25**（2027-01-22）
**程式計算排程**：整體進度 43.7%｜清單內剩餘 17.5 + 清單外 9.6 人天 / 容量 30.0 人天 → 餘裕 **+2.9** 人天（系統燈號 🟡）
**主管判斷燈號**：🟡 Remaining margin +2.9 man-days but key MC runs and RC extraction pending.
**API 預算分配**：effort = `high`（Critical path: Monte Carlo and RC extraction required for sign‑off.）

### 對昨日回報的回饋
A-103 blocker: Monte Carlo runs missing for TC across SS/-40C and TT/25C; no run IDs/logs. A-101 missing full post‑layout transient and MC for ENOB/INL/DNL. Provide detailed logs and run IDs.

### 今日會議
| 時間 | 會議 | 與會 | 議程 |
|---|---|---|---|
| 14:00 | Cross‑dept sync | Kevin Chang、Layout Lead、CAD Admin、Foundry FAE | Review Monte Carlo resource allocation and RC extraction status. |

### 主管自己要處理
- Escalate I-A1-02 license queue to CAD lead today.
- Confirm PTAT resistor model delivery by EOD.

---
## 🟢 PRJ-D1 · VPU-CORE — 視訊編解碼子系統（H.265/AV1，hard macro hardening）
**工程師**：吳宜庭 (Ting Wu)（Digital Design / Implementation Engineer（RTL-to-GDS，6 年））｜**製程**：TSMC N4P（0.75V，SVT/LVT/ULVT 混用，12T 標準元件庫）｜**階段**：Route 階段 timing 收斂 + RTL 後期 bug fix
**里程碑倒數（上班日）**：RTL freeze（之後僅 ECO） **T-5**（2026-12-23）｜Route-stage timing closure（WNS>=0） **T-30**（2027-01-29）｜Physical signoff（DRC/LVS/IR/EM clean） **T-45**（2027-02-26）｜Tape-out（full mask） **T-54**（2027-03-12）
**程式計算排程**：整體進度 49.5%｜清單內剩餘 24.2 + 清單外 68.0 人天 / 容量 113.4 人天 → 餘裕 **+21.1** 人天（系統燈號 🟢）
**主管判斷燈號**：🟢 Overall schedule has +21.1 man‑day buffer.
**API 預算分配**：effort = `high`（Critical path: CDC waiver and STA are blockers for RTL‑freeze (T‑5).）

### 對昨日回報的回饋
D-202 CDC/RDC sign‑off still shows 15.59 CDC violations, 5.59 RDC violations, and 4.38 waivers lacking owner sign‑off. D-201 UVM regression coverage at 96.95% (target 99%), pass rate 98.82% (target 99.5%), and 2.35 open P0/P1 bugs. No run IDs or log paths were submitted.

### 主管自己要處理
- Escalate license queue issue I-D1-01 to CAD admin today.
- Schedule 15‑minute sync at 14:00 with layout lead to verify constraints for STA.

---
## 🟡 PRJ-P1 · PMIC-BUCK2P — SoC 核心電源 2-phase 8A Buck（VOUT 0.5~1.1V DVS，SPMI 介面）
**工程師**：陳冠宇 (Eric Chen)（PMIC Design Engineer（電源管理，7 年））｜**製程**：TSMC BCD 0.13um（5V LDMOS，OTP trim）｜**階段**：Post-layout 閉迴路驗證 / 保護機制 FMEA
**里程碑倒數（上班日）**：Post-layout loop & transient signoff **T-20**（2027-01-15）｜Layout freeze（EM/ESD/SOA signoff） **T-25**（2027-01-22）｜Tape-out（過年前交版） **T-33**（2027-02-03）
**程式計算排程**：整體進度 52.7%｜清單內剩餘 18.9 + 清單外 27.2 人天 / 容量 49.5 人天 → 餘裕 **+3.4** 人天（系統燈號 🟡）
**主管判斷燈號**：🟡 少量剩餘人天，license 排隊風險。
**API 預算分配**：effort = `high`（Critical path: Post-layout loop signoff due 2027-01-15.）

### 對昨日回報的回饋
未提交 P-306 SS/-40C 與 FF/150C run IDs、log 路徑與 Bode 圖，需於今 EOD 前完成。

### 今日會議
| 時間 | 會議 | 與會 | 議程 |
|---|---|---|---|
| 09:30 | Post‑layout Loop Sync | Eric Chen、Layout Lead、FAE | Review simulation results, address license queue, align on corner models. |

### 主管自己要處理
- Monitor license queue, prioritize ngspice jobs for Eric.
- Ensure Confluence page created before EOD.

---
## 🔴 PRJ-S1 · ASIC-NPU4 — 客戶 ASIC：邊緣推論加速器（INT8 3.2 TOPS，482 個 memory instance）
**工程師**：黃柏翰 (Brian Huang)（ASIC Physical Design / DFT Engineer（8 年））｜**製程**：TSMC N5（0.75V，MCMM 14 scenarios，flip-chip BGA）｜**階段**：Signoff ECO / Tapeout 衝刺（T-31 天）
**里程碑倒數（上班日）**：MCMM timing signoff **T-13**（2027-01-06）｜Physical signoff（DRC/LVS/ERC） **T-17**（2027-01-12）｜Tape-out（GDS release to foundry） **T-20**（2027-01-15）
**程式計算排程**：整體進度 61.7%｜清單內剩餘 18.4 + 清單外 31.2 人天 / 容量 48.0 人天 → 餘裕 **-1.6** 人天（系統燈號 🔴）
**主管判斷燈號**：🔴 Schedule margin -1.6 days, missing daily report, MBIST & DFT failures.
**API 預算分配**：effort = `high`（Critical path: MCMM timing and MBIST coverage must meet tape-out deadline.）

### 對昨日回報的回饋
No daily report submitted yesterday; S-402 MBIST coverage 99.6% (target 100%); S-401 TDF coverage 96.9958% (target 97.5%); Pattern count 19034.8 (target ≤18000); MCMM STA WNS negative. Need run IDs and logs for MCMM analysis.

### 今日會議
| 時間 | 會議 | 與會 | 議程 |
|---|---|---|---|
| 10:30 | MCMM Timing Sync | Jason Lin、Brian Huang、FAE_TSMC、CAD Admin | Review corner setup, Monte Carlo progress, and any license blockers. |
| 14:00 | MBIST Review | Jason Lin、Brian Huang、DFT Lead | Discuss failing patterns and plan immediate fixes. |

### 主管自己要處理
- Escalate license queue I-S1-01 to CAD manager today.
- Reminder to Brian to submit daily report by EOD.

---
## 🟡 PRJ-R1 · NR-TRX-N77 — Sub-6GHz 5G NR 收發機（n77/n78: 3.3–4.2GHz）RX Front-end + Fractional-N PLL + TX
**工程師**：劉雅婷 (Tina Liu)（RFIC Design Engineer（4 年））｜**製程**：TSMC N6RF（RF-MOM、thick top metal，EMX 擷取）｜**階段**：Post-layout（EMX）共模擬 + 系統 EVM budget
**里程碑倒數（上班日）**：Post-layout EM co-sim signoff（LNA/VCO/PLL） **T-30**（2027-01-29）｜Layout freeze **T-33**（2027-02-04）｜Tape-out（年後第一週） **T-45**（2027-02-26）
**程式計算排程**：整體進度 41.6%｜清單內剩餘 24.5 + 清單外 39.1 人天 / 容量 67.5 人天 → 餘裕 **+3.8** 人天（系統燈號 🟡）
**主管判斷燈號**：🟡 Schedule margin small; EMCO sign‑off pending.
**API 預算分配**：effort = `high`（P0 EMCO sign‑off required for LNA/VCO/PLL; risk of tape‑out delay.）

### 對昨日回報的回饋
No daily report submitted; EMCO run missing (run_20261215_postlayout_emco_sim_<tag>) and required corners/logs. This is a blocker (R‑A1‑01).

### 今日會議
| 時間 | 會議 | 與會 | 議程 |
|---|---|---|---|
| 14:00 | EMCO Sign‑off Sync | Jason Lin、Tina Liu、Layout Lead、FAE | Review EM simulation results, verify corners, assign any follow‑up runs. |

### 主管自己要處理
- Escalate missing daily report to engineer; enforce reporting compliance.

---
### 系統備註
- PRJ-A1: 丟棄不存在的 task ['A-103-MC-20261216-01', 'A-101-POSTLAYOUT-20261216-01']
- PRJ-D1: 丟棄不存在的 task ['STA-20231216', 'CDC-20231216']
- PRJ-P1: 丟棄不存在的 task ['T-POSTLAYOUT-LOOP-P0', 'T-EFFICIENCY-ADJ-P1']
- PRJ-S1: 丟棄不存在的 task ['TASK-MCMM-ANALYSIS-20261216', 'TASK-MBIST-COVERAGE-20261216']
- PRJ-R1: 丟棄不存在的 task ['T-EMCO-01', 'T-VCO-01']

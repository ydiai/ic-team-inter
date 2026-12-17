# ☀️ 晨間派工 — 2026-12-17（週四）
**主管：林建宏 (Jason Lin)**　資深經理，設計處（Analog / Digital / PMIC / ASIC / RF 專案群）

> 數字來源圖例：🧪 = 本次真的執行了 ngspice / Python（可信、可重現；ngspice 為無 PDK 的 behavioral sanity check）｜🎭 = 工程師角色扮演的合理推估（模擬 Spectre/PrimeTime/Calibre 等結果，**非真實 EDA 輸出**）｜📎 = kickoff 基準值

## 晨會開場
【PRJ-A1】Bandgap TC/PSRR 未達標，需立即跑 MC 與 post‑layout SS/-40C ADC 驗證。

【PRJ-D1】VPU-CORE route stage tight on CDC waiver clearance and timing closure; risk of license queue delay.

【PRJ-P1】Post-layout loop Bode & FMEA are critical; missing SS/-40C and FF/150C corners.

【PRJ-S1】PRJ-S1 目前 MCMM STA 與 MBIST 仍未達標，license 排隊可能成為阻礙。

【PRJ-R1】Focus on closing VCO PN and LNA NF margins before end of week.

---
## 🟡 PRJ-A1 · SAR-ADC12 — 感測器資料擷取 12-bit 100MS/s SAR ADC + Bandgap/Ref Buffer IP
**工程師**：張志豪 (Kevin Chang)（Analog/Mixed-signal Design Engineer（5 年））｜**製程**：TSMC N6（核心 0.9V / IO 1.8V，MoM cap，PDK v1.2a）｜**階段**：Layout 第 2 版 / Post-layout 驗證
**里程碑倒數（上班日）**：Post-layout 模擬 signoff **T-14**（2027-01-08）｜Layout freeze（DRC/LVS clean） **T-19**（2027-01-15）｜Tape-out（MPW shuttle） **T-24**（2027-01-22）
**程式計算排程**：整體進度 43.7%｜清單內剩餘 17.5 + 清單外 9.2 人天 / 容量 28.8 人天 → 餘裕 **+2.1** 人天（系統燈號 🟡）
**主管判斷燈號**：🟡 Bandgap TC/PSRR 失敗，ADC SNDR 仍低於目標，仍有餘裕但需加速關鍵驗證。
**API 預算分配**：effort = `high`（關鍵 P0 任務需在 2027-01-08 前完成 post‑layout sign‑off，且 license 排隊可能成 blocker。）

### 對昨日回報的回饋
A-102 進度 70% 仍缺 SS/-40C offset MC (run ID missing); A-103 TC/PSRR/Settle 未達 spec，缺 -40C 與 MC；A-101 SNDR/ENOB 仍未達標，缺 SS/-40C post‑layout run ID。

### 今日會議
| 時間 | 會議 | 與會 | 議程 |
|---|---|---|---|
| 15:00 | Post‑layout ADC Sync | Kevin Chang、Layout Lead、PD Lead | Review ADC SS/-40C run results, discuss any anomalies. |
| 10:30 | Comparator MC Review | Kevin Chang、CAD License Owner | Validate Monte Carlo setup, confirm model availability. |

### 主管自己要處理
- 監控 LSF queue, 如超過 4h 立即開 ticket 給 CAD
- 確認 I‑A1‑01 已取得更新 PTAT 模型，若未完成，立即 escalation

---
## 🟢 PRJ-D1 · VPU-CORE — 視訊編解碼子系統（H.265/AV1，hard macro hardening）
**工程師**：吳宜庭 (Ting Wu)（Digital Design / Implementation Engineer（RTL-to-GDS，6 年））｜**製程**：TSMC N4P（0.75V，SVT/LVT/ULVT 混用，12T 標準元件庫）｜**階段**：Route 階段 timing 收斂 + RTL 後期 bug fix
**里程碑倒數（上班日）**：RTL freeze（之後僅 ECO） **T-4**（2026-12-23）｜Route-stage timing closure（WNS>=0） **T-29**（2027-01-29）｜Physical signoff（DRC/LVS/IR/EM clean） **T-44**（2027-02-26）｜Tape-out（full mask） **T-53**（2027-03-12）
**程式計算排程**：整體進度 49.5%｜清單內剩餘 24.2 + 清單外 66.8 人天 / 容量 111.3 人天 → 餘裕 **+20.3** 人天（系統燈號 🟢）
**主管判斷燈號**：🟢 Overall schedule margin +20.1 days, but CDC waiver pending.
**API 預算分配**：effort = `high`（P0 CDC clearance critical path; license queue risk requires immediate attention.）

### 對昨日回報的回饋
D-202 CDC/RDC sign‑off still at 15.59/5.59 unwaived, waiver_without_owner 4.38; D-201 coverage 96.95% and regression 98.82%; license queue blocker noted.

### 今日會議
| 時間 | 會議 | 與會 | 議程 |
|---|---|---|---|
| 10:00-10:30 | CDC Waiver Sync | Ting Wu、CAD Lead、Verification Lead | Review remaining CDC/RDC items, assign owners, confirm license availability |
| 15:00-15:30 | UVM Coverage Review | Ting Wu、Verification Lead | Discuss hole‑bin classification and plan exclusions |

### 主管自己要處理
- Escalate license queue to CAD lead
- Monitor CDC counts hourly via dashboard

---
## 🟡 PRJ-P1 · PMIC-BUCK2P — SoC 核心電源 2-phase 8A Buck（VOUT 0.5~1.1V DVS，SPMI 介面）
**工程師**：陳冠宇 (Eric Chen)（PMIC Design Engineer（電源管理，7 年））｜**製程**：TSMC BCD 0.13um（5V LDMOS，OTP trim）｜**階段**：Post-layout 閉迴路驗證 / 保護機制 FMEA
**里程碑倒數（上班日）**：Post-layout loop & transient signoff **T-19**（2027-01-15）｜Layout freeze（EM/ESD/SOA signoff） **T-24**（2027-01-22）｜Tape-out（過年前交版） **T-32**（2027-02-03）
**程式計算排程**：整體進度 52.7%｜清單內剩餘 18.9 + 清單外 26.4 人天 / 容量 48.0 人天 → 餘裕 **+2.7** 人天（系統燈號 🟡）
**主管判斷燈號**：🟡 余裕 +2.7 人天，仍需追蹤 license 排隊與缺失角落
**API 預算分配**：effort = `high`（Post‑layout loop & FMEA are on critical path to tape‑out）

### 對昨日回報的回饋
缺 SS/-40C & FF/150C post‑layout Bode, Reg_access <98%, Phase_margin <55°, Efficiencies below spec, Iq PFM high, transient undershoot 41 mV.

### 今日會議
| 時間 | 會議 | 與會 | 議程 |
|---|---|---|---|
| 09:45-10:00 | Post‑layout Loop Sync | Eric Chen、Layout Lead、CAD Admin | 確認 Bode simulation input, license排隊, 交付時間 |

### 主管自己要處理
- 監控 CAD license queue於 09:30‑10:00，若超過 20 min，立即開 ticket 給 CAD admin
- 09:45 召開 15 min跨部門 sync (Eric + Layout + CAD) 確認 netlist與 license 狀態

---
## 🔴 PRJ-S1 · ASIC-NPU4 — 客戶 ASIC：邊緣推論加速器（INT8 3.2 TOPS，482 個 memory instance）
**工程師**：黃柏翰 (Brian Huang)（ASIC Physical Design / DFT Engineer（8 年））｜**製程**：TSMC N5（0.75V，MCMM 14 scenarios，flip-chip BGA）｜**階段**：Signoff ECO / Tapeout 衝刺（T-31 天）
**里程碑倒數（上班日）**：MCMM timing signoff **T-12**（2027-01-06）｜Physical signoff（DRC/LVS/ERC） **T-16**（2027-01-12）｜Tape-out（GDS release to foundry） **T-19**（2027-01-15）
**程式計算排程**：整體進度 61.7%｜清單內剩餘 18.4 + 清單外 29.6 人天 / 容量 45.6 人天 → 餘裕 **-2.4** 人天（系統燈號 🔴）
**主管判斷燈號**：🔴 餘裕 -2.4 人天，S-403 MCMM STA 仍有 -11ps WNS，MBIST coverage 99.6% < 100%。
**API 預算分配**：effort = `high`（Critical path: MCMM STA signoff (P0) and MBIST coverage (P2) within 12 days.）

### 對昨日回報的回饋
S-402 MBIST coverage 99.6% (FAIL) / GLS 92% (FAIL); S-401 ATPG coverage 96.9958% (FAIL), pattern count 19034.8 (FAIL), compression 58.79x (FAIL); S-403 STA WNS -11.191ps setup, -6.267ps hold, 4.1151 DRV violations (FAIL). License queue I-S1-01 未解決，缺 daily report。

### 今日會議
| 時間 | 會議 | 與會 | 議程 |
|---|---|---|---|
| 10:30 | STA Sync | Jason Lin、Brian Huang、CAD License Owner | Review MCMM STA run results, decide on ECO actions. |
| 15:00 | MBIST Review | Jason Lin、Brian Huang | Discuss remaining memory coverage gaps and BIRA repair updates. |

### 主管自己要處理
- Escalate license queue I-S1-01 to CAD lead if not cleared by 12:00.
- Ensure Brian submits missing 2026-12-16 daily report before EOD.

---
## 🟡 PRJ-R1 · NR-TRX-N77 — Sub-6GHz 5G NR 收發機（n77/n78: 3.3–4.2GHz）RX Front-end + Fractional-N PLL + TX
**工程師**：劉雅婷 (Tina Liu)（RFIC Design Engineer（4 年））｜**製程**：TSMC N6RF（RF-MOM、thick top metal，EMX 擷取）｜**階段**：Post-layout（EMX）共模擬 + 系統 EVM budget
**里程碑倒數（上班日）**：Post-layout EM co-sim signoff（LNA/VCO/PLL） **T-29**（2027-01-29）｜Layout freeze **T-32**（2027-02-04）｜Tape-out（年後第一週） **T-44**（2027-02-26）
**程式計算排程**：整體進度 41.6%｜清單內剩餘 24.5 + 清單外 38.3 人天 / 容量 66.0 人天 → 餘裕 **+3.2** 人天（系統燈號 🟡）
**主管判斷燈號**：🟡 Remaining margin but risk of spec miss on VCO and LNA
**API 預算分配**：effort = `high`（P0 VCO PN and LNA NF are critical path for EM signoff）

### 對昨日回報的回饋
R-502 VCO PN -117.85 dBc/Hz (target -121.38), tuning range 25.45% (target 26%), KVCO var 16.59% (target <=15%). R-501 LNA NF 2.1038 dB (target <=2.0), Gain 21.714 dB (target >=22), S11 -9.248 dB (target <=-10). License queue blocker I-R1-01 still open.

### 今日會議
| 時間 | 會議 | 與會 | 議程 |
|---|---|---|---|
| 15:00 | Cross‑dept sync | Tina Liu、CAD lead、PD lead、FAE | Review VCO PN and LNA NF progress, discuss license blocker |

### 主管自己要處理
- Escalate license queue I-R1-01 to CAD lead
- Monitor Monte Carlo job completion

---
### 系統備註
- PRJ-A1: 丟棄不存在的 task ['T-A1-01', 'T-A1-02']
- PRJ-D1: 丟棄不存在的 task ['D-202-1', 'D-201-1']
- PRJ-P1: 丟棄不存在的 task ['P-306-POSTLAYOUT-BODE', 'P-301-PEAK-CURRENT-COMP']
- PRJ-S1: 丟棄不存在的 task ['S-403-01', 'S-402-01']
- PRJ-R1: 丟棄不存在的 task ['A-001', 'A-002']

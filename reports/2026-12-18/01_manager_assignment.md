# ☀️ 晨間派工 — 2026-12-18（週五）
**主管：林建宏 (Jason Lin)**　資深經理，設計處（Analog / Digital / PMIC / ASIC / RF 專案群）

> 數字來源圖例：🧪 = 本次真的執行了 ngspice / Python（可信、可重現；ngspice 為無 PDK 的 behavioral sanity check）｜🎭 = 工程師角色扮演的合理推估（模擬 Spectre/PrimeTime/Calibre 等結果，**非真實 EDA 輸出**）｜📎 = kickoff 基準值

## 晨會開場
【PRJ-A1】Post‑layout sign‑off deadline approaching; main concern is missing SS/‑40C SNDR and Bandgap TC/PSRR corners.

【PRJ-D1】Focus on CDC waiver clearance and timing hold optimization to meet RTL freeze.

【PRJ-P1】Post‑layout loop & FMEA data gaps risk tape‑out schedule.

【PRJ-S1】Focus on MCMM STA post‑layout run for SS/-40C/LowVDD and start ECO to fix WNS after license secured.

【PRJ-R1】Focus on VCO PN at SS/-40C and LNA NF Monte Carlo across SS/-40C & TT/125C to clear blockers.

---
## 🟡 PRJ-A1 · SAR-ADC12 — 感測器資料擷取 12-bit 100MS/s SAR ADC + Bandgap/Ref Buffer IP
**工程師**：張志豪 (Kevin Chang)（Analog/Mixed-signal Design Engineer（5 年））｜**製程**：TSMC N6（核心 0.9V / IO 1.8V，MoM cap，PDK v1.2a）｜**階段**：Layout 第 2 版 / Post-layout 驗證
**里程碑倒數（上班日）**：Post-layout 模擬 signoff **T-13**（2027-01-08）｜Layout freeze（DRC/LVS clean） **T-18**（2027-01-15）｜Tape-out（MPW shuttle） **T-23**（2027-01-22）
**程式計算排程**：整體進度 43.7%｜清單內剩餘 17.5 + 清單外 8.8 人天 / 容量 27.6 人天 → 餘裕 **+1.3** 人天（系統燈號 🟡）
**主管判斷燈號**：🟡 Remaining effort within margin but two critical corners still failing.
**API 預算分配**：effort = `high`（Critical path: post‑layout SNDR sweep and Bandgap corner MC runs must finish before layout freeze (2027‑01‑15).）

### 對昨日回報的回饋
A-102 Monte‑Carlo comparator offset completed (license blocker cleared); A-103 Bandgap TC/PSRR still FAIL; A-101 SNDR/ENOB below target; license queue still pending for full corner runs.

### 今日會議
| 時間 | 會議 | 與會 | 議程 |
|---|---|---|---|
| 10:30 | Cross‑dept sync – Post‑layout sign‑off | Kevin Chang、Layout Lead、CAD License Owner、PDK Contact | Review SNDR sweep plan, Bandgap MC status, license queue mitigation. |

### 主管自己要處理
- Escalate license queue to CAD manager for immediate extra license allocation.
- Confirm PTAT resistor model availability; if not, open fast‑track request with foundry PDK team.

---
## 🟢 PRJ-D1 · VPU-CORE — 視訊編解碼子系統（H.265/AV1，hard macro hardening）
**工程師**：吳宜庭 (Ting Wu)（Digital Design / Implementation Engineer（RTL-to-GDS，6 年））｜**製程**：TSMC N4P（0.75V，SVT/LVT/ULVT 混用，12T 標準元件庫）｜**階段**：Route 階段 timing 收斂 + RTL 後期 bug fix
**里程碑倒數（上班日）**：RTL freeze（之後僅 ECO） **T-3**（2026-12-23）｜Route-stage timing closure（WNS>=0） **T-28**（2027-01-29）｜Physical signoff（DRC/LVS/IR/EM clean） **T-43**（2027-02-26）｜Tape-out（full mask） **T-52**（2027-03-12）
**程式計算排程**：整體進度 49.5%｜清單內剩餘 24.2 + 清單外 65.5 人天 / 容量 109.2 人天 → 餘裕 **+19.4** 人天（系統燈號 🟢）
**主管判斷燈號**：🟢 Schedule margin sufficient, but license queue is blocker.
**API 預算分配**：effort = `high`（P0 CDC clearance and P0 timing hold are critical path for RTL freeze.）

### 對昨日回報的回饋
D-202 CDC/RDC sign‑off lagging; license queue blocker; need two BUFX2 buffers on reset path; obtain CDC owner sign‑offs.

### 今日會議
| 時間 | 會議 | 與會 | 議程 |
|---|---|---|---|
| 10:30 | CDC Waiver Sync | Ting Wu、CDC Owner Team、PM | Review pending CDC violations, assign owners, collect signatures. |
| 15:00 | STA Hold Review | Ting Wu、Physical Design Lead、CAD_Team | Validate buffer insertion impact, confirm timing closure. |

### 主管自己要處理
- Escalate license queue to CAD_Team lead; request priority slot for 2 days.
- Notify CDC owners via Teams channel #cdc‑owners.

---
## 🟡 PRJ-P1 · PMIC-BUCK2P — SoC 核心電源 2-phase 8A Buck（VOUT 0.5~1.1V DVS，SPMI 介面）
**工程師**：陳冠宇 (Eric Chen)（PMIC Design Engineer（電源管理，7 年））｜**製程**：TSMC BCD 0.13um（5V LDMOS，OTP trim）｜**階段**：Post-layout 閉迴路驗證 / 保護機制 FMEA
**里程碑倒數（上班日）**：Post-layout loop & transient signoff **T-18**（2027-01-15）｜Layout freeze（EM/ESD/SOA signoff） **T-23**（2027-01-22）｜Tape-out（過年前交版） **T-31**（2027-02-03）
**程式計算排程**：整體進度 52.7%｜清單內剩餘 18.9 + 清單外 25.6 人天 / 容量 46.5 人天 → 餘裕 **+2.0** 人天（系統燈號 🟡）
**主管判斷燈號**：🟡 License queue and missing evidence causing slight slip risk.
**API 預算分配**：effort = `high`（Critical path: post‑layout loop signoff & OCP FMEA require immediate evidence.）

### 對昨日回報的回饋
Missing run IDs/logs for Bode and OCP simulations; reg coverage and PM margin below spec.

### 今日會議
| 時間 | 會議 | 與會 | 議程 |
|---|---|---|---|
| 10:30 | License queue mitigation sync | Eric Chen、CAD Lead、Jason Lin | Discuss temporary license purchase and priority queue with CAD team. |

### 主管自己要處理
- Escalate license request if not granted by EOD.
- Verify run IDs and log paths in Confluence.

---
## 🔴 PRJ-S1 · ASIC-NPU4 — 客戶 ASIC：邊緣推論加速器（INT8 3.2 TOPS，482 個 memory instance）
**工程師**：黃柏翰 (Brian Huang)（ASIC Physical Design / DFT Engineer（8 年））｜**製程**：TSMC N5（0.75V，MCMM 14 scenarios，flip-chip BGA）｜**階段**：Signoff ECO / Tapeout 衝刺（T-31 天）
**里程碑倒數（上班日）**：MCMM timing signoff **T-11**（2027-01-06）｜Physical signoff（DRC/LVS/ERC） **T-15**（2027-01-12）｜Tape-out（GDS release to foundry） **T-18**（2027-01-15）
**程式計算排程**：整體進度 61.7%｜清單內剩餘 18.4 + 清單外 28.1 人天 / 容量 43.2 人天 → 餘裕 **-3.3** 人天（系統燈號 🔴）
**主管判斷燈號**：🔴 Schedule margin -3.3 person‑days, license queue blocker, MCMM STA failures.
**API 預算分配**：effort = `high`（Critical path: MCMM STA signoff and ECO for WNS; license queue must be resolved.）

### 對昨日回報的回饋
S-403 MCMM STA missing SS/-40C/LowVDD run ID & Monte Carlo data; S-402 MBIST coverage below 100%; license queue I‑S1‑01 blocker.

### 今日會議
| 時間 | 會議 | 與會 | 議程 |
|---|---|---|---|
| 09:30 | License Queue Escalation | Brian Huang、CAD Team Lead、Jason Lin | Secure I‑S1‑01 slots or temporary borrowing. |
| 15:00 | MCMM STA Review | Brian Huang、Physical Design Lead、Jason Lin | Review run results and plan next steps. |

### 主管自己要處理
- Escalate license request to CAD manager; monitor ECO progress.

---
## 🟡 PRJ-R1 · NR-TRX-N77 — Sub-6GHz 5G NR 收發機（n77/n78: 3.3–4.2GHz）RX Front-end + Fractional-N PLL + TX
**工程師**：劉雅婷 (Tina Liu)（RFIC Design Engineer（4 年））｜**製程**：TSMC N6RF（RF-MOM、thick top metal，EMX 擷取）｜**階段**：Post-layout（EMX）共模擬 + 系統 EVM budget
**里程碑倒數（上班日）**：Post-layout EM co-sim signoff（LNA/VCO/PLL） **T-28**（2027-01-29）｜Layout freeze **T-31**（2027-02-04）｜Tape-out（年後第一週） **T-43**（2027-02-26）
**程式計算排程**：整體進度 41.6%｜清單內剩餘 24.5 + 清單外 37.4 人天 / 容量 64.5 人天 → 餘裕 **+2.6** 人天（系統燈號 🟡）
**主管判斷燈號**：🟡 Remaining margin +2.6 person‑days, but critical P0 blockers remain.
**API 預算分配**：effort = `high`（P0 VCO PN and LNA NF are schedule critical blockers.）

### 對昨日回報的回饋
VCO PN still ~4 dB above target; license queue blocker for EM extraction. LNA NF marginal, need MC run. Provide run IDs and logs for post‑layout extraction and Monte‑Carlo NF sims.

### 今日會議
| 時間 | 會議 | 與會 | 議程 |
|---|---|---|---|
| 13:30 | VCO PN Sync | Jason Lin、Tina Liu、CAD Lead | Review EM extraction status, discuss license queue, confirm run ID naming. |
| 15:00 | LNA Monte‑Carlo Review | Jason Lin、Tina Liu、PD Lead | Validate Monte‑Carlo setup, confirm corner definitions, assign post‑run analysis. |

### 主管自己要處理
- Escalate license queue issue I‑R1‑01 to CAD lead today.
- Monitor VCO extraction progress hourly; if not started by 13:00, re‑assign additional layout resource.

---
### 系統備註
- PRJ-A1: 丟棄不存在的 task ['T-A1-01', 'T-A1-03']
- PRJ-D1: 丟棄不存在的 task ['D-202-1', 'D-202-2']
- PRJ-P1: 丟棄不存在的 task ['A-001', 'A-002']
- PRJ-S1: 丟棄不存在的 task ['PRJ-S1-MCMM-STA-P0', 'PRJ-S1-ECO-WNS-P1']
- PRJ-R1: 丟棄不存在的 task ['T-20261218-VCO-PN', 'T-20261218-LNA-MC']

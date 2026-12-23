# ☀️ 晨間派工 — 2026-12-23（週三）
**主管：林建宏 (Jason Lin)**　資深經理，設計處（Analog / Digital / PMIC / ASIC / RF 專案群）

> 數字來源圖例：🧪 = 本次真的執行了 ngspice / Python（可信、可重現；ngspice 為無 PDK 的 behavioral sanity check）｜🎭 = 工程師角色扮演的合理推估（模擬 Spectre/PrimeTime/Calibre 等結果，**非真實 EDA 輸出**）｜📎 = kickoff 基準值

## 晨會開場
【PRJ-A1】Post-layout signoff approaching, risk of bandgap TC and VREF IR margin failing.

【PRJ-D1】RTL freeze 完成，關鍵在 CDC/RDC 清理與 UVM coverage 提升，時間緊迫。

【PRJ-P1】Post‑layout loop & transient signoff is critical; risk of license queue delay.

【PRJ-S1】S-403 MCMM STA signoff margin is critical; need to close WNS violations before tape-out.

【PRJ-R1】Post‑layout EM extraction and VCO phase‑noise are critical; risk of schedule slip due to license queue.

---
## 🔴 PRJ-A1 · SAR-ADC12 — 感測器資料擷取 12-bit 100MS/s SAR ADC + Bandgap/Ref Buffer IP
**工程師**：張志豪 (Kevin Chang)（Analog/Mixed-signal Design Engineer（5 年））｜**製程**：TSMC N6（核心 0.9V / IO 1.8V，MoM cap，PDK v1.2a）｜**階段**：Layout 第 2 版 / Post-layout 驗證
**里程碑倒數（上班日）**：Post-layout 模擬 signoff **T-10**（2027-01-08）｜Layout freeze（DRC/LVS clean） **T-15**（2027-01-15）｜Tape-out（MPW shuttle） **T-20**（2027-01-22）
**程式計算排程**：整體進度 43.7%｜清單內剩餘 17.5 + 清單外 7.7 人天 / 容量 24.0 人天 → 餘裕 **-1.1** 人天（系統燈號 🔴）
**主管判斷燈號**：🔴 Overall schedule -1.1 person-days, critical bandgap TC and VREF IR margin.
**API 預算分配**：effort = `high`（Critical path: Bandgap TC and VREF IR margin must be fixed before layout freeze.）

### 對昨日回報的回饋
A-103 missing Monte Carlo runs for SS/-40C corners; A-104 VREF IR drop still >100uV, no post-layout run ID provided.

### 今日會議
| 時間 | 會議 | 與會 | 議程 |
|---|---|---|---|
| 14:00 | Cross‑dept sync | Kevin Chang、Layout Lead、CAD Lead、Foundry FAE | Status of Bandgap MC and VREF IR margin, license queue update. |

### 主管自己要處理
- Escalate license queue to CAD manager if >2 pending jobs.
- Request updated PTAT model from foundry by EOD.

---
## 🟡 PRJ-D1 · VPU-CORE — 視訊編解碼子系統（H.265/AV1，hard macro hardening）
**工程師**：吳宜庭 (Ting Wu)（Digital Design / Implementation Engineer（RTL-to-GDS，6 年））｜**製程**：TSMC N4P（0.75V，SVT/LVT/ULVT 混用，12T 標準元件庫）｜**階段**：Route 階段 timing 收斂 + RTL 後期 bug fix
**里程碑倒數（上班日）**：RTL freeze（之後僅 ECO） **T-0**（2026-12-23）｜Route-stage timing closure（WNS>=0） **T-25**（2027-01-29）｜Physical signoff（DRC/LVS/IR/EM clean） **T-40**（2027-02-26）｜Tape-out（full mask） **T-49**（2027-03-12）
**程式計算排程**：整體進度 49.5%｜清單內剩餘 24.2 + 清單外 61.7 人天 / 容量 102.9 人天 → 餘裕 **+16.9** 人天（系統燈號 🟢）
**主管判斷燈號**：🟡 CDC waiver 仍高，需立即收斂。
**API 預算分配**：effort = `high`（P0 CDC/RDC 清理與 P1 UVM coverage 改善是路徑收斂關鍵，屬 critical path。）

### 對昨日回報的回饋
D-202 CDC/RDC 仍未達目標，現有 15.5891 CDC、5.5889 RDC、4.3772 無簽署 waiver；D-201 UVM coverage 96.95% 低於 97.5%，回歸通過率 98.82% 低於 99.0%。

### 今日會議
| 時間 | 會議 | 與會 | 議程 |
|---|---|---|---|
| 10:30 | CDC/RDC Waiver Sync | Ting Wu、CDC Owner、CAD_Team Lead | 確認未簽署 waiver 進度與同步器設計方案 |
| 14:00 | UVM Coverage Review | Ting Wu、Verification Lead | 檢視 coverage hole, 分配 test開發任務 |

### 主管自己要處理
- 要求 Ting Wu 在 09:15 前提交當日 CDC/RDC 初步統計表
- 召開 10:30 CDC waiver 同步會議 (Attendees: Ting Wu, CDC Owner, CAD_Team)

---
## 🔴 PRJ-P1 · PMIC-BUCK2P — SoC 核心電源 2-phase 8A Buck（VOUT 0.5~1.1V DVS，SPMI 介面）
**工程師**：陳冠宇 (Eric Chen)（PMIC Design Engineer（電源管理，7 年））｜**製程**：TSMC BCD 0.13um（5V LDMOS，OTP trim）｜**階段**：Post-layout 閉迴路驗證 / 保護機制 FMEA
**里程碑倒數（上班日）**：Post-layout loop & transient signoff **T-15**（2027-01-15）｜Layout freeze（EM/ESD/SOA signoff） **T-20**（2027-01-22）｜Tape-out（過年前交版） **T-28**（2027-02-03）
**程式計算排程**：整體進度 30.2%｜清單內剩餘 27.9 + 清單外 23.1 人天 / 容量 42.0 人天 → 餘裕 **-9.0** 人天（系統燈號 🔴）
**主管判斷燈號**：🔴 余裕 -9 人天，license 排隊為 blocker。
**API 預算分配**：effort = `high`（Critical path: Post‑layout loop signoff & transient signoff before tape‑out.）

### 對昨日回報的回饋
P-306 仍未達到 98% 訪問率與 95% 覆蓋率，且仍有 0.85 timing violations；P-301 相位裕度僅 49°，未達 55°。缺少 SS/-40C corner 的 run ID 與 log 路徑，證據不完整。

### 主管自己要處理
- 提醒 Eric 09:30 前提交缺失的 evidence
- 檢查 LSF queue 狀態，若超過 15 分鐘即啟動臨時 license 申請

---
## 🔴 PRJ-S1 · ASIC-NPU4 — 客戶 ASIC：邊緣推論加速器（INT8 3.2 TOPS，482 個 memory instance）
**工程師**：黃柏翰 (Brian Huang)（ASIC Physical Design / DFT Engineer（8 年））｜**製程**：TSMC N5（0.75V，MCMM 14 scenarios，flip-chip BGA）｜**階段**：Signoff ECO / Tapeout 衝刺（T-31 天）
**里程碑倒數（上班日）**：MCMM timing signoff **T-8**（2027-01-06）｜Physical signoff（DRC/LVS/ERC） **T-12**（2027-01-12）｜Tape-out（GDS release to foundry） **T-15**（2027-01-15）
**程式計算排程**：整體進度 61.7%｜清單內剩餘 18.4 + 清單外 23.4 人天 / 容量 36.0 人天 → 餘裕 **-5.8** 人天（系統燈號 🔴）
**主管判斷燈號**：🔴 Schedule margin -5.8 person-days, critical path overload.
**API 預算分配**：effort = `high`（Critical path (MCMM STA) and DFT pattern count blockers require immediate attention.）

### 對昨日回報的回饋
S-403 still -11.191ps setup WNS; S-401 pattern count 19034 > 18000; both lack corner logs and run IDs.

### 今日會議
| 時間 | 會議 | 與會 | 議程 |
|---|---|---|---|
| 09:30 | STA Critical Path Sync | Jason Lin、Brian Huang、PD Lead、CAD Lead | Review WNS closure progress, assign buffer insertion tasks. |
| 14:00 | DFT Review | Jason Lin、Brian Huang、Test Lead | Discuss pattern count reduction strategy and compression targets. |

### 主管自己要處理
- Escalate license queue I-S1-01 to CAD lead; request one extra FTE for STA buffer insertion.

---
## 🔴 PRJ-R1 · NR-TRX-N77 — Sub-6GHz 5G NR 收發機（n77/n78: 3.3–4.2GHz）RX Front-end + Fractional-N PLL + TX
**工程師**：劉雅婷 (Tina Liu)（RFIC Design Engineer（4 年））｜**製程**：TSMC N6RF（RF-MOM、thick top metal，EMX 擷取）｜**階段**：Post-layout（EMX）共模擬 + 系統 EVM budget
**里程碑倒數（上班日）**：Post-layout EM co-sim signoff（LNA/VCO/PLL） **T-25**（2027-01-29）｜Layout freeze **T-28**（2027-02-04）｜Tape-out（年後第一週） **T-40**（2027-02-26）
**程式計算排程**：整體進度 40.6%｜清單內剩餘 25.5 + 清單外 34.8 人天 / 容量 60.0 人天 → 餘裕 **-0.3** 人天（系統燈號 🔴）
**主管判斷燈號**：🔴 Schedule margin -0.3 days, high risk on VCO PN and LNA NF.
**API 預算分配**：effort = `high`（Critical path: VCO PN impacts PLL jitter; LNA NF impacts system sensitivity.）

### 對昨日回報的回饋
R-502 VCO PN at -117.85 dBc/Hz (target -121.38) and tuning range 25.45% (target >=26%); R-501 LNA NF 2.104 dB (target <=2.0 dB) and Gain 21.71 dB (target >=22 dB). Missing SS/125C corner data for both.

### 今日會議
| 時間 | 會議 | 與會 | 議程 |
|---|---|---|---|
| 15:00 | Cross‑team sync | Tina Liu、Chen (CAD)、PMIC lead、Foundry FAE | Review VCO PN progress, discuss EM extraction bottleneck |

### 主管自己要處理
- Monitor license queue hourly; if >5 pending, re‑allocate CAD node.

---
### 系統備註
- PRJ-A1: 丟棄不存在的 task ['A-103-01', 'A-104-01']
- PRJ-D1: 丟棄不存在的 task ['D-202-20231223-1', 'D-201-20231223-1']
- PRJ-P1: 丟棄不存在的 task ['P-306-01', 'P-301-01']
- PRJ-S1: 丟棄不存在的 task ['T-20261223-01-MCMMSTA', 'T-20261223-02-DFT']
- PRJ-R1: 丟棄不存在的 task ['A-001', 'A-002']

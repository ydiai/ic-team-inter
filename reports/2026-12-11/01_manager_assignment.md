# ☀️ 晨間派工 — 2026-12-11（週五）
**主管：林建宏 (Jason Lin)**　資深經理，設計處（Analog / Digital / PMIC / ASIC / RF 專案群）

> 數字來源圖例：🧪 = 本次真的執行了 ngspice / Python（可信、可重現；ngspice 為無 PDK 的 behavioral sanity check）｜🎭 = 工程師角色扮演的合理推估（模擬 Spectre/PrimeTime/Calibre 等結果，**非真實 EDA 輸出**）｜📎 = kickoff 基準值

## 晨會開場
【PRJ-A1】Bandgap TC/PSRR/settle and C-DAC SNDR ENOB are lagging; need corner coverage and Monte Carlo runs.

【PRJ-D1】VPU-CORE route timing 收斂緊迫，CDC waiver 仍未完成簽核。

【PRJ-P1】Post-layout loop signoff approaching; biggest risk is missing SS/-40C corner data for SPMI and loop stability.

【PRJ-S1】MCMM STA timing margin不足與 MBIST coverage未達標是本週最大風險。

【PRJ-R1】Focus on closing VCO spec gaps and LNA NF/Gain issues; risk of system budget shortfall if not met.

---
## 🟡 PRJ-A1 · SAR-ADC12 — 感測器資料擷取 12-bit 100MS/s SAR ADC + Bandgap/Ref Buffer IP
**工程師**：張志豪 (Kevin Chang)（Analog/Mixed-signal Design Engineer（5 年））｜**製程**：TSMC N6（核心 0.9V / IO 1.8V，MoM cap，PDK v1.2a）｜**階段**：Layout 第 2 版 / Post-layout 驗證
**里程碑倒數（上班日）**：Post-layout 模擬 signoff **T-18**（2027-01-08）｜Layout freeze（DRC/LVS clean） **T-23**（2027-01-15）｜Tape-out（MPW shuttle） **T-28**（2027-01-22）
**程式計算排程**：整體進度 43.7%｜清單內剩餘 17.5 + 清單外 10.8 人天 / 容量 33.6 人天 → 餘裕 **+5.4** 人天（系統燈號 🟢）
**主管判斷燈號**：🟡 P0 Bandgap spec failure and P1 C-DAC SNDR shortfall risk schedule slip.
**API 預算分配**：effort = `high`（Critical path: Bandgap TC & PSRR and C-DAC SNDR must meet spec before post‑layout sign‑off.）

### 對昨日回報的回饋
No prior day report; focus on missing SS/-40C corners and Monte Carlo coverage.

### P0 · A-103 Bandgap + Reference buffer：TC / PSRR / settling（-40~125C）
- **今日目標**：Complete Monte Carlo (MC) runs for Bandgap TC, PSRR, and reference settle across TT, SS, and -40C corners; update trim tables.
- **目前**：進度 50%｜剩餘 2.98 人天｜due 2026-12-30
- **驗收標準**：
  - TC <= 25.5 ppm/C @ -40C (post‑trim) – corner: SS/-40C, run ID run_20261211_Bandgap_TC_MC
  - PSRR_1MHz >= 50 dB @ TT (25C) – corner: TT/25C, run ID run_20261211_Bandgap_PSRR
  - Ref settle <= 4.0 ns @ 0.5 LSB (146µV) – corner: SS/125C, run ID run_20261211_Bandgap_settle
- **技術指引**：
  - Use Spectre with Monte Carlo option, 200 runs per corner, seed = 12345; enable mismatch for PTAT resistor (update model from I‑A1‑01).
  - Allocate 2 LSF nodes via bsub -n 8 -R "span[hosts=1]"; request 2 licenses (spectre, ade‑xl).
  - Post‑process with Python script calc_bandgap_mc.py to extract TC, PSRR, settle; log to /proj/PRJ-A1/analog/run_20261211_Bandgap_*.
- **交付物**：
  - run ID run_20261211_Bandgap_TC_MC, path /proj/PRJ-A1/analog/run_20261211_Bandgap_TC_MC/log.txt
  - run ID run_20261211_Bandgap_PSRR, path /proj/PRJ-A1/analog/run_20261211_Bandgap_PSRR/log.txt
  - run ID run_20261211_Bandgap_settle, path /proj/PRJ-A1/analog/run_20261211_Bandgap_settle/log.txt
  - Updated trim table Bandgap_trim_20261211.xlsx on Confluence page.
- **EOD checkpoint**：All three MC runs completed, logs uploaded, and spec table updated; no license queue pending.
- **支援**：Foundry FAE for PTAT model (I‑A1‑01).；CAD admin to prioritize license queue (I‑A1‑02).
- **若 slip**：Missing TC/PSRR may push post‑layout sign‑off beyond 2027‑01‑08, causing tape‑out delay.

<details><summary>Spec 現況（程式判定）</summary>

| 狀態 | Spec | 目標 | 目前值 | 來源 | 條件 |
|---|---|---|---|---|---|
| ✅ | VBG | 1.194 ~ 1.206 V | 1.2008 V | 📎 2026-12-10 | trim 後, -40~125C, VDD±10% |
| ❌ | TC | <= 25.5 ppm/C | 30.171 ppm/C | 🎭 2026-12-16 | box method, trim 後 |
| ❌ | PSRR_1MHz | >= 50 dB | 47.8957 dB | 🎭 2026-12-16 | VBG 節點, TT/25C |
| ❌ | Ref_settle_0p5LSB | <= 4.0 ns | 4.4605 ns | 🎭 2026-12-16 | VREFP 到 0.5LSB(=146uV) 內, SS/125C |
| ✅ | Iq | <= 180 uA | 162 uA | 📎 2026-12-10 | bandgap+buffer |

</details>

### P1 · A-101 C-DAC post-layout（xACT RC）重跑：SNDR/ENOB/INL/DNL
- **今日目標**：Re‑run post‑layout C‑DAC simulation with updated RC extraction; achieve SNDR >= 66 dB and ENOB >= 10.6 bits at TT, SS, and -40C.
- **目前**：進度 61%｜剩餘 3.13 人天｜due 2027-01-06
- **驗收標準**：
  - SNDR >= 66.0 dB @ fin=49.9 MHz, fs=100 MS/s, corner TT/25C – run ID run_20261211_CDAC_SNDR_TT
  - ENOB >= 10.6 bit (derived from SNDR) – same run ID
  - SNDR >= 65.5 dB @ SS/-40C – run ID run_20261211_CDAC_SNDR_SS
  - ENOB >= 10.5 bit @ SS/-40C – same run ID
- **技術指引**：
  - Extract parasitics with xACT RC (include metal‑2/3 coupling).
  - Run Spectre with post‑layout netlist; enable -rundir and -log; use 3‑sigma Monte Carlo (100 runs) for SS/-40C.
  - Use python_calc script calc_cdac_perf.py to compute SNDR/ENOB; verify FFT length 2^16, coherent sampling.
- **交付物**：
  - run ID run_20261211_CDAC_SNDR_TT, path /proj/PRJ-A1/analog/run_20261211_CDAC_SNDR_TT/log.txt
  - run ID run_20261211_CDAC_SNDR_SS, path /proj/PRJ-A1/analog/run_20261211_CDAC_SNDR_SS/log.txt
  - Performance summary PDF placed on Confluence.
- **EOD checkpoint**：Both TT and SS runs finished, SNDR/ENOB meet spec, logs uploaded.
- **支援**：Layout team to provide updated extracted RC files (deadline 2026‑12‑12 09:00).
- **若 slip**：Failure to meet ENOB may require redesign of DAC unit caps, impacting schedule.

<details><summary>Spec 現況（程式判定）</summary>

| 狀態 | Spec | 目標 | 目前值 | 來源 | 條件 |
|---|---|---|---|---|---|
| ❌ | SNDR | >= 66.0 dB | 65.1733 dB | 🎭 2026-12-16 | fin=49.9MHz fs=100MS/s, TT/25C, post-layout RCC |
| ❌ | ENOB | >= 10.6 bit | 10.4922 bit | 🎭 2026-12-16 | 同上 |
| ✅ | DNL_max | <= 0.6 LSB | 0.52 LSB | 📎 2026-12-12 | MC 500 runs, 3σ |
| ✅ | INL_max | <= 1.0 LSB | 0.93 LSB | 📎 2026-12-12 | MC 500 runs, 3σ |
| ✅ | Power | <= 1.6 mW | 1.52 mW | 📎 2026-12-12 | fs=100MS/s, VDD=0.9V, TT/25C |

</details>

### 今日會議
| 時間 | 會議 | 與會 | 議程 |
|---|---|---|---|
| 13:30 | Bandgap MC Sync | Kevin Chang、CAD admin、Foundry FAE | Review MC results, discuss trim updates, resolve license queue. |
| 15:30 | C‑DAC Post‑layout Review | Kevin Chang、Layout lead | Validate RC extraction, set up Spectre runs, confirm FFT settings. |

### 主管自己要處理
- Prioritize license allocation for Spectre (request 2 additional licenses from CAD).
- Escalate PTAT model request to foundry (I‑A1‑01).

---
## 🟢 PRJ-D1 · VPU-CORE — 視訊編解碼子系統（H.265/AV1，hard macro hardening）
**工程師**：吳宜庭 (Ting Wu)（Digital Design / Implementation Engineer（RTL-to-GDS，6 年））｜**製程**：TSMC N4P（0.75V，SVT/LVT/ULVT 混用，12T 標準元件庫）｜**階段**：Route 階段 timing 收斂 + RTL 後期 bug fix
**里程碑倒數（上班日）**：RTL freeze（之後僅 ECO） **T-8**（2026-12-23）｜Route-stage timing closure（WNS>=0） **T-33**（2027-01-29）｜Physical signoff（DRC/LVS/IR/EM clean） **T-48**（2027-02-26）｜Tape-out（full mask） **T-57**（2027-03-12）
**程式計算排程**：整體進度 49.5%｜清單內剩餘 24.2 + 清單外 71.8 人天 / 容量 119.7 人天 → 餘裕 **+23.6** 人天（系統燈號 🟢）
**主管判斷燈號**：🟢 餘裕 +23.6 人天，系統燈號綠。
**API 預算分配**：effort = `high`（兩項 P1 任務直接影響 RTL freeze 與 route timing 收斂，屬關鍵路徑）

### 對昨日回報的回饋
D-202 CDC/RDC sign‑off 仍有 15.59 CDC_unwaived、5.59 RDC_unwaived、4.38 waiver 無 owner；D-201 UVM regression coverage 96.95% 低於 99%，回歸通過率 98.82% 低於 99.5%，仍有 2.35 P0/P1 bugs。

### 今日會議
| 時間 | 會議 | 與會 | 議程 |
|---|---|---|---|
| 14:00 | Cross‑Dept Sync – CDC Waiver Owner Assignment | Ting Wu、John Lee (FAE)、Mei Chen (Layout)、Li Na (Verification) | 確認每筆 waiver 的 owner，更新 Confluence 表格 |

### 主管自己要處理
- 監控 license queue，必要時向 CAD 提升 priority
- 於 14:00 召開 15 分鐘跨部門 sync，確認 CDC owner 指派進度

---
## 🟡 PRJ-P1 · PMIC-BUCK2P — SoC 核心電源 2-phase 8A Buck（VOUT 0.5~1.1V DVS，SPMI 介面）
**工程師**：陳冠宇 (Eric Chen)（PMIC Design Engineer（電源管理，7 年））｜**製程**：TSMC BCD 0.13um（5V LDMOS，OTP trim）｜**階段**：Post-layout 閉迴路驗證 / 保護機制 FMEA
**里程碑倒數（上班日）**：Post-layout loop & transient signoff **T-23**（2027-01-15）｜Layout freeze（EM/ESD/SOA signoff） **T-28**（2027-01-22）｜Tape-out（過年前交版） **T-36**（2027-02-03）
**程式計算排程**：整體進度 52.7%｜清單內剩餘 18.9 + 清單外 29.7 人天 / 容量 54.0 人天 → 餘裕 **+5.4** 人天（系統燈號 🟡）
**主管判斷燈號**：🟡 Overall schedule OK but P0 task slipping.
**API 預算分配**：effort = `high`（Critical P0 verification and loop stability before tape‑out.）

### 對昨日回報的回饋
P-306 Reg_access 97.77% (<98), Reg_coverage 92.29% (<95), DVS_step_timing 0.8477 violations; P-301 Phase margin 49° (<55) at SS/-40C; P-303 Eff 87.48% (<88), Iq 29.82uA (>28).

### 今日會議
| 時間 | 會議 | 與會 | 議程 |
|---|---|---|---|
| 15:00-15:30 | Post‑layout Verification Sync | Eric Chen、Layout Lead、FAE | Review SPMI verification progress and loop compensation results. |

### 主管自己要處理
- Block license queue for ngspice until EOD.
- Escalate any missing corner files to IP vendor.

---
## 🟡 PRJ-S1 · ASIC-NPU4 — 客戶 ASIC：邊緣推論加速器（INT8 3.2 TOPS，482 個 memory instance）
**工程師**：黃柏翰 (Brian Huang)（ASIC Physical Design / DFT Engineer（8 年））｜**製程**：TSMC N5（0.75V，MCMM 14 scenarios，flip-chip BGA）｜**階段**：Signoff ECO / Tapeout 衝刺（T-31 天）
**里程碑倒數（上班日）**：MCMM timing signoff **T-16**（2027-01-06）｜Physical signoff（DRC/LVS/ERC） **T-20**（2027-01-12）｜Tape-out（GDS release to foundry） **T-23**（2027-01-15）
**程式計算排程**：整體進度 61.7%｜清單內剩餘 18.4 + 清單外 35.9 人天 / 容量 55.2 人天 → 餘裕 **+0.9** 人天（系統燈號 🟡）
**主管判斷燈號**：🟡 剩餘 0.9 人天餘裕，僅需集中解決關鍵 timing 與 MBIST 問題。
**API 預算分配**：effort = `high`（P0 timing signoff 與 P2 MBIST 為 tape-out 前關鍵路徑，需加速處理。）

### 對昨日回報的回饋
S-402 MBIST coverage 99.6% (target 100%)；S-401 DFT pattern count 19034 (>18000)；S-403 Setup_WNS_PBA -11.191ps (target >=0)；license 排隊 I-S1-01 仍未解決。

### 今日會議
| 時間 | 會議 | 與會 | 議程 |
|---|---|---|---|
| 09:30 | MCMM STA Sync | Jason Lin、Brian Huang、Layout Lead、FAE_TSMC_N5 | 檢討最差 scenario WNS，決定 clock skew 調整策略 |
| 14:00 | MBIST Review | Jason Lin、Brian Huang、DFT Lead | 確認失敗 pattern 與 BIRA 修復進度 |

---
## 🟡 PRJ-R1 · NR-TRX-N77 — Sub-6GHz 5G NR 收發機（n77/n78: 3.3–4.2GHz）RX Front-end + Fractional-N PLL + TX
**工程師**：劉雅婷 (Tina Liu)（RFIC Design Engineer（4 年））｜**製程**：TSMC N6RF（RF-MOM、thick top metal，EMX 擷取）｜**階段**：Post-layout（EMX）共模擬 + 系統 EVM budget
**里程碑倒數（上班日）**：Post-layout EM co-sim signoff（LNA/VCO/PLL） **T-33**（2027-01-29）｜Layout freeze **T-36**（2027-02-04）｜Tape-out（年後第一週） **T-48**（2027-02-26）
**程式計算排程**：整體進度 41.6%｜清單內剩餘 24.5 + 清單外 41.8 人天 / 容量 72.0 人天 → 餘裕 **+5.7** 人天（系統燈號 🟡）
**主管判斷燈號**：🟡 Remaining effort within margin but critical specs pending.
**API 預算分配**：effort = `high`（P0 VCO spec failure and LNA NF risk are on critical path.）

### 對昨日回報的回饋
No report submitted yesterday; ensure today's deliverables have run IDs and logs.

### 今日會議
| 時間 | 會議 | 與會 | 議程 |
|---|---|---|---|
| 15:00 | RFIC Sync | Tina Liu、Jason Lin、CAD Admin、Foundry FAE | Review VCO and LNA simulation results, discuss any blockers. |

### 主管自己要處理
- Escalate any license queue blockage immediately.
- Review run logs before end of day.

---
### 系統備註
- PRJ-D1: 丟棄不存在的 task ['D-202-1', 'D-201-1']
- PRJ-P1: 丟棄不存在的 task ['A-001', 'A-002']
- PRJ-S1: 丟棄不存在的 task ['A-001', 'A-002']
- PRJ-R1: 丟棄不存在的 task ['A-001-VCO-Perf', 'A-002-LNA-NFGain']

# ☀️ 晨間派工 — 2026-12-24（週四）
**主管：林建宏 (Jason Lin)**　資深經理，設計處（Analog / Digital / PMIC / ASIC / RF 專案群）

> 數字來源圖例：🧪 = 本次真的執行了 ngspice / Python（可信、可重現；ngspice 為無 PDK 的 behavioral sanity check）｜🎭 = 工程師角色扮演的合理推估（模擬 Spectre/PrimeTime/Calibre 等結果，**非真實 EDA 輸出**）｜📎 = kickoff 基準值

## 晨會開場
【PRJ-A1】Bandgap TC & PSRR still failing; Monte Carlo missing for SS/-40C; license queue risk.

【PRJ-D1】VPU-CORE route stage tight on CDC sign‑off and coverage; risk of license queue delay.

【PRJ-P1】Post‑layout loop signoff risk high; need phase‑margin and SPMI coverage evidence ASAP.

【PRJ-S1】MCMM STA signoff and DFT pattern count are critical blockers; license queue must be cleared ASAP.

【PRJ-R1】Post‑layout EM co‑sim sign‑off is at risk; need extraction data for all blocks and updated EVM budget.

---
## 🔴 PRJ-A1 · SAR-ADC12 — 感測器資料擷取 12-bit 100MS/s SAR ADC + Bandgap/Ref Buffer IP
**工程師**：張志豪 (Kevin Chang)（Analog/Mixed-signal Design Engineer（5 年））｜**製程**：TSMC N6（核心 0.9V / IO 1.8V，MoM cap，PDK v1.2a）｜**階段**：Layout 第 2 版 / Post-layout 驗證
**里程碑倒數（上班日）**：Post-layout 模擬 signoff **T-9**（2027-01-08）｜Layout freeze（DRC/LVS clean） **T-14**（2027-01-15）｜Tape-out（MPW shuttle） **T-19**（2027-01-22）
**程式計算排程**：整體進度 43.7%｜清單內剩餘 17.5 + 清單外 7.3 人天 / 容量 22.8 人天 → 餘裕 **-2.0** 人天（系統燈號 🔴）
**主管判斷燈號**：🔴 余裕 -2 人天，关键指标未达标，license 队列风险
**API 預算分配**：effort = `high`（关键指标 (TC, PSRR, ENOB) 必须在本周完成以免影响 Tape-out）

### 對昨日回報的回饋
未收到 Kevin 的回报；缺少 run_20261223_postlayout_SS-40C、run_20261223_MC_25C、run_20261223_MC_-40C；License queue 未确认。

### 今日會議
| 時間 | 會議 | 與會 | 議程 |
|---|---|---|---|
| 09:30 | Weekly Sync – Analog Team | Kevin Chang、Jason Lin、CAD Lead | Review post‑layout SS/-40C results & Monte Carlo progress; address license queue. |

### 主管自己要處理
- Verify license queue status before 10:00
- Escalate I‑A1-02 if queue not cleared by EOD

---
## 🟢 PRJ-D1 · VPU-CORE — 視訊編解碼子系統（H.265/AV1，hard macro hardening）
**工程師**：吳宜庭 (Ting Wu)（Digital Design / Implementation Engineer（RTL-to-GDS，6 年））｜**製程**：TSMC N4P（0.75V，SVT/LVT/ULVT 混用，12T 標準元件庫）｜**階段**：Route 階段 timing 收斂 + RTL 後期 bug fix
**里程碑倒數（上班日）**：Route-stage timing closure（WNS>=0） **T-24**（2027-01-29）｜Physical signoff（DRC/LVS/IR/EM clean） **T-39**（2027-02-26）｜Tape-out（full mask） **T-48**（2027-03-12）
**程式計算排程**：整體進度 49.5%｜清單內剩餘 24.3 + 清單外 60.5 人天 / 容量 100.8 人天 → 餘裕 **+16.1** 人天（系統燈號 🟢）
**主管判斷燈號**：🟢 Overall schedule margin +16.1 person‑days, but CDC and coverage are critical blockers.
**API 預算分配**：effort = `high`（P0 CDC sign‑off and P1 coverage closure are on the critical path to timing closure.）

### 對昨日回報的回饋
D-202 still at CDC_unwaived 15.6, RDC_unwaived 5.6, Waiver_without_owner_signoff 4.4; D-201 coverage 96.95%, regression pass 98.82%, open P0/P1 bugs 2.35. License queue blocker noted.

### P0 · D-202 CDC / RDC sign-off（Spyglass）
- **今日目標**：Complete Spyglass CDC/RDC analysis with all violations cleared and waivers fully signed off.
- **目前**：進度 63%｜剩餘 2.22 人天｜due 2026-12-21
- **驗收標準**：
  - CDC_unwaived count = 0 (all paths classified, synchronizer inserted where needed)
  - RDC_unwaived count = 0 (async reset crossings resolved)
  - Waiver_without_owner_signoff count = 0 (each waiver has owner signature, root‑cause doc, and handshake evidence)
  - Run log stored at /proj/PRJ-D1/digital/run_20261224_cdc_signoff.log
- **技術指引**：
  - Use Spyglass v2026.2 with license; if license queue persists, request temporary pool from CAD_Team (I-D1-01).
  - Run: bsub -q spyglass -R "select[mem>8000]" -M 8000 -o /proj/PRJ-D1/digital/run_20261224_cdc_signoff.log run_spyglass_cdc.sh
  - For each CDC violation, add synchronizer cell from ULVT library and update constraints in ./constraints/cdc_constraints.sdc
  - Document owner, root‑cause, and handshake in Confluence page PRJ-D1/CDC_Signoff_20261224
- **交付物**：
  - /proj/PRJ-D1/digital/run_20261224_cdc_signoff.log
  - Confluence page PRJ-D1/CDC_Signoff_20261224 (evidence of waivers)
- **EOD checkpoint**：All three counts = 0 in the log and Confluence page updated.
- **支援**：CAD_Team for license；Layout_Team for any floorplan constraints
- **若 slip**：Timing closure delayed; may need to add extra RTL engineer and push timing sign‑off to 2027-02-05.

<details><summary>Spec 現況（程式判定）</summary>

| 狀態 | Spec | 目標 | 目前值 | 來源 | 條件 |
|---|---|---|---|---|---|
| ❌ | CDC_unwaived | <= 0 count | 15.5891 count | 🎭 2026-12-16 | 含 convergence/glitch/reconvergence |
| ❌ | RDC_unwaived | <= 0 count | 5.5889 count | 🎭 2026-12-16 | async reset crossing |
| ❌ | Waiver_without_owner_signoff | <= 0 count | 4.3772 count | 🎭 2026-12-16 | 每條 waiver 需 CDC owner 簽核 |

</details>

### P1 · D-201 UVM regression 與 coverage closure（nightly 1,200 tests）
- **今日目標**：Raise UVM functional coverage to >=99.0% and regression pass rate to >=99.5% across required corners.
- **目前**：進度 71%｜剩餘 3.52 人天｜due 2026-12-23
- **驗收標準**：
  - Func_coverage >= 99.0% (including newly added corner stimuli)
  - Regression_pass_rate >= 99.5% on nightly 1,200‑test suite (3 seeds)
  - Open P0/P1 bugs = 0 in Jira
  - Run log at /proj/PRJ-D1/digital/run_20261224_uvm_regression.log
- **技術指引**：
  - Generate missing corner stimuli for SS, -40C, low‑VDD (0.65V) using ./scripts/gen_corner_stimuli.sh
  - Execute regression: bsub -q uvm -R "select[mem>16000]" -M 16000 -o /proj/PRJ-D1/digital/run_20261224_uvm_regression.log run_uvm_regression.sh -seeds 3
  - Update coverage reports: ./tools/coverage_report.py -run /proj/PRJ-D1/digital/run_20261224_uvm_regression.log
  - Close bugs via Jira bulk transition; attach failing test logs.
- **交付物**：
  - /proj/PRJ-D1/digital/run_20261224_uvm_regression.log
  - Updated coverage report PDF at /proj/PRJ-D1/digital/coverage_20261224.pdf
- **EOD checkpoint**：Coverage >=99.0% and pass rate >=99.5% confirmed in log; all P0/P1 bugs closed.
- **支援**：Test_Team for stimulus generation；Jira_Admin for bulk bug transition
- **若 slip**：Potential delay to timing closure if bugs remain; may require additional regression cycles next week.

<details><summary>Spec 現況（程式判定）</summary>

| 狀態 | Spec | 目標 | 目前值 | 來源 | 條件 |
|---|---|---|---|---|---|
| ❌ | Func_coverage | >= 99.0 % | 96.9473 % | 🎭 2026-12-16 | covergroup 全域，排除已核准 exclusion |
| ✅ | Line_coverage | >= 98.0 % | 98.6 % | 📎 2026-12-14 | VCS urg merge |
| ✅ | Toggle_coverage | >= 93.0 % | 93.1 % | 📎 2026-12-14 | block-level |
| ❌ | Regression_pass_rate | >= 99.5 % | 98.8228 % | 🎭 2026-12-16 | nightly 1,200 tests, 3 seeds |
| ❌ | Open_P0P1_bugs | <= 0 count | 2.346 count | 🎭 2026-12-16 | Jira |

</details>

### 今日會議
| 時間 | 會議 | 與會 | 議程 |
|---|---|---|---|
| 09:30 | CDC Sign‑off Sync | Ting Wu、CAD_Team Lead、Design Manager | Review remaining CDC/RDC violations, assign owners, confirm license availability. |
| 14:00 | UVM Coverage Review | Ting Wu、Verification Lead、Test Engineer | Present new corner stimuli, discuss remaining hole‑bins, assign test development. |

---
## 🔴 PRJ-P1 · PMIC-BUCK2P — SoC 核心電源 2-phase 8A Buck（VOUT 0.5~1.1V DVS，SPMI 介面）
**工程師**：陳冠宇 (Eric Chen)（PMIC Design Engineer（電源管理，7 年））｜**製程**：TSMC BCD 0.13um（5V LDMOS，OTP trim）｜**階段**：Post-layout 閉迴路驗證 / 保護機制 FMEA
**里程碑倒數（上班日）**：Post-layout loop & transient signoff **T-14**（2027-01-15）｜Layout freeze（EM/ESD/SOA signoff） **T-19**（2027-01-22）｜Tape-out（過年前交版） **T-27**（2027-02-03）
**程式計算排程**：整體進度 31.9%｜清單內剩餘 27.2 + 清單外 22.3 人天 / 容量 40.5 人天 → 餘裕 **-9.0** 人天（系統燈號 🔴）
**主管判斷燈號**：🔴 Schedule margin -9 days, critical P0 tasks pending.
**API 預算分配**：effort = `high`（Critical path: P-306 & P-301 are P0, license queue blocker, schedule margin negative.）

### 對昨日回報的回饋
P-306 missing run_id/log for SS/-40C regression (97.77% access, 92.29% coverage); P-301 lacks authoritative post‑layout AC run ID, Monte Carlo not done, license queue still blocking.

### 今日會議
| 時間 | 會議 | 與會 | 議程 |
|---|---|---|---|
| 09:30 | License Queue Sync | Eric Chen、CAD Team Lead、Jason Lin | Allocate temporary CAD license for Eric, confirm LSF queue priority. |
| 15:00 | Post‑layout Loop Review | Eric Chen、Analog Team Lead、FAE | Review AC run results and Monte Carlo summary. |

### 主管自己要處理
- Approve temporary CAD license usage immediately; document allocation in Confluence.

---
## 🔴 PRJ-S1 · ASIC-NPU4 — 客戶 ASIC：邊緣推論加速器（INT8 3.2 TOPS，482 個 memory instance）
**工程師**：黃柏翰 (Brian Huang)（ASIC Physical Design / DFT Engineer（8 年））｜**製程**：TSMC N5（0.75V，MCMM 14 scenarios，flip-chip BGA）｜**階段**：Signoff ECO / Tapeout 衝刺（T-31 天）
**里程碑倒數（上班日）**：MCMM timing signoff **T-7**（2027-01-06）｜Physical signoff（DRC/LVS/ERC） **T-11**（2027-01-12）｜Tape-out（GDS release to foundry） **T-14**（2027-01-15）
**程式計算排程**：整體進度 61.7%｜清單內剩餘 18.4 + 清單外 21.8 人天 / 容量 33.6 人天 → 餘裕 **-6.6** 人天（系統燈號 🔴）
**主管判斷燈號**：🔴 Schedule margin -6.6 days, license queue blocker.
**API 預算分配**：effort = `high`（Critical path: MCMM STA signoff (P0) and DFT compression (P1) within 2 weeks.）

### 對昨日回報的回饋
S-403_ECO blocker license queue; need Monte Carlo analysis. S-401_DFT need extra compression passes and updated run logs.

### 今日會議
| 時間 | 會議 | 與會 | 議程 |
|---|---|---|---|
| 10:30 | MCMM STA Sync | Jason Lin、Brian Huang、CAD Lead、Physical Design Lead | Review ECO impact on WNS, license status, Monte Carlo plan. |
| 15:00 | DFT Progress Review | Jason Lin、Brian Huang、DFT Lead | Pattern count reduction strategy, compression passes, license check. |

### 主管自己要處理
- Escalate Fusion Compiler license request to CAD lead; request 2 additional slots until 01/05.
- Approve spare‑cell budget for ECO (2 cells).

---
## 🔴 PRJ-R1 · NR-TRX-N77 — Sub-6GHz 5G NR 收發機（n77/n78: 3.3–4.2GHz）RX Front-end + Fractional-N PLL + TX
**工程師**：劉雅婷 (Tina Liu)（RFIC Design Engineer（4 年））｜**製程**：TSMC N6RF（RF-MOM、thick top metal，EMX 擷取）｜**階段**：Post-layout（EMX）共模擬 + 系統 EVM budget
**里程碑倒數（上班日）**：Post-layout EM co-sim signoff（LNA/VCO/PLL） **T-24**（2027-01-29）｜Layout freeze **T-27**（2027-02-04）｜Tape-out（年後第一週） **T-39**（2027-02-26）
**程式計算排程**：整體進度 40.6%｜清單內剩餘 25.5 + 清單外 33.9 人天 / 容量 58.5 人天 → 餘裕 **-1.0** 人天（系統燈號 🔴）
**主管判斷燈號**：🔴 Schedule margin -1.0 person‑day, blockers on extraction run IDs and license queue.
**API 預算分配**：effort = `high`（Critical path: EM extraction and system EVM budget affect post‑layout sign‑off deadline.）

### 對昨日回報的回饋
Tina must submit run_20261223_extraction_LNA_SS40C and upload logs; backup CAD resource assigned; license priority needed.

### 今日會議
| 時間 | 會議 | 與會 | 議程 |
|---|---|---|---|
| 10:30 | EM Extraction Sync | Jason Lin、Tina Liu、Alice Chen、CAD Manager | Review extraction run IDs, verify corner coverage, address license issues. |
| 15:00 | EVM Budget Review | Jason Lin、Tina Liu、System Architect | Validate updated EVM numbers against system spec. |

### 主管自己要處理
- Escalate license queue to CAD manager for high‑priority access.
- Monitor extraction progress via daily JIRA updates.

---
### 系統備註
- PRJ-A1: 丟棄不存在的 task ['T-A1-POSTLAYOUT-01', 'T-A1-MC-01']
- PRJ-P1: 丟棄不存在的 task ['T-001-P306', 'T-002-P301']
- PRJ-S1: 丟棄不存在的 task ['T-403-ECO-20261224-01', 'T-401-DFT-20261224-01']
- PRJ-R1: 丟棄不存在的 task ['T-EM-001', 'T-EVM-002']

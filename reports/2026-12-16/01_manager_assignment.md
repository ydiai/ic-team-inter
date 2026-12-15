# ☀️ 晨間派工 — 2026-12-16（週三）
**主管：林建宏 (Jason Lin)**　資深經理，設計處（Analog / Digital / PMIC / ASIC / RF 專案群）

> 數字來源圖例：🧪 = 本次真的執行了 ngspice / Python（可信、可重現；ngspice 為無 PDK 的 behavioral sanity check）｜🎭 = 工程師角色扮演的合理推估（模擬 Spectre/PrimeTime/Calibre 等結果，**非真實 EDA 輸出**）｜📎 = kickoff 基準值

## 晨會開場
【PRJ-A1】[mock] 今日重點：依程式餘裕排序。

【PRJ-D1】[mock] 今日重點：依程式餘裕排序。

【PRJ-P1】[mock] 今日重點：依程式餘裕排序。

【PRJ-S1】[mock] 今日重點：依程式餘裕排序。

【PRJ-R1】[mock] 今日重點：依程式餘裕排序。

**跨專案注意事項**
- [mock] license 峰值：避免同時開大量 job
- [mock] license 峰值：避免同時開大量 job
- [mock] license 峰值：避免同時開大量 job
- [mock] license 峰值：避免同時開大量 job
- [mock] license 峰值：避免同時開大量 job

---
## 🟡 PRJ-A1 · SAR-ADC12 — 感測器資料擷取 12-bit 100MS/s SAR ADC + Bandgap/Ref Buffer IP
**工程師**：張志豪 (Kevin Chang)（Analog/Mixed-signal Design Engineer（5 年））｜**製程**：TSMC N6（核心 0.9V / IO 1.8V，MoM cap，PDK v1.2a）｜**階段**：Layout 第 2 版 / Post-layout 驗證
**里程碑倒數（上班日）**：Post-layout 模擬 signoff **T-15**（2027-01-08）｜Layout freeze（DRC/LVS clean） **T-20**（2027-01-15）｜Tape-out（MPW shuttle） **T-25**（2027-01-22）
**程式計算排程**：整體進度 40.3%｜清單內剩餘 18.5 + 清單外 9.6 人天 / 容量 30.0 人天 → 餘裕 **+1.9** 人天（系統燈號 🟡）
**主管判斷燈號**：🟡 [mock] 程式餘裕 +1.9 人天
**API 預算分配**：effort = `medium`（[mock] 依燈號）

### 對昨日回報的回饋
[mock] 請補 corner 與 evidence。

### P0 · A-103 Bandgap + Reference buffer：TC / PSRR / settling（-40~125C）
- **今日目標**：[mock] 推進 Bandgap + Reference buffer：TC / PSRR / settling（-40~125C），優先處理未達標 spec
- **目前**：進度 42%｜剩餘 3.48 人天｜due 2026-12-30
- **驗收標準**：
  - TC <= 25 ppm/C @ box method, trim 後
  - PSRR_1MHz >= 50 dB @ VBG 節點, TT/25C
  - Ref_settle_0p5LSB <= 4.0 ns @ VREFP 到 0.5LSB(=146uV) 內, SS/125C
- **技術指引**：
  - [mock] 先看最差 corner，再回頭看 typical
  - 附 run ID 與 log 路徑
- **交付物**：
  - run_20261216_a103_*
  - Confluence evidence page
- **EOD checkpoint**：今日 EOD 前貼 spec 對照表
- **支援**：CAD: license 狀態
- **若 slip**：A-103 due 2026-12-30，slip 會壓縮後續 task

<details><summary>Spec 現況（程式判定）</summary>

| 狀態 | Spec | 目標 | 目前值 | 來源 | 條件 |
|---|---|---|---|---|---|
| ✅ | VBG | 1.194 ~ 1.206 V | 1.2008 V | 📎 2026-12-10 | trim 後, -40~125C, VDD±10% |
| ❌ | TC | <= 25 ppm/C | 31.5 ppm/C | 📎 2026-12-10 | box method, trim 後 |
| ❌ | PSRR_1MHz | >= 50 dB | 47.2 dB | 📎 2026-12-10 | VBG 節點, TT/25C |
| ❌ | Ref_settle_0p5LSB | <= 4.0 ns | 4.6 ns | 📎 2026-12-10 | VREFP 到 0.5LSB(=146uV) 內, SS/125C |
| ✅ | Iq | <= 180 uA | 162 uA | 📎 2026-12-10 | bandgap+buffer |

</details>

### P1 · A-101 C-DAC post-layout（xACT RC）重跑：SNDR/ENOB/INL/DNL
- **今日目標**：[mock] 推進 C-DAC post-layout（xACT RC）重跑：SNDR/ENOB/INL/DNL，優先處理未達標 spec
- **目前**：進度 57%｜剩餘 3.44 人天｜due 2027-01-06
- **驗收標準**：
  - SNDR >= 66.0 dB @ fin=49.9MHz fs=100MS/s, TT/25C, post-layout RCC
  - ENOB >= 10.6 bit @ 同上
- **技術指引**：
  - [mock] 先看最差 corner，再回頭看 typical
  - 附 run ID 與 log 路徑
- **交付物**：
  - run_20261216_a101_*
  - Confluence evidence page
- **EOD checkpoint**：今日 EOD 前貼 spec 對照表
- **支援**：CAD: license 狀態
- **若 slip**：A-101 due 2027-01-06，slip 會壓縮後續 task

<details><summary>Spec 現況（程式判定）</summary>

| 狀態 | Spec | 目標 | 目前值 | 來源 | 條件 |
|---|---|---|---|---|---|
| ❌ | SNDR | >= 66.0 dB | 64.8 dB | 📎 2026-12-12 | fin=49.9MHz fs=100MS/s, TT/25C, post-layout RCC |
| ❌ | ENOB | >= 10.6 bit | 10.47 bit | 📎 2026-12-12 | 同上 |
| ✅ | DNL_max | <= 0.6 LSB | 0.52 LSB | 📎 2026-12-12 | MC 500 runs, 3σ |
| ✅ | INL_max | <= 1.0 LSB | 0.93 LSB | 📎 2026-12-12 | MC 500 runs, 3σ |
| ✅ | Power | <= 1.6 mW | 1.52 mW | 📎 2026-12-12 | fs=100MS/s, VDD=0.9V, TT/25C |

</details>

### P1 · A-104 Layout review R2：C-DAC common-centroid、shielding、VREF 線 EM/IR
- **今日目標**：[mock] 推進 Layout review R2：C-DAC common-centroid、shielding、VREF 線 EM/IR，優先處理未達標 spec
- **目前**：進度 30%｜剩餘 3.5 人天｜due 2027-01-08
- **驗收標準**：
  - VREFP_IR_drop <= 100 uV @ Voltus-Fi, 平均+峰值電流
  - EM_margin_VREF >= 20 % @ 110C Black's eq., 10yr
  - DAC_mismatch_layout_parasitic <= 0.5 % @ 單位電容寄生差 (xACT)
- **技術指引**：
  - [mock] 先看最差 corner，再回頭看 typical
  - 附 run ID 與 log 路徑
- **交付物**：
  - run_20261216_a104_*
  - Confluence evidence page
- **EOD checkpoint**：今日 EOD 前貼 spec 對照表
- **支援**：CAD: license 狀態
- **若 slip**：A-104 due 2027-01-08，slip 會壓縮後續 task

<details><summary>Spec 現況（程式判定）</summary>

| 狀態 | Spec | 目標 | 目前值 | 來源 | 條件 |
|---|---|---|---|---|---|
| ❌ | VREFP_IR_drop | <= 100 uV | 138 uV | 📎 2026-12-09 | Voltus-Fi, 平均+峰值電流 |
| ❌ | EM_margin_VREF | >= 20 % | 14 % | 📎 2026-12-09 | 110C Black's eq., 10yr |
| ❔ | DAC_mismatch_layout_parasitic | <= 0.5 % | — |   | 單位電容寄生差 (xACT) |

</details>

### 今日會議
| 時間 | 會議 | 與會 | 議程 |
|---|---|---|---|
| 14:00 | Design Review | 張志豪 (Kevin Chang) | [mock] |

### 主管自己要處理
- [mock] 向 CAD 確認 license

---
## 🟢 PRJ-D1 · VPU-CORE — 視訊編解碼子系統（H.265/AV1，hard macro hardening）
**工程師**：吳宜庭 (Ting Wu)（Digital Design / Implementation Engineer（RTL-to-GDS，6 年））｜**製程**：TSMC N4P（0.75V，SVT/LVT/ULVT 混用，12T 標準元件庫）｜**階段**：Route 階段 timing 收斂 + RTL 後期 bug fix
**里程碑倒數（上班日）**：RTL freeze（之後僅 ECO） **T-5**（2026-12-23）｜Route-stage timing closure（WNS>=0） **T-30**（2027-01-29）｜Physical signoff（DRC/LVS/IR/EM clean） **T-45**（2027-02-26）｜Tape-out（full mask） **T-54**（2027-03-12）
**程式計算排程**：整體進度 44.7%｜清單內剩餘 26.6 + 清單外 68.0 人天 / 容量 113.4 人天 → 餘裕 **+18.8** 人天（系統燈號 🟢）
**主管判斷燈號**：🟢 [mock] 程式餘裕 +18.8 人天
**API 預算分配**：effort = `medium`（[mock] 依燈號）

### 對昨日回報的回饋
[mock] 請補 corner 與 evidence。

### P0 · D-204 Innovus route-stage timing closure（setup/hold/DRV/congestion）
- **今日目標**：[mock] 推進 Innovus route-stage timing closure（setup/hold/DRV/congestion），優先處理未達標 spec
- **目前**：進度 25%｜剩餘 10.5 人天｜due 2027-01-29
- **驗收標準**：
  - Setup_WNS >= 0 ps @ SSGNP_0p675v_m40c_cworst_CCworst_T
  - Setup_TNS >= 0 ps @ 同上
  - Hold_WNS >= 0 ps @ FFGNP_0p825v_125c_cbest_CCbest
- **技術指引**：
  - [mock] 先看最差 corner，再回頭看 typical
  - 附 run ID 與 log 路徑
- **交付物**：
  - run_20261216_d204_*
  - Confluence evidence page
- **EOD checkpoint**：今日 EOD 前貼 spec 對照表
- **支援**：CAD: license 狀態
- **若 slip**：D-204 due 2027-01-29，slip 會壓縮後續 task

<details><summary>Spec 現況（程式判定）</summary>

| 狀態 | Spec | 目標 | 目前值 | 來源 | 條件 |
|---|---|---|---|---|---|
| ❌ | Setup_WNS | >= 0 ps | -38 ps | 📎 2026-12-14 | SSGNP_0p675v_m40c_cworst_CCworst_T |
| ❌ | Setup_TNS | >= 0 ps | -4812 ps | 📎 2026-12-14 | 同上 |
| ❌ | Hold_WNS | >= 0 ps | -12 ps | 📎 2026-12-14 | FFGNP_0p825v_125c_cbest_CCbest |
| ❌ | DRV_violations | <= 0 count | 143 count | 📎 2026-12-14 | max_tran/max_cap/max_fanout |
| ❌ | Congestion_overflow | <= 0.05 % | 0.11 % | 📎 2026-12-14 | H+V GRC overflow |

</details>

### P1 · D-202 CDC / RDC sign-off（Spyglass）
- **今日目標**：[mock] 推進 CDC / RDC sign-off（Spyglass），優先處理未達標 spec
- **目前**：進度 55%｜剩餘 2.7 人天｜due 2026-12-21
- **驗收標準**：
  - CDC_unwaived <= 0 count @ 含 convergence/glitch/reconvergence
  - RDC_unwaived <= 0 count @ async reset crossing
  - Waiver_without_owner_signoff <= 0 count @ 每條 waiver 需 CDC owner 簽核
- **技術指引**：
  - [mock] 先看最差 corner，再回頭看 typical
  - 附 run ID 與 log 路徑
- **交付物**：
  - run_20261216_d202_*
  - Confluence evidence page
- **EOD checkpoint**：今日 EOD 前貼 spec 對照表
- **支援**：CAD: license 狀態
- **若 slip**：D-202 due 2026-12-21，slip 會壓縮後續 task

<details><summary>Spec 現況（程式判定）</summary>

| 狀態 | Spec | 目標 | 目前值 | 來源 | 條件 |
|---|---|---|---|---|---|
| ❌ | CDC_unwaived | <= 0 count | 21 count | 📎 2026-12-14 | 含 convergence/glitch/reconvergence |
| ❌ | RDC_unwaived | <= 0 count | 9 count | 📎 2026-12-14 | async reset crossing |
| ❌ | Waiver_without_owner_signoff | <= 0 count | 6 count | 📎 2026-12-14 | 每條 waiver 需 CDC owner 簽核 |

</details>

### P1 · D-201 UVM regression 與 coverage closure（nightly 1,200 tests）
- **今日目標**：[mock] 推進 UVM regression 與 coverage closure（nightly 1,200 tests），優先處理未達標 spec
- **目前**：進度 62%｜剩餘 4.56 人天｜due 2026-12-23
- **驗收標準**：
  - Func_coverage >= 99.0 % @ covergroup 全域，排除已核准 exclusion
  - Regression_pass_rate >= 99.5 % @ nightly 1,200 tests, 3 seeds
  - Open_P0P1_bugs <= 0 count @ Jira
- **技術指引**：
  - [mock] 先看最差 corner，再回頭看 typical
  - 附 run ID 與 log 路徑
- **交付物**：
  - run_20261216_d201_*
  - Confluence evidence page
- **EOD checkpoint**：今日 EOD 前貼 spec 對照表
- **支援**：CAD: license 狀態
- **若 slip**：D-201 due 2026-12-23，slip 會壓縮後續 task

<details><summary>Spec 現況（程式判定）</summary>

| 狀態 | Spec | 目標 | 目前值 | 來源 | 條件 |
|---|---|---|---|---|---|
| ❌ | Func_coverage | >= 99.0 % | 96.4 % | 📎 2026-12-14 | covergroup 全域，排除已核准 exclusion |
| ✅ | Line_coverage | >= 98.0 % | 98.6 % | 📎 2026-12-14 | VCS urg merge |
| ✅ | Toggle_coverage | >= 93.0 % | 93.1 % | 📎 2026-12-14 | block-level |
| ❌ | Regression_pass_rate | >= 99.5 % | 98.7 % | 📎 2026-12-14 | nightly 1,200 tests, 3 seeds |
| ❌ | Open_P0P1_bugs | <= 0 count | 3 count | 📎 2026-12-14 | Jira |

</details>

### 今日會議
| 時間 | 會議 | 與會 | 議程 |
|---|---|---|---|
| 14:00 | Design Review | 吳宜庭 (Ting Wu) | [mock] |

### 主管自己要處理
- [mock] 向 CAD 確認 license

---
## 🟡 PRJ-P1 · PMIC-BUCK2P — SoC 核心電源 2-phase 8A Buck（VOUT 0.5~1.1V DVS，SPMI 介面）
**工程師**：陳冠宇 (Eric Chen)（PMIC Design Engineer（電源管理，7 年））｜**製程**：TSMC BCD 0.13um（5V LDMOS，OTP trim）｜**階段**：Post-layout 閉迴路驗證 / 保護機制 FMEA
**里程碑倒數（上班日）**：Post-layout loop & transient signoff **T-20**（2027-01-15）｜Layout freeze（EM/ESD/SOA signoff） **T-25**（2027-01-22）｜Tape-out（過年前交版） **T-33**（2027-02-03）
**程式計算排程**：整體進度 50.2%｜清單內剩餘 19.9 + 清單外 27.2 人天 / 容量 49.5 人天 → 餘裕 **+2.3** 人天（系統燈號 🟡）
**主管判斷燈號**：🟡 [mock] 程式餘裕 +2.3 人天
**API 預算分配**：effort = `medium`（[mock] 依燈號）

### 對昨日回報的回饋
[mock] 請補 corner 與 evidence。

### P0 · P-306 SPMI slave / DVS controller / OTP trim readback 驗證（SV+UVM-lite）
- **今日目標**：[mock] 推進 SPMI slave / DVS controller / OTP trim readback 驗證（SV+UVM-lite），優先處理未達標 spec
- **目前**：進度 70%｜剩餘 1.5 人天｜due 2026-12-24
- **驗收標準**：
  - Reg_access_tests_pass >= 100 % @ SPMI R/W/ext-R/W/ARB
  - Reg_coverage >= 95 % @ uvm_reg
  - DVS_step_timing_violations <= 0 count @ 6.25mV/step, 10mV/us slew config
- **技術指引**：
  - [mock] 先看最差 corner，再回頭看 typical
  - 附 run ID 與 log 路徑
- **交付物**：
  - run_20261216_p306_*
  - Confluence evidence page
- **EOD checkpoint**：今日 EOD 前貼 spec 對照表
- **支援**：CAD: license 狀態
- **若 slip**：P-306 due 2026-12-24，slip 會壓縮後續 task

<details><summary>Spec 現況（程式判定）</summary>

| 狀態 | Spec | 目標 | 目前值 | 來源 | 條件 |
|---|---|---|---|---|---|
| ❌ | Reg_access_tests_pass | >= 100 % | 97 % | 📎 2026-12-13 | SPMI R/W/ext-R/W/ARB |
| ❌ | Reg_coverage | >= 95 % | 91 % | 📎 2026-12-13 | uvm_reg |
| ❌ | DVS_step_timing_violations | <= 0 count | 1 count | 📎 2026-12-13 | 6.25mV/step, 10mV/us slew config |

</details>

### P1 · P-303 效率 / Iq（FPWM、PFM、ULP 模式），Dead-time 與 ZCD 調校
- **今日目標**：[mock] 推進 效率 / Iq（FPWM、PFM、ULP 模式），Dead-time 與 ZCD 調校，優先處理未達標 spec
- **目前**：進度 60%｜剩餘 2.0 人天｜due 2026-12-30
- **驗收標準**：
  - Eff_full_load_8A >= 88.0 % @ 同上 IOUT=8A
  - Eff_10mA_PFM >= 78.0 % @ VIN=3.8V VOUT=0.9V
  - Iq_PFM <= 28 uA @ no load, VIN=3.8V
- **技術指引**：
  - [mock] 先看最差 corner，再回頭看 typical
  - 附 run ID 與 log 路徑
- **交付物**：
  - run_20261216_p303_*
  - Confluence evidence page
- **EOD checkpoint**：今日 EOD 前貼 spec 對照表
- **支援**：CAD: license 狀態
- **若 slip**：P-303 due 2026-12-30，slip 會壓縮後續 task

<details><summary>Spec 現況（程式判定）</summary>

| 狀態 | Spec | 目標 | 目前值 | 來源 | 條件 |
|---|---|---|---|---|---|
| ✅ | Eff_peak | >= 91.5 % | 91.9 % | 📎 2026-12-12 | VIN=3.8V VOUT=0.9V IOUT=2A, L=0.33uH DCR=9mΩ, 2.4MHz |
| ❌ | Eff_full_load_8A | >= 88.0 % | 87.2 % | 📎 2026-12-12 | 同上 IOUT=8A |
| ❌ | Eff_10mA_PFM | >= 78.0 % | 77.1 % | 📎 2026-12-12 | VIN=3.8V VOUT=0.9V |
| ❌ | Iq_PFM | <= 28 uA | 31 uA | 📎 2026-12-12 | no load, VIN=3.8V |

</details>

### P1 · P-305 Power stage layout：LDMOS Rdson/寄生、SW node ringing、EM、SOA、HV ESD
- **今日目標**：[mock] 推進 Power stage layout：LDMOS Rdson/寄生、SW node ringing、EM、SOA、HV ESD，優先處理未達標 spec
- **目前**：進度 40%｜剩餘 4.8 人天｜due 2027-01-19
- **驗收標準**：
  - Rdson_HS_125C <= 24 mΩ @ post-layout 擷取，含 metal+bond 路徑
  - EM_margin_power_metal >= 15 % @ 125C, 10 yr, Totem
  - ESD_HBM >= 2000 V @ TLP/ESD sim, HV pin 與 SW
- **技術指引**：
  - [mock] 先看最差 corner，再回頭看 typical
  - 附 run ID 與 log 路徑
- **交付物**：
  - run_20261216_p305_*
  - Confluence evidence page
- **EOD checkpoint**：今日 EOD 前貼 spec 對照表
- **支援**：CAD: license 狀態
- **若 slip**：P-305 due 2027-01-19，slip 會壓縮後續 task

<details><summary>Spec 現況（程式判定）</summary>

| 狀態 | Spec | 目標 | 目前值 | 來源 | 條件 |
|---|---|---|---|---|---|
| ❌ | Rdson_HS_125C | <= 24 mΩ | 25.6 mΩ | 📎 2026-12-10 | post-layout 擷取，含 metal+bond 路徑 |
| ✅ | Rdson_LS_125C | <= 14 mΩ | 13.2 mΩ | 📎 2026-12-10 | 同上 |
| ✅ | SW_node_peak | <= 6.8 V | 6.4 V | 📎 2026-12-10 | VIN=5.5V, 8A turn-off; LDMOS BVdss margin |
| ❌ | EM_margin_power_metal | >= 15 % | 11 % | 📎 2026-12-10 | 125C, 10 yr, Totem |
| ❔ | ESD_HBM | >= 2000 V | — |   | TLP/ESD sim, HV pin 與 SW |

</details>

### 今日會議
| 時間 | 會議 | 與會 | 議程 |
|---|---|---|---|
| 14:00 | Design Review | 陳冠宇 (Eric Chen) | [mock] |

### 主管自己要處理
- [mock] 向 CAD 確認 license

---
## 🔴 PRJ-S1 · ASIC-NPU4 — 客戶 ASIC：邊緣推論加速器（INT8 3.2 TOPS，482 個 memory instance）
**工程師**：黃柏翰 (Brian Huang)（ASIC Physical Design / DFT Engineer（8 年））｜**製程**：TSMC N5（0.75V，MCMM 14 scenarios，flip-chip BGA）｜**階段**：Signoff ECO / Tapeout 衝刺（T-31 天）
**里程碑倒數（上班日）**：MCMM timing signoff **T-13**（2027-01-06）｜Physical signoff（DRC/LVS/ERC） **T-17**（2027-01-12）｜Tape-out（GDS release to foundry） **T-20**（2027-01-15）
**程式計算排程**：整體進度 58.1%｜清單內剩餘 20.1 + 清單外 31.2 人天 / 容量 48.0 人天 → 餘裕 **-3.3** 人天（系統燈號 🔴）
**主管判斷燈號**：🔴 [mock] 程式餘裕 -3.3 人天
**API 預算分配**：effort = `high`（[mock] 依燈號）

### 對昨日回報的回饋
[mock] 請補 corner 與 evidence。

### P0 · S-403 MCMM STA signoff（PrimeTime，14 scenarios，PBA + SI）
- **今日目標**：[mock] 推進 MCMM STA signoff（PrimeTime，14 scenarios，PBA + SI），優先處理未達標 spec
- **目前**：進度 70%｜剩餘 3.6 人天｜due 2027-01-06
- **驗收標準**：
  - Setup_WNS_PBA >= 0 ps @ 所有 setup scenarios
  - Hold_WNS >= 0 ps @ 所有 hold scenarios
  - DRV_violations <= 0 count @ max_tran/cap
- **技術指引**：
  - [mock] 先看最差 corner，再回頭看 typical
  - 附 run ID 與 log 路徑
- **交付物**：
  - run_20261216_s403_*
  - Confluence evidence page
- **EOD checkpoint**：今日 EOD 前貼 spec 對照表
- **支援**：CAD: license 狀態
- **若 slip**：S-403 due 2027-01-06，slip 會壓縮後續 task

<details><summary>Spec 現況（程式判定）</summary>

| 狀態 | Spec | 目標 | 目前值 | 來源 | 條件 |
|---|---|---|---|---|---|
| ❌ | Setup_WNS_PBA | >= 0 ps | -14 ps | 📎 2026-12-14 | 所有 setup scenarios |
| ❌ | Hold_WNS | >= 0 ps | -9 ps | 📎 2026-12-14 | 所有 hold scenarios |
| ❌ | DRV_violations | <= 0 count | 6 count | 📎 2026-12-14 | max_tran/cap |
| ❌ | MinPulse_ClockGating_viol | <= 0 count | 2 count | 📎 2026-12-14 | min pulse width / clock gating |

</details>

### P1 · S-401 DFT：scan ATPG（stuck-at / transition）與 OCC、compression
- **今日目標**：[mock] 推進 DFT：scan ATPG（stuck-at / transition）與 OCC、compression，優先處理未達標 spec
- **目前**：進度 78%｜剩餘 1.32 人天｜due 2026-12-22
- **驗收標準**：
  - TDF_coverage >= 97.5 % @ transition delay, OCC 啟用
  - Pattern_count <= 18000 count @ SA+TDF 合計
  - Compression_ratio >= 60 x @ XOR compressor
- **技術指引**：
  - [mock] 先看最差 corner，再回頭看 typical
  - 附 run ID 與 log 路徑
- **交付物**：
  - run_20261216_s401_*
  - Confluence evidence page
- **EOD checkpoint**：今日 EOD 前貼 spec 對照表
- **支援**：CAD: license 狀態
- **若 slip**：S-401 due 2026-12-22，slip 會壓縮後續 task

<details><summary>Spec 現況（程式判定）</summary>

| 狀態 | Spec | 目標 | 目前值 | 來源 | 條件 |
|---|---|---|---|---|---|
| ✅ | SA_coverage | >= 99.2 % | 99.31 % | 📎 2026-12-14 | test coverage, compressed |
| ❌ | TDF_coverage | >= 97.5 % | 96.9 % | 📎 2026-12-14 | transition delay, OCC 啟用 |
| ❌ | Pattern_count | <= 18000 count | 19400 count | 📎 2026-12-14 | SA+TDF 合計 |
| ❌ | Compression_ratio | >= 60 x | 58 x | 📎 2026-12-14 | XOR compressor |

</details>

### P1 · S-405 Physical signoff：Calibre DRC/LVS/ERC/antenna/density/DFM
- **今日目標**：[mock] 推進 Physical signoff：Calibre DRC/LVS/ERC/antenna/density/DFM，優先處理未達標 spec
- **目前**：進度 35%｜剩餘 3.9 人天｜due 2027-01-12
- **驗收標準**：
  - DRC_violations <= 0 count @ waiver 需 foundry 核可
  - Antenna_violations <= 0 count @ 含 ECO 後
  - Density_violations <= 0 count @ metal density window
- **技術指引**：
  - [mock] 先看最差 corner，再回頭看 typical
  - 附 run ID 與 log 路徑
- **交付物**：
  - run_20261216_s405_*
  - Confluence evidence page
- **EOD checkpoint**：今日 EOD 前貼 spec 對照表
- **支援**：CAD: license 狀態
- **若 slip**：S-405 due 2027-01-12，slip 會壓縮後續 task

<details><summary>Spec 現況（程式判定）</summary>

| 狀態 | Spec | 目標 | 目前值 | 來源 | 條件 |
|---|---|---|---|---|---|
| ❌ | DRC_violations | <= 0 count | 214 count | 📎 2026-12-13 | waiver 需 foundry 核可 |
| ✅ | LVS_mismatch | <= 0 count | 0 count | 📎 2026-12-13 |  |
| ❌ | Antenna_violations | <= 0 count | 17 count | 📎 2026-12-13 | 含 ECO 後 |
| ❌ | Density_violations | <= 0 count | 41 count | 📎 2026-12-13 | metal density window |

</details>

### 今日會議
| 時間 | 會議 | 與會 | 議程 |
|---|---|---|---|
| 14:00 | Design Review | 黃柏翰 (Brian Huang) | [mock] |

### 主管自己要處理
- [mock] 向 CAD 確認 license

---
## 🟡 PRJ-R1 · NR-TRX-N77 — Sub-6GHz 5G NR 收發機（n77/n78: 3.3–4.2GHz）RX Front-end + Fractional-N PLL + TX
**工程師**：劉雅婷 (Tina Liu)（RFIC Design Engineer（4 年））｜**製程**：TSMC N6RF（RF-MOM、thick top metal，EMX 擷取）｜**階段**：Post-layout（EMX）共模擬 + 系統 EVM budget
**里程碑倒數（上班日）**：Post-layout EM co-sim signoff（LNA/VCO/PLL） **T-30**（2027-01-29）｜Layout freeze **T-33**（2027-02-04）｜Tape-out（年後第一週） **T-45**（2027-02-26）
**程式計算排程**：整體進度 37.7%｜清單內剩餘 26.1 + 清單外 39.1 人天 / 容量 67.5 人天 → 餘裕 **+2.2** 人天（系統燈號 🟡）
**主管判斷燈號**：🟡 [mock] 程式餘裕 +2.2 人天
**API 預算分配**：effort = `medium`（[mock] 依燈號）

### 對昨日回報的回饋
[mock] 請補 corner 與 evidence。

### P0 · R-502 VCO（6.6–8.4GHz，÷2 → LO 3.3–4.2GHz）：相位雜訊 / 調頻範圍 / KVCO / FoM
- **今日目標**：[mock] 推進 VCO（6.6–8.4GHz，÷2 → LO 3.3–4.2GHz）：相位雜訊 / 調頻範圍 / KVCO / FoM，優先處理未達標 spec
- **目前**：進度 45%｜剩餘 4.4 人天｜due 2027-01-08
- **驗收標準**：
  - PN_1MHz_LO3p7G <= -119 dBc/Hz @ ÷2 後 LO=3.7GHz, PSS/PNOISE, TT/25C
  - Tuning_range >= 26 % @ 6.6~8.4GHz + margin, 全 corner
  - KVCO_variation <= 15 % @ ±, 整段頻率
- **技術指引**：
  - [mock] 先看最差 corner，再回頭看 typical
  - 附 run ID 與 log 路徑
- **交付物**：
  - run_20261216_r502_*
  - Confluence evidence page
- **EOD checkpoint**：今日 EOD 前貼 spec 對照表
- **支援**：CAD: license 狀態
- **若 slip**：R-502 due 2027-01-08，slip 會壓縮後續 task

<details><summary>Spec 現況（程式判定）</summary>

| 狀態 | Spec | 目標 | 目前值 | 來源 | 條件 |
|---|---|---|---|---|---|
| ❌ | PN_1MHz_LO3p7G | <= -119 dBc/Hz | -117.4 dBc/Hz | 📎 2026-12-10 | ÷2 後 LO=3.7GHz, PSS/PNOISE, TT/25C |
| ❌ | Tuning_range | >= 26 % | 25.1 % | 📎 2026-12-10 | 6.6~8.4GHz + margin, 全 corner |
| ❌ | KVCO_variation | <= 15 % | 17 % | 📎 2026-12-10 | ±, 整段頻率 |
| ❌ | VCO_FoM | >= 183 dBc/Hz | 181.7 dBc/Hz | 📎 2026-12-10 | VCO 核心 @1MHz |
| ✅ | VCO_Idc | <= 9.0 mA | 8.8 mA | 📎 2026-12-10 | VDD=0.9V |

</details>

### P1 · R-501 LNA post-layout（EMX）：NF / Gain / S11 / IIP3（高增益模式）
- **今日目標**：[mock] 推進 LNA post-layout（EMX）：NF / Gain / S11 / IIP3（高增益模式），優先處理未達標 spec
- **目前**：進度 50%｜剩餘 3.5 人天｜due 2027-01-12
- **驗收標準**：
  - NF_worst <= 2.0 dB @ 3.3~4.2GHz, 含 ESD+bond, SS/125C
  - Gain_HG >= 22 dB @ TT/25C 中心頻
  - S11_worst <= -10 dB @ 3.3~4.2GHz
- **技術指引**：
  - [mock] 先看最差 corner，再回頭看 typical
  - 附 run ID 與 log 路徑
- **交付物**：
  - run_20261216_r501_*
  - Confluence evidence page
- **EOD checkpoint**：今日 EOD 前貼 spec 對照表
- **支援**：CAD: license 狀態
- **若 slip**：R-501 due 2027-01-12，slip 會壓縮後續 task

<details><summary>Spec 現況（程式判定）</summary>

| 狀態 | Spec | 目標 | 目前值 | 來源 | 條件 |
|---|---|---|---|---|---|
| ❌ | NF_worst | <= 2.0 dB | 2.15 dB | 📎 2026-12-11 | 3.3~4.2GHz, 含 ESD+bond, SS/125C |
| ❌ | Gain_HG | >= 22 dB | 21.6 dB | 📎 2026-12-11 | TT/25C 中心頻 |
| ❌ | S11_worst | <= -10 dB | -9.1 dB | 📎 2026-12-11 | 3.3~4.2GHz |
| ❌ | IIP3_HG | >= -6 dBm | -7.2 dBm | 📎 2026-12-11 | two-tone 100kHz 間隔, 中心頻 |
| ✅ | Idc | <= 8.5 mA | 8.1 mA | 📎 2026-12-11 | VDD=1.0V |

</details>

### P1 · R-504 TX chain（DAC→BBF→upconv→PA driver）+ 系統 EVM budget（NR 100MHz, 256QAM）
- **今日目標**：[mock] 推進 TX chain（DAC→BBF→upconv→PA driver）+ 系統 EVM budget（NR 100MHz, 256QAM），優先處理未達標 spec
- **目前**：進度 30%｜剩餘 5.6 人天｜due 2027-01-22
- **驗收標準**：
  - EVM_rms_256QAM <= -38 dB @ NR 100MHz, 30kHz SCS, TRX 自身 budget
  - ACLR_adj >= 47 dBc @ 含 PA driver 非線性 (AM-AM/AM-PM)
  - Image_rejection >= 40 dBc @ IQ calibration 後
- **技術指引**：
  - [mock] 先看最差 corner，再回頭看 typical
  - 附 run ID 與 log 路徑
- **交付物**：
  - run_20261216_r504_*
  - Confluence evidence page
- **EOD checkpoint**：今日 EOD 前貼 spec 對照表
- **支援**：CAD: license 狀態
- **若 slip**：R-504 due 2027-01-22，slip 會壓縮後續 task

<details><summary>Spec 現況（程式判定）</summary>

| 狀態 | Spec | 目標 | 目前值 | 來源 | 條件 |
|---|---|---|---|---|---|
| ❌ | EVM_rms_256QAM | <= -38 dB | -35.9 dB | 📎 2026-12-09 | NR 100MHz, 30kHz SCS, TRX 自身 budget |
| ❌ | ACLR_adj | >= 47 dBc | 45.2 dBc | 📎 2026-12-09 | 含 PA driver 非線性 (AM-AM/AM-PM) |
| ✅ | LO_leakage | <= -45 dBc | -47 dBc | 📎 2026-12-09 | 校正後 |
| ❌ | Image_rejection | >= 40 dBc | 38 dBc | 📎 2026-12-09 | IQ calibration 後 |

</details>

### 今日會議
| 時間 | 會議 | 與會 | 議程 |
|---|---|---|---|
| 14:00 | Design Review | 劉雅婷 (Tina Liu) | [mock] |

### 主管自己要處理
- [mock] 向 CAD 確認 license


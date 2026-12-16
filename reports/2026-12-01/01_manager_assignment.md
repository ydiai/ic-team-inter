# ☀️ 晨間派工 — 2026-12-01（週二）
**主管：林建宏 (Jason Lin)**　資深經理，設計處（Analog / Digital / PMIC / ASIC / RF 專案群）

> 數字來源圖例：🧪 = 本次真的執行了 ngspice / Python（可信、可重現；ngspice 為無 PDK 的 behavioral sanity check）｜🎭 = 工程師角色扮演的合理推估（模擬 Spectre/PrimeTime/Calibre 等結果，**非真實 EDA 輸出**）｜📎 = kickoff 基準值

## 晨會開場
【PRJ-A1】PRJ-A1 最擔心：A-103 三項 spec 全未達（TC 30.171 ppm/C > 25.5，PSRR_1MHz 47.90 dB < 50，Ref_settle_0p5LSB 4.46 ns > 4.0 ns），A-101 SNDR 65.17 dB < 66/ENOB 10.49 bit < 10.6，且缺 corner/run ID 證據；A-104 依賴 A-101，VREFP IR 與 EM margin 也未達。

【PRJ-D1】最擔心 CDC/RDC 未收斂擋住 2026-12-23 RTL freeze（T-16 工作天）：CDC_unwaived 15.5891、RDC_unwaived 5.5889、Waiver_without_owner_signoff 4.3772 皆 FAIL。今日 D-202 設唯一 P0 逐條 root cause + CDC owner 簽核，D-201 同步拆 coverage 96.9473% 與 nightly pass 98.8228% 缺口。

【PRJ-P1】test

【PRJ-S1】PRJ-S1 系統燈號 Y（餘裕 +7.6 人天），S-403（P0）與 S-401（P1）多項 spec FAIL，需今日集中攻堅。

【PRJ-R1】本專案今日主要關注 VCO (R-502) 與 LNA (R-501) 兩項 P0/P1 task，確認 corner 條件與系統預算是否撐得住；VCO PN 與調幅未達標，需快速優化並檢查 SS/125C corner；LNA NF 偏 2.1 dB，Gain 不足 22 dB，需在 EMX post-layout 中調整電路並驗收 S11。

**跨專案注意事項**
- 本專案 kickoff 首日，無跨專案依賴；license 排隊 I-D1-01 若影響其他專案，CAD team 需統一回覆佇列時間。
- 確認 license 排隊狀況 (I-R1-01) 是否已解決，否則可能影響 EMX 仿真啟動

---
## 🟢 PRJ-A1 · SAR-ADC12 — 感測器資料擷取 12-bit 100MS/s SAR ADC + Bandgap/Ref Buffer IP
**工程師**：張志豪 (Kevin Chang)（Analog/Mixed-signal Design Engineer（5 年））｜**製程**：TSMC N6（核心 0.9V / IO 1.8V，MoM cap，PDK v1.2a）｜**階段**：Layout 第 2 版 / Post-layout 驗證
**里程碑倒數（上班日）**：Post-layout 模擬 signoff **T-26**（2027-01-08）｜Layout freeze（DRC/LVS clean） **T-31**（2027-01-15）｜Tape-out（MPW shuttle） **T-36**（2027-01-22）
**程式計算排程**：整體進度 43.7%｜清單內剩餘 17.5 + 清單外 13.8 人天 / 容量 43.2 人天 → 餘裕 **+11.9** 人天（系統燈號 🟢）
**主管判斷燈號**：🟢 整體進度 43.7%；清單內剩餘 17.5 人天 + 清表外 13.8 人天，至最終 tape-out 容量 43.2 人天，餘裕 +11.9 人天，系統燈號 G
**API 預算分配**：effort = `high`（A-103 為 P0 critical path 且 3 項 FAIL；A-101 有 SNDR/ENOB FAIL；A-104 依賴 A-101；專案餘裕僅 +11.9 人天，需高 effort。）

### 對昨日回報的回饋
昨日回報：A-102 70% (P2)；A-103 50% (P0) 三項 FAIL（TC 30.171 ppm/C、PSRR_1MHz 47.8957 dB、Ref_settle_0p5LSB 4.4605 ns），缺 TT/SS/-40C MC run ID；A-101 61% (P1) FAIL SNDR 65.1733 dB、ENOB 10.4922 bit，缺 post-layout RCC 三 corner 數據；A-104 35% (P1) 依賴 A-101，VREFP_IR_drop 125.8522 uV、EM_margin_VREF 15.8198 % 未達，缺 Voltus-Fi run ID。

### P0 · A-103 Bandgap + Reference buffer：TC / PSRR / settling（-40~125C）
- **今日目標**：Complete Monte Carlo (MC) runs for Bandgap TC, PSRR, and reference settle across TT, SS, and -40C corners; update trim tables; achieve TC <= 25.5 ppm/C @ box method (trim after), PSRR_1MHz >= 50 dB @ VBG node (TT/25C), Ref_settle_0p5LSB <= 4.0 ns @ VREFP to 0.5LSB (=146 µV) inside (SS/125C).
- **目前**：進度 50%｜剩餘 2.98 人天｜due 2026-12-30
- **驗收標準**：
  - Bandgap TC <= 25.5 ppm/C @ box method after trim (目前 30.171 ppm/C)；需 -40C corner 數據
  - PSRR_1MHz >= 50 dB @ VBG node, TT/25C (目前 47.8957 dB)
  - Ref_settle_0p5LSB <= 4.0 ns @ VREFP to 0.5LSB (=146 µV) inside, SS/125C (目前 4.4605 ns)
  - MC runs across TT, SS, -40C corners；run count >= 100 (R-A1-02)，σ 與 3σ 有報告
  - Trim tables (OTP/fuse) updated；trim 後 TC 重測 <= 25.5 ppm/C
- **技術指引**：
  - 先檢查 license 排隊（I-A1-02, needed_by 明天）；若 queue > 4h 申請臨時 license（R-A1-01）
  - MC 用 ngspice run_id run_20261201_a103_mc_tt / run_20261201_a103_mc_ss / run_20261201_a103_mc_m40，log 路徑 /proj/PRJ-A1/analog/a103/mc_<corner>
  - TC 用 box method；PSRR 在 VBG node；Ref settle 在 VREFP to 0.5LSB (=146 µV) under SS/125C；三 corner 都要有 run ID
  - Foundry PAE 更新後 PTAT resistor models（I-A1-01, needed_by 2026-12-30）
  - Python 後處理 (FFT/ENOB) 只對 ngspice/calc 才標 ngspice/calc；其他 EDA 結果標 roleplay
- **交付物**：
  - run_20261201_a103_mc_tt (/proj/PRJ-A1/analog/a103/mc_tt)
  - run_20261201_a103_mc_ss (/proj/PRJ-A1/analog/a103/mc_ss)
  - run_20261201_a103_mc_m40 (/proj/PRJ-A1/analog/a103/mc_m40)
  - run_20261201_a103_tc_trim (/proj/PRJ-A1/analog/a103/tc_trim) 與 trim table（Confluence /proj/PRJ-A1/analog/a103/trims）
  - PSRR_1MHz 與 Ref_settle_0p5LSB 的 run ID 與 log
- **EOD checkpoint**：EOD 2026-12-01：A-103 三項 FAIL 的 run ID 與 log 已寫入 Confluence；MC run count、σ、3σ 已填；trim 後 TC <= 25.5 ppm/C。
- **支援**：Analog/Mixed-signal Design Engineer Kevin Chang；Foundry PAE（PTAT resistor models, I-A1-01）；License admin（queue check, I-A1-02）
- **若 slip**：A-103 為唯一 P0；若 TC/PSRR/Ref settle 未達，Bandgap/Reference IP 交付與 tape-out 前 signoff 延遲，A-104 EM/IR 驗證也需等 VREF 規格。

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
- **今日目標**：以更新的 RC extraction 重跑 C-DAC post-layout (xACT RC) 模擬，達成 SNDR >= 66.0 dB 與 ENOB >= 10.6 bit，並確認 INL/DNL；TT/25C、SS、-40C 三 corner 皆需。
- **目前**：進度 61%｜剩餘 3.13 人天｜due 2027-01-06
- **驗收標準**：
  - SNDR >= 66.0 dB @ fin=49.9MHz fs=100MS/s, TT/25C, post-layout RCC（目前 65.1733 dB）
  - ENOB >= 10.6 bit（目前 10.4922 bit）
  - INL/DNL 符合 spec，且 TT/25C、SS、-40C 三 corner 都有數據
  - 所有 simulation 有 run ID 與 log；明確 pre- 或 post-layout
- **技術指引**：
  - 用更新 layout 重做 RC extraction；post-layout sim run_id run_20261201_a101_postlayout_rc，路徑 /proj/PRJ-A1/analog/a101/postlayout_rc
  - 三 corner（TT/25C, SS, -40C）都跑；SNDR/ENOB/INL/DNL 每 corner 報告
  - license 排隊檢查（I-A1-02）
  - Python 後處理 (FFT/ENOB) 只對 ngspice/calc 才標 ngspice/calc；其他 EDA 結果標 roleplay
- **交付物**：
  - run_20261201_a101_postlayout_rc (/proj/PRJ-A1/analog/a101/postlayout_rc) 與 SNDR/ENOB/INL/DNL 結果表
  - 每 corner 的 run ID
- **EOD checkpoint**：EOD 2026-12-01：SNDR >= 66 dB 且 ENOB >= 10.6 bit 在 TT/25C 達成（或剩餘 gap 有清楚原因）；SS/-40C 數據已產出。
- **支援**：Analog/Mixed-signal Design Engineer Kevin Chang；Layout team（RC extraction 資料）
- **若 slip**：A-104 (Layout review R2) 依賴 A-101；A-101 slip 會延遲 common-centroid/shielding/VREF EM-IR 驗證，且 tape-out 前 post-layout signoff 2027-01-08 有壓力。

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
| 09:00 | PRJ-A1 晨間 sync | Jason Lin、Kevin Chang、Analog Design Lead | 確認 2026-12-25 假日；審 A-103/A-101 缺 corner 與 run ID |

### 主管自己要處理
- 核對 2026-12-25（行憲紀紀念日）是否放假，從 A-103/A-101 的 workdays 中移除，更新 EDF。
- I-A1-02 license 排隊：立即申請 CAD 確認 queue；若 >4h 申請臨時 license（R-A1-01）。
- I-A1-01 PTAT resistor models 由 foundry PAE 補齊（needed_by 2026-12-30），A-103 TC 需要。

---
## 🟢 PRJ-A1 · SAR-ADC12 — 感測器資料擷取 12-bit 100MS/s SAR ADC + Bandgap/Ref Buffer IP
**工程師**：張志豪 (Kevin Chang)（Analog/Mixed-signal Design Engineer（5 年））｜**製程**：TSMC N6（核心 0.9V / IO 1.8V，MoM cap，PDK v1.2a）｜**階段**：Layout 第 2 版 / Post-layout 驗證
**里程碑倒數（上班日）**：Post-layout 模擬 signoff **T-26**（2027-01-08）｜Layout freeze（DRC/LVS clean） **T-31**（2027-01-15）｜Tape-out（MPW shuttle） **T-36**（2027-01-22）
**程式計算排程**：整體進度 43.7%｜清單內剩餘 17.5 + 清單外 13.8 人天 / 容量 43.2 人天 → 餘裕 **+11.9** 人天（系統燈號 🟢）
**主管判斷燈號**：🟢 整體進度 43.7%；清單內剩餘 17.5 人天 + 清表外 13.8 人天，至最終 tape-out 容量 43.2 人天，餘裕 +11.9 人天，系統燈號 G

### 對昨日回報的回饋
昨日回報：A-102 70% (P2)；A-103 50% (P0) 三項 FAIL（TC 30.171 ppm/C、PSRR_1MHz 47.8957 dB、Ref_settle_0p5LSB 4.4605 ns），缺 TT/SS/-40C MC run ID；A-101 61% (P1) FAIL SNDR 65.1733 dB、ENOB 10.4922 bit，缺 post-layout RCC 三 corner 數據；A-104 35% (P1) 依賴 A-101，VREFP_IR_drop 125.8522 uV、EM_margin_VREF 15.8198 % 未達，缺 Voltus-Fi run ID。

### P0 · A-103 Bandgap + Reference buffer：TC / PSRR / settling（-40~125C）
- **今日目標**：Complete Monte Carlo (MC) runs for Bandgap TC, PSRR, and reference settle across TT, SS, and -40C corners; update trim tables; achieve TC <= 25.5 ppm/C @ box method (trim after), PSRR_1MHz >= 50 dB @ VBG node (TT/25C), Ref_settle_0p5LSB <= 4.0 ns @ VREFP to 0.5LSB (=146 µV) inside (SS/125C).
- **目前**：進度 50%｜剩餘 2.98 人天｜due 2026-12-30
- **驗收標準**：
  - Bandgap TC <= 25.5 ppm/C @ box method after trim (目前 30.171 ppm/C)；需 -40C corner 數據
  - PSRR_1MHz >= 50 dB @ VBG node, TT/25C (目前 47.8957 dB)
  - Ref_settle_0p5LSB <= 4.0 ns @ VREFP to 0.5LSB (=146 µV) inside, SS/125C (目前 4.4605 ns)
  - MC runs across TT, SS, -40C corners；run count >= 100 (R-A1-02)，σ 與 3σ 有報告
  - Trim tables (OTP/fuse) updated；trim 後 TC 重測 <= 25.5 ppm/C
- **技術指引**：
  - 先檢查 license 排隊（I-A1-02, needed_by 明天）；若 queue > 4h 申請臨時 license（R-A1-01）
  - MC 用 ngspice run_id run_20261201_a103_mc_tt / run_20261201_a103_mc_ss / run_20261201_a103_mc_m40，log 路徑 /proj/PRJ-A1/analog/a103/mc_<corner>
  - TC 用 box method；PSRR 在 VBG node；Ref settle 在 VREFP to 0.5LSB (=146 µV) under SS/125C；三 corner 都要有 run ID
  - Foundry PAE 更新後 PTAT resistor models（I-A1-01, needed_by 2026-12-30）
  - Python 後處理 (FFT/ENOB) 只對 ngspice/calc 才標 ngspice/calc；其他 EDA 結果標 roleplay
- **交付物**：
  - run_20261201_a103_mc_tt (/proj/PRJ-A1/analog/a103/mc_tt)
  - run_20261201_a103_mc_ss (/proj/PRJ-A1/analog/a103/mc_ss)
  - run_20261201_a103_mc_m40 (/proj/PRJ-A1/analog/a103/mc_m40)
  - run_20261201_a103_tc_trim (/proj/PRJ-A1/analog/a103/tc_trim) 與 trim table（Confluence /proj/PRJ-A1/analog/a103/trims）
  - PSRR_1MHz 與 Ref_settle_0p5LSB 的 run ID 與 log
- **EOD checkpoint**：EOD 2026-12-01：A-103 三項 FAIL 的 run ID 與 log 已寫入 Confluence；MC run count、σ、3σ 已填；trim 後 TC <= 25.5 ppm/C。
- **支援**：Analog/Mixed-signal Design Engineer Kevin Chang；Foundry PAE（PTAT resistor models, I-A1-01）；License admin（queue check, I-A1-02）
- **若 slip**：A-103 為唯一 P0；若 TC/PSRR/Ref settle 未達，Bandgap/Reference IP 交付與 tape-out 前 signoff 延遲，A-104 EM/IR 驗證也需等 VREF 規格。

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
- **今日目標**：以更新的 RC extraction 重跑 C-DAC post-layout (xACT RC) 模擬，達成 SNDR >= 66.0 dB 與 ENOB >= 10.6 bit，並確認 INL/DNL；TT/25C、SS、-40C 三 corner 皆需。
- **目前**：進度 61%｜剩餘 3.13 人天｜due 2027-01-06
- **驗收標準**：
  - SNDR >= 66.0 dB @ fin=49.9MHz fs=100MS/s, TT/25C, post-layout RCC（目前 65.1733 dB）
  - ENOB >= 10.6 bit（目前 10.4922 bit）
  - INL/DNL 符合 spec，且 TT/25C、SS、-40C 三 corner 都有數據
  - 所有 simulation 有 run ID 與 log；明確 pre- 或 post-layout
- **技術指引**：
  - 用更新 layout 重做 RC extraction；post-layout sim run_id run_20261201_a101_postlayout_rc，路徑 /proj/PRJ-A1/analog/a101/postlayout_rc
  - 三 corner（TT/25C, SS, -40C）都跑；SNDR/ENOB/INL/DNL 每 corner 報告
  - license 排隊檢查（I-A1-02）
  - Python 後處理 (FFT/ENOB) 只對 ngspice/calc 才標 ngspice/calc；其他 EDA 結果標 roleplay
- **交付物**：
  - run_20261201_a101_postlayout_rc (/proj/PRJ-A1/analog/a101/postlayout_rc) 與 SNDR/ENOB/INL/DNL 結果表
  - 每 corner 的 run ID
- **EOD checkpoint**：EOD 2026-12-01：SNDR >= 66 dB 且 ENOB >= 10.6 bit 在 TT/25C 達成（或剩餘 gap 有清楚原因）；SS/-40C 數據已產出。
- **支援**：Analog/Mixed-signal Design Engineer Kevin Chang；Layout team（RC extraction 資料）
- **若 slip**：A-104 (Layout review R2) 依賴 A-101；A-101 slip 會延遲 common-centroid/shielding/VREF EM-IR 驗證，且 tape-out 前 post-layout signoff 2027-01-08 有壓力。

<details><summary>Spec 現況（程式判定）</summary>

| 狀態 | Spec | 目標 | 目前值 | 來源 | 條件 |
|---|---|---|---|---|---|
| ❌ | SNDR | >= 66.0 dB | 65.1733 dB | 🎭 2026-12-16 | fin=49.9MHz fs=100MS/s, TT/25C, post-layout RCC |
| ❌ | ENOB | >= 10.6 bit | 10.4922 bit | 🎭 2026-12-16 | 同上 |
| ✅ | DNL_max | <= 0.6 LSB | 0.52 LSB | 📎 2026-12-12 | MC 500 runs, 3σ |
| ✅ | INL_max | <= 1.0 LSB | 0.93 LSB | 📎 2026-12-12 | MC 500 runs, 3σ |
| ✅ | Power | <= 1.6 mW | 1.52 mW | 📎 2026-12-12 | fs=100MS/s, VDD=0.9V, TT/25C |

</details>

---
## 🟢 PRJ-D1 · VPU-CORE — 視訊編解碼子系統（H.265/AV1，hard macro hardening）
**工程師**：吳宜庭 (Ting Wu)（Digital Design / Implementation Engineer（RTL-to-GDS，6 年））｜**製程**：TSMC N4P（0.75V，SVT/LVT/ULVT 混用，12T 標準元件庫）｜**階段**：Route 階段 timing 收斂 + RTL 後期 bug fix
**里程碑倒數（上班日）**：RTL freeze（之後僅 ECO） **T-16**（2026-12-23）｜Route-stage timing closure（WNS>=0） **T-41**（2027-01-29）｜Physical signoff（DRC/LVS/IR/EM clean） **T-56**（2027-02-26）｜Tape-out（full mask） **T-65**（2027-03-12）
**程式計算排程**：整體進度 49.5%｜清單內剩餘 24.2 + 清單外 81.9 人天 / 容量 136.5 人天 → 餘裕 **+30.4** 人天（系統燈號 🟢）
**主管判斷燈號**：🟢 程式燈號 G：整體進度 49.5%，餘裕 +30.4 人天（容量 136.5 vs 剩餘清單內 24.2 + 清單外 81.9）。但 D-202/D-201 spec FAIL 且卡 RTL freeze 2026-12-23，故維持 G 但 CDC 列 critical path P0/high effort，不可解讀為放鬆。
**API 預算分配**：effort = `high`（CDC 是 RTL freeze (2026-12-23, T-16 工作天) 的 critical path 且三項 spec 全 FAIL，須 P0 盯緊；整體雖 G、餘裕 +30.4 人天，但不能因此降 effort。）

### 對昨日回報的回饋
Kickoff 首日，無前日 EOD 回報可審；以程式 baseline（🎭roleplay）為準：D-202 CDC_unwaived 15.5891、RDC_unwaived 5.5889、Waiver_without_owner_signoff 4.3772，目標皆 <=0；D-201 Func_coverage 96.9473%（目標 >=99.0%）、Regression_pass_rate 98.8228%（目標 >=99.5%，nightly 1,200 tests/3 seeds）、Open_P0P1_bugs 2.346（目標 <=0）。目前缺今日 run ID/log 路徑，今日派工要求補齊；CDC 不接受 blanket waiver 帶過，須 owner 簽核與 root cause。

### P0 · D-202 CDC / RDC sign-off（Spyglass）
- **今日目標**：推進 Spyglass CDC/RDC sign-off：把 CDC_unwaived 由 15.5891、RDC_unwaived 由 5.5889 逐條分類（convergence/glitch/reconvergence、async reset crossing），今日 EOD 前收斂到 CDC <=5 count、RDC <=2 count 的 interim 水位，且今日審過的 waiver 之 Waiver_without_owner_signoff 必須 =0（每條具名 CDC owner + root cause + synchronizer/handshake 證據），為 2026-12-21 due、<=0 的 sign-off 清路。
- **目前**：進度 63%｜剩餘 2.2 人天｜due 2026-12-21
- **驗收標準**：
  - CDC_unwaived <=5 count（今日 interim；最終 sign-off 目標 <=0 count @ Spyglass CDC，含 convergence/glitch/reconvergence，N4P 0.75V SVT/LVT/ULVT 混用）
  - RDC_unwaived <=2 count（今日 interim；最終目標 <=0 count @ async reset crossing）
  - Waiver_without_owner_signoff =0 count（今日提交審查的每條 waiver 皆有 CDC owner 具名簽核、root cause、同步器/handshake 證據連結）
  - 產出 run_20261201_D202_cdc1 的 Spyglass log 與 unwaived 清單 delta（前後 count 對照），路徑與 Jira 連結貼回 D-202
- **技術指引**：
  - 在 /proj/vpu-core/digital/cdc/run_20261201_D202_cdc1/ 以 bsub 跑 Spyglass CDC/RDC（goal: cdc_setup_check + cdc_verify_struct + rdc_verify_struct），log 完整保留；license 排隊若 >30 min 立刻在 I-D1-01 更新 blocker（owner=CAD team，needed_by=2026-12-17 已 escalated），不要默默等。
  - 匯出 unwaived CSV 逐條分類：真 bug 就修 RTL/SDC（2FF synchronizer、handshake、async reset deassert sync），假陽性才提 waiver；每條 waiver 欄位必填 owner、root cause、evidence（RTL 行號/SDC constraint/波形或 Spyglass message ID）。
  - 禁止用一筆 blanket waiver 蓋掉 convergence/glitch/reconvergence 群組；Waiver_without_owner_signoff 在 EOD 檢查時以今日審查清單逐條核對，缺簽核直接退回。
  - 重跑後比較 run_20261201_D202_cdc1 vs baseline count，delta 與剩餘清單寫入 Confluence CDC sign-off 頁並連結 Jira D-202。
- **交付物**：
  - run ID: run_20261201_D202_cdc1，log 路徑 /proj/vpu-core/digital/cdc/run_20261201_D202_cdc1/spyglass.log
  - Unwaived/waiver 對照表（CSV 或 Confluence 表）：message ID、分類、owner、root cause、evidence 連結、處置（fix/waive）
  - 今日審查 waiver 的 CDC owner 簽核紀錄（具名+日期）
- **EOD checkpoint**：2026-12-01 18:30 前在 Jira D-202 貼 run_20261201_D202_cdc1 log 路徑、CDC/RDC 前後 count、owner 簽核清單；若 CDC >5 或 RDC >2 或 Waiver_without_owner_signoff >0，標 blocker（owner、needed_by）並說明明日收斂路徑，不接受口頭『應該沒問題』。
- **支援**：CDC owner 具名審查與簽核（今日 10:00 waiver review，缺席需指派代理人）；CAD team 處理 license 排隊 I-D1-01；主管擋跨部門資源：RTL fix 若需改 SDC/reset 架構，今日 sync 直接拍板
- **若 slip**：CDC/RDC 卡住將直接擋 2026-12-23 RTL freeze（T-16 工作天），freeze 後只能 ECO，後續 Genus/Formality 與 Route timing closure（2027-01-29）連鎖滑動；無 owner 簽核的 waiver 在 sign-off 會被退件。

<details><summary>Spec 現況（程式判定）</summary>

| 狀態 | Spec | 目標 | 目前值 | 來源 | 條件 |
|---|---|---|---|---|---|
| ❌ | CDC_unwaived | <= 0 count | 15.5891 count | 🎭 2026-12-16 | 含 convergence/glitch/reconvergence |
| ❌ | RDC_unwaived | <= 0 count | 5.5889 count | 🎭 2026-12-16 | async reset crossing |
| ❌ | Waiver_without_owner_signoff | <= 0 count | 4.3772 count | 🎭 2026-12-16 | 每條 waiver 需 CDC owner 簽核 |

</details>

### P1 · D-201 UVM regression 與 coverage closure（nightly 1,200 tests）
- **今日目標**：拆解 UVM coverage 與 regression 缺口：今日 EOD 前把 Func_coverage 由 96.9473% 推進到 >=97.5% interim 並產出剩餘 hole bin 清單（區分 unreachable 待 exclusion 簽核 vs testcase 未寫），Regression_pass_rate 由 98.8228% 推進到 >=99.0% interim（nightly 1,200 tests），Open_P0P1_bugs 由 2.346 逐條對應到 failing test 並給 owner/ETA，為 2026-12-23 due 達標 >=99.0% / >=99.5% / <=0 鋪路。
- **目前**：進度 71%｜剩餘 3.52 人天｜due 2026-12-23
- **驗收標準**：
  - Func_coverage >=97.5%（今日 interim；最終 >=99.0% @ covergroup 全域，排除已核准 exclusion，nightly 1,200 tests/3 seeds）
  - Regression_pass_rate >=99.0%（今日 interim；最終 >=99.5% @ nightly 1,200 tests，3 seeds）
  - Open_P0P1_bugs 逐條對應表完成：每條有 failing test 名稱、Jira ID、owner、ETA，目標 <=0 count @ Jira
  - Coverage hole 清單完整：每個未覆蓋 bin 標記 unreachable（附 exclusion 簽核需求）或 missing testcase（附今日新增/排程 testcase 名稱）
- **技術指引**：
  - 在 /proj/vpu-core/digital/uvm/run_20261201_D201_regr1/ 以 bsub 跑 nightly regression（1,200 tests、seeds 1/2/3），run ID run_20261201_D201_regr1；pass rate 以實際 log 統計，不用推估值。
  - 用 URG 匯出 coverage report（urg -dir <simdb> -format both），列 top hole bins by covergroup/coverpoint，逐 bin 判定 unreachable vs missing testcase；unreachable 需 exclusion 簽核流程，不可自行 exclude 衝數字。
  - 將 failing tests（約 1.18% of 1,200）分群對應 Open_P0P1_bugs 2.346，P0/P1 優先序：先修擋 coverage 的 testcase bug 與 RTL bug，waive 需附理由與 owner。
  - 結果寫入 Confluence coverage closure 頁並連結 Jira D-201，含 run ID、log 路徑、pass/fail 明細、hole bin 表。
- **交付物**：
  - run ID: run_20261201_D201_regr1，路徑 /proj/vpu-core/digital/uvm/run_20261201_D201_regr1/regression.log 與 URG coverage report
  - Coverage hole bin 清單（unreachable/missing testcase 分類 + exclusion 簽核需求）
  - Failing test ↔ P0/P1 bug 對應表（Jira ID、owner、ETA）
- **EOD checkpoint**：2026-12-01 18:30 前在 Jira D-201 貼 run_20261201_D201_regr1 log、coverage/pass rate 數字與 hole 清單；若 coverage <97.5% 或 pass <99.0%，標 blocker（owner、needed_by）並列明日 testcase/RTL fix 排程。
- **支援**：UVM/testbench owner 協助分群 failing tests 與 hole bins；CAD team 確保 nightly regression 的 license/LSF 資源（與 I-D1-01 一併追蹤）；主管於週三 cross-dept sync 協調 testcase 人力
- **若 slip**：Coverage/regression 未收斂將擋 RTL freeze 後的驗證簽核，bug 晚爆會被迫走 ECO 並壓縮 Route timing closure（2027-01-29）與 physical signoff（2027-02-26）緩衝。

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
| 2026-12-01 10:00 | CDC waiver review（D-202 P0） | 林建宏 (Jason Lin)、吳宜庭 (Ting Wu)、CDC owner | 逐條審 CDC/RDC unwaived 15.5891/5.5889，確認 owner、root cause、synchronizer/handshake 證據；無簽核 waiver 不放行。 |
| 2026-12-01 15:00 | Coverage / regression triage（D-201） | 林建宏 (Jason Lin)、吳宜庭 (Ting Wu) | 看 URG hole bins 與 nightly failing tests 分群，拍板 unreachable exclusion vs 新增 testcase。 |

### 主管自己要處理
- 追蹤 escalated I-D1-01 license 排隊（owner=CAD team，needed_by=2026-12-17），要求今日回覆排隊預估時間，超過 30 min 即升級。
- 確認 2026-12-25 行憲紀念日是否放假，影響 RTL freeze（2026-12-23）後緩衝計算。
- 要求 CDC owner 簽核紀錄留痕於 Jira/Confluence；無 owner 的 waiver 一律退回，不接受 blanket waiver。

---
## 🟢 PRJ-P1 · PMIC-BUCK2P — SoC 核心電源 2-phase 8A Buck（VOUT 0.5~1.1V DVS，SPMI 介面）
**工程師**：陳冠宇 (Eric Chen)（PMIC Design Engineer（電源管理，7 年））｜**製程**：TSMC BCD 0.13um（5V LDMOS，OTP trim）｜**階段**：Post-layout 閉迴路驗證 / 保護機制 FMEA
**里程碑倒數（上班日）**：Post-layout loop & transient signoff **T-31**（2027-01-15）｜Layout freeze（EM/ESD/SOA signoff） **T-36**（2027-01-22）｜Tape-out（過年前交版） **T-44**（2027-02-03）
**程式計算排程**：整體進度 52.7%｜清單內剩餘 18.9 + 清單外 36.3 人天 / 容量 66.0 人天 → 餘裕 **+10.8** 人天（系統燈號 🟢）
**主管判斷燈號**：🟢 test
**API 預算分配**：effort = `high`（r）

### 對昨日回報的回饋
test

### P0 · P-301 Peak-current-mode 迴路：compensation + slope comp，跨 PVT 穩定度
- **今日目標**：g
- **目前**：進度 58%｜剩餘 3.78 人天｜due 2026-12-26
- **驗收標準**：
  - a >= 1
- **技術指引**：
  - t
- **交付物**：
  - d
- **EOD checkpoint**：e
- **支援**：—
- **若 slip**：r

<details><summary>Spec 現況（程式判定）</summary>

| 狀態 | Spec | 目標 | 目前值 | 來源 | 條件 |
|---|---|---|---|---|---|
| ❌ | Phase_margin_worst | >= 55 deg | 49 deg | 📎 2026-12-12 | SS/-40C/VIN=2.5V/VOUT=1.1V/8A, fsw=2.4MHz |
| ✅ | Gain_margin_worst | >= 10 dB | 12.4 dB | 📎 2026-12-12 | 同上 |
| ✅ | Crossover_fc | 300 ~ 450 kHz | 372 kHz | 📎 2026-12-12 | fsw/8~fsw/5.3 |
| ✅ | Subharmonic_oscillation | <= 0 count | 0 count | 📎 2026-12-12 | D>50% 條件 (VIN=2.5V,VOUT=1.1V...) |

</details>

---
## 🟡 PRJ-S1 · ASIC-NPU4 — 客戶 ASIC：邊緣推論加速器（INT8 3.2 TOPS，482 個 memory instance）
**工程師**：黃柏翰 (Brian Huang)（ASIC Physical Design / DFT Engineer（8 年））｜**製程**：TSMC N5（0.75V，MCMM 14 scenarios，flip-chip BGA）｜**階段**：Signoff ECO / Tapeout 衝刺（T-31 天）
**里程碑倒數（上班日）**：MCMM timing signoff **T-24**（2027-01-06）｜Physical signoff（DRC/LVS/ERC） **T-28**（2027-01-12）｜Tape-out（GDS release to foundry） **T-31**（2027-01-15）
**程式計算排程**：整體進度 61.7%｜清單內剩餘 18.4 + 清單外 48.4 人天 / 容量 74.4 人天 → 餘裕 **+7.6** 人天（系統燈號 🟡）
**主管判斷燈號**：🟡 系統燈號 Y，關鍵路徑 S-403/S-401 未達標

### 對昨日回報的回饋
今日 kickoff 後首次晨會，無昨日回報。

### P0 · S-403 MCMM STA signoff（PrimeTime，14 scenarios，PBA + SI）
- **今日目標**：MCMM STA signoff 關鍵違規收斂
- **目前**：進度 78%｜剩餘 2.62 人天｜due 2027-01-06
- **驗收標準**：
  - Setup WNS >= 0 ps
  - Hold WNS >= 0 ps
  - DRV violations <= 0
- **技術指引**：
  - PrimeTime PX -mode mcmm -scenario all_14
- **交付物**：
  - run_20261201_S403_STA.rpt
- **EOD checkpoint**：18:00 前完成 14 scenarios
- **支援**：—
- **若 slip**：S-403 為關鍵里程碑

<details><summary>Spec 現況（程式判定）</summary>

| 狀態 | Spec | 目標 | 目前值 | 來源 | 條件 |
|---|---|---|---|---|---|
| ❌ | Setup_WNS_PBA | >= 0.0 ps | -11.191 ps | 🎭 2026-12-16 | 所有 setup scenarios |
| ❌ | Hold_WNS | >= 0 ps | -6.2667 ps | 🎭 2026-12-16 | 所有 hold scenarios |
| ❌ | DRV_violations | <= 0 count | 4.1151 count | 🎭 2026-12-16 | max_tran/cap |
| ❌ | MinPulse_ClockGating_viol | <= 0 count | 1.3601 count | 🎭 2026-12-16 | min pulse width / clock gating |

</details>

---
## 🟡 PRJ-R1 · NR-TRX-N77 — Sub-6GHz 5G NR 收發機（n77/n78: 3.3–4.2GHz）RX Front-end + Fractional-N PLL + TX
**工程師**：劉雅婷 (Tina Liu)（RFIC Design Engineer（4 年））｜**製程**：TSMC N6RF（RF-MOM、thick top metal，EMX 擷取）｜**階段**：Post-layout（EMX）共模擬 + 系統 EVM budget
**里程碑倒數（上班日）**：Post-layout EM co-sim signoff（LNA/VCO/PLL） **T-41**（2027-01-29）｜Layout freeze **T-44**（2027-02-04）｜Tape-out（年後第一週） **T-56**（2027-02-26）
**程式計算排程**：整體進度 41.6%｜清單內剩餘 24.5 + 清單外 48.7 人天 / 容量 84.0 人天 → 餘裕 **+10.7** 人天（系統燈號 🟡）
**主管判斷燈號**：🟡 VCO 與 LNA 仍有 FAIL 需在今日解決，但餘裕仍在 Y 範圍
**API 預算分配**：effort = `high`（VCO 與 LNA 均為 P0/P1 critical path，餘裕不足，需全力投入解決 FAIL spec）

### 對昨日回報的回饋
昨日無回報（kickoff day）

### P0 · R-502 VCO（6.6–8.4GHz，÷2 → LO 3.3–4.2GHz）：相位雜訊 / 調頻範圍 / KVCO / FoM
- **今日目標**：推進 VCO 相位雜訊、調頻範圍、KVCO 變異與 FoM 之優化；檢查 SS/125C corner 與 EMX 模擬結果；產生符合 spec 的 run ID 並更新 Confluence
- **目前**：進度 51%｜剩餘 3.94 人天｜due 2027-01-08
- **驗收標準**：
  - PN_1MHz_LO3p7G <= -121.38 dBc/Hz @ ÷2 後 LO=3.7GHz
  - Tuning_range >= 26 % @ 6.6~8.4GHz (含 margin)
  - KVCO_variation <= 15 % @ ± 頻段
  - FoM >= -180 dB (依計算)
  - 所有 corner (TT/25C, SS/125C) 皆通過
- **技術指引**：
  - 使用 ngspice 提取 PNOISE，於 1MHz offset 觀測相位雜訊
  - 執行 corner 模擬 (TT/25C, SS/125C) 並比對 KVCO
  - 若 PN 不達標，檢查 tank Q 與 ESD bond 損耗
  - 微調 varactor 尺寸與 LC 共振頻率以達成調幅目標
  - 將結果上傳至 Confluence 並標記 run ID
- **交付物**：
  - run_20261201_VCO_TT25C
  - run_20261201_VCO_SS125C
  - Confluence page 更新 VCO spec 符合情況
  - log file path: /proj/PRJ-R1/RFIC/VCO/postlayout/20261201/
- **EOD checkpoint**：完成 VCO post-layout EM+SPICE 仿真兩個 corner，數據已匯入 Jira task R-502, 並標示 EDF 完成
- **支援**：FAE (Foundry) 協助檢查 PDK 層級 KVCO；Layout team 若需重新擷取 EMX 圖層；Tina Liu 監控進度
- **若 slip**：VCO spec 未達會直接影響 PLL jitter 與系統 EVM budget，可能導致 tape-out deadline slip

<details><summary>Spec 現況（程式判定）</summary>

| 狀態 | Spec | 目標 | 目前值 | 來源 | 條件 |
|---|---|---|---|---|---|
| ❌ | PN_1MHz_LO3p7G | <= -121.38 dBc/Hz | -117.851 dBc/Hz | 🎭 2026-12-16 | ÷2 後 LO=3.7GHz, PSS/PNOISE, TT/25C |
| ❌ | Tuning_range | >= 26 % | 25.4467 % | 🎭 2026-12-16 | 6.6~8.4GHz + margin, 全 corner |
| ❌ | KVCO_variation | <= 15 % | 16.5863 % | 🎭 2026-12-16 | ±, 整段頻率 |
| ❌ | VCO_FoM | >= 183 dBc/Hz | 182.1363 dBc/Hz | 🎭 2026-12-16 | VCO 核心 @1MHz |
| ✅ | VCO_Idc | <= 9.0 mA | 8.8 mA | 📎 2026-12-10 | VDD=0.9V |

</details>

### P1 · R-501 LNA post-layout（EMX）：NF / Gain / S11 / IIP3（高增益模式）
- **今日目標**：推進 LNA post-layout (EMX) NF、Gain、S11 與 IIP3 之優化；特別檢查 SS/125C corner ESD+bond 損耗；產生符合 spec 的 run ID
- **目前**：進度 56%｜剩餘 3.05 人天｜due 2027-01-12
- **驗收標準**：
  - NF_worst <= 2.0 dB @ 3.3~4.2GHz, 含 ESD+bond, SS/125C
  - Gain_HG >= 22 dB @ TT/25C 中心頻
  - S11_worst <= -10 dB @ 3.3~4.2GHz
  - IIP3 >= 15 dBm (高增益模式)
- **技術指引**：
  - 執行 EMX 後贗模擬，提取真實寄生效應
  - 檢查 ESD bond wire 寄生對 NF 的影響，必要時調整 bond wire 尺寸
  - 微調 LNA input/output matching 電容以提升 S11
  - 使用 Friis cascade 重新計算整體系統 NF
  - 將結果上傳至 Confluence 並標記 run ID
- **交付物**：
  - run_20261201_LNA_TT25C
  - run_20261201_LNA_SS125C
  - Confluence page 更新 LNA spec 符合情況
  - log file path: /proj/PRJ-R1/RFIC/LNA/postlayout/20261201/
- **EOD checkpoint**：完成 LNA post-layout EM+SPICE 仿真兩個 corner，數據已匯入 Jira task R-501, 並標示 EDF 完成
- **支援**：FAE 協助 ESD/ bond wire 模型驗證；Layout team 若需重新擷取 EMX 圖層；Tina Liu 監控進度
- **若 slip**：LNA NF >2.0 dB 會惡化整體 RX sensitivity，可能需要在系統層預留額外噪聲預算，影響 tape-out 進度

<details><summary>Spec 現況（程式判定）</summary>

| 狀態 | Spec | 目標 | 目前值 | 來源 | 條件 |
|---|---|---|---|---|---|
| ❌ | NF_worst | <= 2.0 dB | 2.1038 dB | 🎭 2026-12-16 | 3.3~4.2GHz, 含 ESD+bond, SS/125C |
| ❌ | Gain_HG | >= 22 dB | 21.7142 dB | 🎭 2026-12-16 | TT/25C 中心頻 |
| ❌ | S11_worst | <= -10 dB | -9.248 dB | 🎭 2026-12-16 | 3.3~4.2GHz |
| ❌ | IIP3_HG | >= -6 dBm | -6.7763 dBm | 🎭 2026-12-16 | two-tone 100kHz 間隔, 中心頻 |
| ✅ | Idc | <= 8.5 mA | 8.1 mA | 📎 2026-12-11 | VDD=1.0V |

</details>


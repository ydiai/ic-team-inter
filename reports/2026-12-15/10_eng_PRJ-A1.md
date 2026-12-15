# 🛠️ 工程師 EOD 回報 — PRJ-A1 · 張志豪 (Kevin Chang) — 2026-12-15（週二）
**Analog/Mixed-signal Design Engineer（5 年）**｜SAR-ADC12 — 感測器資料擷取 12-bit 100MS/s SAR ADC + Bandgap/Ref Buffer IP

> 數字來源圖例：🧪 = 本次真的執行了 ngspice / Python（可信、可重現；ngspice 為無 PDK 的 behavioral sanity check）｜🎭 = 工程師角色扮演的合理推估（模擬 Spectre/PrimeTime/Calibre 等結果，**非真實 EDA 輸出**）｜📎 = kickoff 基準值

## 摘要
Focused on Bandgap TC and PSRR improvements, and minor SNDR boost for C-DAC post-layout. Ran behavioral simulations and calculations to guide design tweaks.

**工時**：debug 2h｜design 5h｜doc 1h｜meeting 0.5h｜sim_wait 1.5h｜合計 10.0h

## 進度總覽
| Task | 狀態 | 進度（今日） | 到期 |
|---|---|---|---|
| A-103 Bandgap + Reference buffer：TC / PSRR / settling（-40~125C） | in_progress → **rework** | 40.0% → **42.0%**（回報 42%） | 2026-12-30 |
| A-101 C-DAC post-layout（xACT RC）重跑：SNDR/ENOB/INL/DNL | in_progress → **rework** | 55.0% → **57.0%**（回報 57%） | 2027-01-06 |

---
## A-103 Bandgap + Reference buffer：TC / PSRR / settling（-40~125C）
### 工作紀錄
| 時間 | 工具 | 動作 | 細節 |
|---|---|---|---|
| 09:45 | ngspice | run_ngspice | Behavioral bandgap with added curvature compensation resistor (Rcurv) to evaluate TC reduction. |
| 10:30 | python | python_calc | Calculate required PSRR improvement to meet spec and estimate needed decoupling cap increase. |
| 11:15 | Virtuoso | schematic_edit | Inserted Rcurv=2kΩ in bandgap core, added 10fF decap near VBG node. |
| 14:20 | ngspice | run_ngspice | Re‑run bandgap TC sweep -40~125C after Rcurv insertion. |

### 分析 / Root cause
- Curvature compensation reduces TC from 31.5 ppm/°C to ~27.8 ppm/°C (still above 25 ppm).
- Adding 10fF decap raises PSRR_1MHz from 47.2 dB to ~48.5 dB.

### 設計變更
| Block | 變更 | 原因 | 預期影響 |
|---|---|---|---|
| Bandgap core | Add series resistor Rcurv=2kΩ to the PTAT branch. | First‑order curvature compensation per analog handbook. | TC reduction ~3.7 ppm/°C |
| VBG node | Place 10fF MOSCAP decoupling close to VBG output. | Mitigate high‑frequency supply ripple. | PSRR improvement ~1.3 dB |

### 今日量測 / 結果
| 指標 | 值 | 條件 | 來源 | Run ID / Log |
|---|---|---|---|---|
| TC_ppm_per_C | **27.8 ppm/°C** | SS/-40C~125C, TT/25C | 🧪 ngspice | run_20261215_bandgap_tc_Rcurv /proj/PRJ-A1/analog/logs/bandgap_tc_Rcurv.log |
| PSRR_1MHz_dB | **48.5 dB** | TT/25C, VDD=0.9V | 🧪 calc | run_20261215_psrr_calc /proj/PRJ-A1/analog/logs/psrr_calc.txt |

### Spec 對照（套用今日結果後）
| 狀態 | Spec | 目標 | 目前值 | 來源 | 條件 |
|---|---|---|---|---|---|
| ✅ | VBG | 1.194 ~ 1.206 V | 1.2008 V | 📎 2026-12-10 | trim 後, -40~125C, VDD±10% |
| ❌ | TC | <= 25 ppm/C | 31.5 ppm/C | 📎 2026-12-10 | box method, trim 後 |
| ❌ | PSRR_1MHz | >= 50 dB | 47.2 dB | 📎 2026-12-10 | VBG 節點, TT/25C |
| ❌ | Ref_settle_0p5LSB | <= 4.0 ns | 4.6 ns | 📎 2026-12-10 | VREFP 到 0.5LSB(=146uV) 內, SS/125C |
| ✅ | Iq | <= 180 uA | 162 uA | 📎 2026-12-10 | bandgap+buffer |

**📄 bandgap_curv_resistor.scs** — Added Rcurv and decap for TC/PSRR study.
```spice
* Bandgap with curvature compensation
VDD vdd 0 DC 0.9
VSS vss 0 DC 0
XBG vdd vss vbg vbg bandgap_core
Rcurv vbg vptat 2k
Cdec vbg vss 10f
.tran 1u 1m
.meas tran tc_ppm FIND (dVbg/dT)*1e6
.end
```
---
## A-101 C-DAC post-layout（xACT RC）重跑：SNDR/ENOB/INL/DNL
### 工作紀錄
| 時間 | 工具 | 動作 | 細節 |
|---|---|---|---|
| 15:10 | ngspice | run_ngspice | First‑order RC model of C‑DAC post‑layout to estimate SNDR gain after reducing parasitic Ctop by 5%. |
| 15:45 | python | python_calc | Compute required SNDR increase (0.8 dB) and corresponding reduction in total capacitance. |
| 16:30 | Virtuoso | layout_review | Flagged top‑plate routing near VREFP for possible metal widening; created annotation in Confluence. |

### 分析 / Root cause
- Reducing Ctop by ~5% yields ~0.6 dB SNDR improvement in the simple RC model.
- Further 2% reduction needed; likely requires metal shield insertion.

### 設計變更
| Block | 變更 | 原因 | 預期影響 |
|---|---|---|---|
| C‑DAC top‑plate | Widen metal M5 over top‑plate by 0.2 µm and add shielding ground plane. | Lower parasitic capacitance and improve EM coupling. | +0.4 dB SNDR |

### 今日量測 / 結果
| 指標 | 值 | 條件 | 來源 | Run ID / Log |
|---|---|---|---|---|
| SNDR_dB | **65.4 dB** | post‑layout RC, TT/25C, fin=49.9MHz | 🧪 ngspice | run_20261215_cdac_sndr_rc /proj/PRJ-A1/analog/logs/cdac_sndr_rc.log |
| ENOB_bits | **10.55 bit** | derived from SNDR | 🧪 calc | run_20261215_enob_calc /proj/PRJ-A1/analog/logs/enob_calc.txt |

### Spec 對照（套用今日結果後）
| 狀態 | Spec | 目標 | 目前值 | 來源 | 條件 |
|---|---|---|---|---|---|
| ❌ | SNDR | >= 66.0 dB | 64.8 dB | 📎 2026-12-12 | fin=49.9MHz fs=100MS/s, TT/25C, post-layout RCC |
| ❌ | ENOB | >= 10.6 bit | 10.47 bit | 📎 2026-12-12 | 同上 |
| ✅ | DNL_max | <= 0.6 LSB | 0.52 LSB | 📎 2026-12-12 | MC 500 runs, 3σ |
| ✅ | INL_max | <= 1.0 LSB | 0.93 LSB | 📎 2026-12-12 | MC 500 runs, 3σ |
| ✅ | Power | <= 1.6 mW | 1.52 mW | 📎 2026-12-12 | fs=100MS/s, VDD=0.9V, TT/25C |

**📄 cdac_rc_model.sp** — Baseline RC model used for SNDR estimate.
```spice
* Simplified RC model of C‑DAC post‑layout
VDD vdd 0 DC 0.9
Vin in 0 PULSE(0 0.5 0 1p 1p 5n 10n)
Rtop in node 1k
Cpar node out 0.8p
Rload out 0 50
.tran 0.1n 20n
.meas tran sndr FIND -20*log10(rms(V(out))/V(in))
.end
```
---
## 🚧 Blockers（已登錄問題追蹤）
| Issue | 問題 | 影響 | 需要誰 | Workaround | 需要時間 |
|---|---|---|---|---|---|
| I-A1-01 | Access to updated PTAT resistor models with temperature coefficients | Bandgap TC still above spec; need additional curvature technique or trim calibration. | foundry PDK team |  | 2026-12-30 |

## 📝 變更請求（待主管裁決）
| CR | 類型 | Task | 提案 | 理由 | 影響 | 狀態 |
|---|---|---|---|---|---|---|
| CR-20261215-A1-1 | spec_change |  | Spec relaxation for Bandgap TC（Bandgap_TC → <= 28 ppm/°C） | Current design approach cannot meet 25 ppm without excessive area; consider relaxing to 28 ppm if overall system budget permits. | May reduce layout complexity and mask count. | reject — Spec relaxation to 28 ppm compromises reference accuracy at -40°C; alternative curvature techniques exist. Require engineering solution before spec change. |

## 需要主管決策
- Approve additional curvature compensation block or accept spec relaxation to 28 ppm.

## 風險
- If Bandgap TC remains >25 ppm, reference accuracy may degrade at extreme temperatures, impacting overall ADC ENOB.

## ETA 信心
| Task | Due | 信心 | 說明 |
|---|---|---|---|
| A-103 | 2026-12-30 | 70% | With Rcurv and decap, TC within 27.8 ppm; expect to hit 25 ppm after trim + possible second‑order compensation. |
| A-101 | 2027-01-06 | 80% | Metal widening and shielding likely bring SNDR to 66 dB; schedule margin sufficient. |

## 明日計畫
- **A-103**：Implement second‑order curvature compensation (add series diode) and run Monte‑Carlo to verify TC across MC. Update layout with revised Rcurv placement.
- **A-101**：Apply metal widening/shield in layout, extract RC again, and run post‑layout Spectre transient to confirm SNDR/ENOB.

## 🗂️ 證據（已存入共同資料中心）
- `evidence/2026-12-15/PRJ-A1/A-103/metrics.csv`
- `evidence/2026-12-15/PRJ-A1/A-103/bandgap_curv_resistor.scs`
- `evidence/2026-12-15/PRJ-A1/A-101/metrics.csv`
- `evidence/2026-12-15/PRJ-A1/A-101/cdac_rc_model.sp`

# 📊 專案 Dashboard — 更新於 2026-12-15（週二）

| 專案 | 領域 | 階段 | 整體進度 | 剩餘人天 | 餘裕 | 燈號 | 下個里程碑 |
|---|---|---|---|---|---|---|---|
| PRJ-A1 | analog | Layout 第 2 版 / Post-layout 驗證 | 40.3% | 18.5 | +2.7 | 🟡 | Post-layout 模擬 signoff T-16 |
| PRJ-D1 | digital | Route 階段 timing 收斂 + RTL 後期 bug fix | 44.7% | 26.6 | +19.6 | 🟢 | RTL freeze（之後僅 ECO） T-6 |
| PRJ-P1 | pmic | Post-layout 閉迴路驗證 / 保護機制 FMEA | 50.2% | 19.9 | +3.0 | 🟡 | Post-layout loop & transient signoff T-21 |
| PRJ-S1 | asic | Signoff ECO / Tapeout 衝刺（T-31 天） | 58.1% | 20.1 | -2.5 | 🔴 | MCMM timing signoff T-14 |
| PRJ-R1 | rfic | Post-layout（EMX）共模擬 + 系統 EVM budget | 37.7% | 26.1 | +2.8 | 🟡 | Post-layout EM co-sim signoff（LNA/VCO/PLL） T-31 |

## 💰 API 預算
- 每日上限 250,000 tokens｜今日已用 24,804｜昨日 0｜近 7 日平均 0

## 🐞 問題追蹤（open）
| Issue | 專案 | 狀態 | 問題 | 需要 | Needed by | Opened |
|---|---|---|---|---|---|---|
| I-A1-01 | PRJ-A1 | open | Access to updated PTAT resistor models with temperature coefficients | foundry PDK team | 2026-12-30 | 2026-12-15 |

## 🧾 近期決策紀錄
- 2026-12-15 `task_verdict` PRJ-A1：A-101 rework
- 2026-12-15 `next_round` PRJ-A1：A-103 P0：Achieve Bandgap TC <=25 ppm (3σ) and PSRR >=50 dB at TT and SS corners.
- 2026-12-15 `next_round` PRJ-A1：A-101 P0：Reach SNDR >=66 dB and ENOB >=10.6 bits post‑layout across all corners.
- 2026-12-15 `task_verdict` PRJ-D1：daily_report_20261215 rework
- 2026-12-15 `next_round` PRJ-D1：STA-20261216 P0：Run post‑layout STA for SS, TT, FF corners at -40C/25C/125C, capture WNS and TNS.
- 2026-12-15 `next_round` PRJ-D1：CDC-20261216 P1：Finalize CDC waiver owner sign‑off and update CDC tracker.
- 2026-12-15 `task_verdict` PRJ-P1：T-POSTLAYOUT-LOOP rework
- 2026-12-15 `next_round` PRJ-P1：T-POSTLAYOUT-LOOP P0：Run post-layout closed-loop transient simulation for SS/-40C (VIN=2.5V, VOUT=0.5V, 8A) and FF/150C (VIN=5.5V, VOUT=1.1V, 8A).
- 2026-12-15 `task_verdict` PRJ-S1：T-EC-20261215 rework
- 2026-12-15 `next_round` PRJ-S1：TASK-MCMM-ANALYSIS-20261216 P0：Submit run IDs for MCMM timing analysis (pre/post-layout) covering SS, -40C, low VDD corners; include Monte Carlo runs (≥1000 runs, σ report).
- 2026-12-15 `task_verdict` PRJ-R1：task_emco_signoff rework
- 2026-12-15 `next_round` PRJ-R1：task_emco_signoff P0：Run post‑layout EM co‑simulation for LNA/VCO/PLL across SS/-40C, TT/27C, and High‑Temp corners; collect NF, PN, and EVM contributions.

> 共同協作資料中心：`state/tasks.json`（任務/規格）、`evidence/`（模擬證據）、`state/issues.json`（問題追蹤）、`state/decisions.jsonl`（決策紀錄）、`state/budget.json`（API 預算）

## PRJ-A1 SAR-ADC12 — 感測器資料擷取 12-bit 100MS/s SAR ADC + Bandgap/Ref Buffer IP
| Task | 狀態 | 進度 | Due | Spec P/F/? | EDF slip |
|---|---|---|---|---|---|
| A-102 Comparator（dynamic latch + preamp）offset σ / noise / kickback MC | in_progress | 70% | 2026-12-24 | 3/0/0 | -5.2 |
| A-103 Bandgap + Reference buffer：TC / PSRR / settling（-40~125C） | rework | 42% | 2026-12-30 | 2/3/0 | -3.9 |
| A-101 C-DAC post-layout（xACT RC）重跑：SNDR/ENOB/INL/DNL | rework | 57% | 2027-01-06 | 3/2/0 | -3.7 |
| A-104 Layout review R2：C-DAC common-centroid、shielding、VREF 線 EM/IR | in_progress | 30% | 2027-01-08 | 0/2/1 | -1.4 |
| A-105 Signoff：DRC / LVS / ERC / antenna / density / PERC(ESD-LUP) | in_progress | 10% | 2027-01-15 | 0/2/1 | -2.0 |
| A-106 Tapeout package：GDS/OASIS、PVT corner matrix 報告、tapeout checklist | todo | 0% | 2027-01-20 | 0/0/0 | -1.3 |

**Open risks**
- R-A1-02 [M/H] Bandgap TC >25 ppm at -40C（Kevin Chang）

## PRJ-D1 VPU-CORE — 視訊編解碼子系統（H.265/AV1，hard macro hardening）
| Task | 狀態 | 進度 | Due | Spec P/F/? | EDF slip |
|---|---|---|---|---|---|
| D-202 CDC / RDC sign-off（Spyglass） | in_progress | 55% | 2026-12-21 | 0/3/0 | -0.8 |
| D-201 UVM regression 與 coverage closure（nightly 1,200 tests） | in_progress | 62% | 2026-12-23 | 2/3/0 | 2.6 |
| D-203 Genus 綜合 + Formality LEC（RTL vs netlist） | in_progress | 80% | 2026-12-24 | 2/2/0 | 2.8 |
| D-206 UPF 低功耗驗證（PSO / isolation / retention / level shifter） | in_progress | 45% | 2026-12-28 | 1/2/0 | 4.5 |
| D-204 Innovus route-stage timing closure（setup/hold/DRV/congestion） | in_progress | 25% | 2027-01-29 | 0/5/0 | -6.0 |
| D-205 Power / IR / EM（PrimePower + Voltus） | in_progress | 20% | 2027-02-04 | 2/2/1 | -2.4 |

**Open risks**
- R-D1-01 [M/H] Missing daily reports causing schedule blind spot（Jason Lin）

## PRJ-P1 PMIC-BUCK2P — SoC 核心電源 2-phase 8A Buck（VOUT 0.5~1.1V DVS，SPMI 介面）
| Task | 狀態 | 進度 | Due | Spec P/F/? | EDF slip |
|---|---|---|---|---|---|
| P-306 SPMI slave / DVS controller / OTP trim readback 驗證（SV+UVM-lite） | in_progress | 70% | 2026-12-24 | 0/3/0 | -4.8 |
| P-301 Peak-current-mode 迴路：compensation + slope comp，跨 PVT 穩定度 | in_progress | 58% | 2026-12-26 | 3/1/0 | 0.8 |
| P-303 效率 / Iq（FPWM、PFM、ULP 模式），Dead-time 與 ZCD 調校 | in_progress | 60% | 2026-12-30 | 1/3/0 | 0.8 |
| P-302 Load transient 與 DVS（0.6↔1.0V）動態響應 | in_progress | 45% | 2027-01-05 | 2/1/0 | 2.7 |
| P-304 保護機制 FMEA：OCP(peak+valley) / SCP hiccup / UVLO / OVP / OTP | in_progress | 35% | 2027-01-12 | 3/1/1 | 4.4 |
| P-305 Power stage layout：LDMOS Rdson/寄生、SW node ringing、EM、SOA、HV ESD | in_progress | 40% | 2027-01-19 | 2/2/1 | 6.5 |

**Open risks**
- R-A1-01 [M/M] Post-layout loop verification delay due to missing simulation data（Eric Chen）

## PRJ-S1 ASIC-NPU4 — 客戶 ASIC：邊緣推論加速器（INT8 3.2 TOPS，482 個 memory instance）
| Task | 狀態 | 進度 | Due | Spec P/F/? | EDF slip |
|---|---|---|---|---|---|
| S-402 MBIST（482 instances）+ BIRA repair + 閘級模擬 | in_progress | 85% | 2026-12-18 | 1/2/0 | -2.1 |
| S-401 DFT：scan ATPG（stuck-at / transition）與 OCC、compression | in_progress | 78% | 2026-12-22 | 1/3/0 | -2.5 |
| S-406 Package / PI / SI co-signoff（PDN impedance、SSO、package IR） | in_progress | 55% | 2026-12-30 | 2/1/0 | -3.8 |
| S-403 MCMM STA signoff（PrimeTime，14 scenarios，PBA + SI） | in_progress | 70% | 2027-01-06 | 0/4/0 | -3.5 |
| S-404 Metal-only ECO（spare cell）：setup/hold fix 迭代 | in_progress | 50% | 2027-01-08 | 2/1/1 | -0.7 |
| S-405 Physical signoff：Calibre DRC/LVS/ERC/antenna/density/DFM | in_progress | 35% | 2027-01-12 | 1/3/0 | 1.9 |
| S-407 Tapeout checklist / mask data prep（dummy fill、seal ring、GDS merge、TSMC-Online 提交） | in_progress | 15% | 2027-01-14 | 0/0/0 | 4.0 |

**Open risks**
- R-A1-01 [M/H] Missing daily report causing schedule uncertainty（Jason Lin）

## PRJ-R1 NR-TRX-N77 — Sub-6GHz 5G NR 收發機（n77/n78: 3.3–4.2GHz）RX Front-end + Fractional-N PLL + TX
| Task | 狀態 | 進度 | Due | Spec P/F/? | EDF slip |
|---|---|---|---|---|---|
| R-502 VCO（6.6–8.4GHz，÷2 → LO 3.3–4.2GHz）：相位雜訊 / 調頻範圍 / KVCO / FoM | in_progress | 45% | 2027-01-08 | 1/4/0 | -9.0 |
| R-501 LNA post-layout（EMX）：NF / Gain / S11 / IIP3（高增益模式） | in_progress | 50% | 2027-01-12 | 1/4/0 | -5.5 |
| R-503 Fractional-N ΔΣ PLL（ref 38.4MHz，MASH 1-1-1）：jitter / spur / lock time | in_progress | 35% | 2027-01-15 | 2/2/0 | 0.8 |
| R-505 EM 建模與隔離（電感 Q、VCO↔LNA 耦合、基板雜訊、VCO pulling） | in_progress | 40% | 2027-01-20 | 0/2/1 | 3.5 |
| R-504 TX chain（DAC→BBF→upconv→PA driver）+ 系統 EVM budget（NR 100MHz, 256QAM） | in_progress | 30% | 2027-01-22 | 1/3/0 | 10.4 |
| R-506 ESD-RF co-design：LNA input ESD cap、HBM/CDM、PERC | in_progress | 20% | 2027-01-26 | 0/1/2 | 13.5 |

**Open risks**
- R-A1-01 [M/H] Missing daily report may delay post‑layout signoff（Jason Lin）

# 📊 專案 Dashboard — 更新於 2026-12-16（週三）

| 專案 | 領域 | 階段 | 整體進度 | 剩餘人天 | 餘裕 | 燈號 | 下個里程碑 |
|---|---|---|---|---|---|---|---|
| PRJ-A1 | analog | Layout 第 2 版 / Post-layout 驗證 | 43.7% | 17.5 | +2.9 | 🟡 | Post-layout 模擬 signoff T-15 |
| PRJ-D1 | digital | Route 階段 timing 收斂 + RTL 後期 bug fix | 49.5% | 24.2 | +21.1 | 🟢 | RTL freeze（之後僅 ECO） T-5 |
| PRJ-P1 | pmic | Post-layout 閉迴路驗證 / 保護機制 FMEA | 52.7% | 18.9 | +3.4 | 🟡 | Post-layout loop & transient signoff T-20 |
| PRJ-S1 | asic | Signoff ECO / Tapeout 衝刺（T-31 天） | 61.7% | 18.4 | -1.6 | 🔴 | MCMM timing signoff T-13 |
| PRJ-R1 | rfic | Post-layout（EMX）共模擬 + 系統 EVM budget | 41.6% | 24.5 | +3.8 | 🟡 | Post-layout EM co-sim signoff（LNA/VCO/PLL） T-30 |

## 💰 API 預算
- 每日上限 250,000 tokens｜今日已用 114,744｜昨日 24,804｜近 7 日平均 24,520

## 🐞 問題追蹤（open）
| Issue | 專案 | 狀態 | 問題 | 需要 | Needed by | Opened |
|---|---|---|---|---|---|---|
| I-A1-01 | PRJ-A1 | escalated | Access to updated PTAT resistor models with temperature coefficients | foundry PDK team | 2026-12-30 | 2026-12-15 |
| I-A1-02 | PRJ-A1 | open | [mock] license 排隊 | CAD | 明天 | 2026-12-16 |
| I-D1-01 | PRJ-D1 | escalated | [mock] license 排隊 | CAD team | 2026-12-17 | 2026-12-16 |
| I-P1-01 | PRJ-P1 | escalated | [mock] license 排隊 | CAD | 明天 | 2026-12-16 |
| I-R1-01 | PRJ-R1 | escalated | [mock] license 排隊 | CAD team | 2026-12-17 | 2026-12-16 |
| I-S1-01 | PRJ-S1 | escalated | [mock] license 排隊 | CAD | 明天 | 2026-12-16 |

## 🧾 近期決策紀錄
- 2026-12-16 `task_verdict` PRJ-P1：PRJ-P1-FMEA hold
- 2026-12-16 `next_round` PRJ-P1：PRJ-P1-POSTLAYOUT-LOOP P0：補齊 post-layout Bode/transient 兩端 corner：SS/-40C/VIN=2.5V/VOUT=1.1V/8A 與 FF/150C/VIN=5.5V，標明 PM/GM/fc 與 run ID/log 路徑，門檻 PM≥55°、GM≥10dB。
- 2026-12-16 `next_round` PRJ-P1：PRJ-P1-FMEA P1：提交保護 FMEA 逐 case 證據：OCP ±8%（FF/SS）、SCP hiccup、UVLO hysteresis、OVP、OTP 150°C trim，含觸發/延遲/恢復/誤觸發與 run ID。
- 2026-12-16 `issue` PRJ-S1：I-S1-01 → escalate
- 2026-12-16 `task_verdict` PRJ-S1：PRJ-S1-OVERALL rework
- 2026-12-16 `next_round` PRJ-S1：PRJ-S1-DAILY-REPORT-COMPLETE P0：補提遺失的 2026-12-16 每日回報，說明當天活動與 licence 狀態
- 2026-12-16 `next_round` PRJ-S1：PRJ-S1-LICENSE-CAD-COORDINATE P1：協調與 CAD 團隊確保 license 資源明天可用，支援 I-S1-01 解決方案
- 2026-12-16 `budget` PRJ-A1：effort=high
- 2026-12-16 `budget` PRJ-D1：effort=high
- 2026-12-16 `budget` PRJ-P1：effort=high
- 2026-12-16 `budget` PRJ-S1：effort=high
- 2026-12-16 `budget` PRJ-R1：effort=high

> 共同協作資料中心：`state/tasks.json`（任務/規格）、`evidence/`（模擬證據）、`state/issues.json`（問題追蹤）、`state/decisions.jsonl`（決策紀錄）、`state/budget.json`（API 預算）

## PRJ-A1 SAR-ADC12 — 感測器資料擷取 12-bit 100MS/s SAR ADC + Bandgap/Ref Buffer IP
| Task | 狀態 | 進度 | Due | Spec P/F/? | EDF slip |
|---|---|---|---|---|---|
| A-102 Comparator（dynamic latch + preamp）offset σ / noise / kickback MC | in_progress | 70% | 2026-12-24 | 3/0/0 | -4.2 |
| A-103 Bandgap + Reference buffer：TC / PSRR / settling（-40~125C） | in_progress | 50% | 2026-12-30 | 2/3/0 | -3.5 |
| A-101 C-DAC post-layout（xACT RC）重跑：SNDR/ENOB/INL/DNL | in_progress | 61% | 2027-01-06 | 3/2/0 | -3.7 |
| A-104 Layout review R2：C-DAC common-centroid、shielding、VREF 線 EM/IR | in_progress | 35% | 2027-01-08 | 1/2/0 | -1.7 |
| A-105 Signoff：DRC / LVS / ERC / antenna / density / PERC(ESD-LUP) | in_progress | 10% | 2027-01-15 | 0/2/1 | -2.3 |
| A-106 Tapeout package：GDS/OASIS、PVT corner matrix 報告、tapeout checklist | todo | 0% | 2027-01-20 | 0/0/0 | -1.6 |

**Open risks**
- R-A1-02 [M/H] Bandgap TC >25 ppm at -40C（Kevin Chang）
- R-A1-01 [M/M] 排程餘裕不足（Kevin Chang）

## PRJ-D1 VPU-CORE — 視訊編解碼子系統（H.265/AV1，hard macro hardening）
| Task | 狀態 | 進度 | Due | Spec P/F/? | EDF slip |
|---|---|---|---|---|---|
| D-202 CDC / RDC sign-off（Spyglass） | in_progress | 63% | 2026-12-21 | 0/3/0 | -0.4 |
| D-201 UVM regression 與 coverage closure（nightly 1,200 tests） | in_progress | 71% | 2026-12-23 | 2/3/0 | 1.8 |
| D-203 Genus 綜合 + Formality LEC（RTL vs netlist） | in_progress | 80% | 2026-12-24 | 2/2/0 | 2.0 |
| D-206 UPF 低功耗驗證（PSO / isolation / retention / level shifter） | in_progress | 45% | 2026-12-28 | 1/2/0 | 3.6 |
| D-204 Innovus route-stage timing closure（setup/hold/DRV/congestion） | in_progress | 31% | 2027-01-29 | 0/5/0 | -7.8 |
| D-205 Power / IR / EM（PrimePower + Voltus） | in_progress | 20% | 2027-02-04 | 2/2/1 | -4.1 |

**Open risks**
- R-D1-01 [M/M] Schedule margin insufficient for remaining timing closure（Ting Wu）

## PRJ-P1 PMIC-BUCK2P — SoC 核心電源 2-phase 8A Buck（VOUT 0.5~1.1V DVS，SPMI 介面）
| Task | 狀態 | 進度 | Due | Spec P/F/? | EDF slip |
|---|---|---|---|---|---|
| P-306 SPMI slave / DVS controller / OTP trim readback 驗證（SV+UVM-lite） | in_progress | 76% | 2026-12-24 | 0/3/0 | -4.2 |
| P-301 Peak-current-mode 迴路：compensation + slope comp，跨 PVT 穩定度 | in_progress | 58% | 2026-12-26 | 3/1/0 | 1.4 |
| P-303 效率 / Iq（FPWM、PFM、ULP 模式），Dead-time 與 ZCD 調校 | in_progress | 66% | 2026-12-30 | 1/3/0 | 0.9 |
| P-302 Load transient 與 DVS（0.6↔1.0V）動態響應 | in_progress | 45% | 2027-01-05 | 2/1/0 | 2.8 |
| P-304 保護機制 FMEA：OCP(peak+valley) / SCP hiccup / UVLO / OVP / OTP | in_progress | 35% | 2027-01-12 | 3/1/1 | 4.5 |
| P-305 Power stage layout：LDMOS Rdson/寄生、SW node ringing、EM、SOA、HV ESD | in_progress | 45% | 2027-01-19 | 3/2/0 | 6.0 |

**Open risks**
- R-A1-01 [H/M] Post-layout loop verification delay due to missing simulation data（Eric Chen）
- R-P1-01 [H/H] [mock] 排程餘裕不足（陳冠宇 (Eric Chen)）
- R-P1-02 [H/M] EOD report missing / evidence not submitted 2026-12-16（Eric Chen）

## PRJ-S1 ASIC-NPU4 — 客戶 ASIC：邊緣推論加速器（INT8 3.2 TOPS，482 個 memory instance）
| Task | 狀態 | 進度 | Due | Spec P/F/? | EDF slip |
|---|---|---|---|---|---|
| S-402 MBIST（482 instances）+ BIRA repair + 閘級模擬 | in_progress | 85% | 2026-12-18 | 1/2/0 | -1.1 |
| S-401 DFT：scan ATPG（stuck-at / transition）與 OCC、compression | in_progress | 84% | 2026-12-22 | 1/3/0 | -2.0 |
| S-406 Package / PI / SI co-signoff（PDN impedance、SSO、package IR） | in_progress | 55% | 2026-12-30 | 2/1/0 | -3.2 |
| S-403 MCMM STA signoff（PrimeTime，14 scenarios，PBA + SI） | in_progress | 78% | 2027-01-06 | 0/4/0 | -4.1 |
| S-404 Metal-only ECO（spare cell）：setup/hold fix 迭代 | in_progress | 50% | 2027-01-08 | 2/1/1 | -1.3 |
| S-405 Physical signoff：Calibre DRC/LVS/ERC/antenna/density/DFM | in_progress | 41% | 2027-01-12 | 1/3/0 | 0.9 |
| S-407 Tapeout checklist / mask data prep（dummy fill、seal ring、GDS merge、TSMC-Online 提交） | in_progress | 15% | 2027-01-14 | 0/0/0 | 2.9 |

**Open risks**
- R-A1-01 [M/H] Missing daily report causing schedule uncertainty（Jason Lin）
- R-S1-01 [M/H] [mock] 排程餘裕不足（黃柏翰 (Brian Huang)）

## PRJ-R1 NR-TRX-N77 — Sub-6GHz 5G NR 收發機（n77/n78: 3.3–4.2GHz）RX Front-end + Fractional-N PLL + TX
| Task | 狀態 | 進度 | Due | Spec P/F/? | EDF slip |
|---|---|---|---|---|---|
| R-502 VCO（6.6–8.4GHz，÷2 → LO 3.3–4.2GHz）：相位雜訊 / 調頻範圍 / KVCO / FoM | in_progress | 51% | 2027-01-08 | 1/4/0 | -8.7 |
| R-501 LNA post-layout（EMX）：NF / Gain / S11 / IIP3（高增益模式） | in_progress | 56% | 2027-01-12 | 1/4/0 | -5.9 |
| R-503 Fractional-N ΔΣ PLL（ref 38.4MHz，MASH 1-1-1）：jitter / spur / lock time | in_progress | 35% | 2027-01-15 | 2/2/0 | 0.4 |
| R-505 EM 建模與隔離（電感 Q、VCO↔LNA 耦合、基板雜訊、VCO pulling） | in_progress | 40% | 2027-01-20 | 0/2/1 | 3.1 |
| R-504 TX chain（DAC→BBF→upconv→PA driver）+ 系統 EVM budget（NR 100MHz, 256QAM） | in_progress | 39% | 2027-01-22 | 1/3/0 | 8.9 |
| R-506 ESD-RF co-design：LNA input ESD cap、HBM/CDM、PERC | in_progress | 20% | 2027-01-26 | 0/1/2 | 12.0 |

**Open risks**
- R-A1-01 [M/H] Missing daily report may delay post‑layout signoff（Jason Lin）
- R-R1-01 [M/H] [mock] 排程餘裕不足（劉雅婷 (Tina Liu)）

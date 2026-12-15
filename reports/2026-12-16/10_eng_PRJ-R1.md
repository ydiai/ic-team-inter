# 🛠️ 工程師 EOD 回報 — PRJ-R1 · 劉雅婷 (Tina Liu) — 2026-12-16（週三）
**RFIC Design Engineer（4 年）**｜NR-TRX-N77 — Sub-6GHz 5G NR 收發機（n77/n78: 3.3–4.2GHz）RX Front-end + Fractional-N PLL + TX

> 數字來源圖例：🧪 = 本次真的執行了 ngspice / Python（可信、可重現；ngspice 為無 PDK 的 behavioral sanity check）｜🎭 = 工程師角色扮演的合理推估（模擬 Spectre/PrimeTime/Calibre 等結果，**非真實 EDA 輸出**）｜📎 = kickoff 基準值

## 摘要
[mock] 今日完成情況：依主管派工推進；詳見各 task。

**工時**：design 4h｜sim_wait 2h｜debug 2h｜meeting 1h｜doc 1h｜合計 10.0h

## 進度總覽
| Task | 狀態 | 進度（今日） | 到期 |
|---|---|---|---|
| R-502 VCO（6.6–8.4GHz，÷2 → LO 3.3–4.2GHz）：相位雜訊 / 調頻範圍 / KVCO / FoM | in_progress → **in_progress** | 45.0% → **50.8%**（回報 50.8%） | 2027-01-08 |
| R-501 LNA post-layout（EMX）：NF / Gain / S11 / IIP3（高增益模式） | in_progress → **in_progress** | 50.0% → **56.4%**（回報 56.4%） | 2027-01-12 |
| R-504 TX chain（DAC→BBF→upconv→PA driver）+ 系統 EVM budget（NR 100MHz, 256QAM） | in_progress → **in_progress** | 30.0% → **38.8%**（回報 38.8%） | 2027-01-22 |

---
## R-502 VCO（6.6–8.4GHz，÷2 → LO 3.3–4.2GHz）：相位雜訊 / 調頻範圍 / KVCO / FoM
### 工作紀錄
| 時間 | 工具 | 動作 | 細節 |
|---|---|---|---|
| 09:30 | LSF | [mock] 提交 job | bsub -q normal -n 8 ... |

### 分析 / Root cause
- [mock] 逐步逼近 spec

### 今日量測 / 結果
| 指標 | 值 | 條件 | 來源 | Run ID / Log |
|---|---|---|---|---|
| PN_1MHz_LO3p7G | **-117.851 dBc/Hz** | ÷2 後 LO=3.7GHz, PSS/PNOISE, TT/25C | 🎭 roleplay | run_20261216_r502_mock /proj/prj-r1/run/R-502/mock.log |
| Tuning_range | **25.4467 %** | 6.6~8.4GHz + margin, 全 corner | 🎭 roleplay | run_20261216_r502_mock /proj/prj-r1/run/R-502/mock.log |
| KVCO_variation | **16.5863 %** | ±, 整段頻率 | 🎭 roleplay | run_20261216_r502_mock /proj/prj-r1/run/R-502/mock.log |
| VCO_FoM | **182.1363 dBc/Hz** | VCO 核心 @1MHz | 🎭 roleplay | run_20261216_r502_mock /proj/prj-r1/run/R-502/mock.log |
| RC_tau_sanity | **1.0 us** | ngspice behavioral RC, ideal | 🧪 ngspice |   |

### Spec 對照（套用今日結果後）
| 狀態 | Spec | 目標 | 目前值 | 來源 | 條件 |
|---|---|---|---|---|---|
| ❌ | PN_1MHz_LO3p7G | <= -121.38 dBc/Hz | -117.851 dBc/Hz | 🎭 2026-12-16 | ÷2 後 LO=3.7GHz, PSS/PNOISE, TT/25C |
| ❌ | Tuning_range | >= 26 % | 25.4467 % | 🎭 2026-12-16 | 6.6~8.4GHz + margin, 全 corner |
| ❌ | KVCO_variation | <= 15 % | 16.5863 % | 🎭 2026-12-16 | ±, 整段頻率 |
| ❌ | VCO_FoM | >= 183 dBc/Hz | 182.1363 dBc/Hz | 🎭 2026-12-16 | VCO 核心 @1MHz |
| ✅ | VCO_Idc | <= 9.0 mA | 8.8 mA | 📎 2026-12-10 | VDD=0.9V |

**📄 R-502_notes.txt**
```text
[mock] artifact
```
---
## R-501 LNA post-layout（EMX）：NF / Gain / S11 / IIP3（高增益模式）
### 工作紀錄
| 時間 | 工具 | 動作 | 細節 |
|---|---|---|---|
| 09:30 | LSF | [mock] 提交 job | bsub -q normal -n 8 ... |

### 分析 / Root cause
- [mock] 逐步逼近 spec

### 今日量測 / 結果
| 指標 | 值 | 條件 | 來源 | Run ID / Log |
|---|---|---|---|---|
| NF_worst | **2.1038 dB** | 3.3~4.2GHz, 含 ESD+bond, SS/125C | 🎭 roleplay | run_20261216_r501_mock /proj/prj-r1/run/R-501/mock.log |
| Gain_HG | **21.7142 dB** | TT/25C 中心頻 | 🎭 roleplay | run_20261216_r501_mock /proj/prj-r1/run/R-501/mock.log |
| S11_worst | **-9.248 dB** | 3.3~4.2GHz | 🎭 roleplay | run_20261216_r501_mock /proj/prj-r1/run/R-501/mock.log |
| IIP3_HG | **-6.7763 dBm** | two-tone 100kHz 間隔, 中心頻 | 🎭 roleplay | run_20261216_r501_mock /proj/prj-r1/run/R-501/mock.log |

### Spec 對照（套用今日結果後）
| 狀態 | Spec | 目標 | 目前值 | 來源 | 條件 |
|---|---|---|---|---|---|
| ❌ | NF_worst | <= 2.0 dB | 2.1038 dB | 🎭 2026-12-16 | 3.3~4.2GHz, 含 ESD+bond, SS/125C |
| ❌ | Gain_HG | >= 22 dB | 21.7142 dB | 🎭 2026-12-16 | TT/25C 中心頻 |
| ❌ | S11_worst | <= -10 dB | -9.248 dB | 🎭 2026-12-16 | 3.3~4.2GHz |
| ❌ | IIP3_HG | >= -6 dBm | -6.7763 dBm | 🎭 2026-12-16 | two-tone 100kHz 間隔, 中心頻 |
| ✅ | Idc | <= 8.5 mA | 8.1 mA | 📎 2026-12-11 | VDD=1.0V |

**📄 R-501_notes.txt**
```text
[mock] artifact
```
---
## R-504 TX chain（DAC→BBF→upconv→PA driver）+ 系統 EVM budget（NR 100MHz, 256QAM）
### 工作紀錄
| 時間 | 工具 | 動作 | 細節 |
|---|---|---|---|
| 09:30 | LSF | [mock] 提交 job | bsub -q normal -n 8 ... |

### 分析 / Root cause
- [mock] 逐步逼近 spec

### 今日量測 / 結果
| 指標 | 值 | 條件 | 來源 | Run ID / Log |
|---|---|---|---|---|
| EVM_rms_256QAM | **-36.4383 dB** | NR 100MHz, 30kHz SCS, TRX 自身 budget | 🎭 roleplay | run_20261216_r504_mock /proj/prj-r1/run/R-504/mock.log |
| ACLR_adj | **45.4705 dBc** | 含 PA driver 非線性 (AM-AM/AM-PM) | 🎭 roleplay | run_20261216_r504_mock /proj/prj-r1/run/R-504/mock.log |
| Image_rejection | **38.4647 dBc** | IQ calibration 後 | 🎭 roleplay | run_20261216_r504_mock /proj/prj-r1/run/R-504/mock.log |

### Spec 對照（套用今日結果後）
| 狀態 | Spec | 目標 | 目前值 | 來源 | 條件 |
|---|---|---|---|---|---|
| ❌ | EVM_rms_256QAM | <= -38 dB | -36.4383 dB | 🎭 2026-12-16 | NR 100MHz, 30kHz SCS, TRX 自身 budget |
| ❌ | ACLR_adj | >= 47 dBc | 45.4705 dBc | 🎭 2026-12-16 | 含 PA driver 非線性 (AM-AM/AM-PM) |
| ✅ | LO_leakage | <= -45 dBc | -47 dBc | 📎 2026-12-09 | 校正後 |
| ❌ | Image_rejection | >= 40 dBc | 38.4647 dBc | 🎭 2026-12-16 | IQ calibration 後 |

**📄 R-504_notes.txt**
```text
[mock] artifact
```
---
## 🚧 Blockers（已登錄問題追蹤）
| Issue | 問題 | 影響 | 需要誰 | Workaround | 需要時間 |
|---|---|---|---|---|---|
| I-R1-01 | [mock] license 排隊 | 跑 corner 延後 | CAD |  | 明天 |

## 📝 變更請求（待主管裁決）
| CR | 類型 | Task | 提案 | 理由 | 影響 | 狀態 |
|---|---|---|---|---|---|---|
| CR-20261216-R1-1 | spec_change | R-502 | [mock] 放寬 PN_1MHz_LO3p7G（PN_1MHz_LO3p7G → <= -121.38 dBc/Hz） | [mock] trade-off | [mock] | approve — [mock] |

## ETA 信心
| Task | Due | 信心 | 說明 |
|---|---|---|---|
| R-502 |  | 70% | [mock] |
| R-501 |  | 70% | [mock] |
| R-504 |  | 70% | [mock] |

## 明日計畫
- **R-502**：[mock]

## 🗂️ 證據（已存入共同資料中心）
- `evidence/2026-12-16/PRJ-R1/R-502/metrics.csv`
- `evidence/2026-12-16/PRJ-R1/R-502/R-502_notes.txt`
- `evidence/2026-12-16/PRJ-R1/R-501/metrics.csv`
- `evidence/2026-12-16/PRJ-R1/R-501/R-501_notes.txt`
- `evidence/2026-12-16/PRJ-R1/R-504/metrics.csv`
- `evidence/2026-12-16/PRJ-R1/R-504/R-504_notes.txt`
- `evidence/2026-12-16/PRJ-R1/tool1_run_ngspice.cir`
- `evidence/2026-12-16/PRJ-R1/tool1_run_ngspice.out.txt`
- `evidence/2026-12-16/PRJ-R1/tool2_python_calc.py`
- `evidence/2026-12-16/PRJ-R1/tool2_python_calc.out.txt`

## 🧪 真實工具執行紀錄
<details><summary><b>run_ngspice</b> — ok=True — mock</summary>

```spice
* mock sanity: RC step response
V1 in 0 PULSE(0 1 0 1n 1n 1u 2u)
R1 in out 1k
C1 out 0 1n
.control
tran 10n 2u
meas tran t63 when v(out)=0.632 rise=1
echo rc_tau_us = 1.0
.endc
.end
```
**結果**
```
{'t63': 1.000165e-06, 'rc_tau_us': 1.0}
```
</details>
<details><summary><b>python_calc</b> — ok=True — </summary>

```python
print((64.8-1.76)/6.02)
```
**結果**
```
10.471760797342194

```
</details>

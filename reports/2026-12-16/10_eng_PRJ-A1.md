# 🛠️ 工程師 EOD 回報 — PRJ-A1 · 張志豪 (Kevin Chang) — 2026-12-16（週三）
**Analog/Mixed-signal Design Engineer（5 年）**｜SAR-ADC12 — 感測器資料擷取 12-bit 100MS/s SAR ADC + Bandgap/Ref Buffer IP

> 數字來源圖例：🧪 = 本次真的執行了 ngspice / Python（可信、可重現；ngspice 為無 PDK 的 behavioral sanity check）｜🎭 = 工程師角色扮演的合理推估（模擬 Spectre/PrimeTime/Calibre 等結果，**非真實 EDA 輸出**）｜📎 = kickoff 基準值

## 摘要
[mock] 今日完成情況：依主管派工推進；詳見各 task。

**工時**：design 4h｜sim_wait 2h｜debug 2h｜meeting 1h｜doc 1h｜合計 10.0h

## 進度總覽
| Task | 狀態 | 進度（今日） | 到期 |
|---|---|---|---|
| A-103 Bandgap + Reference buffer：TC / PSRR / settling（-40~125C） | rework → **in_progress** | 42.0% → **50.4%**（回報 50.4%） | 2026-12-30 |
| A-101 C-DAC post-layout（xACT RC）重跑：SNDR/ENOB/INL/DNL | rework → **in_progress** | 57.0% → **60.9%**（回報 60.9%） | 2027-01-06 |
| A-104 Layout review R2：C-DAC common-centroid、shielding、VREF 線 EM/IR | in_progress → **in_progress** | 30.0% → **34.9%**（回報 34.9%） | 2027-01-08 |

---
## A-103 Bandgap + Reference buffer：TC / PSRR / settling（-40~125C）
### 工作紀錄
| 時間 | 工具 | 動作 | 細節 |
|---|---|---|---|
| 09:30 | LSF | [mock] 提交 job | bsub -q normal -n 8 ... |

### 分析 / Root cause
- [mock] 逐步逼近 spec

### 今日量測 / 結果
| 指標 | 值 | 條件 | 來源 | Run ID / Log |
|---|---|---|---|---|
| TC | **30.171 ppm/C** | box method, trim 後 | 🎭 roleplay | run_20261216_a103_mock /proj/prj-a1/run/A-103/mock.log |
| PSRR_1MHz | **47.8957 dB** | VBG 節點, TT/25C | 🎭 roleplay | run_20261216_a103_mock /proj/prj-a1/run/A-103/mock.log |
| Ref_settle_0p5LSB | **4.4605 ns** | VREFP 到 0.5LSB(=146uV) 內, SS/125C | 🎭 roleplay | run_20261216_a103_mock /proj/prj-a1/run/A-103/mock.log |
| RC_tau_sanity | **1.0 us** | ngspice behavioral RC, ideal | 🧪 ngspice |   |

### Spec 對照（套用今日結果後）
| 狀態 | Spec | 目標 | 目前值 | 來源 | 條件 |
|---|---|---|---|---|---|
| ✅ | VBG | 1.194 ~ 1.206 V | 1.2008 V | 📎 2026-12-10 | trim 後, -40~125C, VDD±10% |
| ❌ | TC | <= 25.5 ppm/C | 30.171 ppm/C | 🎭 2026-12-16 | box method, trim 後 |
| ❌ | PSRR_1MHz | >= 50 dB | 47.8957 dB | 🎭 2026-12-16 | VBG 節點, TT/25C |
| ❌ | Ref_settle_0p5LSB | <= 4.0 ns | 4.4605 ns | 🎭 2026-12-16 | VREFP 到 0.5LSB(=146uV) 內, SS/125C |
| ✅ | Iq | <= 180 uA | 162 uA | 📎 2026-12-10 | bandgap+buffer |

**📄 A-103_notes.txt**
```text
[mock] artifact
```
---
## A-101 C-DAC post-layout（xACT RC）重跑：SNDR/ENOB/INL/DNL
### 工作紀錄
| 時間 | 工具 | 動作 | 細節 |
|---|---|---|---|
| 09:30 | LSF | [mock] 提交 job | bsub -q normal -n 8 ... |

### 分析 / Root cause
- [mock] 逐步逼近 spec

### 今日量測 / 結果
| 指標 | 值 | 條件 | 來源 | Run ID / Log |
|---|---|---|---|---|
| SNDR | **65.1733 dB** | fin=49.9MHz fs=100MS/s, TT/25C, post-layout RCC | 🎭 roleplay | run_20261216_a101_mock /proj/prj-a1/run/A-101/mock.log |
| ENOB | **10.4922 bit** | 同上 | 🎭 roleplay | run_20261216_a101_mock /proj/prj-a1/run/A-101/mock.log |

### Spec 對照（套用今日結果後）
| 狀態 | Spec | 目標 | 目前值 | 來源 | 條件 |
|---|---|---|---|---|---|
| ❌ | SNDR | >= 66.0 dB | 65.1733 dB | 🎭 2026-12-16 | fin=49.9MHz fs=100MS/s, TT/25C, post-layout RCC |
| ❌ | ENOB | >= 10.6 bit | 10.4922 bit | 🎭 2026-12-16 | 同上 |
| ✅ | DNL_max | <= 0.6 LSB | 0.52 LSB | 📎 2026-12-12 | MC 500 runs, 3σ |
| ✅ | INL_max | <= 1.0 LSB | 0.93 LSB | 📎 2026-12-12 | MC 500 runs, 3σ |
| ✅ | Power | <= 1.6 mW | 1.52 mW | 📎 2026-12-12 | fs=100MS/s, VDD=0.9V, TT/25C |

**📄 A-101_notes.txt**
```text
[mock] artifact
```
---
## A-104 Layout review R2：C-DAC common-centroid、shielding、VREF 線 EM/IR
### 工作紀錄
| 時間 | 工具 | 動作 | 細節 |
|---|---|---|---|
| 09:30 | LSF | [mock] 提交 job | bsub -q normal -n 8 ... |

### 分析 / Root cause
- [mock] 逐步逼近 spec

### 今日量測 / 結果
| 指標 | 值 | 條件 | 來源 | Run ID / Log |
|---|---|---|---|---|
| VREFP_IR_drop | **125.8522 uV** | Voltus-Fi, 平均+峰值電流 | 🎭 roleplay | run_20261216_a104_mock /proj/prj-a1/run/A-104/mock.log |
| EM_margin_VREF | **15.8198 %** | 110C Black's eq., 10yr | 🎭 roleplay | run_20261216_a104_mock /proj/prj-a1/run/A-104/mock.log |
| DAC_mismatch_layout_parasitic | **0.485 %** | 單位電容寄生差 (xACT) | 🎭 roleplay | run_20261216_a104_mock /proj/prj-a1/run/A-104/mock.log |

### Spec 對照（套用今日結果後）
| 狀態 | Spec | 目標 | 目前值 | 來源 | 條件 |
|---|---|---|---|---|---|
| ❌ | VREFP_IR_drop | <= 100 uV | 125.8522 uV | 🎭 2026-12-16 | Voltus-Fi, 平均+峰值電流 |
| ❌ | EM_margin_VREF | >= 20 % | 15.8198 % | 🎭 2026-12-16 | 110C Black's eq., 10yr |
| ✅ | DAC_mismatch_layout_parasitic | <= 0.5 % | 0.485 % | 🎭 2026-12-16 | 單位電容寄生差 (xACT) |

**📄 A-104_notes.txt**
```text
[mock] artifact
```
---
## 🚧 Blockers（已登錄問題追蹤）
| Issue | 問題 | 影響 | 需要誰 | Workaround | 需要時間 |
|---|---|---|---|---|---|
| I-A1-02 | [mock] license 排隊 | 跑 corner 延後 | CAD |  | 明天 |

## 📝 變更請求（待主管裁決）
| CR | 類型 | Task | 提案 | 理由 | 影響 | 狀態 |
|---|---|---|---|---|---|---|
| CR-20261216-A1-1 | spec_change | A-103 | [mock] 放寬 TC（TC → <= 25.5 ppm/C） | [mock] trade-off | [mock] | approve — [mock] |

## ETA 信心
| Task | Due | 信心 | 說明 |
|---|---|---|---|
| A-103 |  | 70% | [mock] |
| A-101 |  | 70% | [mock] |
| A-104 |  | 70% | [mock] |

## 明日計畫
- **A-103**：[mock]

## 🗂️ 證據（已存入共同資料中心）
- `evidence/2026-12-16/PRJ-A1/A-103/metrics.csv`
- `evidence/2026-12-16/PRJ-A1/A-103/A-103_notes.txt`
- `evidence/2026-12-16/PRJ-A1/A-101/metrics.csv`
- `evidence/2026-12-16/PRJ-A1/A-101/A-101_notes.txt`
- `evidence/2026-12-16/PRJ-A1/A-104/metrics.csv`
- `evidence/2026-12-16/PRJ-A1/A-104/A-104_notes.txt`
- `evidence/2026-12-16/PRJ-A1/tool1_run_ngspice.cir`
- `evidence/2026-12-16/PRJ-A1/tool1_run_ngspice.out.txt`
- `evidence/2026-12-16/PRJ-A1/tool2_python_calc.py`
- `evidence/2026-12-16/PRJ-A1/tool2_python_calc.out.txt`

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

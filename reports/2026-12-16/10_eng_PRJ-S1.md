# 🛠️ 工程師 EOD 回報 — PRJ-S1 · 黃柏翰 (Brian Huang) — 2026-12-16（週三）
**ASIC Physical Design / DFT Engineer（8 年）**｜ASIC-NPU4 — 客戶 ASIC：邊緣推論加速器（INT8 3.2 TOPS，482 個 memory instance）

> 數字來源圖例：🧪 = 本次真的執行了 ngspice / Python（可信、可重現；ngspice 為無 PDK 的 behavioral sanity check）｜🎭 = 工程師角色扮演的合理推估（模擬 Spectre/PrimeTime/Calibre 等結果，**非真實 EDA 輸出**）｜📎 = kickoff 基準值

## 摘要
[mock] 今日完成情況：依主管派工推進；詳見各 task。

**工時**：design 4h｜sim_wait 2h｜debug 2h｜meeting 1h｜doc 1h｜合計 10.0h

## 進度總覽
| Task | 狀態 | 進度（今日） | 到期 |
|---|---|---|---|
| S-403 MCMM STA signoff（PrimeTime，14 scenarios，PBA + SI） | in_progress → **in_progress** | 70.0% → **78.2%**（回報 78.2%） | 2027-01-06 |
| S-401 DFT：scan ATPG（stuck-at / transition）與 OCC、compression | in_progress → **in_progress** | 78.0% → **84.1%**（回報 84.1%） | 2026-12-22 |
| S-405 Physical signoff：Calibre DRC/LVS/ERC/antenna/density/DFM | in_progress → **in_progress** | 35.0% → **41.2%**（回報 41.2%） | 2027-01-12 |

---
## S-403 MCMM STA signoff（PrimeTime，14 scenarios，PBA + SI）
### 工作紀錄
| 時間 | 工具 | 動作 | 細節 |
|---|---|---|---|
| 09:30 | LSF | [mock] 提交 job | bsub -q normal -n 8 ... |

### 分析 / Root cause
- [mock] 逐步逼近 spec

### 今日量測 / 結果
| 指標 | 值 | 條件 | 來源 | Run ID / Log |
|---|---|---|---|---|
| Setup_WNS_PBA | **-11.191 ps** | 所有 setup scenarios | 🎭 roleplay | run_20261216_s403_mock /proj/prj-s1/run/S-403/mock.log |
| Hold_WNS | **-6.2667 ps** | 所有 hold scenarios | 🎭 roleplay | run_20261216_s403_mock /proj/prj-s1/run/S-403/mock.log |
| DRV_violations | **4.1151 count** | max_tran/cap | 🎭 roleplay | run_20261216_s403_mock /proj/prj-s1/run/S-403/mock.log |
| MinPulse_ClockGating_viol | **1.3601 count** | min pulse width / clock gating | 🎭 roleplay | run_20261216_s403_mock /proj/prj-s1/run/S-403/mock.log |
| RC_tau_sanity | **1.0 us** | ngspice behavioral RC, ideal | 🧪 ngspice |   |

### Spec 對照（套用今日結果後）
| 狀態 | Spec | 目標 | 目前值 | 來源 | 條件 |
|---|---|---|---|---|---|
| ❌ | Setup_WNS_PBA | >= 0.0 ps | -11.191 ps | 🎭 2026-12-16 | 所有 setup scenarios |
| ❌ | Hold_WNS | >= 0 ps | -6.2667 ps | 🎭 2026-12-16 | 所有 hold scenarios |
| ❌ | DRV_violations | <= 0 count | 4.1151 count | 🎭 2026-12-16 | max_tran/cap |
| ❌ | MinPulse_ClockGating_viol | <= 0 count | 1.3601 count | 🎭 2026-12-16 | min pulse width / clock gating |

**📄 S-403_notes.txt**
```text
[mock] artifact
```
---
## S-401 DFT：scan ATPG（stuck-at / transition）與 OCC、compression
### 工作紀錄
| 時間 | 工具 | 動作 | 細節 |
|---|---|---|---|
| 09:30 | LSF | [mock] 提交 job | bsub -q normal -n 8 ... |

### 分析 / Root cause
- [mock] 逐步逼近 spec

### 今日量測 / 結果
| 指標 | 值 | 條件 | 來源 | Run ID / Log |
|---|---|---|---|---|
| TDF_coverage | **96.9958 %** | transition delay, OCC 啟用 | 🎭 roleplay | run_20261216_s401_mock /proj/prj-s1/run/S-401/mock.log |
| Pattern_count | **19034.8268 count** | SA+TDF 合計 | 🎭 roleplay | run_20261216_s401_mock /proj/prj-s1/run/S-401/mock.log |
| Compression_ratio | **58.7864 x** | XOR compressor | 🎭 roleplay | run_20261216_s401_mock /proj/prj-s1/run/S-401/mock.log |

### Spec 對照（套用今日結果後）
| 狀態 | Spec | 目標 | 目前值 | 來源 | 條件 |
|---|---|---|---|---|---|
| ✅ | SA_coverage | >= 99.2 % | 99.31 % | 📎 2026-12-14 | test coverage, compressed |
| ❌ | TDF_coverage | >= 97.5 % | 96.9958 % | 🎭 2026-12-16 | transition delay, OCC 啟用 |
| ❌ | Pattern_count | <= 18000 count | 19034.8268 count | 🎭 2026-12-16 | SA+TDF 合計 |
| ❌ | Compression_ratio | >= 60 x | 58.7864 x | 🎭 2026-12-16 | XOR compressor |

**📄 S-401_notes.txt**
```text
[mock] artifact
```
---
## S-405 Physical signoff：Calibre DRC/LVS/ERC/antenna/density/DFM
### 工作紀錄
| 時間 | 工具 | 動作 | 細節 |
|---|---|---|---|
| 09:30 | LSF | [mock] 提交 job | bsub -q normal -n 8 ... |

### 分析 / Root cause
- [mock] 逐步逼近 spec

### 今日量測 / 結果
| 指標 | 值 | 條件 | 來源 | Run ID / Log |
|---|---|---|---|---|
| DRC_violations | **181.8633 count** | waiver 需 foundry 核可 | 🎭 roleplay | run_20261216_s405_mock /proj/prj-s1/run/S-405/mock.log |
| Antenna_violations | **11.2323 count** | 含 ECO 後 | 🎭 roleplay | run_20261216_s405_mock /proj/prj-s1/run/S-405/mock.log |
| Density_violations | **30.0701 count** | metal density window | 🎭 roleplay | run_20261216_s405_mock /proj/prj-s1/run/S-405/mock.log |

### Spec 對照（套用今日結果後）
| 狀態 | Spec | 目標 | 目前值 | 來源 | 條件 |
|---|---|---|---|---|---|
| ❌ | DRC_violations | <= 0 count | 181.8633 count | 🎭 2026-12-16 | waiver 需 foundry 核可 |
| ✅ | LVS_mismatch | <= 0 count | 0 count | 📎 2026-12-13 |  |
| ❌ | Antenna_violations | <= 0 count | 11.2323 count | 🎭 2026-12-16 | 含 ECO 後 |
| ❌ | Density_violations | <= 0 count | 30.0701 count | 🎭 2026-12-16 | metal density window |

**📄 S-405_notes.txt**
```text
[mock] artifact
```
---
## 🚧 Blockers（已登錄問題追蹤）
| Issue | 問題 | 影響 | 需要誰 | Workaround | 需要時間 |
|---|---|---|---|---|---|
| I-S1-01 | [mock] license 排隊 | 跑 corner 延後 | CAD |  | 明天 |

## 📝 變更請求（待主管裁決）
| CR | 類型 | Task | 提案 | 理由 | 影響 | 狀態 |
|---|---|---|---|---|---|---|
| CR-20261216-S1-1 | spec_change | S-403 | [mock] 放寬 Setup_WNS_PBA（Setup_WNS_PBA → >= 0.0 ps） | [mock] trade-off | [mock] | approve — [mock] |

## ETA 信心
| Task | Due | 信心 | 說明 |
|---|---|---|---|
| S-403 |  | 70% | [mock] |
| S-401 |  | 70% | [mock] |
| S-405 |  | 70% | [mock] |

## 明日計畫
- **S-403**：[mock]

## 🗂️ 證據（已存入共同資料中心）
- `evidence/2026-12-16/PRJ-S1/S-403/metrics.csv`
- `evidence/2026-12-16/PRJ-S1/S-403/S-403_notes.txt`
- `evidence/2026-12-16/PRJ-S1/S-401/metrics.csv`
- `evidence/2026-12-16/PRJ-S1/S-401/S-401_notes.txt`
- `evidence/2026-12-16/PRJ-S1/S-405/metrics.csv`
- `evidence/2026-12-16/PRJ-S1/S-405/S-405_notes.txt`
- `evidence/2026-12-16/PRJ-S1/tool1_run_ngspice.cir`
- `evidence/2026-12-16/PRJ-S1/tool1_run_ngspice.out.txt`
- `evidence/2026-12-16/PRJ-S1/tool2_python_calc.py`
- `evidence/2026-12-16/PRJ-S1/tool2_python_calc.out.txt`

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

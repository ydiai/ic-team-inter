# 🛠️ 工程師 EOD 回報 — PRJ-D1 · 吳宜庭 (Ting Wu) — 2026-12-16（週三）
**Digital Design / Implementation Engineer（RTL-to-GDS，6 年）**｜VPU-CORE — 視訊編解碼子系統（H.265/AV1，hard macro hardening）

> 數字來源圖例：🧪 = 本次真的執行了 ngspice / Python（可信、可重現；ngspice 為無 PDK 的 behavioral sanity check）｜🎭 = 工程師角色扮演的合理推估（模擬 Spectre/PrimeTime/Calibre 等結果，**非真實 EDA 輸出**）｜📎 = kickoff 基準值

## 摘要
[mock] 今日完成情況：依主管派工推進；詳見各 task。

**工時**：design 4h｜sim_wait 2h｜debug 2h｜meeting 1h｜doc 1h｜合計 10.0h

## 進度總覽
| Task | 狀態 | 進度（今日） | 到期 |
|---|---|---|---|
| D-204 Innovus route-stage timing closure（setup/hold/DRV/congestion） | in_progress → **in_progress** | 25.0% → **30.6%**（回報 30.6%） | 2027-01-29 |
| D-202 CDC / RDC sign-off（Spyglass） | in_progress → **in_progress** | 55.0% → **63.3%**（回報 63.3%） | 2026-12-21 |
| D-201 UVM regression 與 coverage closure（nightly 1,200 tests） | in_progress → **in_progress** | 62.0% → **70.7%**（回報 70.7%） | 2026-12-23 |

---
## D-204 Innovus route-stage timing closure（setup/hold/DRV/congestion）
### 工作紀錄
| 時間 | 工具 | 動作 | 細節 |
|---|---|---|---|
| 09:30 | LSF | [mock] 提交 job | bsub -q normal -n 8 ... |

### 分析 / Root cause
- [mock] 逐步逼近 spec

### 今日量測 / 結果
| 指標 | 值 | 條件 | 來源 | Run ID / Log |
|---|---|---|---|---|
| Setup_WNS | **-25.2157 ps** | SSGNP_0p675v_m40c_cworst_CCworst_T | 🎭 roleplay | run_20261216_d204_mock /proj/prj-d1/run/D-204/mock.log |
| Setup_TNS | **-3185.1497 ps** | 同上 | 🎭 roleplay | run_20261216_d204_mock /proj/prj-d1/run/D-204/mock.log |
| Hold_WNS | **-7.2685 ps** | FFGNP_0p825v_125c_cbest_CCbest | 🎭 roleplay | run_20261216_d204_mock /proj/prj-d1/run/D-204/mock.log |
| DRV_violations | **87.2406 count** | max_tran/max_cap/max_fanout | 🎭 roleplay | run_20261216_d204_mock /proj/prj-d1/run/D-204/mock.log |
| Congestion_overflow | **0.0928 %** | H+V GRC overflow | 🎭 roleplay | run_20261216_d204_mock /proj/prj-d1/run/D-204/mock.log |
| RC_tau_sanity | **1.0 us** | ngspice behavioral RC, ideal | 🧪 ngspice |   |

### Spec 對照（套用今日結果後）
| 狀態 | Spec | 目標 | 目前值 | 來源 | 條件 |
|---|---|---|---|---|---|
| ❌ | Setup_WNS | >= 0.0 ps | -25.2157 ps | 🎭 2026-12-16 | SSGNP_0p675v_m40c_cworst_CCworst_T |
| ❌ | Setup_TNS | >= 0 ps | -3185.1497 ps | 🎭 2026-12-16 | 同上 |
| ❌ | Hold_WNS | >= 0 ps | -7.2685 ps | 🎭 2026-12-16 | FFGNP_0p825v_125c_cbest_CCbest |
| ❌ | DRV_violations | <= 0 count | 87.2406 count | 🎭 2026-12-16 | max_tran/max_cap/max_fanout |
| ❌ | Congestion_overflow | <= 0.05 % | 0.0928 % | 🎭 2026-12-16 | H+V GRC overflow |

**📄 D-204_notes.txt**
```text
[mock] artifact
```
---
## D-202 CDC / RDC sign-off（Spyglass）
### 工作紀錄
| 時間 | 工具 | 動作 | 細節 |
|---|---|---|---|
| 09:30 | LSF | [mock] 提交 job | bsub -q normal -n 8 ... |

### 分析 / Root cause
- [mock] 逐步逼近 spec

### 今日量測 / 結果
| 指標 | 值 | 條件 | 來源 | Run ID / Log |
|---|---|---|---|---|
| CDC_unwaived | **15.5891 count** | 含 convergence/glitch/reconvergence | 🎭 roleplay | run_20261216_d202_mock /proj/prj-d1/run/D-202/mock.log |
| RDC_unwaived | **5.5889 count** | async reset crossing | 🎭 roleplay | run_20261216_d202_mock /proj/prj-d1/run/D-202/mock.log |
| Waiver_without_owner_signoff | **4.3772 count** | 每條 waiver 需 CDC owner 簽核 | 🎭 roleplay | run_20261216_d202_mock /proj/prj-d1/run/D-202/mock.log |

### Spec 對照（套用今日結果後）
| 狀態 | Spec | 目標 | 目前值 | 來源 | 條件 |
|---|---|---|---|---|---|
| ❌ | CDC_unwaived | <= 0 count | 15.5891 count | 🎭 2026-12-16 | 含 convergence/glitch/reconvergence |
| ❌ | RDC_unwaived | <= 0 count | 5.5889 count | 🎭 2026-12-16 | async reset crossing |
| ❌ | Waiver_without_owner_signoff | <= 0 count | 4.3772 count | 🎭 2026-12-16 | 每條 waiver 需 CDC owner 簽核 |

**📄 D-202_notes.txt**
```text
[mock] artifact
```
---
## D-201 UVM regression 與 coverage closure（nightly 1,200 tests）
### 工作紀錄
| 時間 | 工具 | 動作 | 細節 |
|---|---|---|---|
| 09:30 | LSF | [mock] 提交 job | bsub -q normal -n 8 ... |

### 分析 / Root cause
- [mock] 逐步逼近 spec

### 今日量測 / 結果
| 指標 | 值 | 條件 | 來源 | Run ID / Log |
|---|---|---|---|---|
| Func_coverage | **96.9473 %** | covergroup 全域，排除已核准 exclusion | 🎭 roleplay | run_20261216_d201_mock /proj/prj-d1/run/D-201/mock.log |
| Regression_pass_rate | **98.8228 %** | nightly 1,200 tests, 3 seeds | 🎭 roleplay | run_20261216_d201_mock /proj/prj-d1/run/D-201/mock.log |
| Open_P0P1_bugs | **2.346 count** | Jira | 🎭 roleplay | run_20261216_d201_mock /proj/prj-d1/run/D-201/mock.log |

### Spec 對照（套用今日結果後）
| 狀態 | Spec | 目標 | 目前值 | 來源 | 條件 |
|---|---|---|---|---|---|
| ❌ | Func_coverage | >= 99.0 % | 96.9473 % | 🎭 2026-12-16 | covergroup 全域，排除已核准 exclusion |
| ✅ | Line_coverage | >= 98.0 % | 98.6 % | 📎 2026-12-14 | VCS urg merge |
| ✅ | Toggle_coverage | >= 93.0 % | 93.1 % | 📎 2026-12-14 | block-level |
| ❌ | Regression_pass_rate | >= 99.5 % | 98.8228 % | 🎭 2026-12-16 | nightly 1,200 tests, 3 seeds |
| ❌ | Open_P0P1_bugs | <= 0 count | 2.346 count | 🎭 2026-12-16 | Jira |

**📄 D-201_notes.txt**
```text
[mock] artifact
```
---
## 🚧 Blockers（已登錄問題追蹤）
| Issue | 問題 | 影響 | 需要誰 | Workaround | 需要時間 |
|---|---|---|---|---|---|
| I-D1-01 | [mock] license 排隊 | 跑 corner 延後 | CAD |  | 明天 |

## 📝 變更請求（待主管裁決）
| CR | 類型 | Task | 提案 | 理由 | 影響 | 狀態 |
|---|---|---|---|---|---|---|
| CR-20261216-D1-1 | spec_change | D-204 | [mock] 放寬 Setup_WNS（Setup_WNS → >= 0.0 ps） | [mock] trade-off | [mock] | approve — [mock] |

## ETA 信心
| Task | Due | 信心 | 說明 |
|---|---|---|---|
| D-204 |  | 70% | [mock] |
| D-202 |  | 70% | [mock] |
| D-201 |  | 70% | [mock] |

## 明日計畫
- **D-204**：[mock]

## 🗂️ 證據（已存入共同資料中心）
- `evidence/2026-12-16/PRJ-D1/D-204/metrics.csv`
- `evidence/2026-12-16/PRJ-D1/D-204/D-204_notes.txt`
- `evidence/2026-12-16/PRJ-D1/D-202/metrics.csv`
- `evidence/2026-12-16/PRJ-D1/D-202/D-202_notes.txt`
- `evidence/2026-12-16/PRJ-D1/D-201/metrics.csv`
- `evidence/2026-12-16/PRJ-D1/D-201/D-201_notes.txt`
- `evidence/2026-12-16/PRJ-D1/tool1_run_ngspice.cir`
- `evidence/2026-12-16/PRJ-D1/tool1_run_ngspice.out.txt`
- `evidence/2026-12-16/PRJ-D1/tool2_python_calc.py`
- `evidence/2026-12-16/PRJ-D1/tool2_python_calc.out.txt`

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

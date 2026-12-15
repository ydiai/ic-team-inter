# 🛠️ 工程師 EOD 回報 — PRJ-P1 · 陳冠宇 (Eric Chen) — 2026-12-16（週三）
**PMIC Design Engineer（電源管理，7 年）**｜PMIC-BUCK2P — SoC 核心電源 2-phase 8A Buck（VOUT 0.5~1.1V DVS，SPMI 介面）

> 數字來源圖例：🧪 = 本次真的執行了 ngspice / Python（可信、可重現；ngspice 為無 PDK 的 behavioral sanity check）｜🎭 = 工程師角色扮演的合理推估（模擬 Spectre/PrimeTime/Calibre 等結果，**非真實 EDA 輸出**）｜📎 = kickoff 基準值

## 摘要
[mock] 今日完成情況：依主管派工推進；詳見各 task。

**工時**：design 4h｜sim_wait 2h｜debug 2h｜meeting 1h｜doc 1h｜合計 10.0h

## 進度總覽
| Task | 狀態 | 進度（今日） | 到期 |
|---|---|---|---|
| P-306 SPMI slave / DVS controller / OTP trim readback 驗證（SV+UVM-lite） | in_progress → **in_progress** | 70.0% → **75.6%**（回報 75.6%） | 2026-12-24 |
| P-303 效率 / Iq（FPWM、PFM、ULP 模式），Dead-time 與 ZCD 調校 | in_progress → **in_progress** | 60.0% → **66.4%**（回報 66.4%） | 2026-12-30 |
| P-305 Power stage layout：LDMOS Rdson/寄生、SW node ringing、EM、SOA、HV ESD | in_progress → **in_progress** | 40.0% → **45.1%**（回報 45.1%） | 2027-01-19 |

---
## P-306 SPMI slave / DVS controller / OTP trim readback 驗證（SV+UVM-lite）
### 工作紀錄
| 時間 | 工具 | 動作 | 細節 |
|---|---|---|---|
| 09:30 | LSF | [mock] 提交 job | bsub -q normal -n 8 ... |

### 分析 / Root cause
- [mock] 逐步逼近 spec

### 今日量測 / 結果
| 指標 | 值 | 條件 | 來源 | Run ID / Log |
|---|---|---|---|---|
| Reg_access_tests_pass | **97.7667 %** | SPMI R/W/ext-R/W/ARB | 🎭 roleplay | run_20261216_p306_mock /proj/prj-p1/run/P-306/mock.log |
| Reg_coverage | **92.291 %** | uvm_reg | 🎭 roleplay | run_20261216_p306_mock /proj/prj-p1/run/P-306/mock.log |
| DVS_step_timing_violations | **0.8477 count** | 6.25mV/step, 10mV/us slew config | 🎭 roleplay | run_20261216_p306_mock /proj/prj-p1/run/P-306/mock.log |
| RC_tau_sanity | **1.0 us** | ngspice behavioral RC, ideal | 🧪 ngspice |   |

### Spec 對照（套用今日結果後）
| 狀態 | Spec | 目標 | 目前值 | 來源 | 條件 |
|---|---|---|---|---|---|
| ❌ | Reg_access_tests_pass | >= 98.0 % | 97.7667 % | 🎭 2026-12-16 | SPMI R/W/ext-R/W/ARB |
| ❌ | Reg_coverage | >= 95 % | 92.291 % | 🎭 2026-12-16 | uvm_reg |
| ❌ | DVS_step_timing_violations | <= 0 count | 0.8477 count | 🎭 2026-12-16 | 6.25mV/step, 10mV/us slew config |

**📄 P-306_notes.txt**
```text
[mock] artifact
```
---
## P-303 效率 / Iq（FPWM、PFM、ULP 模式），Dead-time 與 ZCD 調校
### 工作紀錄
| 時間 | 工具 | 動作 | 細節 |
|---|---|---|---|
| 09:30 | LSF | [mock] 提交 job | bsub -q normal -n 8 ... |

### 分析 / Root cause
- [mock] 逐步逼近 spec

### 今日量測 / 結果
| 指標 | 值 | 條件 | 來源 | Run ID / Log |
|---|---|---|---|---|
| Eff_full_load_8A | **87.4814 %** | 同上 IOUT=8A | 🎭 roleplay | run_20261216_p303_mock /proj/prj-p1/run/P-303/mock.log |
| Eff_10mA_PFM | **77.2702 %** | VIN=3.8V VOUT=0.9V | 🎭 roleplay | run_20261216_p303_mock /proj/prj-p1/run/P-303/mock.log |
| Iq_PFM | **29.8209 uA** | no load, VIN=3.8V | 🎭 roleplay | run_20261216_p303_mock /proj/prj-p1/run/P-303/mock.log |

### Spec 對照（套用今日結果後）
| 狀態 | Spec | 目標 | 目前值 | 來源 | 條件 |
|---|---|---|---|---|---|
| ✅ | Eff_peak | >= 91.5 % | 91.9 % | 📎 2026-12-12 | VIN=3.8V VOUT=0.9V IOUT=2A, L=0.33uH DCR=9mΩ, 2.4MHz |
| ❌ | Eff_full_load_8A | >= 88.0 % | 87.4814 % | 🎭 2026-12-16 | 同上 IOUT=8A |
| ❌ | Eff_10mA_PFM | >= 78.0 % | 77.2702 % | 🎭 2026-12-16 | VIN=3.8V VOUT=0.9V |
| ❌ | Iq_PFM | <= 28 uA | 29.8209 uA | 🎭 2026-12-16 | no load, VIN=3.8V |

**📄 P-303_notes.txt**
```text
[mock] artifact
```
---
## P-305 Power stage layout：LDMOS Rdson/寄生、SW node ringing、EM、SOA、HV ESD
### 工作紀錄
| 時間 | 工具 | 動作 | 細節 |
|---|---|---|---|
| 09:30 | LSF | [mock] 提交 job | bsub -q normal -n 8 ... |

### 分析 / Root cause
- [mock] 逐步逼近 spec

### 今日量測 / 結果
| 指標 | 值 | 條件 | 來源 | Run ID / Log |
|---|---|---|---|---|
| Rdson_HS_125C | **25.1774 mΩ** | post-layout 擷取，含 metal+bond 路徑 | 🎭 roleplay | run_20261216_p305_mock /proj/prj-p1/run/P-305/mock.log |
| EM_margin_power_metal | **12.4303 %** | 125C, 10 yr, Totem | 🎭 roleplay | run_20261216_p305_mock /proj/prj-p1/run/P-305/mock.log |
| ESD_HBM | **2060.0 V** | TLP/ESD sim, HV pin 與 SW | 🎭 roleplay | run_20261216_p305_mock /proj/prj-p1/run/P-305/mock.log |

### Spec 對照（套用今日結果後）
| 狀態 | Spec | 目標 | 目前值 | 來源 | 條件 |
|---|---|---|---|---|---|
| ❌ | Rdson_HS_125C | <= 24 mΩ | 25.1774 mΩ | 🎭 2026-12-16 | post-layout 擷取，含 metal+bond 路徑 |
| ✅ | Rdson_LS_125C | <= 14 mΩ | 13.2 mΩ | 📎 2026-12-10 | 同上 |
| ✅ | SW_node_peak | <= 6.8 V | 6.4 V | 📎 2026-12-10 | VIN=5.5V, 8A turn-off; LDMOS BVdss margin |
| ❌ | EM_margin_power_metal | >= 15 % | 12.4303 % | 🎭 2026-12-16 | 125C, 10 yr, Totem |
| ✅ | ESD_HBM | >= 2000 V | 2060.0 V | 🎭 2026-12-16 | TLP/ESD sim, HV pin 與 SW |

**📄 P-305_notes.txt**
```text
[mock] artifact
```
---
## 🚧 Blockers（已登錄問題追蹤）
| Issue | 問題 | 影響 | 需要誰 | Workaround | 需要時間 |
|---|---|---|---|---|---|
| I-P1-01 | [mock] license 排隊 | 跑 corner 延後 | CAD |  | 明天 |

## 📝 變更請求（待主管裁決）
| CR | 類型 | Task | 提案 | 理由 | 影響 | 狀態 |
|---|---|---|---|---|---|---|
| CR-20261216-P1-1 | spec_change | P-306 | [mock] 放寬 Reg_access_tests_pass（Reg_access_tests_pass → >= 98.0 %） | [mock] trade-off | [mock] | approve — [mock] |

## ETA 信心
| Task | Due | 信心 | 說明 |
|---|---|---|---|
| P-306 |  | 70% | [mock] |
| P-303 |  | 70% | [mock] |
| P-305 |  | 70% | [mock] |

## 明日計畫
- **P-306**：[mock]

## 🗂️ 證據（已存入共同資料中心）
- `evidence/2026-12-16/PRJ-P1/P-306/metrics.csv`
- `evidence/2026-12-16/PRJ-P1/P-306/P-306_notes.txt`
- `evidence/2026-12-16/PRJ-P1/P-303/metrics.csv`
- `evidence/2026-12-16/PRJ-P1/P-303/P-303_notes.txt`
- `evidence/2026-12-16/PRJ-P1/P-305/metrics.csv`
- `evidence/2026-12-16/PRJ-P1/P-305/P-305_notes.txt`
- `evidence/2026-12-16/PRJ-P1/tool1_run_ngspice.cir`
- `evidence/2026-12-16/PRJ-P1/tool1_run_ngspice.out.txt`
- `evidence/2026-12-16/PRJ-P1/tool2_python_calc.py`
- `evidence/2026-12-16/PRJ-P1/tool2_python_calc.out.txt`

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

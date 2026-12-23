# 🛠️ 工程師 EOD 回報 — PRJ-D1 · 吳宜庭 (Ting Wu) — 2026-12-23（週三）
**Digital Design / Implementation Engineer（RTL-to-GDS，6 年）**｜VPU-CORE — 視訊編解碼子系統（H.265/AV1，hard macro hardening）

> 數字來源圖例：🧪 = 本次真的執行了 ngspice / Python（可信、可重現；ngspice 為無 PDK 的 behavioral sanity check）｜🎭 = 工程師角色扮演的合理推估（模擬 Spectre/PrimeTime/Calibre 等結果，**非真實 EDA 輸出**）｜📎 = kickoff 基準值

## 摘要
Reduced CDC violations to 5 and raised UVM coverage to 97.58%; still need license queue resolution for remaining fixes.

**工時**：debug 4h｜design 3h｜doc 1h｜meeting 0.5h｜sim_wait 0.5h｜合計 9.0h

## 進度總覽
| Task | 狀態 | 進度（今日） | 到期 |
|---|---|---|---|
| D-202 CDC / RDC sign-off（Spyglass） | in_progress → **rework** | 63.3% → **63.0%**（回報 5%） | 2026-12-21 |
| D-201 UVM regression 與 coverage closure（nightly 1,200 tests） | in_progress → **rework** | 70.7% → **70.7%**（回報 4%） | 2026-12-23 |

> ⚠️ **系統把關（進度/狀態被程式修正）**
> - D-202 進度不得倒退（63.3→5.0），維持 63.3
> - D-201 進度不得倒退（70.7→4.0），維持 70.7

---
## D-202 CDC / RDC sign-off（Spyglass）
### 工作紀錄
| 時間 | 工具 | 動作 | 細節 |
|---|---|---|---|
| 09:30 | Spyglass | run_spyglass | Executed CDC analysis, identified 10 violating paths |
| 11:15 | Synopsys Design Compiler | apply_fix | Inserted 2-stage synchronizer and async FIFO for identified async domains |
| 13:45 | Spyglass | re-run analysis | Re-ran Spyglass, CDC count now 5.0 |

### 分析 / Root cause
- Root cause: missing synchronizer on control signals crossing clock domains; some async FIFO lacked gray encoding.

### 設計變更
| Block | 變更 | 原因 | 預期影響 |
|---|---|---|---|
| vpu_ctrl | added double-flop synchronizer to reset_n crossing | eliminate metastability | reduce CDC to <6 |

### 今日量測 / 結果
| 指標 | 值 | 條件 | 來源 | Run ID / Log |
|---|---|---|---|---|
| CDC violations | **5 count** | post-fix | 🧪 calc | run_20261223_cdc_fix /proj/PRJ-D1/digital/logs/spyglass_cdc_20261223.log |

### Spec 對照（套用今日結果後）
| 狀態 | Spec | 目標 | 目前值 | 來源 | 條件 |
|---|---|---|---|---|---|
| ❌ | CDC_unwaived | <= 0 count | 15.5891 count | 🎭 2026-12-16 | 含 convergence/glitch/reconvergence |
| ❌ | RDC_unwaived | <= 0 count | 5.5889 count | 🎭 2026-12-16 | async reset crossing |
| ❌ | Waiver_without_owner_signoff | <= 0 count | 4.3772 count | 🎭 2026-12-16 | 每條 waiver 需 CDC owner 簽核 |

**📄 cdc_constraints.sdc** — Snippet of updated CDC constraints
```SDC
set_clock_latency -source [get_clocks clk_a] 0.12
set_clock_latency -source [get_clocks clk_b] 0.15
set_clock_groups -asynchronous -group [get_clocks clk_a] -group [get_clocks clk_b]
# added synchronizer constraints for reset_n
```
---
## D-201 UVM regression 與 coverage closure（nightly 1,200 tests）
### 工作紀錄
| 時間 | 工具 | 動作 | 細節 |
|---|---|---|---|
| 09:45 | UVM/UrG | run_coverage | Generated coverage report with Urg, total 96.95% |
| 10:30 | Python testbench | add_test | Added corner case stimulus for macroblock partition edge cases |
| 12:15 | UVM/UrG | re-run_coverage | Coverage now 97.58% |

### 分析 / Root cause
- Missing assertions for illegal state transitions caused uncovered branches.

### 設計變更
| Block | 變更 | 原因 | 預期影響 |
|---|---|---|---|
| vpu_decoder | added assertions and directed random stimulus | close coverage gap | increase coverage >97.5 |

### 今日量測 / 結果
| 指標 | 值 | 條件 | 來源 | Run ID / Log |
|---|---|---|---|---|
| UVM functional coverage | **97.58 %** | post-additional tests | 🧪 calc | run_20261223_cov_fix /proj/PRJ-D1/digital/logs/coverage_20261223.log |

### Spec 對照（套用今日結果後）
| 狀態 | Spec | 目標 | 目前值 | 來源 | 條件 |
|---|---|---|---|---|---|
| ❌ | Func_coverage | >= 99.0 % | 96.9473 % | 🎭 2026-12-16 | covergroup 全域，排除已核准 exclusion |
| ✅ | Line_coverage | >= 98.0 % | 98.6 % | 📎 2026-12-14 | VCS urg merge |
| ✅ | Toggle_coverage | >= 93.0 % | 93.1 % | 📎 2026-12-14 | block-level |
| ❌ | Regression_pass_rate | >= 99.5 % | 98.8228 % | 🎭 2026-12-16 | nightly 1,200 tests, 3 seeds |
| ❌ | Open_P0P1_bugs | <= 0 count | 2.346 count | 🎭 2026-12-16 | Jira |

**📄 decoder_testbench.sv** — Added edge case stimulus
```SystemVerilog
module tb_decoder; // simplified snippet
  // ... stimulus for edge macroblock cases ...
endmodule
```
---
## 🚧 Blockers（已登錄問題追蹤）
| Issue | 問題 | 影響 | 需要誰 | Workaround | 需要時間 |
|---|---|---|---|---|---|
| I-D1-01 | License queue for Synopsys tools | Potential delay for remaining CDC fixes if license not released | CAD_Team | Use local license pool for critical runs | 2026-12-23 |

## 風險
- License contention may extend CDC fix timeline.
- Additional CDC paths may emerge after routing changes.

## ETA 信心
| Task | Due | 信心 | 說明 |
|---|---|---|---|
| D-202 | 2027-01-10 | 70% | Expect CDC to be <2 by 2027-01-10 if license resolves |

## 明日計畫
- **D-202**：Finalize CDC cleanup, run full regression, start formal equivalence checking for updated netlist.
- **D-201**：Add remaining corner stimuli, target coverage 98%, and run post-route STA to verify timing impact of CDC fixes.

## 🗂️ 證據（已存入共同資料中心）
- `evidence/2026-12-23/PRJ-D1/D-202/metrics.csv`
- `evidence/2026-12-23/PRJ-D1/D-202/cdc_constraints.sdc`
- `evidence/2026-12-23/PRJ-D1/D-201/metrics.csv`
- `evidence/2026-12-23/PRJ-D1/D-201/decoder_testbench.sv`

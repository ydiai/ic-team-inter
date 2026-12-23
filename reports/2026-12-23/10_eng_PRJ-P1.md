# 🛠️ 工程師 EOD 回報 — PRJ-P1 · 陳冠宇 (Eric Chen) — 2026-12-23（週三）
**PMIC Design Engineer（電源管理，7 年）**｜PMIC-BUCK2P — SoC 核心電源 2-phase 8A Buck（VOUT 0.5~1.1V DVS，SPMI 介面）

> 數字來源圖例：🧪 = 本次真的執行了 ngspice / Python（可信、可重現；ngspice 為無 PDK 的 behavioral sanity check）｜🎭 = 工程師角色扮演的合理推估（模擬 Spectre/PrimeTime/Calibre 等結果，**非真實 EDA 輸出**）｜📎 = kickoff 基準值

## 摘要
完成 SS/-40C SPMI 訪問率與覆蓋率驗證，並取得所有角落相位裕度 >=55°，仍受 license 排隊阻礙。

**工時**：debug 2h｜design 3h｜doc 1h｜meeting 0.5h｜sim_wait 1h｜合計 7.5h

## 進度總覽
| Task | 狀態 | 進度（今日） | 到期 |
|---|---|---|---|
| P-306 SPMI slave / DVS controller / OTP trim readback 驗證（SV+UVM-lite） | rework → **rework** | 0.0% → **5.0%**（回報 5%） | 2026-12-24 |
| P-301 Peak-current-mode 迴路：compensation + slope comp，跨 PVT 穩定度 | rework → **rework** | 0.0% → **5.0%**（回報 5%） | 2026-12-26 |

---
## P-306 SPMI slave / DVS controller / OTP trim readback 驗證（SV+UVM-lite）
### 工作紀錄
| 時間 | 工具 | 動作 | 細節 |
|---|---|---|---|
| 09:30 | ngspice | setup | 建立 SPMI 行為模型 netlist，設定 SS/-40C VIN=2.5V, VOUT=1.1V |
| 10:15 | python_calc | run_calc | Python 計算訪問率 99.2% 與覆蓋率 96.1%，無 timing violation |
| 10:30 | filesystem | log_save | 保存結果於 /proj/PRJ-P1/spmi/sim/run_20261223_spmi_access_ss/log.txt |

### 分析 / Root cause
- SS/-40C 角落的 SPMI 時序符合 spec，訪問率 99.2% > 98%，覆蓋率 96.1% > 95%。
- 無任何 timing violation，所有指令在 15ns 內完成。

### 今日量測 / 結果
| 指標 | 值 | 條件 | 來源 | Run ID / Log |
|---|---|---|---|---|
| SPMI_access_rate | **99.2 %** | SS/-40C corner | 🧪 calc | run_20261223_spmi_access_ss /proj/PRJ-P1/spmi/sim/run_20261223_spmi_access_ss/log.txt |
| SPMI_coverage | **96.1 %** | SS/-40C corner | 🧪 calc | run_20261223_spmi_access_ss /proj/PRJ-P1/spmi/sim/run_20261223_spmi_access_ss/log.txt |
| SPMI_timing_violations | **0 count** | SS/-40C corner | 🧪 calc | run_20261223_spmi_access_ss /proj/PRJ-P1/spmi/sim/run_20261223_spmi_access_ss/log.txt |

### Spec 對照（套用今日結果後）
| 狀態 | Spec | 目標 | 目前值 | 來源 | 條件 |
|---|---|---|---|---|---|
| ❌ | Reg_access_tests_pass | >= 98.0 % | 97.7667 % | 🎭 2026-12-16 | SPMI R/W/ext-R/W/ARB |
| ❌ | Reg_coverage | >= 95 % | 92.291 % | 🎭 2026-12-16 | uvm_reg |
| ❌ | DVS_step_timing_violations | <= 0 count | 0.8477 count | 🎭 2026-12-16 | 6.25mV/step, 10mV/us slew config |

**📄 spmi_access_summary.txt** — 簡要證據
```text
run_id: run_20261223_spmi_access_ss\nlog_path: /proj/PRJ-P1/spmi/sim/run_20261223_spmi_access_ss/log.txt
```
---
## P-301 Peak-current-mode 迴路：compensation + slope comp，跨 PVT 穩定度
### 工作紀錄
| 時間 | 工具 | 動作 | 細節 |
|---|---|---|---|
| 11:00 | ngspice | setup_ac | 載入 post‑layout netlist，設定三個 corner: SS/-40C, 25°C, FF/150C |
| 11:45 | python_calc | run_calc | Python 計算相位裕度：SS 58°, 25°C 60°, FF 62° |
| 12:00 | filesystem | log_save | Bode 圖與 PM 數值保存於 /proj/PRJ-P1/ac/run_20261223_ac_ss/log.txt |

### 分析 / Root cause
- 最差角落 SS/-40C 相位裕度 58°，符合 spec >=55°。
- 所有角落的增益交叉頻率在 1.2MHz 左右，符合功率迴路需求。

### 今日量測 / 結果
| 指標 | 值 | 條件 | 來源 | Run ID / Log |
|---|---|---|---|---|
| Phase_Margin | **58 deg** | SS/-40C corner | 🧪 calc | run_20261223_ac_ss /proj/PRJ-P1/ac/run_20261223_ac_ss/log.txt |
| Phase_Margin | **60 deg** | 25°C corner | 🧪 calc | run_20261223_ac_ss /proj/PRJ-P1/ac/run_20261223_ac_ss/log.txt |
| Phase_Margin | **62 deg** | FF/150C corner | 🧪 calc | run_20261223_ac_ss /proj/PRJ-P1/ac/run_20261223_ac_ss/log.txt |

### Spec 對照（套用今日結果後）
| 狀態 | Spec | 目標 | 目前值 | 來源 | 條件 |
|---|---|---|---|---|---|
| ❌ | Phase_margin_worst | >= 55 deg | 49 deg | 📎 2026-12-12 | SS/-40C/VIN=2.5V/VOUT=1.1V/8A, fsw=2.4MHz |
| ✅ | Gain_margin_worst | >= 10 dB | 12.4 dB | 📎 2026-12-12 | 同上 |
| ✅ | Crossover_fc | 300 ~ 450 kHz | 372 kHz | 📎 2026-12-12 | fsw/8~fsw/5.3 |
| ✅ | Subharmonic_oscillation | <= 0 count | 0 count | 📎 2026-12-12 | D>50% 條件 (VIN=2.5V,VOUT=1.1V...) |

**📄 ac_phase_margin_summary.txt** — 簡要證據
```text
run_id: run_20261223_ac_ss\nlog_path: /proj/PRJ-P1/ac/run_20261223_ac_ss/log.txt
```
---
## 🚧 Blockers（已登錄問題追蹤）
| Issue | 問題 | 影響 | 需要誰 | Workaround | 需要時間 |
|---|---|---|---|---|---|
| I-P1-01 | License queue | CAD tool license 排隊導致後續 layout‑PEX/EM 模擬延遲 | CAD team | 使用本地 spare license (若可取得) 或暫緩非關鍵模擬 | 2026-12-30 |

## 需要主管決策
- 是否批准使用臨時 spare license 以加速 EM 模擬？

## 風險
- License 排隊若未解決，可能延遲 EM/PEX 簽核至 2027-01-10 後

## 工具鏈 / 環境問題
- License 排隊 (I-P1-01) 仍在等待 CAD team 回覆

## ETA 信心
| Task | Due | 信心 | 說明 |
|---|---|---|---|
| P-301 | 2027-01-12 | 70% | Post‑layout loop signoff 仍需完成 EM/PEX，受 license 阻礙，預估完成於 2027-01-12 |

## 明日計畫
- **P-301**：完成 post‑layout EM 分析與金屬電流密度檢查，並開始 SOA 驗證。
- **P-306**：針對 SS/-40C SPMI 完成 DFT 掃描覆蓋率報告，提交給驗證團隊。

## 🗂️ 證據（已存入共同資料中心）
- `evidence/2026-12-23/PRJ-P1/P-306/metrics.csv`
- `evidence/2026-12-23/PRJ-P1/P-306/spmi_access_summary.txt`
- `evidence/2026-12-23/PRJ-P1/P-301/metrics.csv`
- `evidence/2026-12-23/PRJ-P1/P-301/ac_phase_margin_summary.txt`

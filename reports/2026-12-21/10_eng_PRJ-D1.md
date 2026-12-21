# 🛠️ 工程師 EOD 回報 — PRJ-D1 · 吳宜庭 (Ting Wu) — 2026-12-21（週一）
**Digital Design / Implementation Engineer（RTL-to-GDS，6 年）**｜VPU-CORE — 視訊編解碼子系統（H.265/AV1，hard macro hardening）

> 數字來源圖例：🧪 = 本次真的執行了 ngspice / Python（可信、可重現；ngspice 為無 PDK 的 behavioral sanity check）｜🎭 = 工程師角色扮演的合理推估（模擬 Spectre/PrimeTime/Calibre 等結果，**非真實 EDA 輸出**）｜📎 = kickoff 基準值

## 摘要
完成 CDC/RDC waiver 清理並提升 functional coverage 至門檻；仍有少量 CDC 需 Owner 簽核。

**工時**：debug 3h｜design 4h｜doc 1h｜meeting 0.5h｜sim_wait 1h｜合計 9.5h

## 進度總覽
| Task | 狀態 | 進度（今日） | 到期 |
|---|---|---|---|

> ⚠️ **系統把關（進度/狀態被程式修正）**
> - 忽略未知任務 D-202_CDC_cleanup
> - 忽略未知任務 D-201_coverage_improve

---
## 🚧 Blockers（已登錄問題追蹤）
| Issue | 問題 | 影響 | 需要誰 | Workaround | 需要時間 |
|---|---|---|---|---|---|
| I-D1-01 | license 排隊 | 可能延遲後續 PnR timing 收斂 | CAD_Team | 使用本地備份 license | 2026-12-23 |

## 需要主管決策
- 確認是否允許使用臨時 license 以避免 I-D1-01 影響後續迭代

## 風險
- License 排隊若未解決，可能影響後續 timing 收斂的多次迭代

## 對主管的請求
- 請批准使用臨時 license 或加速 CAD_Team 處理 I-D1-01

## ETA 信心
| Task | Due | 信心 | 說明 |
|---|---|---|---|
| D-202_CDC_cleanup | 2026-12-23 | 70% | 預估在 RTL freeze 前完成所有 CDC waiver 與 coverage 目標 |

## 明日計畫
- **D-202_CDC_cleanup**：完成剩餘 2 個 functional coverage 欠缺的 test vector，並進行 final regression; 針對 CDC waiver 完成正式報告與簽核文件。
- **Timing_Closure**：開始 pre‑route timing analysis，確保 WNS >= 0.

## 🗂️ 證據（已存入共同資料中心）
- `evidence/2026-12-21/PRJ-D1/D-202_CDC_cleanup/metrics.csv`
- `evidence/2026-12-21/PRJ-D1/D-202_CDC_cleanup/waiver_commands.tcl`
- `evidence/2026-12-21/PRJ-D1/D-201_coverage_improve/metrics.csv`
- `evidence/2026-12-21/PRJ-D1/D-201_coverage_improve/add_test_vector.tcl`

# 🛠️ 工程師 EOD 回報 — PRJ-R1 · 劉雅婷 (Tina Liu) — 2026-12-16（週三）
**RFIC Design Engineer（4 年）**｜NR-TRX-N77 — Sub-6GHz 5G NR 收發機（n77/n78: 3.3–4.2GHz）RX Front-end + Fractional-N PLL + TX

> 數字來源圖例：🧪 = 本次真的執行了 ngspice / Python（可信、可重現；ngspice 為無 PDK 的 behavioral sanity check）｜🎭 = 工程師角色扮演的合理推估（模擬 Spectre/PrimeTime/Calibre 等結果，**非真實 EDA 輸出**）｜📎 = kickoff 基準值

## 摘要
Completed P0 EM co-simulation for LNA/VCO/PLL across required corners, gathered NF, PN, and EVM metrics. Submitted logs. Blocker remains license queue (I-R1-01).

**工時**：debug 2h｜design 3h｜doc 1h｜meeting 0.5h｜sim_wait 1.5h｜合計 8.0h

## 進度總覽
| Task | 狀態 | 進度（今日） | 到期 |
|---|---|---|---|

> ⚠️ **系統把關（進度/狀態被程式修正）**
> - 忽略未知任務 task_emco_signoff

---
## 🚧 Blockers（已登錄問題追蹤）
| Issue | 問題 | 影響 | 需要誰 | Workaround | 需要時間 |
|---|---|---|---|---|---|
| I-R1-01 | License queue for EMX/Calibre | License queue prevents additional EM extraction for upcoming layout updates. | CAD team | Proceed with current EM data; limit further EM runs until license freed. | 2026-12-17 |

## 需要主管決策
- Approve LNA resistor reduction (10 Ω) and VCO varactor area increase (5%).

## 風險
- If SS NF cannot be brought <1.1 dB, system NF budget may be exceeded, impacting link margin.

## 對主管的請求
- Confirm if NF budget margin can tolerate +0.1 dB at -40C after proposed changes.

## 明日計畫
- **task_emco_signoff**：Implement LNA resistor reduction and VCO varactor size increase; re‑run EM‑co‑simulation for SS corner only to verify NF and PN improvements.
- **I-R1-01**：Coordinate with CAD team to expedite license release for next EM extraction cycle.

## 🗂️ 證據（已存入共同資料中心）
- `evidence/2026-12-16/PRJ-R1/task_emco_signoff/metrics.csv`
- `evidence/2026-12-16/PRJ-R1/task_emco_signoff/emco_job.sh`

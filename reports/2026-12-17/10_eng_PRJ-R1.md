# 🛠️ 工程師 EOD 回報 — PRJ-R1 · 劉雅婷 (Tina Liu) — 2026-12-17（週四）
**RFIC Design Engineer（4 年）**｜NR-TRX-N77 — Sub-6GHz 5G NR 收發機（n77/n78: 3.3–4.2GHz）RX Front-end + Fractional-N PLL + TX

> 數字來源圖例：🧪 = 本次真的執行了 ngspice / Python（可信、可重現；ngspice 為無 PDK 的 behavioral sanity check）｜🎭 = 工程師角色扮演的合理推估（模擬 Spectre/PrimeTime/Calibre 等結果，**非真實 EDA 輸出**）｜📎 = kickoff 基準值

## 摘要
VCO PN still ~4 dB above target; LNA NF cannot tolerate +0.1 dB margin, risk remains.

**工時**：debug 2h｜design 3h｜doc 1h｜meeting 0.5h｜sim_wait 0.5h｜合計 7.0h

## 進度總覽
| Task | 狀態 | 進度（今日） | 到期 |
|---|---|---|---|

> ⚠️ **系統把關（進度/狀態被程式修正）**
> - 忽略未知任務 VCO-P0
> - 忽略未知任務 LNA-P0

---
## 🚧 Blockers（已登錄問題追蹤）
| Issue | 問題 | 影響 | 需要誰 | Workaround | 需要時間 |
|---|---|---|---|---|---|
| I-R1-01 | License queue for EMX/Calibre | EMX/Calibre license queue blocks further EM extraction for updated layout. | CAD team | Proceed with behavioral sims and design tweaks; postpone full EM signoff. | 2026-12-18 |

## 需要主管決策
- Confirm if system NF budget can absorb +0.1 dB NF increase at -40C.
- Approve additional layout iteration for VCO Q improvement.

## 風險
- VCO PN may still miss target if Q improvement limited by metal density rules.
- LNA NF margin zero; any process variation could cause failure.

## 對主管的請求
- If VCO PN cannot meet -121.38 dBc/Hz after Q boost, consider relaxing PN spec by 2 dB to preserve schedule.

## ETA 信心
| Task | Due | 信心 | 說明 |
|---|---|---|---|
| VCO-P0 | 2027-01-10 | 70% | If VCO Q increase succeeds, PN spec reachable; LNA NF still marginal, may need extra bias. |
| LNA-P0 | 2027-01-05 | 80% | LNA gain/match tweaks likely meet spec within two layout iterations. |

## 明日計畫
- **VCO-P0**：Implement VCO tank geometry change in layout; run EM extraction once license cleared.
- **LNA-P0**：Apply LNA source resistor and shunt cap tweaks; run post-layout Monte Carlo NF simulation.

## 🗂️ 證據（已存入共同資料中心）
- `evidence/2026-12-17/PRJ-R1/VCO-P0/metrics.csv`
- `evidence/2026-12-17/PRJ-R1/VCO-P0/vco_behavioral.sp`
- `evidence/2026-12-17/PRJ-R1/LNA-P0/metrics.csv`
- `evidence/2026-12-17/PRJ-R1/LNA-P0/lna_nf_summary.txt`
- `evidence/2026-12-17/PRJ-R1/tool1_python_calc.py`
- `evidence/2026-12-17/PRJ-R1/tool1_python_calc.out.txt`

## 🧪 真實工具執行紀錄
<details><summary><b>python_calc</b> — ok=True — Check NF budget tolerance</summary>

```python
current_nf = 2.1038
add = 0.1
new_nf = current_nf + add
margin = 2.0 - new_nf
print('new_nf', new_nf)
print('margin', margin)
```
**結果**
```
new_nf 2.2038
margin -0.2038000000000002

```
</details>

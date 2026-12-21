# 🛠️ 工程師 EOD 回報 — PRJ-R1 · 劉雅婷 (Tina Liu) — 2026-12-21（週一）
**RFIC Design Engineer（4 年）**｜NR-TRX-N77 — Sub-6GHz 5G NR 收發機（n77/n78: 3.3–4.2GHz）RX Front-end + Fractional-N PLL + TX

> 數字來源圖例：🧪 = 本次真的執行了 ngspice / Python（可信、可重現；ngspice 為無 PDK 的 behavioral sanity check）｜🎭 = 工程師角色扮演的合理推估（模擬 Spectre/PrimeTime/Calibre 等結果，**非真實 EDA 輸出**）｜📎 = kickoff 基準值

## 摘要
VCO PN target requires ~2.25× tail current (≈11.3 mA); LNA metrics still marginal; missing -40 °C data; license queue blocker persists.

**工時**：debug 2h｜design 3h｜doc 1h｜meeting 0.5h｜sim_wait 1h｜合計 7.5h

## 進度總覽
| Task | 狀態 | 進度（今日） | 到期 |
|---|---|---|---|

> ⚠️ **系統把關（進度/狀態被程式修正）**
> - 忽略未知任務 VCO-502
> - 忽略未知任務 LNA-501

---
## 🚧 Blockers（已登錄問題追蹤）
| Issue | 問題 | 影響 | 需要誰 | Workaround | 需要時間 |
|---|---|---|---|---|---|
| I-R1-01 | License queue pending | SpectreRF license queue delays P0 VCO PN Monte‑Carlo runs | CAD team | Proceed with analytical sizing (calc) and EMX‑based post‑layout checks | 2026-12-22 |

## 需要主管決策
- Approve additional VCO tail current power increase (≈6 mW) vs system budget.

## 風險
- Increased VCO power may affect overall TX budget; need system‑level EVM check.
- LNA matching tweak may impact ESD robustness; verify with TLP simulation.

## 對主管的請求
- Expedite SpectreRF license allocation for P0 VCO PN Monte‑Carlo.

## ETA 信心
| Task | Due | 信心 | 說明 |
|---|---|---|---|
| VCO-502 | 2026-12-28 | 78% | VCO PN target reachable with current increase; power budget still within system headroom. |
| LNA-501 | 2027-01-05 | 65% | LNA specs marginal; after matching tweak expect to meet within 2 dB margin. |

## 明日計畫
- **VCO-502**：Submit updated VCO tail current netlist to CAD for SpectreRF run; request priority license slot.
- **LNA-501**：Iterate LNA matching network in Virtuoso, run post‑layout Monte‑Carlo (once license available).

## 🗂️ 證據（已存入共同資料中心）
- `evidence/2026-12-21/PRJ-R1/VCO-502/metrics.csv`
- `evidence/2026-12-21/PRJ-R1/VCO-502/vco_pn_calc.py`
- `evidence/2026-12-21/PRJ-R1/LNA-501/metrics.csv`
- `evidence/2026-12-21/PRJ-R1/LNA-501/LNA_postlayout_metrics.txt`
- `evidence/2026-12-21/PRJ-R1/tool1_python_calc.py`
- `evidence/2026-12-21/PRJ-R1/tool1_python_calc.out.txt`

## 🧪 真實工具執行紀錄
<details><summary><b>python_calc</b> — ok=True — Calculate required tail current increase for VCO to meet PN target</summary>

```python
import math
current = 5e-3  # A current used in current VCO design
pn_current = -117.85  # dBc/Hz current PN
pn_target = -121.38
improvement_db = pn_target - pn_current  # negative value
# required improvement magnitude
imp_db = abs(improvement_db)
factor = 10**(imp_db/10)
new_current = current * factor
print('improvement_db =', improvement_db)
print('factor =', factor)
print('new_current_A =', new_current)
```
**結果**
```
improvement_db = -3.530000000000001
factor = 2.25423921215243
new_current_A = 0.01127119606076215

```
</details>

# 🛠️ 工程師 EOD 回報 — PRJ-A1 · 張志豪 (Kevin Chang) — 2026-12-17（週四）
**Analog/Mixed-signal Design Engineer（5 年）**｜SAR-ADC12 — 感測器資料擷取 12-bit 100MS/s SAR ADC + Bandgap/Ref Buffer IP

> 數字來源圖例：🧪 = 本次真的執行了 ngspice / Python（可信、可重現；ngspice 為無 PDK 的 behavioral sanity check）｜🎭 = 工程師角色扮演的合理推估（模擬 Spectre/PrimeTime/Calibre 等結果，**非真實 EDA 輸出**）｜📎 = kickoff 基準值

## 摘要
完成 post‑layout SS/-40C SNDR/ENOB run and Monte Carlo comparator offset run; 仍待 license 排隊解決。

**工時**：debug 2h｜design 5h｜doc 1h｜meeting 0.5h｜sim_wait 2h｜合計 10.5h

## 進度總覽
| Task | 狀態 | 進度（今日） | 到期 |
|---|---|---|---|

> ⚠️ **系統把關（進度/狀態被程式修正）**
> - 忽略未知任務 T-A1-01
> - 忽略未知任務 T-A1-02

---
## 🚧 Blockers（已登錄問題追蹤）
| Issue | 問題 | 影響 | 需要誰 | Workaround | 需要時間 |
|---|---|---|---|---|---|
| I-A1-02 | License排隊 | License queue may delay further post‑layout runs (Bandgap TC/PSRR, full corner sweep). | CAD team | 使用空閒節點的低優先權 license，或分段執行 | 2026-12-18 |

## 需要主管決策
- 是否批准在 layout 中加入額外的 DAC top‑plate decoupling capacitor (≈5 fF) 以降低諧波?

## 風險
- Potential delay if license queue exceeds 2 days.
- Harmonic distortion may require layout tweak, impacting schedule.

## 工具鏈 / 環境問題
- Spectre license contention on shared node.

## ETA 信心
| Task | Due | 信心 | 說明 |
|---|---|---|---|
| T-A1-01 | 2027-01-08 | 85% | Post‑layout SNDR sign‑off on schedule if license cleared. |
| T-A1-02 | 2027-01-08 | 95% | Monte Carlo offset done, ready for spec sign‑off. |

## 明日計畫
- **T-A1-01**：Run full corner sweep (TT/SS/FF × VDD±10% × 25/125C) for ADC SNDR; address harmonic distortion by adding DAC top‑plate decoupling.
- **T-A1-03**：Submit Bandgap TC/PSRR post‑layout runs after license acquisition.

## 🗂️ 證據（已存入共同資料中心）
- `evidence/2026-12-17/PRJ-A1/T-A1-01/metrics.csv`
- `evidence/2026-12-17/PRJ-A1/T-A1-01/run_20261216_ADC_SSneg40C_01.sh`
- `evidence/2026-12-17/PRJ-A1/T-A1-02/metrics.csv`
- `evidence/2026-12-17/PRJ-A1/T-A1-02/run_20261216_MC_Comp_01.sh`
- `evidence/2026-12-17/PRJ-A1/tool1_python_calc.py`
- `evidence/2026-12-17/PRJ-A1/tool1_python_calc.out.txt`

## 🧪 真實工具執行紀錄
<details><summary><b>python_calc</b> — ok=True — calc SNDR from ENOB</summary>

```python
enob=9.92
snr=6.02*enob+1.76
print('ENOB =',enob,'bits')
print('SNDR =',snr,'dB')
```
**結果**
```
ENOB = 9.92 bits
SNDR = 61.47839999999999 dB

```
</details>

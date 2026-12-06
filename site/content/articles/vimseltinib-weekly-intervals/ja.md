ビムセルチニブの米国添付文書は週2回投与、投与間隔72時間以上と記載している。報告された消失半減期は約6日である ([1](#ref-1))。一週間の総量を固定し、投与間隔によって濃度の振れ幅がどう変わるかを計算した。

## 同じ週間総量を三通りに配分する

単一コンパートメントで、投与直後の濃度増分は用量に比例し、その後は半減期6日で指数的に減衰するとした。各投与の寄与を足し、定常状態での1週間を比較した。等量を週2回投与する3日・4日間隔を基準とし、等間隔の3.5日・3.5日と、同じ週間総量を週1回にまとめる仮想条件を置いた。線形モデルで週総量とクリアランスを固定したため、1週間の平均濃度は3条件で等しい。

**表1. 半減期6日の定常状態における週間ピークとトラフ。**

| Gaps between doses | Peak / weekly mean | Trough / weekly mean |
| --- | ---: | ---: |
| 3 and 4 days | 1.245 | 0.784 |
| 3.5 and 3.5 days | 1.216 | 0.811 |
| 7 days | 1.458 | 0.650 |

表1で3日と4日の間隔を交互に置くと、毎週のピークは3日間隔の直後、トラフは4日間隔の終わりに位置する。週1回にまとめた仮想条件では、3日・4日間隔に比べ、ピークは約17%高く、トラフは約17%低かった。

## 試験が検証した比較

MOTION第3相では、症候性腱滑膜巨細胞腫に対する週2回投与をプラセボと比較した ([2](#ref-2))。試験で許容された最短間隔は24時間で、現在の米国添付文書の72時間とは異なる。表1の週1回条件は仮想で、MOTIONの比較群には含まれなかった。吸収に要する時間や患者間のばらつきはモデルに含まず、どの濃度が効果や有害事象を左右するかも計算からは分からない。

## 再現用資料

[計算コードと集計結果](shared/vimseltinib-weekly-intervals/vimseltinib-weekly-intervals.zip)。半減期4日と8日の感度も収録する。

## 参照

1. <a id="ref-1"></a>U.S. Food and Drug Administration. (2026, June). *ROMVIMZA prescribing information* [Package insert]. [https://www.accessdata.fda.gov/drugsatfda_docs/label/2026/219304s002lbl.pdf#page=2](https://www.accessdata.fda.gov/drugsatfda_docs/label/2026/219304s002lbl.pdf#page=2) [Dosage; [Pharmacokinetics](https://www.accessdata.fda.gov/drugsatfda_docs/label/2026/219304s002lbl.pdf#page=10).]
2. <a id="ref-2"></a>Gelderblom, H., Bhadri, V., Stacchiotti, S., Bauer, S., Wagner, A. J., van de Sande, M., Bernthal, N. M., López Pousa, A., Razak, A. A., Italiano, A., Ahmed, M., Le Cesne, A., Tinoco, G., Boye, K., Martín-Broto, J., Palmerini, E., Tafuto, S., Pratap, S., Powers, B. C., . . . Ravi, V. (2024). Vimseltinib versus placebo for tenosynovial giant cell tumour (MOTION): A multicentre, randomised, double-blind, placebo-controlled, phase 3 trial. *The Lancet*, *403*(10445), 2709–2719. [https://doi.org/10.1016/S0140-6736%2824%2900885-7](https://doi.org/10.1016/S0140-6736%2824%2900885-7)

2026年のVirtual Cell Challengeでは、試験用の3細胞株について、未処理の対照細胞から摂動後の発現を予測した。優勝したBioInsight AI Labの総合スコアは0.4399だった。評価の基準点と、総合値の内訳を主催者の報告で確認した ([1](#ref-1))。

## 基準点は細胞株の平均応答と実測データの分割

各指標は細胞株ごとに、摂動間の平均応答を予測する基準を0とし、実測細胞を無作為に二分する操作を5回繰り返した平均を1とするように尺度を設定した。1は実測データを分割した場合の参照値であり、新たな独立実験での成績を測った値ではない。平均二乗誤差（MSE）のスコアは0〜1に制限される。他の指標では基準0を下回る場合や、参照値1を上回る場合がある。総合値は6指標と3細胞株のスコアの単純平均である ([1](#ref-1))。

## 総合値の内訳

表の各値は3細胞株の平均である。

| Metric | Score |
| --- | ---: |
| Perturbation discrimination (PDS) | 0.8313 |
| Mean squared error (MSE) | 0.6842 |
| Normalized mean absolute error (NMAE) | 0.4399 |
| FIDELITY | 0.1908 |
| REACH | 0.4288 |
| JACCARD | 0.0642 |

優勝チームの公表値を平均すると、小数第4位で0.4399に一致する。摂動応答を他の摂動から見分けるPDSと、発現が有意に変化した遺伝子集合の重なりを調べるJACCARDの差は0.7671だった。両者の尺度はそれぞれの基準点で調整されているため、この差は正解率の差ではない。総合値は最終順位を比べるには使えるが、どの用途に予測を使えるかを判断するには、用途に対応する指標と細胞株を確認する必要がある ([1](#ref-1))。

## データとコードの公開状況

[再計算用コード](shared/vcc-replicate-score/companion.zip)を展開し、`python analysis.py` を実行する。主催者が示した丸め後の集計値を用いて平均と差を計算する。細胞ごとの生データを用いた評価は行っていない。

## 参照

1. <a id="ref-1"></a> Arc Institute. (2026, November 19). *Virtual Cell Challenge 2026: Winners and wrap-up*. [https://arcinstitute.org/news/virtual-cell-challenge-2026-wrap-up#results](https://arcinstitute.org/news/virtual-cell-challenge-2026-wrap-up#results) [Scoring and results.]

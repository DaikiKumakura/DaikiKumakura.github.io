無作為化試験で共変量を調整すると、効果の点推定と精度がどちらも変わり得る。International Stroke Trial（IST）では、アスピリン割付の条件付きオッズ比が0.938、同じモデルから標準化した周辺オッズ比が0.948だった。どちらの数字が変わったかを見るには、推定対象を先に揃える必要がある。

## 同じ集団で三つの推定値を作る

ISTはアスピリンとヘパリンの要因無作為化試験である ([1](#ref-1))。公開訂正版19,435人から、6か月死亡と生存時の依存状態を評価でき、使用する共変量も記録された19,244人を選んだ。転帰不明は191人で、共変量欠測による追加除外は0人。アスピリン割付9,616人、割付なし9,628人を解析した。6か月フォローアップに記録された死亡または依存を1とした。厳密な180日転帰は作成していない。治療変数はアスピリンの無作為割付とした ([2](#ref-2))。

未調整と、年齢・割付時の意識状態・ヘパリン割付を含むロジスティック回帰を当てはめた。ヘパリンのパイロット区分Hは変数表に従い中用量区分Mとまとめた。条件付きオッズ比は調整回帰のアスピリン係数を指数化した。周辺推定では各参加者の共変量をそのままに、全員をアスピリン割付ありとした予測となしとした予測を作り、それぞれ平均した。得た二つのリスクから周辺オッズ比とリスク差を求めた。区間は観測した共変量分布を固定したモデルベースのデルタ法による。

## 調整後に変わる量と保たれる量

表1．6か月フォローアップ記録での死亡または依存。リスク差の向きはアスピリン割付ありからなしを引いた値。

| Estimator | Odds ratio | 95% interval | Risk difference (percentage points) | 95% interval (points) |
| --- | ---: | ---: | ---: | ---: |
| Unadjusted marginal | 0.948 | 0.894–1.005 | −1.25 | −2.62 to 0.11 |
| Adjusted standardized marginal | 0.948 | 0.899–1.0003 | −1.24 | −2.49 to 0.006 |
| Adjusted conditional | 0.938 | — | — | — |

表1の同じ周辺指標では、未調整と調整で点推定はほとんど動かなかった。リスク差の区間幅は約2.73ポイントから約2.50ポイントに縮んだ。条件付きオッズ比と周辺オッズ比の違いにはオッズ比の非可縮約性が関わる。予後因子で層別したオッズを比べる操作と、同じ集団の平均リスクからオッズを作る操作は一般には一致しない。ここで見た違いだけから、割付に交絡があったとは判断できない。

原著の予後調整とは方法が異なる。完全例選択により、割付時の比較可能性は保証されなくなる。回帰モデルの指定も結果に影響し得る。区間の精度比較はこの試験とモデルに限る。今日の患者への適用を検証した解析ではない。

## データとコードの公開状況

[公開データ版2](https://doi.org/10.7488/ds/104)から `IST_corrected.csv` を取得し、`Rscript analysis.R IST_corrected.csv` で再実行できる。[再実行用ZIP](shared/ist-covariate-adjustment/ist-covariate-adjustment.zip)にコードと集計を収録した。

## 参照

<span id="ref-1"></span>1. (1997). The International Stroke Trial (IST): A randomised trial of aspirin, subcutaneous heparin, both, or neither among 19 435 patients with acute ischaemic stroke. *The Lancet*, *349*(9065), 1569–1581. [https://doi.org/10.1016/S0140-6736(97)04011-7](https://doi.org/10.1016/S0140-6736%2897%2904011-7) 04011-7)

<span id="ref-2"></span>2. Sandercock, P., Niewada, M., & Czlonkowska, A. (2011). *International stroke trial database (version 2)* [Data set]. University of Edinburgh. Department of Clinical Neurosciences. [https://doi.org/10.7488/ds/104](https://doi.org/10.7488/ds/104)

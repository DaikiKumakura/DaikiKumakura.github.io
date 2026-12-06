陽性が少ない集団では、同じ順位づけでも陽性判定の中に陰性が占める割合が変わる。この影響を、平均適合率（AP）とROC曲線下面積（AUROC）で比べる。クラス不均衡下では、適合率–再現率曲線を使った指標の解釈が、陽性率やROC曲線の形に依存する ([1](#ref-1))。

## 細胞画像の特徴を固定し陽性率だけを変える

Wisconsin Diagnostic Breast Cancerの公開データ569件（悪性212、良性357）を使用した。スコアには細胞核の平均半径をそのまま用い、大きいほど悪性寄りと順位づけた ([2](#ref-2))。モデルの学習は行っていない。陽性群と陰性群それぞれのスコア分布を固定し、陽性率だけを重みで変えた。しきい値ごとの適合率は、陽性率×真陽性率を、陽性率×真陽性率と陰性率×偽陽性率の合計で割った値である。APは、しきい値を下げたときの再現率の増分で適合率を重みづけした和とした。

**表1. クラス内の分布を固定し陽性率を変えた結果。**

| Positive prevalence | AUROC | Average precision | AP / prevalence |
| ---: | ---: | ---: | ---: |
| 0.1% | 0.938 | 0.482 | 482.10 |
| 1% | 0.938 | 0.593 | 59.27 |
| 10% | 0.938 | 0.802 | 8.02 |
| 37.3% | 0.938 | 0.923 | 2.48 |
| 50% | 0.938 | 0.948 | 1.90 |

表1では、陽性率を1%から10%に上げるとAPは0.593から0.802へ上がり、AUROCは一定だった。無情報スコアの母集団での適合率にあたる陽性率でAPを割っても、59.27から8.02へ動いた。APを陽性率で割る操作は、無作為順位からの倍率を示すが、陽性率の影響を取り除くものではない。異なる順位づけを比べるなら、同じ陽性率へ標準化したAPのほか、その集団で重要なしきい値の成績も確認できる。

低い陽性率でもこの例のAPが高めに残る一因は、悪性212件のうち97件が良性の観測最大値を上回ることだ。この部分だけでAPに97/212（約0.458）を加える。357件の陰性から得た結果を、真の偽陽性率がゼロである証拠とみなすことはできない。重み付けで陽性率を変えた仮想比較は、実際の診療集団での検証と異なる。集団が変わってクラス内のスコア分布も変われば、AUROCも動き得る。

## 再現用資料

[コードと結果](shared/average-precision-prevalence/average-precision-prevalence.zip)。学習をせず、公開データ ([2](#ref-2)) のスコアと分類ラベルを入力する。UCIのZIPをダウンロードし、抽出せずに python analysis.py uci.zip を実行する。

## 参照

1. <a id="ref-1"></a>McDermott, M., Zhang, H., Hansen, L., Angelotti, G., & Gallifant, J. (2024). A closer look at AUROC and AUPRC under class imbalance. In *Advances in Neural Information Processing Systems 37* (pp. 44102–44163). Neural Information Processing Systems Foundation, Inc. (NeurIPS). [https://doi.org/10.52202/079017-1400](https://doi.org/10.52202/079017-1400)
2. <a id="ref-2"></a>William Wolberg, O. M. (1993). *Breast cancer wisconsin (diagnostic)* [Data set]. UCI Machine Learning Repository. [https://doi.org/10.24432/C5DW2B](https://doi.org/10.24432/C5DW2B)

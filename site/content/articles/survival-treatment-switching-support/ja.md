AURA3では対照治療を受けた136人のうち99人がオシメルチニブへ切り替えた。原著の試験では進行後に切替可能だった ([1](#ref-1))。切替が多いとき、切替がなかった場合の生存推定を左右するのは、割合に加え、どの予後層に未切替例が残っているかである。

## 同じ割合で予後層の内訳を変える

合成対照群140人を2つの予後層に等確率で割り当て、切替前の死亡ハザードを月あたり0.025と0.075とした。6か月時点の生存者のうち期待値で73%が切り替わるように、層別の確率を設定し、各予後層の中では生存者の切替を独立に割り当てた。73%は原著の実投与者分母の割合を目安とした合成ランドマークの条件であり、原著の切替時刻や分母を再現した値ではない。切替後ハザードに0.60または1.00を掛けた。

36か月の制限平均生存時間（RMST）を、切替を含む観測時間の平均と、切替なしを推定する逆確率重み付けで比較した。後者では6か月までの生存時間を全員から取り、以後は未切替者の生存時間に既知の層別未切替確率の逆数を掛けた。参加者別の寄与から正規近似95%区間を計算し、未切替者の重みに対して実効標本数を求めた。

## 未切替例の偏りと推定精度

表1．各設定2,400反復。RMSTと標準偏差は月。被覆率は切替なしの真値18.09か月に対する値。

| Remain unswitched at month 6, low/high risk | Post-switch hazard multiplier | Observed RMST | Weighted RMST | Empirical SD of weighted RMST | 95% coverage | Mean effective n |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| 27% / 27% | 0.60 | 20.10 | 18.00 | 2.67 | 93.7% | 28.2 |
| 45.5% / 2% | 0.60 | 20.24 | 18.20 | 5.33 | 75.0% | 13.6 |
| 45.5% / 2% | 1.00 | 18.09 | 18.17 | 5.52 | 74.9% | 14.1 |

表1では、切替後の効果を同じに保っても、高リスク層で未切替例がほとんどいない場合、重み付き推定値の標準偏差は約2倍になり、区間の被覆率は75.0%に下がった。切替に効果がない設定でも被覆率は74.9%だった。高リスク層の未切替例が0人の試験は、合成設定で40.8%と計算できる。平均推定値の真値への近さと、個々の試験から得る区間の精度は異なる。

切替確率を既知とした場合でも、少数の未切替例に情報が集中すると、通常の正規近似には限界がある。実試験では予後因子の測定と切替過程の推定も必要になる。この計算はAURA3の切替調整効果を再推定していない。

## データとコードの公開状況

入力は合成。標準ライブラリで `python analysis.py` を実行する。[再実行用ZIP](shared/survival-treatment-switching-support/survival-treatment-switching-support.zip)にコード、乱数シード710–712、集計を収録した。

## 参照

<span id="ref-1"></span>1. Papadimitrakopoulou, V., Mok, T., Han, J.-Y., Ahn, M.-J., Delmonte, A., Ramalingam, S., Kim, S., Shepherd, F., Laskin, J., He, Y., Akamatsu, H., Theelen, W., Su, W.-C., John, T., Sebastian, M., Mann, H., Miranda, M., Laus, G., Rukazenkov, Y., & Wu, Y.-L. (2020). Osimertinib versus platinum–pemetrexed for patients with EGFR T790M advanced NSCLC and progression on a prior EGFR-tyrosine kinase inhibitor: AURA3 overall survival analysis. *Annals of Oncology*, *31*(11), 1536–1544. [https://doi.org/10.1016/j.annonc.2020.08.2100](https://doi.org/10.1016/j.annonc.2020.08.2100)

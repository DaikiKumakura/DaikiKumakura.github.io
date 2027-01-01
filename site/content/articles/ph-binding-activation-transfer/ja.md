[English](ph-binding-activation-transfer-en.html)

酸性条件でCD3に結合しやすい抗体を作れば、酸性条件でT細胞を活性化する抗体になるだろうか。結合のpH選択性と活性化のpH選択性が一致しないことは、原著ですでに報告されている。本記事ではその差を新しい発見として扱わず、親抗体で校正した単純な変換式が改変抗体の活性化\(\mathrm{EC}_{50}\)をどこまで予測できるかを計算した。

中性条件のQ90LEでは、予測\(\mathrm{EC}_{50}\)は公表値の約59倍と46倍になった。結合データを加えても、改変による差を一切予測しない基準法より、全条件の対数誤差は小さくならなかった。

## 同じ抗体形式でも測定系は異なる

対象は2026年4月公開のpH応答性anti-CD3抗体研究のFigure 10である。親抗体40G5cと改変体Q90LE・T89LDを、同じ二価IgG形式で比較している。結合はJurkat細胞の平均蛍光強度、活性化は二つのドナー由来の初代T細胞における48時間後のCD4陽性細胞のCD69発現である。図の記号は各条件を二重測定した平均値で、T細胞の提供者は2人だった（[La Sala et al., 2026, Figure 10](https://pmc.ncbi.nlm.nih.gov/articles/PMC13128029/#f0010)）。

| Antibody | Binding \(\mathrm{EC}_{50}\), pH 6.5 | Binding \(\mathrm{EC}_{50}\), pH 7.4 | Activation \(\mathrm{EC}_{50}\), pH 6.5 (D1/D2) | Activation \(\mathrm{EC}_{50}\), pH 7.4 (D1/D2) |
| --- | ---: | ---: | ---: | ---: |
| Parental | 0.078 | 0.106 | 6.31 / 7.03 | 10.42 / 8.15 |
| Q90LE | 0.17 | 136.64 | 20.07 / 17.82 | 227.82 / 230.85 |
| T89LD | 1.96 | 103.74 | 33.94 / 30.82 | 300.19 / 230.65 |

単位はnM。原図内の数値表を転記した。これらは原著が濃度反応曲線から推定した\(\mathrm{EC}_{50}\)で、今回生データから推定し直した値ではない。

結合アッセイは溶液中の抗体とJurkat細胞を4℃で反応させている。一方、活性化アッセイでは抗体をプレートにコートして洗浄した後、T細胞を培養する。活性化\(\mathrm{EC}_{50}\)の横軸はコート時の抗体濃度であり、培養中の遊離薬物濃度ではない。この違いを無視して二つの\(\mathrm{EC}_{50}\)を同じ機序パラメータとして結び付けることはできない（[原著のBinding assay on Jurkat cellsとPrimary T cell activation assay](https://pmc.ncbi.nlm.nih.gov/articles/PMC13128029/)）。

親抗体における結合と活性化の倍率関係を、そのまま改変体に適用できるかを調べた。用途は、この抗体モジュールの評価系間の予測可能性を調べることに限定する。腫瘍標的とCD3を架橋する完成したTCEの薬効や、安全な投与濃度を予測するものではない。

## 親抗体だけで変換係数を決める

ドナー\(d\)、pH条件\(h\)について、親抗体の結合\(\mathrm{EC}_{50}\)を\(B_{0h}\)、活性化\(\mathrm{EC}_{50}\)を\(A_{0dh}\)とする。変換係数を

\[
r_{dh}=\frac{A_{0dh}}{B_{0h}}
\]

で校正し、改変体\(v\)の活性化\(\mathrm{EC}_{50}\)を

\[
\widehat A_{vdh}=r_{dh}B_{vh}
\]

と予測した。対数表示では、傾きを1に固定して切片だけを親抗体から決める式である。親抗体は条件ごとに1点なので、傾き自体をデータから推定したとは言わない。改変体の活性化\(\mathrm{EC}_{50}\)は係数の校正に使っていない。

比較対象は、結合測定を使わずに\(\widehat A_{vdh}=A_{0dh}\)とする親抗体のみの基準法である。どちらも、2ドナー×2改変体×2条件の8個の公表\(\mathrm{EC}_{50}\)要約値で評価した。独立した8人のデータではなく、公開後の遡及的な改変体外挿である。

## 中性条件での予測が外れた

![Figure 1. 親抗体から校正した活性化EC50予測と公表EC50](shared/ph-binding-activation-transfer/figures/transfer-prediction.svg)

| Donor | Variant and pH | Published activation \(\mathrm{EC}_{50}\) | Prediction from binding \(\mathrm{EC}_{50}\) | Predicted / published |
| --- | --- | ---: | ---: | ---: |
| D1 | Q90LE, 6.5 | 20.07 | 13.75 | 0.69 |
| D1 | Q90LE, 7.4 | 227.82 | 13,431.97 | 58.96 |
| D1 | T89LD, 6.5 | 33.94 | 158.56 | 4.67 |
| D1 | T89LD, 7.4 | 300.19 | 10,197.84 | 33.97 |
| D2 | Q90LE, 6.5 | 17.82 | 15.32 | 0.86 |
| D2 | Q90LE, 7.4 | 230.85 | 10,505.81 | 45.51 |
| D2 | T89LD, 6.5 | 30.82 | 176.65 | 5.73 |
| D2 | T89LD, 7.4 | 230.65 | 7,976.24 | 34.58 |

濃度の単位はnM。出力は`outputs/tables/heldout-variants.csv`。酸性条件のQ90LEは比較的近かったが、その関係を中性条件やT89LDへ一般化できなかった。特に、中性で弱くなる結合を親抗体と同じ倍率で活性化へ移すと、活性化に必要なコート濃度を大幅に過大予測した。

![Figure 2. 結合と活性化のpH選択性](shared/ph-binding-activation-transfer/figures/selectivity-transfer.svg)

選択性はpH 7.4の\(\mathrm{EC}_{50}\)をpH 6.5の\(\mathrm{EC}_{50}\)で割った比である。Q90LEでは、転記した結合\(\mathrm{EC}_{50}\)からの比は約804、親抗体で校正後の活性化比の予測はD1で約977、D2で約686だった。公表活性化\(\mathrm{EC}_{50}\)の比は約11.35と12.95である。

原著の結合fold change欄は789.83で、表示された0.17と136.64の比とは少し異なる。これは未表示の桁での計算が考えられるため、その欄を丸め済み\(\mathrm{EC}_{50}\)の比に黙って置き換えていない。本解析の再計算は表示\(\mathrm{EC}_{50}\)を入力としており、原著のfold欄は別に記録した。

## 結合を加えても基準法を上回らなかった

| Donor | Parent-calibrated binding-transfer log RMSE | Parent-only-baseline log RMSE |
| --- | ---: | ---: |
| D1 | 2.809 | 2.499 |
| D2 | 2.748 | 2.520 |

各ドナーの4個の改変体・pH要約値における\(\sqrt{\mathrm{mean}\{\log(\widehat A/A)^2\}}\)。出力は`outputs/tables/comparison.csv`。基準法も誤差が大きく、実用的な予測法として支持されたわけではない。

![Figure 3. 二つのドナーでの改変体予測誤差](shared/ph-binding-activation-transfer/figures/prediction-errors.svg)

表示値の最終桁の半分の幅で入力\(\mathrm{EC}_{50}\)を変えた2,000回のシナリオでは、中性Q90LEの予測/公表値はD1で58.65–59.26、D2で45.28–45.75だった。原著の推定不確実性やドナー間変動を表す信頼区間ではないが、表示桁の丸めだけでは予測の乖離を説明できなかった（`outputs/tables/rounding-sensitivity.csv`）。

D1の中性条件では、結合\(\mathrm{EC}_{50}\)はT89LDの方が低いのに、活性化\(\mathrm{EC}_{50}\)はQ90LEの方が低かった。D2の活性化\(\mathrm{EC}_{50}\)は230.85と230.65とほぼ同じで、その小差を明確な順位とは扱わない。また、\(\mathrm{EC}_{50}\)は各曲線自身の反応幅の中点であり、全抗体共通の絶対CD69陽性率を達成する濃度ではない。最大反応も異なるため、\(\mathrm{EC}_{50}\)の順位だけで実用的な活性化濃度や安全域を選ぶことはできない。

## この変換式で分からないこと

今回計算したのは、二価anti-CD3抗体の二つの測定系を単一倍率でつなぐ仮説である。原著がすでに指摘した結合と活性化の不一致を、未使用改変体の予測誤差として定量化した。Figure 11の一価形式や、pH 6.0でのSPR測定は混ぜていない。pHは6.5と7.4の2条件なので、その間の連続的なpH応答や活性化速度を推定していない。

実測の生データと\(\mathrm{EC}_{50}\)の推定誤差は公開表から取得できず、8要約値を用いて信頼区間を作り直すこともしていない。CD69発現はT細胞活性化の指標であって、腫瘍細胞傷害ではない。結合が弱いことから機能的な不活性を直接推定せず、測定系ごとの対応関係を検証する必要があるという範囲の結果である。

## 再実行資料

[解析コード・転記値・出力表](shared/ph-binding-activation-transfer/ph-binding-activation-transfer-analysis.zip)。`analysis/download_sources.py`で公開Figure 10を確認し、`analysis/run.py`で係数校正・未使用改変体の予測・図表作成を行う。`python -m unittest discover -s tests`で親抗体の再現と未使用結果の分離を検査する。原図は再配布せず、取得URLとSHA-256を記録した。

## 参照

La Sala G, Kroell KB, Pincha M, et al. Engineering of acidic pH-responsive anti-CD3 binding antibodies. *mAbs*. 2026;18(1):2658902. [doi:10.1080/19420862.2026.2658902](https://doi.org/10.1080/19420862.2026.2658902).

## Cite this article

Kumakura D. Can pH-selective binding predict primary T-cell activation? 2026. A parent-calibrated transfer benchmark using published \(\mathrm{EC}_{50}\) summaries.

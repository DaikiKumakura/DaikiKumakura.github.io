RASolute 302は、治療歴のある転移性膵管腺がん患者をダラキソンラシブ群と化学療法群に割り付けた第3相試験である ([1](#ref-1))。欧州の添付文書に掲載された2026年6月15日カットの事後更新解析では、全500人の全生存期間（OS）中央値は12.4か月と6.7か月だった ([2](#ref-2))。中央値は生存確率が初めて50%以下になる時点である。無作為化後の最初の12か月に限ると、平均生存時間にはどれだけ差があったのか。

## 公開図のベクトル座標を積分する

制限平均生存時間（RMST）は、無作為化から指定時点までの生存曲線の下面積である ([3](#ref-3))。主に12か月までを比較し、観察窓への依存を見るために6、9、15か月でも計算した。使用したのは欧州添付文書の[図1](https://ec.europa.eu/health/documents/community-register/2026/20261116171392/anx_171392_en.pdf#page=12)である。対応する同文書の[表4](https://ec.europa.eu/health/documents/community-register/2026/20261116171392/anx_171392_en.pdf#page=11)には、全体集団248人対252人の更新解析が掲載されている。2026年2月10日カットの主解析では中央値13.2か月対6.7か月であり、二つの解析時点を区別した ([2](#ref-2))。

PDFのベクトルをSVGに変換した。横軸0〜19か月と縦軸0〜1の目盛りから座標を変換し、打ち切り記号から分かれて描画されていた黒と灰色の階段曲線を抽出した。各水平区間の長さにその区間の生存確率を掛けて加算した。図から求めた中央値は12.419か月と6.702か月で、0.1か月に丸めると更新解析の報告値と一致した。

曲線から月ごとの生存確率だけを拾う場合も考えた。生存曲線は単調非増加なので、1か月区間の右端と左端の生存確率がそれぞれ区間面積の下限と上限を与える。各群の面積の範囲から群間差の範囲を計算した。

## 12か月の差は約2.2か月

12か月RMSTはダラキソンラシブ群9.31か月、化学療法群7.08か月であり、丸める前の値から求めた差は2.22か月だった。12か月時点の生存確率は、それぞれ図から約52%と約27%と読めた。中央値の差5.7か月は、生存確率50%を横切る時点の差を表す。RMST差2.22か月は、12か月の窓内で平均して生存していた時間の差を表す。

**表1.** RASolute 302更新解析の公開図から求めた制限平均生存時間（RMST）。差はダラキソンラシブ群から化学療法群を引いた値。月次境界は月ごとの値と単調性から得た範囲で、リスク集合の人数は原図に記載されたもの。

| Horizon (months) | Daraxonrasib RMST (months) | Chemotherapy RMST (months) | Difference (months) | Monthly-grid bounds for difference (months) | At risk (daraxonrasib / chemotherapy) |
| ---: | ---: | ---: | ---: | ---: | ---: |
| 6 | 5.42 | 4.75 | 0.67 | 0.35–1.01 | 193 / 133 |
| 9 | 7.56 | 6.11 | 1.45 | 0.98–1.95 | 149 / 80 |
| 12 | 9.31 | 7.08 | 2.22 | 1.64–2.84 | 76 / 35 |
| 15 | 10.67 | 7.91 | 2.77 | 2.12–3.48 | 16 / 10 |

月ごとの点だけを残すと、12か月RMST差の範囲は1.64〜2.84か月だった。これは図から使う情報を間引いたときの範囲であり、試験の推定値の標本変動を表す信頼区間とは意味が異なる。15か月では両群のリスク集合が16人と10人まで減っており、曲線の平坦部の先へ外挿せず、12か月の結果を中心に解釈した。

## データとコードの公開状況

[再現用ZIP](shared/ras-km-public-curve/companion.zip)に、図から抽出した座標とPythonコードを収録した。`python analysis.py` で表の計算を再現できる。元PDFからの座標抽出にはPopplerの `pdftocairo` を使う。元図は欧州添付文書で閲覧できる ([2](#ref-2))。

## 参照

1. <a id="ref-1"></a> O’Reilly, E. M., Wainberg, Z. A., Hendifar, A. E., Borad, M. J., Pietrantonio, F., Pant, S., Hammel, P., Cremolini, C., Manji, G. A., Oberstein, P. E., Garrido-Laguna, I., Springfeld, C., Azad, N. S., Ueno, M., Chui, S. Y., Zhang, Y., Patel, H., Lee, Y., Salman, Z., & Wolpin, B. M. (2026). Daraxonrasib or chemotherapy in previously treated metastatic pancreatic cancer. *New England Journal of Medicine*, *395*(4), 325–337. [https://doi.org/10.1056/NEJMoa2605555](https://doi.org/10.1056/NEJMoa2605555)
2. <a id="ref-2"></a> European Commission. (2026). *Rasonque: Annex I: Summary of product characteristics*. [https://ec.europa.eu/health/documents/community-register/2026/20261116171392/anx_171392_en.pdf#page=12](https://ec.europa.eu/health/documents/community-register/2026/20261116171392/anx_171392_en.pdf#page=12) [Section 5.1, Table 4 and Figure 1.]
3. <a id="ref-3"></a> Uno, H., Claggett, B., Tian, L., Inoue, E., Gallo, P., Miyata, T., Schrag, D., Takeuchi, M., Uyama, Y., Zhao, L., Skali, H., Solomon, S., Jacobus, S., Hughes, M., Packer, M., & Wei, L.-J. (2014). Moving beyond the hazard ratio in quantifying the between-group difference in survival analysis. *Journal of Clinical Oncology*, *32*(22), 2380–2385. [https://doi.org/10.1200/JCO.2014.55.2208](https://doi.org/10.1200/JCO.2014.55.2208)

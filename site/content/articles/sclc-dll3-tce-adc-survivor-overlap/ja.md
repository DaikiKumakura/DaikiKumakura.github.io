二つの薬の単剤で、同じ細胞集団の60%と50%が生き残ったとする。両方の単剤で生き残る細胞の割合は、同じ母集団を仮定しても10〜50%のどこにでもあり得る。生存率を掛けて30%とするには、無作為に選んだ同一細胞について、二つの潜在的な生存結果が独立という追加仮定が要る。

## 単剤の生存率から引ける境界

100個の仮想細胞を用意し、それぞれについて、同じ時点でT細胞エンゲージャー（TCE）の単剤下と抗体薬物複合体（ADC）の単剤下で生存するかを考える。各細胞の二つの生存状態は仮想的な対応であり、別々の実験群から測った周辺割合だけでは対応を観測できない。

TCEで生き残る集合をA、ADCで生き残る集合をBとする。両方に含まれる個数は、小さい方の集合の大きさ50を超えない。和集合が100を超えないため、共通部分には少なくとも\(60 + 50 - 100 = 10\)個が必要になる。以下の三つの対応は、どれも同じ単剤の生存率を再現する。

| Scenario | Both | TCE only | ADC only | Neither |
| --- | ---: | ---: | ---: | ---: |
| Minimum overlap | 10 | 50 | 40 | 0 |
| Independent survival | 30 | 30 | 20 | 20 |
| Maximum overlap | 50 | 10 | 0 | 40 |

50個の場合と10個の場合とでは、両単剤を生き残る仮想細胞数が5倍違う。この幅は統計的な信頼区間ではなく、集計値に完全に適合する対応の範囲だ。実際の併用時の生存をこの共通部分と同一視するには、併用下でどちらか一方の単剤で死ぬ細胞が必ず死に、両単剤で生き残る細胞が必ず生き残るという、さらに別の仮定が必要になる。

## 公開資料でどこまで確かめられるか

小細胞肺がんでは、Mishraらが単一細胞RNA解析と血中循環腫瘍細胞の解析を通じてDLL3発現の不均一性を報告した。[Fig. 6F](https://pmc.ncbi.nlm.nih.gov/articles/PMC13067943/#F6)には標的の共発現集計もある。どちらも標的状態の記述に使える一方、各細胞が二つの単剤で生き残るかという対応は与えない ([1](#ref-1))。

公開特許出願WO2026193244A1の実施例1には、DLL3を標的とするTCEのタルラタマブと、B7-H3を標的とするADCのYL201の単剤と順次曝露の比較があり、実施例2には腫瘍量の比較がある。これらは条件別に全体の反応を追う資料だ。参照した実施例から、単剤後と併用後の標的別残存構成を比較できる対応データは確認できなかった ([2](#ref-2))。

## 再計算と適用範囲

[計算コードをダウンロード](shared/sclc-dll3-tce-adc-survivor-overlap/companion.zip)。Python標準ライブラリだけで100個の例の可能な分割を全列挙し、境界と独立の場合の値を検算する。60%と50%は仮定値であり、特定の薬や臨床患者のデータには適用していない。残存する細胞の構成を検証するには、同じ系で得た条件別の構成データが要る。

## 参照

1. <a id="ref-1"></a> Mishra, A., Meador, C. B., Kikkeri, K., Cunneely, Q., Lin, M., Carmona-LaSalle, T. J., Huang, S.-B., Bell, R., Putaturo, V., Xia, W., Liang, J. H., Fang, J., San Vicente, S., Zielinski, C. E., Digumarthy, S. R., Hung, Y. P., Yeap, B. Y., Edd, J. F., Lawrence, M. S., . . . Haber, D. A. (2026). Circulating tumor cells predict response to the DLL3-targeting bispecific antibody tarlatamab. *Cancer Discovery*, *16*(5), 911–930. [https://doi.org/10.1158/2159-8290.CD-25-1483](https://doi.org/10.1158/2159-8290.CD-25-1483)
2. <a id="ref-2"></a> *Combination therapy for small cell lung cancer* (Patent application WO2026193244A1). (n.d.). Google Patents. [https://patents.google.com/patent/WO2026193244A1/en](https://patents.google.com/patent/WO2026193244A1/en) [Examples 1–2.]

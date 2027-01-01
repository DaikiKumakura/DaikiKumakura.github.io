ダトポタマブ デルクステカン（Dato-DXd）の効果とTROP2の正規化膜比（NMR）の関係を読むとき、薬剤を変える比較と、同じ薬剤の中で指標陽性と陰性を比べる比較がある。TROPION-Lung01の後ろ向き解析から、検体が評価できた352例のうち、非扁平上皮・治療標的となる遺伝子異常なしの221例を対象に、この二つの比較を照合した ([1](#ref-1))。

## 陽性群と陰性群の治療間ハザード比

無増悪生存期間（PFS）の中央値と、各指標群内でのDato-DXd対ドセタキセルのハザード比（HR）を示す。NMRは膜と細胞質の染色に基づく指標であり、陽性ラベルを単純なTROP2高発現と読み替えると、対象が変わる ([1](#ref-1), [2](#ref-2))。

| NMR subgroup | Dato-DXd median PFS | Docetaxel median PFS | Treatment HR (95% CI) |
|---|---:|---:|---:|
| Positive | 7.2 months | 4.1 months | 0.52 (0.35–0.78) |
| Negative | 4.0 months | 4.4 months | 1.22 (0.74–2.00) |

陽性群の治療HRを陰性群の治療HRで割ると\(0.52/1.22 = 0.43\)となる。報告された95%信頼区間の対数幅から標準誤差を近似し、互いに重ならない二群の推定値を独立と仮定すると、HRの比の近似95%区間は0.23〜0.81となった。これは丸めた要約値による記述的計算で、共変量を含む患者単位モデルは再推定していない。

同じ試験について、原著の0.40と0.94は、各治療群の中で陽性と陰性を比較した別方向のHRである。原著が報告した治療と指標の交互作用のp値は0.0098だった ([1](#ref-1))。各層の中央値の差だけでは、時間全体の効果差は推定できない。

## どこまで使えるか

この解析は評価可能な検体のある一部分集団で、閾値は同じ試験内で最適化された。推定値は治療効果の修飾と整合するが、独立した前向き集団での再現性や、陰性群での有害性を確立するものではない。陰性群の治療HRの区間には1が含まれ、評価不能者への一般化にも別の根拠が要る。

## データとコードの公開状況

`python analysis.py` は公表された区間から対数標準誤差とHRの比を再計算する。

[ZIP](shared/trop2-nmr-treatment-contrast/companion.zip)

## 参照

1. <a id="ref-1"></a> Garassino, M. C., Ahn, M.-J., Schick, M., Kapil, A., Paz-Ares, L., Lisberg, A., Johnson, M. L., Pérol, M., Shimizu, T., Heist, R., Spira, A., Okamoto, I., Girard, N., Cornelissen, R., Pons-Tostivint, E., Hong, M. H., Zwirtes, R., Chiaverelli, R., Rebelatto, M., . . . Sands, J. (2026). Normalized membrane ratio of TROP2 as a predictor of clinical outcomes with datopotamab deruxtecan in non-small-cell lung cancer. *Nature Medicine*. [https://doi.org/10.1038/s41591-026-04716-9](https://doi.org/10.1038/s41591-026-04716-9) Nature Medicine (2026), Fig. 4.
2. <a id="ref-2"></a> AstraZeneca. (2024). *TROPION-Lung01 exploratory biomarker analysis*. [https://www.astrazeneca.se/media/pressmeddelanden/svenska_pressmeddelanden/2024/novel-computational-pathology-based-trop2-biomarker-for-datopota.html](https://www.astrazeneca.se/media/pressmeddelanden/svenska_pressmeddelanden/2024/novel-computational-pathology-based-trop2-biomarker-for-datopota.html) [WCLC analysis table.]

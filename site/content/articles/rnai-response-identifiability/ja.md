DeepRNAiの開発報告では、RNA干渉（RNAi）による直接的な発現変化の予測が課題になっている ([1](#ref-1))。処理後の発現量が変わったという観測だけで、直接の寄与と下流の変化を区別できるだろうか。

## 同じ観測を説明する三つの仮定

発現量の対数2倍数変化を $Y$ とする。説明用に直接の寄与 $D$ と下流の寄与 $S$ が加算されるモデル $Y=D+S$ を置く。$Y=-1$ は処理後の発現量が基準の半分という観測である。次の三つは同じ観測を与える。

| Direct | Downstream | Observed \(\log_2\) fold change | Observed fold change |
| ---: | ---: | ---: | ---: |
| −1 | 0 | −1 | 1/2 |
| 0 | −1 | −1 | 1/2 |
| −2 | +1 | −1 | 1/2 |

同じ条件で観測を増やすと $Y$ の測定誤差は抑えられるが、この式だけでは $D$ と $S$ を決められない。直接性を評価したいベンチマークでは、正解ラベルが総変化を表すのか、機序を区別できる独立な証拠を含むのかで、同じ指標の意味が変わる。総変化の予測精度は、その総変化を再現する能力を示す。

この例は加算を仮定した説明用の計算である。値は仮定で、DeepRNAiの個別の評価や直接効果の大きさを測ったものではない。確認した公開資料は開発者解説とプロジェクトの概要である ([1](#ref-1), [2](#ref-2))。

## データとコードの公開状況

[再計算用ZIP](shared/rnai-response-identifiability/companion.zip)の `python analysis.py` で例を再計算できる。Python標準ライブラリのみを用いる。

## 参照

1. <a id="ref-1"></a> Celaj, A. (2026). *Introducing DeepRNAi* [Developer report]. Deep Genomics. [https://www.deepgenomics.com/blog/introducing-deeprnai-a-transcriptome-wide-model-for-preventing-sirna-drug-failure](https://www.deepgenomics.com/blog/introducing-deeprnai-a-transcriptome-wide-model-for-preventing-sirna-drug-failure)
2. <a id="ref-2"></a> Masse, N. Y., Lau, T. T., Wintersinger, J., Slobodyanyuk, M., Li, R., Chu, V. S., Zhu, H., Kanuparthi, B., La, J., Fischbacher, B., Arseneault, K., Johnson, S., Lu, W.-T., Lorincz-Comi, N., Bohn, E., Cole, C. B., Hoffman, G. R., Lazar, N. H., Findlay, S. D., . . . Frey, B. J. (2026, November 13). *DeepRNAi: Predicting on- and off-target siRNA activity and establishing a benchmark* [Preprint]. openRxiv. [https://doi.org/10.64898/2026.11.12.766311](https://doi.org/10.64898/2026.11.12.766311) [Project overview and preprint citation](https://github.com/deepgenomics/DeepRNAi).

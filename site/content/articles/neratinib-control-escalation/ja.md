ネラチニブのCONTROL試験では、段階増量の2コホートで重度下痢の割合が異なった。違いは投与を続けられた人の割合にも同じように表れるだろうか。公開表の人数から各指標を計算し直し、どの程度の背景差で重度下痢の見かけの差が消えるかを調べた。

## 試験で比較できる集計

CONTROLは、HER2陽性早期乳がんの治療後にネラチニブを投与した逐次募集の非比較試験である。L、BL、CL、CL-PRNは異なる下痢対策を伴う開始時からの固定用量群。DE1とDE2は必要時にロペラミドを用いる方針を共有し、増量計画が異なる。ここではこの2群に焦点を当て、6コホートの結果を表1に示した。重度下痢は投与中に発生したグレード3の下痢で、原著ではグレード4の報告はなかった ([1](#ref-1), [原著図1](https://escholarship.org/content/qt3nz3p0p8/qt3nz3p0p8_noSplash_7f193decb7ce2c98e5009c33e7a71704.pdf#page=2), [原著表3](https://escholarship.org/content/qt3nz3p0p8/qt3nz3p0p8_noSplash_7f193decb7ce2c98e5009c33e7a71704.pdf#page=4), [原著表4](https://escholarship.org/content/qt3nz3p0p8/qt3nz3p0p8_noSplash_7f193decb7ce2c98e5009c33e7a71704.pdf#page=5))。

表1．CONTROL試験の安全性集団における公開集計。強度以外は人数。Lはロペラミド、BLはブデソニドとロペラミド、CLはコレスチポールとロペラミド、CL-PRNはコレスチポールと必要時ロペラミド。DE1とDE2は段階増量。

| Cohort | Safety population | Grade 3 diarrhea | Stopped for diarrhea | Completed one year | Median relative dose intensity |
| --- | ---: | ---: | ---: | ---: | ---: |
| L | 137 | 42 | 28 | 76 | 98% |
| BL | 64 | 18 | 7 | 52 | 98% |
| CL | 136 | 28 | 5 | 97 | 98% |
| CL-PRN | 104 | 34 | 8 | 75 | 95% |
| DE1 | 60 | 8 | 2 | 47 | 99% |
| DE2 | 62 | 17 | 4 | 46 | 98% |

## 下痢の発生と治療の継続

DE1の重度下痢は8/60（13.3%）、DE2は17/62（27.4%）で、絶対差は−14.1ポイントだった。一方、下痢による中止の差は−3.1ポイント、1年完了の差は+4.1ポイントだった。表2はそれぞれに独立二項標本を仮定したNewcombe法の区間を付けたもの ([2](#ref-2))。重度下痢の95%区間も0を含む。区間に反映したのは集計の標本変動で、逐次募集による群の違いは含まれない。

表2．DE1からDE2を引いた絶対差。単位はパーセントポイント。

| Outcome | Difference | 95% interval |
| --- | ---: | ---: |
| Grade 3 diarrhea | −14.1 | −27.8 to 0.3 |
| Stopped for diarrhea | −3.1 | −12.4 to 5.8 |
| Completed one year | +4.1 | −11.0 to 18.9 |

重度下痢、中止、継続は異なる指標である。治療期間や中止が群で異なり、治療中に下痢を観測できた期間も揃うとは限らない。中央値で相対用量強度が98–99%でも、全員が1年間投与を続けたわけではない。相対用量強度を血中曝露や再発抑制の代用と解釈するには別の根拠が要る。

## 背景差が何ポイントなら観察差が消えるか

未測定の二値の背景因子を仮定し、その因子がある人の重度下痢リスクが、ない人より両群で同じ \(\delta\) だけ高いとする。高リスク者がDE2に \(\Delta p\) だけ多いなら、観察されたDE1−DE2差には \(-\delta\Delta p\) の成分が入る。観察差−14.1ポイントを背景差だけで説明するには、\(\delta=25\) ポイントなら高リスク者がDE2に56.3ポイント多く、\(\delta=40\) ポイントなら35.2ポイント多い必要がある。この値は仮想因子について観察差の点推定を消す条件であり、実際の背景因子の分布を推定した値ではない。

CONTROLで見えるのは、各コホートで起きた下痢、中止、治療継続の違いである。段階増量の寄与を評価する次の比較では、必要時薬と管理方法を揃え、同じ評価期間で重度下痢と中止を追う意味がある。これらの集計だけで、再発への効果や患者ごとの投与方法は判断できない。

## データとコードの公開状況

入力は原著表3・4の集計値。[再実行用ZIP](shared/neratinib-control-escalation/neratinib-control-escalation.zip)に転記値を含む計算コード、実行手順、結果を収録した。

## 参照

<span id="ref-1"></span>1. Chan, A., Ruiz-Borrego, M., Marx, G., Chien, A. J., Rugo, H. S., Brufsky, A., Thirlwell, M., Trudeau, M., Bose, R., García-Sáenz, J. A., Egle, D., Pistilli, B., Wassermann, J., Cheong, K. A., Schnappauf, B., Semsek, D., Singer, C. F., Foruzan, N., DiPrimeo, D., . . . Barcenas, C. H. (2023). Final findings from the CONTROL trial: Strategies to reduce the incidence and severity of neratinib-associated diarrhea in patients with HER2-positive early-stage breast cancer. *The Breast*, *67*, 94–101. [https://doi.org/10.1016/j.breast.2022.12.003](https://doi.org/10.1016/j.breast.2022.12.003)

<span id="ref-2"></span>2. Newcombe, R. G. (1998). Interval estimation for the difference between independent proportions: Comparison of eleven methods. *Statistics in Medicine*, *17*(8), 873–890. [https://pubmed.ncbi.nlm.nih.gov/9595617/](https://pubmed.ncbi.nlm.nih.gov/9595617/) [PMID: 9595617.]

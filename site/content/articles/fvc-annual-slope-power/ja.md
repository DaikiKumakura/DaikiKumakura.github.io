特発性肺線維症に対するrentosertibの第2a相では、12週時点の努力性肺活量（FVC）のベースラインからの変化が、60 mg 1日1回群で+98.4 mL、プラセボ群で−20.3 mLと報告された。図2の12週の観測値がある人数はそれぞれ10人と14人で、群平均の単純差は118.7 mLだった。全無作為化例を用いた多重代入後の調整済み群平均の差は97.4 mLだった。FVCは第2a相の副次評価項目である ([1](#ref-1))。公表された第3相計画は約320人を無作為化し、52週間でのFVCの年間低下率を評価する ([2](#ref-2))。2026年10月の企業資料では192対128への3対2割付が示され、主要評価の表記は52週時点のベースラインからの変化量だった。試験登録に記載された年間低下率を対象とする感度分析として、以下ではこの人数を用いた。

## 年間傾きの差とばらつきを別々に置く

週12に118.7 mL離れていても、その後に二群が平行になる、差が広がる、差が縮むといった経過があり得る。週12の差に52/12を掛けると、差が最初から52週まで直線的に拡大すると仮定することになる。そこで、年間傾きの真の差とばらつきを別々に仮定した。

治療群192人、対照群128人で、各人の年間傾きを独立に測れる二群正規モデルを置いた。傾きの共通標準偏差を250、275、300 mL/年とし、両側5%の正規近似で差を検出する確率を計算した。既報のINPULSIS試験も52週の年間FVC低下率を評価しているが、表1の標準偏差は感度分析の仮定である ([3](#ref-3))。

**表1. 仮定した年間傾きの差と標準偏差ごとの検出力。**

| Assumed SD (mL/year) | Effect 50 mL/year | Effect 75 mL/year | Effect 100 mL/year |
| ---: | ---: | ---: | ---: |
| 250 | 41.8% | 74.8% | 93.9% |
| 275 | 35.7% | 66.6% | 89.0% |
| 300 | 30.9% | 59.1% | 83.2% |

表1で標準偏差275 mL/年なら、真の差を50から100 mL/年に変えると、検出力は35.7%から89.0%になる。第2a相の12週時点の差から、この表のどの列を使うべきかは決まらない。

実際の第3相では反復測定、欠測、死亡、治療中止の扱いによって傾き推定の精度が変わる。表1は各人の傾きが観測できる簡略モデルの値で、登録された解析の検出力や試験成功確率を推定したものではない。

## 再現用資料

[検出力の計算コードと集計結果](shared/fvc-annual-slope-power/fvc-annual-slope-power.zip)。

## 参照

1. <a id="ref-1"></a>Xu, Z., et al. (2025). A generative AI-discovered TNIK inhibitor for idiopathic pulmonary fibrosis: A randomized phase 2a trial. *Nature Medicine*. [https://www.nature.com/articles/s41591-025-03743-2.pdf#page=5](https://www.nature.com/articles/s41591-025-03743-2.pdf#page=5) [Figure 2.]
2. <a id="ref-2"></a>Insilico Medicine. (2026, July 8). *Voluntary announcement on initiation of a phase 3 clinical trial of rentosertib* [Issuer disclosure]. Hong Kong Exchanges and Clearing. [https://www1.hkexnews.hk/listedco/listconews/sehk/2026/0708/2026070800129.pdf](https://www1.hkexnews.hk/listedco/listconews/sehk/2026/0708/2026070800129.pdf) [[Trial registration](https://clinicaltrials.gov/study/NCT07687459); [Sponsor presentation, slide 32](https://insilico-medicine-ir-umb.azurewebsites.net/media/famb05gl/ism_2026-corporate-deck_cn_2026-oct-wo-appendix.pdf#page=32).]
3. <a id="ref-3"></a>Richeldi, L., du Bois, R. M., Raghu, G., Azuma, A., Brown, K. K., Costabel, U., et al. (2014). Efficacy and safety of nintedanib in idiopathic pulmonary fibrosis. *New England Journal of Medicine*, *370*, 2071–2082. [https://doi.org/10.1056/NEJMoa1402584](https://doi.org/10.1056/NEJMoa1402584)

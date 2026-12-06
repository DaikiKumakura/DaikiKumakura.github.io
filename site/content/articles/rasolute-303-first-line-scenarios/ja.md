RASolute 303は、転移性膵管腺がんの一次治療で、daraxonrasib単剤、daraxonrasibとゲムシタビン＋nab-パクリタキセルの併用、ゲムシタビン＋nab-パクリタキセルを比較する無作為化非盲検第3相試験である。登録資料は無増悪生存期間（PFS）と全生存期間（OS）を評価項目に含めている。過去の化学療法群のPFS中央値を出発点にすると、対照群の成績に関する仮定だけで6か月PFSの絶対値がどのくらい動くかを計算できる ([1](#ref-1), [2](#ref-2))。 2026年12月1日の試験登録では結果の掲載を確認できなかった。

## 同じ相対効果でも6か月PFSは変わる

MPACT試験のゲムシタビン＋nab-パクリタキセル群のPFS中央値は5.5か月（95%信頼区間4.5〜5.9か月）だった ([3](#ref-3))。感度分析では5.5か月を基準とし、対照群中央値に4.5か月と6.5か月も置いた。この2値は中心から±1か月の変化を示すためのシナリオ値である。各群のPFSに指数分布を仮定し、対照群中央値を $m$、対照群に対するハザード比を $h$ とすると、6か月の無増悪割合は $2^{-6h/m}$ となる。表のハザード比もすべて仮定値である。

表1は対照群の中央値とハザード比を変えた場合の計算結果を示す。

**表1.** 仮想条件における6か月時点の無増悪割合。

| Assumed control median PFS (months) | HR 0.7 | HR 1.0 (control) | HR 1.3 |
| ---: | ---: | ---: | ---: |
| 4.5 | 52.4% | 39.7% | 30.1% |
| 5.5 | 58.9% | 46.9% | 37.4% |
| 6.5 | 63.9% | 52.7% | 43.5% |

たとえばHRを0.7に固定しても、対照群中央値を4.5か月から6.5か月に変えるだけで、治療群の6か月PFSは52.4%から63.9%へ動く。同じ式で、真の効果がない二つの仮想集団でも、PFS中央値6.5か月の集団を4.5か月の集団と外部比較すれば、見かけのHRは $4.5/6.5=0.692$ となる。この例では差を生んだのは集団の基礎ハザードだけである。

## 3群試験で確認できること

対照が同じ無作為化試験では、単剤と化学療法、併用と化学療法の比較をそれぞれ確認できる。単剤に化学療法を加える価値を評価するには、併用群と単剤群の直接比較の推定値、信頼区間、事前に規定された検定上の位置づけ、および有害事象を確認する。対照に対する各比較の有意差の有無だけでは直接比較を判定できない。表は一定ハザードの感度分析であり、PFSからOSや安全性を推定する根拠にはならない。

## データとコードの公開状況

入力は試験登録、MPACTの公表中央値、本文に示した仮定値である。計算コードは[コンパニオンZIP](shared/rasolute-303-first-line-scenarios/companion.zip)に収録した。

## 参照

1. <a id="ref-1"></a> ClinicalTrials.gov. (n.d.). *RASolute 303* (NCT07491445). [https://clinicaltrials.gov/study/NCT07491445](https://clinicaltrials.gov/study/NCT07491445)
2. <a id="ref-2"></a> Health Research Authority. (n.d.). *RASolute 303 research summary*. [https://www.hra.nhs.uk/planning-and-improving-research/application-summaries/research-summaries/rasolute-303/](https://www.hra.nhs.uk/planning-and-improving-research/application-summaries/research-summaries/rasolute-303/)
3. <a id="ref-3"></a> Von Hoff, D. D., Ervin, T., Arena, F. P., Chiorean, E. G., Infante, J., Moore, M., Seay, T., Tjulandin, S. A., Ma, W. W., Saleh, M. N., Harris, M., Reni, M., Dowden, S., Laheru, D., Bahary, N., Ramanathan, R. K., Tabernero, J., Hidalgo, M., Goldstein, D., . . . Renschler, M. F. (2013). Increased survival in pancreatic cancer with nab-paclitaxel plus gemcitabine. *New England Journal of Medicine*, *369*(18), 1691–1703. [https://doi.org/10.1056/nejmoa1304369](https://doi.org/10.1056/nejmoa1304369) *N Engl J Med*. 2013;369:1691–1703.

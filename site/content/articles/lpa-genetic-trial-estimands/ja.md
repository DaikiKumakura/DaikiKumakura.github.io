Burgessらのメンデル無作為化解析では、遺伝的に予測されたリポタンパク質(a)［Lp(a)］が10 mg/dL低いことに対する冠動脈性心疾患のオッズ比は0.942（95%信頼区間0.933–0.951）だった ([1](#ref-1))。一方、OCEAN(a)-Outcomesの登録は、動脈硬化性心血管疾患と高Lp(a)を有する対象者を、olpasiranとプラセボに無作為化し、冠動脈性心疾患死・心筋梗塞・緊急冠血行再建の複合転帰を評価する設計を示す ([2](#ref-2))。

## 同じオッズ比でも絶対差は変わる

オッズ比 $r$ と仮定した基準リスク $p$ から、比較側のリスクを $rp/(1-p+rp)$ と計算する。表では $r=0.942$ を単に数値として代入した。

| Hypothetical baseline risk | Risk at odds ratio 0.942 | Absolute change |
| ---: | ---: | ---: |
| 10.00% | 9.47% | −0.53 pp |
| 30.00% | 28.76% | −1.24 pp |

この計算はオッズ比と絶対リスク差の関係を示す。遺伝的な曝露の差を薬の投与による変化に置き換えるには、曝露期間、対象集団、転帰、遺伝的代理が成り立つ条件の対応が必要になる。試験登録はどの介入と転帰を比較するかを示す。この例は当該試験の効果を推定していない。

## データとコードの公開状況

[再計算用ZIP](shared/lpa-genetic-trial-estimands/companion.zip)の `python analysis.py` で例を再計算できる。Python標準ライブラリのみを用いる。

## 参照

1. <a id="ref-1"></a> Burgess, S., Ference, B. A., Staley, J. R., et al. (2018). Association of LPA variants with risk of coronary disease and the implications for lipoprotein(a)-lowering therapies. *JAMA Cardiology*, *3*(7), 619–627. [https://jamanetwork.com/journals/jamacardiology/fullarticle/2685216](https://jamanetwork.com/journals/jamacardiology/fullarticle/2685216)
2. <a id="ref-2"></a> ClinicalTrials.gov. (n.d.). *OCEAN(a)-Outcomes* (NCT05581303). [https://clinicaltrials.gov/study/NCT05581303#study-plan](https://clinicaltrials.gov/study/NCT05581303#study-plan) [Trial design and outcomes.]

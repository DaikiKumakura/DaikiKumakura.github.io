B細胞性非ホジキンリンパ腫と多発性骨髄腫に対する二重特異性抗体のメタ解析では、2,535人に149件の非再発死亡が報告され、そのうち107件が感染症に分類された ([1](#ref-1))。非再発死亡は、再発や進行が先に確認されていない死亡を指す。原著では死亡時の寛解状態が不明な場合も非再発死亡に算入した。感染症が約72%という値を読むには、全治療例、非再発死亡例、感染による死亡例のどれを数えているかが関わる。

## 分母をそろえてからCOVID-19を除く

**表1. 原著の人数を用いた分母別の記述的割合。**

| Quantity | Count / denominator | Proportion |
| --- | ---: | ---: |
| Reported non-relapse deaths among treated patients | 149/2,535 | 5.88% |
| Deaths attributed to infection among reported non-relapse deaths | 107/149 | 71.8% |
| Reported COVID-19 among all fatal infections | 51/107 | 47.7% |
| Reported COVID-19 among fatal infections with a reported pathogen | 51/77 | 66.2% |
| Non-relapse deaths after removing reported COVID-19 deaths from the numerator | 98/2,535 | 3.87% |
| Deaths attributed to infection among remaining non-relapse deaths | 56/98 | 57.1% |

表1では、病原体が特定された77件を分母にするとCOVID-19は66.2%、病原体を問わず感染死亡107件を分母にすると47.7%だった。病原体の記載がない30件をすべてCOVID-19と仮定した場合は81/107、75.7%となる。この47.7〜75.7%という幅は、死因が感染と分類された107件に限る。死因自体が不明な非再発死亡11件は再分類していない。

明示されたCOVID-19死亡51件だけを除くと、残る非再発死亡98件のうち56件が感染症だった。当時の帰属を使った記述的な分解であり、COVID-19が流行しなかった場合の死亡リスクを表すものではない。

## 粗割合とメタ解析の推定値を分ける

原著は、全体の統合推定を4.7%（95%信頼区間3.4〜6.4%）、COVID-19死亡を除いた感度分析の統合推定を3.5%（2.6〜4.6%）と報告した ([1](#ref-1))。表1の5.88%と3.87%は全コホートの件数を足して同じ分母で割った粗割合であり、研究間のばらつきを扱う統合値とは計算が異なる。コホートごとの追跡期間や病原体の記録状況が異なるため、どの値も全患者を同じ期間追跡した場合の死亡確率としては読めない。

## 再現用資料

[分母別の計算コードと結果](shared/bispecific-nrm-infection-denominators/bispecific-nrm-infection-denominators.zip)。

## 参照

1. <a id="ref-1"></a>Tix T, Alhomoud M, Shouval R, Iacoboni G, Scheffer Cliff ER, Hansen DK, et al. Non-relapse mortality with bispecific antibodies: A systematic review and meta-analysis in lymphoma and multiple myeloma. *Molecular Therapy*. 2025;33(7):3163–3176. [Article](https://doi.org/10.1016/j.ymthe.2025.03.048). [Figure 5](https://pmc.ncbi.nlm.nih.gov/articles/PMC12266037/#fig5).

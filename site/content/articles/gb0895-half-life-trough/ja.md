喘息の第3相試験SOLAIRIA-1とSOLAIRIA-2は、胸腺間質性リンパ球新生因子（TSLP）に対する抗体GB-0895を300 mgずつ26週ごとに皮下投与するレジメンを評価している。企業の届出資料は、第1相の300 mgで平均終末半減期を約98日と報告している ([1](#ref-1))。同じ試験の先行学会報告には約89日という値もある ([2](#ref-2))。この二つの値から、投与間隔の終わりに残る濃度の割合を計算する。

## 半減期と間隔から残存比を求める

各投与で濃度が即時に同じ量だけ上がり、その寄与は線形に加算され、その後は一つの指数関数に従って下がると仮定する。投与間隔を日数で表し、それを半減期で割った値を半減する回数とした。26週は182日なので、半減期98日なら1.86半減期に相当する。したがって、次の投与直前の濃度は直前のピークの \(2^{-182/98}\)、約27.6%となる。

同量を反復投与すると、前の投与の寄与が残る。残存比を \(r\) とすると、定常状態のピークは初回ピークの \(1/(1-r)\) 倍、定常状態のトラフは初回ピークの \(r/(1-r)\) 倍になる。表1に26週の計算を示す。

**表1. 26週ごとに反復投与する場合のモデル上の濃度比。**

| Half-life | Steady-state trough / peak | Steady-state peak / first peak | Steady-state trough / first peak |
| ---: | ---: | ---: | ---: |
| 89 days | 24.2% | 1.32 | 0.32 |
| 98 days | 27.6% | 1.38 | 0.38 |

## 濃度の残存と作用の持続

表1の27.6%は定常状態のピークを分母とした割合で、初回ピークを分母にすると約38%となる。実際の皮下投与では吸収に時間がかかり、終末半減期だけでピークや絶対トラフ濃度は決まらない。89日と98日は別々に報告された値で、表1の差は推定値の信頼区間を表していない。

企業は単回300 mg投与後に炎症性バイオマーカーの抑制が持続したと報告している ([1](#ref-1))。濃度比から必要な作用閾値を求めることはできない。26週レジメンで喘息増悪が減るかを評価するには、重症喘息の無作為化試験の臨床転帰が要る。

## 再現用資料

[計算コードと集計結果](shared/gb0895-half-life-trough/gb0895-half-life-trough.zip)には、仮想的な13・39週の間隔も含む。

## 参照

1. <a id="ref-1"></a>Generate Biomedicines, Inc. (2026). *Form 424B4* [Prospectus]. U.S. Securities and Exchange Commission. [https://www.sec.gov/Archives/edgar/data/2100782/000119312526083190/generate_bio_424b4.htm](https://www.sec.gov/Archives/edgar/data/2100782/000119312526083190/generate_bio_424b4.htm) [ERS 2026 phase 1 poster: [https://generatebiomedicines.com/wp-content/uploads/2026/09/GB-0895-Asthma-Phase-1-study-ERS-Barcelona-2026-Final.pdf#page=1](https://generatebiomedicines.com/wp-content/uploads/2026/09/GB-0895-Asthma-Phase-1-study-ERS-Barcelona-2026-Final.pdf#page=1).]
2. <a id="ref-2"></a>Singh, D., et al. (2025). Late breaking abstract: GB-0895, a high-affinity anti-TSLP mAb, demonstrates prolonged half-life and sustained pharmacological activity supporting every 6-month dosing in asthma. *European Respiratory Journal*, *66*(Suppl 69), OA2332. [https://publications.ersnet.org/highwire_display/entity_view/node/713218/full](https://publications.ersnet.org/highwire_display/entity_view/node/713218/full) [Abstract. [Sponsor presentation, slide 7](https://cdn.generatebiomedicines.com/assets/ERS-2025-Late-Breaker-Presentation.pdf#page=7).]

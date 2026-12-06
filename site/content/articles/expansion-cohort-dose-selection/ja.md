固形がんの早期治験薬申請（IND）に関するFDAの2026年11月草案は、特定のがん種で活性と安全性のシグナルを認めた場合、そのコホートを早期INDの下で40人超に拡大する代わりに、担当部門へ新しいINDを提出する例を示す。同じ節は、用量最適化の無作為化コホートには各用量を特徴づけるだけの標本を求めている ([1](#ref-1))。草案の40人は申請先を切り替える文脈にある。ここでは試験設計の仮想例として、40人を二つの用量に均等配分し、奏効率が高い用量を選べる確率を計算する。

## 奏効者数だけで選ぶ二群の計算

各群の奏効者数が独立な二項分布に従い、奏効者数の多い用量を選ぶ。同数の場合は両用量を等確率で選ぶ。一方の真の奏効率を30%に固定し、もう一方を35%、40%、50%に変えた。各群10、20、40人の場合について、あり得る奏効者数の組み合わせを二項確率で重み付けした。

表1は、真の奏効率が高い用量を選ぶ確率を示す。

**表1. 奏効率の差と群サイズによる正選択確率。**

| Patients per arm | 30% vs 35% | 30% vs 40% | 30% vs 50% |
| ---: | ---: | ---: | ---: |
| 10 | 59.3% | 67.8% | 81.9% |
| 20 | 63.1% | 74.5% | 90.3% |
| 40 | 68.3% | 82.6% | 96.7% |

合計40人を二等分すると、10ポイント差で高い方を選ぶ確率は同数時の裁定を含めて74.5%で、約4回に1回は低い方を選ぶ。合計80人にしても、差が5ポイントなら正選択確率は68.3%だった。両用量の奏効率が等しい場合は、選んだ用量が優れている根拠は得られない。

## 公開された二つの用量探索での人数

皮下ブリナツモマブの第1/2相試験では、Ph陽性の再発・難治性B細胞性急性リンパ性白血病の事後解析に、二つのレジメンから8人ずつが含まれた。1人の転帰で群の観測割合は12.5ポイント動く。抄録は全体で16人中13人が2サイクル以内に完全寛解または部分的血液学的回復を伴う完全寛解に至ったと報告している。チロシンキナーゼ阻害薬の併用人数も群間で異なった ([2](#ref-2))。

小細胞肺がんのalveltamig第2相無作為化試験では、ASCO 2026抄録で報告された投与例60人について、中央判定の前治療ライン別の分子・分母を足すと、10 mgで16/30、30 mgで17/30だった。30人の群で1人の差は3.3ポイントに相当する ([3](#ref-3))。この集計は報告時点の観測値で、どの程度の真の差を見分けられるかは表1のように前提を決めて評価する。

この計算は、群内で一定の奏効確率を置き、同じ評価時点ですべての転帰を独立に観測できると仮定する。毒性、奏効持続期間、減量や中止、評価不能例、早期中止の扱いは含めていない。したがって表1が示すのは、奏効者数だけを使う単純な選択規則の性質である。用量を決める試験では、意味のある差と許容する誤選択を先に定め、毒性や持続期間も判断に含める必要がある。

## 再現用資料

Python標準ライブラリによる[計算コードと集計表](shared/expansion-cohort-dose-selection/expansion-cohort-dose-selection.zip)。

## 参照

1. <a id="ref-1"></a>U.S. Food and Drug Administration. (2026, November). *Early-phase IND protocol recommendations for solid tumors: Draft guidance for industry*. [https://www.fda.gov/media/196814/download#page=13](https://www.fda.gov/media/196814/download#page=13) [Section III.D.]
2. <a id="ref-2"></a>Jabbour, E., et al. (2026). *Subcutaneous blinatumomab for patients with relapsed/refractory Philadelphia chromosome–positive B-cell acute lymphoblastic leukemia: Results from a phase 1/2 study* [Conference abstract PS1481]. EHA 2026. [https://library.ehaweb.org/eha/2026/eha-2026/4208034/elias.jabbour.subcutaneous.blinatumomab.for.patients.with.relapsed.refractory.html](https://library.ehaweb.org/eha/2026/eha-2026/4208034/elias.jabbour.subcutaneous.blinatumomab.for.patients.with.relapsed.refractory.html)
3. <a id="ref-3"></a>Ai, X., Yu, Y., Zhang, T., Yi, T., Li, M., Yao, W., Han, L., Sun, L., Liu, A., Mei, Q., Han, G., Zhang, Z., Li, Y., Li, L., Zheng, L., Fang, Y., Luo, Y., Lv, B., Zhu, A. X., & Lu, S. (2026). Updated results of the randomized phase 2 dose optimization study of alveltamig (ZG006), a trispecific T cell engager targeting DLL3/DLL3/CD3, as monotherapy in patients with advanced small cell lung cancer. *Journal of Clinical Oncology*, *44*(16_suppl), 8109–8109. [https://doi.org/10.1200/JCO.2026.44.16_suppl.8109](https://doi.org/10.1200/JCO.2026.44.16_suppl.8109)

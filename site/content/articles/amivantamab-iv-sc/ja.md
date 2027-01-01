## 背景と目的 {#article-introduction}

文献確認日：2026年10月14日。公開された推定済みPopPKパラメータを用いた条件付き数値計算であり、患者別データの再推定ではない。臨床試験の報告と本記事の計算を区別する。

抗体薬の静脈内投与（IV）を皮下投与（SC）へ変更するとき、投与量をバイオアベイラビリティで補正すれば十分だろうか。

EGFRとMETを標的とする二重特異性抗体アミバンタマブでは、PALOMA-3でSCとIVのPKが比較された ([1](#ref-1))。SCでは投与量が増える一方、投与部位からの吸収に時間がかかる。したがって、体内に入る量が近くても、濃度の時間推移まで同じになるとは限らない。

この記事では、EMAの審査資料にあるIV・SC共通PopPKモデル ([2](#ref-2))を独立に実装した。**基準条件のSC/IV比はCycle 2のAUCで1.079、同Cycle開始前のトラフで1.191だった。曝露を一つの比で代表させると、比較する指標の違いが隠れる。** ただし、この計算だけでPK非劣性を示したことにはならない。

## 問いと計算の使い方 {#_1}

**表1．** 問いと使用範囲。

| Item | Definition |
| --- | --- |
| Question | How do SC/IV AUC and trough ratios differ under the PALOMA-3 schedule and public model? How do F correction, absorption and covariates affect comparison? |
| Intended use | Research interpretation of PK bridging and reproducible public-model endpoints, not individual administration or selection of a new SC dose |
| Analysis | ODE calculation with estimated parameters; no new fitting, individual NLME or trial reanalysis |

本記事のモデルの役割は、既存のブリッジング結果を説明することにある。計算が誤っていた場合、吸収や投与日程の重要性を誤認するおそれがあるため、単位、投与イベント、質量収支、数値積分精度を確認する。臨床判断に単独で影響させる位置付けではない。

## 資料をどうつないだか {#_2}

**表2．** 公開資料と利用範囲。

| Source | Information used | Limitation |
| --- | --- | --- |
| PALOMA-3 ([1](#ref-1)) | Observed PK and geometric mean ratios, GMRs, with 90% CIs | Routes compared from treatment initiation, not switching an existing IV-treated individual |
| EMA/61503/2025, pp. 28–31, 39, 48–49 ([2](#ref-2)) | Structure, coefficients, covariates, schedule and diagnostics | Not Table 3 as named in the text: p. 30 contains the actual Table 4; image checked visually |
| IV SmPC ([3](#ref-3)) | Initial 350 mg, next-day remainder and infusion rates | PALOMA-3 schedule takes priority over other indications or regions |
| 2026 PALOMA report ([4](#ref-4)) | SC development and alternative-interval context | No Q3W or Q4W simulation here |

EMAのモデルはIV・SCを含む1,026人、21,860件の測定可能濃度から構築されている ([2](#ref-2))。ただし、元の患者別濃度と共変量の同時分布は今回の公開資料から取得していない。公表モデルに含まれる試験と、照合するPALOMA-3は重なるため、**以下の照合は独立データによる外部検証ではない**。

また、SmPCに記載されたSCの\(F\)の幾何平均0.666は、患者別推定値の集約である。構造モデルの基準\(F = 0.683\)と同じ種類の値ではなく、置き換えない。

## モデルを定式化する {#_3}

時間をh、薬物量をmg、分布容積をLとする。濃度mg/Lはµg/mLと数値的に等しい。

SC投与量のうち\(F\)倍を、投与からALAG時間後に吸収区画へ加える。IVでは点滴速度を中央区画の入力とする。

\[
C_1=A_1/V_1,\qquad C_2=A_2/V_2
\]

\[
\frac{dA_{SC}}{dt}=-k_aA_{SC}
\]

\[
\frac{dA_1}{dt}=R_{IV}(t)+k_aA_{SC}-CL\,C_1
-\frac{V_{max}C_1}{K_m+C_1}-Q(C_1-C_2)
\]

\[
\frac{dA_2}{dt}=Q(C_1-C_2)
\]

吸収区画には既に\(F\)を掛けた量が入るので、微分式で再度\(F\)を掛けない。消失は線形とMichaelis–Menten型の並列である。

**表3．** 基準の構造パラメータ。

| Parameter | Reference | Unit |
| --- | ---: | --- |
| \(F\) | 0.683 | — |
| \(k_a\) | 0.0172 | h⁻¹ |
| ALAG | 8.44 | h |
| CL | 0.00889 | L/h |
| \(V_1,V_2\) | 2.63, 2.41 | L |
| \(Q\) | 0.0373 | L/h |
| \(V_{max}\) | 0.751 | mg/h |
| \(K_m\) | 18.4 | µg/mL |

出典は[EMA Table 4](https://www.ema.europa.eu/en/documents/variation-report/rybrevant-h-c-005454-x-0014-epar-assessment-report-variation_en.pdf) ([2](#ref-2))。これらは個人の推定値の平均ではなく、共変量の基準条件における固定効果パラメータである。

BMI、年齢、体重、アルブミン、性別を次の公表式で反映する。男性を\(S = 1\)、女性を\(S = 0\)とする。

\[
F=\operatorname{expit}\{\operatorname{logit}(0.683)-0.0363(BMI-24)\}
\]

\[
k_a=0.0172(Age/63)^{-0.521}
\]

\[
CL=0.00889(WT/60)^{0.48}(ALB/40)^{-0.52}
(Age/63)^{-0.218}(1+0.206S)
\]

\[
V_1=2.63(WT/60)^{0.421}(1+0.121S),\qquad
V_2=2.41(WT/60)^{0.421}
\]

WTはkg、ALBはg/L、Ageは年。基準は60 kg、BMI 24、63歳、女性、ALB 40 g/Lとし、個体間変動の\(\eta\)を0に固定した。したがって「平均的な試験患者」の曲線でも、仮想集団の平均曲線でもない。

## 投与日程と評価区間 {#_4}

PALOMA-3の28日Cycleを使う ([2](#ref-2))。両群ともlazertinibを併用した臨床試験だが、本計算で扱う濃度はアミバンタマブだけである。

**表4．** PALOMA-3の体重別用量。

| Weight | IV | SC |
| --- | --- | --- |
| <80 kg | 1050 mg | 1600 mg |
| ≥80 kg | 1400 mg | 2240 mg |

Cycle 1はDay 1、8、15、22、Cycle 2からDay 1と15に投与する。IV初回量はDay 1の350 mgとDay 2の残量に分ける。投与開始を\(t = 0\)とすると、Cycle 2 Day 1の投与直前は672 h、Cycle 4 Day 1の投与直前は2016 hである。

\[
AUC_{C2,D1-D15}=\int_{672}^{1008}C_1(t)\,dt
\]

AUCの単位はmg·h/L（µg·h/mLと数値的に等しい）とする。トラフは各時刻の**投与前**濃度として取得する。SCの吸収ラグとIVの点滴開始・終了で積分区間を分割し、イベントを跨いだ近似を避けた。

点滴は250 mLを前提に、SmPCの速度を中断なしで適用した。初回350 mgは最初の2 hを50 mL/h、その後75 mL/h、60 kg条件のDay 2も同じ速度とする。Week 2は85 mL/h、その後125 mL/hとした。実際の投与中断や速度変更は再現できないため、点滴時間を半分・2倍にした感度解析も行う。SC注入そのものの数分間は瞬時投与で近似し、その後の一次吸収を計算する。\(C_{\max}\)を臨床的な同等性の判定には使用しない。

## Fで補正した用量だけでは濃度推移は揃わない {#f}

まず患者背景を同じ基準値に固定し、IV 1050 mg、SC 1600 mg、SC 1050 mg、SC 1050/F mgを計算した。後ろの二つは比較の仕組みを確認する数理的な対照であり、投与候補の提案ではない。

![公表構造モデルの基準条件におけるIVとSCの濃度推移。下段は初回投与後の拡大。](shared/amivantamab-iv-sc/figures/01-profiles.png)

**図1．** 患者背景を基準値に固定したときの静脈内投与・皮下投与の濃度推移。

SC 1600 mgとIV 1050 mgの、1回当たりのモデル上の全身流入量の比は1.041だった。これは\(F \times 1600/1050\)の計算であり、有限期間AUCの比そのものではない。吸収の遅れと非線形消失、過去の投与から残る薬物があるため、同じ入力量から同じトラフが得られるとは限らない。

全身流入量を一致させたSC 1050/F mgの対照でも、Cycle 2 AUC比は1.031、Cycle 2トラフ比は1.139、Cycle 4トラフ比は1.169だった。入力の量を揃える補正と、濃度推移を揃える比較は異なる。数値は`outputs/tables/input-controls.csv`に保存した。

線形PKで十分な定常状態に達した一投与間隔なら、AUCはF×Dose/CLで表せる。今回は並列非線形消失があり、導入期の指標も使うので、この式をそのまま当てはめない。

## 試験の比と基準条件の比を分ける {#_5}

![PALOMA-3の幾何平均比と90% CI、本計算の基準条件比。両者は異なる推定対象である。](shared/amivantamab-iv-sc/figures/02-endpoints.png)

**図2．** 条件付き比と観測GMR。推定対象は異なる。

**表5．** 条件付き比と試験の集団GMR。

| Endpoint | Conditional SC/IV | Observed PALOMA-3 GMR (90% CI), EMA Table 11 | Observed SC / IV n |
| --- | ---: | --- | ---: |
| Cycle 2 AUC Day 1–15 | 1.079 | 1.032 (0.976–1.090) | 140 / 132 |
| Cycle 2 Day 1 trough | 1.191 | 1.145 (1.040–1.261) | 160 / 142 |
| Cycle 4 Day 1 trough | 1.233 | 1.427 (1.266–1.610) | 98 / 98 |

本計算の数値は`analysis/run_analysis.py`の`outputs/tables/trial-context.csv`に保存した。

Cycle 4の差は大きく、**試験集団のPKを完全に再現できたとは言えない**。患者背景を固定し、\(\eta = 0\)としたときの比と、異なる参加者から推定した集団GMRは一致する必要がない。共変量分布、個体間変動、実際の投与履歴、評価可能患者の選択、モデルの不完全性が関係し得るが、今回の資料だけでは差の原因を分解できない。比の差を観測データに対する予測誤差率とは呼ばない。

Cycle 4の観測トラフを評価できたのは各群98例で、EMAが記す評価可能割合は46.7–47.6%だった。審査資料には、観測値のない症例をモデル予測で補った評価もある。こちらはSC 157例／IV 134例、GMR 1.417（90% CI 1.294–1.551）で、SC 59例／IV 36例がモデル予測で補われている ([2](#ref-2))（Table 11）。上の表・図は観測値のみを用いた評価であり、予測値で補った評価とは区別した。

PALOMA-3のPK非劣性は、指定されたGMRの90% CI下限が0.80以上という基準で評価された ([1](#ref-1), [2](#ref-2))。0.80は個人の濃度下限でも、本計算の合格ラインでもない。EUと非EUで主要トラフ評価時点が異なることも審査資料に記載されている。条件付き比が1を超えるだけでは、この試験の非劣性検証を再現したことにならない。

## 患者背景を変えるとどの比が動くか {#_6}

体重50、60、79、80、100 kgとBMI 20、24、30、35の組合せを計算した。年齢、性別、ALBは基準値のままとし、各背景のIVとSCを対にした。これは臨床集団を標本抽出したものではなく、共変量式の挙動を見る20条件である。

![体重・BMIを変えた条件付きSC/IV比。80 kgで公表用量区分が変わる。](shared/amivantamab-iv-sc/figures/03-covariates.png)

**図3．** 体重・BMI格子での条件付き比。

60 kg・BMI 35では、SC/IV比がCycle 2 AUCで0.915、Cycle 2トラフで1.011、Cycle 4トラフで1.015となった。AUCとトラフが同じ方向・同じ幅で動くわけではない。これはBMIに基づく投与変更を支持する結果ではない。EMAも、BMIと年齢の吸収への影響を臨床的に重要なものとは判断していない ([2](#ref-2))。

体重とBMIは実際には独立でなく、同じBMIでも身長が違う。今回の格子から「何%の患者が曝露不足になるか」は求められない。そこには実際の同時分布と個体間変動が必要である。

## 数値精度とモデルの不確実性は別に確認する {#_7}

基準背景の9つの構造パラメータを一つずつ、公表RSEから作った推定値±\(1.96 \times \mathrm{SE}\)へ動かした。他のパラメータは固定した。共変量係数の推定不確実性は今回の範囲に含めていない。全パラメータの共分散を使った同時信頼領域ではないので、この範囲を予測の95% CIと呼ばない。

**表6．** 一因子ずつの固定効果感度解析。

| Endpoint | Reference ratio | Range across individual parameter changes |
| --- | ---: | ---: |
| Cycle 2 AUC | 1.079 | 1.041–1.117 |
| Cycle 2 trough | 1.191 | 1.149–1.234 |
| Cycle 4 trough | 1.233 | 1.182–1.283 |

数値積分の許容誤差を厳しくしたときの主な曝露指標の相対差は\(1.2 \times 10^{-9}\)以下だった。全身流入量と、吸収・分布区画の残量＋累積消失量を照合した質量収支の相対差は\(6.3 \times 10^{-16}\)以下だった。これらは実装と積分精度の検査であり、患者濃度への適合性を証明する検査ではない。結果は`outputs/verification.json`に保存した。

両経路でCycle 1 Day 8・15・22を省き、Day 1の後はCycle 2 Day 1から同じQ2W日程にした構造確認の対照では、Cycle 2 AUC比0.927、Cycle 2トラフ比1.333となった。IV初回の翌日分割は残している。臨床的に実施すべき日程という意味ではなく、投与履歴を変えると比の読み方まで変わる例である。

固定効果の感度範囲が狭くても、患者集団の比較を再現できたことにはならない。共変量の同時分布、個体間変動、実際の投与履歴の不足は、この感度解析では埋まらない。

点滴時間、非線形消失を除いた場合、週ごとの導入投与を省いた場合も`outputs/tables/sensitivity.csv`に記録した。後二つはモデル構造と投与履歴の寄与を見る対照であり、別の治療法の利益・安全性を評価したものではない。

## 考察 {#pk}

曝露を一つの数字で表すと、AUCの一致とトラフの一致の違いが隠れる。今回のCycle 4トラフでは、患者背景を基準値に固定したときの比と試験集団のGMRの差が大きかった。同じ時点を比べても、推定対象と集団の違いが残る。

集団の代表値が近いことは、個人別の濃度推移が再現できることを意味しない。公開された要約値が支持するのは特定の指標・時点での比較であり、投与法全体の同等性ではない。

## データとコードの公開 {#article-availability}

図・数値表・コードは本記事の計算による。原著の図表画像と患者別データは再配布していない。

[計算コード・数値表・再実行手順](shared/amivantamab-iv-sc/amivantamab-simulation.zip)

## 参照 {#_8}

1. <span id="ref-1"></span>Leighl, N. B., Akamatsu, H., Lim, S. M., Cheng, Y., Minchom, A. R., Marmarelis, M. E., Sanborn, R. E., Chih-Hsin Yang, J., Liu, B., John, T., Massutí, B., Spira, A. I., Lee, S.-H., Wang, J., Li, J., Liu, C., Novello, S., Kondo, M., Tamiya, M., . . . Zurawski, B. (2024). Subcutaneous versus intravenous amivantamab, both in combination with lazertinib, in refractory epidermal growth factor receptor–mutated non–small cell lung cancer: Primary results from the phase III PALOMA-3 study. *Journal of Clinical Oncology*, *42*(30), 3593–3605. [https://doi.org/10.1200/JCO.24.01001](https://doi.org/10.1200/JCO.24.01001)
2. <span id="ref-2"></span> European Medicines Agency. (2025, January 30). *Rybrevant assessment report* (EMA/61503/2025; EMEA/H/C/005454/X/0014). [https://www.ema.europa.eu/en/documents/variation-report/rybrevant-h-c-005454-x-0014-epar-assessment-report-variation_en.pdf](https://www.ema.europa.eu/en/documents/variation-report/rybrevant-h-c-005454-x-0014-epar-assessment-report-variation_en.pdf)
3. <span id="ref-3"></span> Janssen-Cilag Ltd. (n.d.). *Rybrevant 350 mg concentrate for solution for infusion: Summary of product characteristics*. electronic medicines compendium. [https://www.medicines.org.uk/emc/product/13084/smpc](https://www.medicines.org.uk/emc/product/13084/smpc) [Accessed 2026 Oct 14.]
4. <span id="ref-4"></span> *Subcutaneous delivery of amivantamab in patients with advanced solid malignancies: The phase Ib PALOMA study*. (2026). [https://pubmed.ncbi.nlm.nih.gov/41807198/](https://pubmed.ncbi.nlm.nih.gov/41807198/) [PMID: 41807198; PubMed record.]

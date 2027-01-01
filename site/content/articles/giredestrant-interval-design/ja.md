## 背景と目的 {#article-introduction}

同じ1日平均量を投与すれば、薬物動態が線形で、パラメータやバイオアベイラビリティが変わらなければ、定常状態の平均濃度は変わらない。しかし、ピークと投与直前濃度は変わる。その違いを薬効が強まるか、有害事象が減るかは、別に確かめる必要がある。

経口の選択的エストロゲン受容体分解薬（SERD）であるgiredestrantを例に、公開された単回投与の集計PKから小さなモデルを推定し、反復投与の集計値で点検した。続いて15 mgを12時間ごと、30 mgを24時間ごと、60 mgを48時間ごとに投与する仮想条件を比べた。**分割投与でピークが下がるという計算結果は得られたが、徐脈が減るとは結論できなかった。**

文献・開発状況の確認日は2026年10月19日。Giredestrantはこの時点で開発中の薬剤であり、2026年10月にはevERAの第III相結果の論文化が発表されている。ここでは臨床成績の再解析や実際の用量変更を目的としない。([1](#ref-1))

## 何を比較するか {#_1}

**QOI**は、同じ1日平均30 mgを投与するとき、投与間隔によって定常状態のピークと投与直前濃度がどの程度変わるか、そして公開情報からその変化を標的作用や心拍数へ結び付けられるか、である。

**COU**は、公開集計値に基づく投与間隔の探索と、追加試験で測るべき項目の整理に限る。治療・臨床試験の投与条件の選択には用いない。15 mgの分割や60 mgの隔日投与は計算上の条件であり、製剤の分割可否、服薬遵守、臨床効果を確認したレジメンではない。

## 単回投与の集計値でモデルを推定する {#_2}

入力はMalhiらの[Original paper Table 1](https://pmc.ncbi.nlm.nih.gov/articles/PMC10722959/) ([2](#ref-2))と[原論文のTable 2](https://pmc.ncbi.nlm.nih.gov/articles/PMC10722959/)である。個人別の濃度データではなく、進行乳がん患者の集計NCA値を用いる。推定には30 mg単回投与6例の4指標だけを使った。他の用量および反復投与の値は推定に入れていない。([2](#ref-2))

**表1．** 単回30 mgの入力集計値。

| Input | Geometric mean | Geometric CV |
| --- | ---: | ---: |
| \(C_{\max}\) | 177 ng/mL | 23.5% |
| \(\mathrm{AUC}_{0\text{–}24}\) | 2,100 ng·h/mL | 26.4% |
| \(\mathrm{AUC}_{0\text{–}\infty}\) | 5,090 ng·h/mL | 30.1% |
| Terminal half-life | 43.0 h | 14.7% |

これは集計値からの新たな係数推定であり、公表PopPKモデルの移植や個人別NLMEの推定ではない。各指標の幾何平均が、同じ「典型的な1人」のPKから同時に生じるとは限らない点も残る。

### モデルと推定 {#_3}

一次吸収を仮定した2コンパートメントモデルを用いた。

\[
\frac{dA_g}{dt}=-k_aA_g,
\]
\[
\frac{dA_c}{dt}=k_aA_g-\frac{CL/F}{V_c/F}A_c
-\frac{Q/F}{V_c/F}A_c+\frac{Q/F}{V_p/F}A_p,
\]
\[
\frac{dA_p}{dt}=\frac{Q/F}{V_c/F}A_c-\frac{Q/F}{V_p/F}A_p,
\qquad C=\frac{1000A_c}{V_c/F}.
\]

投与時に\(A_g\)へ投与量mgを加える。量はmg、時間はh、容積はL、濃度はng/mLである。見かけのパラメータを使うため、絶対バイオアベイラビリティ\(F\)を別途掛けない。\(A_c,A_p\)もこの経口パラメータ化に対応する計算上の量であり、実測した体内薬物量ではない。

\(k_a=1\ \mathrm{h}^{-1}\)を固定し、\(\mathrm{CL}/F\)、\(V_c/F\)、\(Q/F\)、\(V_p/F\)を対数スケールの最小二乗で求めた。重みには各集計値の\(\sqrt{\log(1+CV^2)/n}\)を用いる。式のCVは百分率を100で割った割合である。ただし同じ患者由来の指標間の共分散が不明なため、これは作業用の重みである。尤度に基づく信頼区間やモデル選択検定には使わない。

**表2．** 集計値から推定した係数。

| Parameter | Estimate |
| --- | ---: |
| \(\mathrm{CL}/F\) | 5.894 L/h |
| \(V_c/F\) | 117.5 L |
| \(Q/F\) | 15.40 L/h |
| \(V_p/F\) | 197.0 L |
| \(k_a\) | Fixed at 1 h⁻¹ |

同じ\(k_a\)を置いた1コンパートメントでは、4指標を同時には合わせられなかった。\(C_{\max}\)は122.4 ng/mL、\(\mathrm{AUC}_{0\text{–}24}\)は2,485.9 ng·h/mL、\(\mathrm{AUC}_{0\text{–}\infty}\)は7,426.5 ng·h/mL、半減期は39.1 hとなる。

![単回30 mgの観測集計値と1・2コンパートメントの比較](shared/giredestrant-interval-design/figures/01-fit.png)

**図1．** 単回投与集計値への適合。4指標への4係数の適合は独立検証ではない。

**2コンパートメントの4指標が一致すること自体は、検証の成功ではない。** 4個の自由パラメータを4個の集計値に合わせており、残差の自由度がない。図は4指標のうち\(C_{\max}\)、\(\mathrm{AUC}_{0\text{–}24}\)、半減期を表示しており、\(\mathrm{AUC}_{0\text{–}\infty}\)は上記の入力表と本文に示した。これはこのモデルでは、ピークが高く、終末相で濃度が緩やかに低下する推移を表せる。吸収速度も集計値だけから一意に決まらない。

## 反復投与時の濃度は過大に予測された {#_4}

[Original paper Table 2](https://pmc.ncbi.nlm.nih.gov/articles/PMC10722959/) ([2](#ref-2))の30 mg反復投与10例と比較する。

**表3．** 推定に使わなかった反復投与値との比較。

| Endpoint | Published geometric mean | Model | Model/published |
| --- | ---: | ---: | ---: |
| \(C_{\max,\mathrm{ss}}\) (ng/mL) | 266 | 322.5 | 1.21 |
| \(\mathrm{AUC}_{0\text{–}24,\mathrm{ss}}\) (ng·h/mL) | 4,320 | 5,090 | 1.18 |
| Cycle 2 Day 1 predose concentration (ng/mL) | 130 | 150.8 | 1.16 |

30 mg付近でも16–21%の過大予測が残る。さらに10、90、250 mgの反復投与で、\(C_{\max}\)の比はそれぞれ1.48、1.35、1.98だった。単回30 mgからの単純な用量比例外挿は、高用量まで十分に再現できていない。

![推定に使わなかった反復投与の公表値に対する予測比](shared/giredestrant-interval-design/figures/02-holdout.png)

**図2．** 未使用の反復投与集計値に対するモデル比。

原著は概ね用量比例性を報告しているが、それは全用量でこの簡略モデルの絶対値が正確という意味ではない。群の違い、少数例、集計方法、個体差、モデル構造などが差に寄与し得る。ここで原因を時間依存CLや非線形吸収に決めつけることはしない。

また、これは同じ試験の別の集計値による点検であり、参加者の重複を除いた分割でも外部検証でもない。蓄積比も指標ごとに対象例数が異なるため、異なる群の幾何平均を割って個人の蓄積比を復元してはいない。以降の投与間隔比較は、**この構造と線形性を仮定した相対比較**として扱う。

## 同じ平均量でも濃度変動は変わる {#_5}

比較は周期的な定常状態で行う。全条件で同一製剤・同じバイオアベイラビリティと吸収速度、時間に依存しないPKパラメータを仮定する。12、24、48時間の投与間隔を公平に比べるため、AUCは同じ48時間の窓に揃える。

\[
AUC_{48}=\frac{48}{\tau}\frac{1000D}{CL/F}.
\]

平均投与量\(D/\tau\)が等しければ\(\mathrm{AUC}_{48}\)も等しい。これはモデルの代数的な性質であり、シミュレーションから得た新しい臨床的知見ではない。

**表4．** 同じ平均量の周期定常状態比較。

| Hypothetical schedule | \(C_{\max}\) (ng/mL) | Predose concentration (ng/mL) | \(\mathrm{AUC}_{48}\) (ng·h/mL) |
| --- | ---: | ---: | ---: |
| 15 mg Q12h | 253.5 | 173.1 | 10,180 |
| 30 mg Q24h | 322.5 | 150.8 | 10,180 |
| 60 mg Q48h | 471.3 | 121.4 | 10,180 |

24時間ごとの投与に比べ、12時間ごとの分割ではピークが低く、直前濃度が高い。48時間ごとでは反対になる。半減期が約43時間あっても、隔日投与でピークと谷の違いが消えるわけではない。

### 仮想患者では何を変動させたか {#_6}

個人別PKや公表された共分散行列を取得できていないため、集団PopPKを推定したとはしない。条件付きの仮想患者2,048人を作り、\(\mathrm{CL}/F\)だけを対数正規分布で変動させた。

\[
(CL/F)_i=(CL/F)_{\mathrm{fit}}\exp(\eta_i),
\qquad\eta_i\sim N\{0,\log(1+CV_{CL}^{2})\}.
\]

CVは30%または60%という仮定である。集計PKのばらつきをそのまま個体間変動へ置き換えた値ではない。CLの中央値を推定値に置き、各仮想患者にすべての投与条件を適用する比較とした。容積、吸収、共変量、測定誤差は変動させていない。

**表5．** CLのみを変動させた仮想患者における投与条件間の濃度比。

| Endpoint | Median | Virtual-individual 5th–95th percentiles |
| --- | ---: | ---: |
| 15 mg Q12h: \(C_{\max}\) | 0.787 | 0.651–0.891 |
| 15 mg Q12h: predose | 1.147 | 1.061–1.331 |
| 60 mg Q48h: \(C_{\max}\) | 1.460 | 1.234–1.740 |
| 60 mg Q48h: predose | 0.806 | 0.633–0.911 |

![定常状態の濃度曲線と、同じ仮想患者内での投与条件の比較](shared/giredestrant-interval-design/figures/03-regimens.png)

**図3．** 周期定常状態の濃度と条件付き仮想患者ごとの投与条件間の濃度比。

この範囲は患者間の仮定上の分布であり、推定値の信頼区間でも実患者に対する予測区間でもない。CV30%の結果も配布表に収録した。集計値からのパラメータ推定不確実性は分布として伝播していない。したがって、この分布幅に推定不確実性が含まれるとは解釈しない。

別に\(k_a=0.5,2,4\ \mathrm{h}^{-1}\)へ固定し直して、同じ4指標から再推定した。30 mg Q24hの\(C_{\max}\)は320.9–326.2 ng/mLと近い一方、単回\(T_{\max}\)は0.92–2.74 hとなった。公表中央値1.75 hと比較しても、吸収の時間経過は十分に特定できていない。投与間隔による変化の方向はこの感度範囲で共通だったが、これで全構造の不確実性を覆ったとはいえない。

## ピークが下がれば徐脈も減るのか {#_7}

臨床原著では、単剤の治療中に徐脈が記録された患者は以下の通りだった。薬剤との因果関係を問わない発現数である。[Clinical paper Table 2](https://pmc.ncbi.nlm.nih.gov/articles/PMC10870118/) ([3](#ref-3))

**表6．** 単剤群で記録された徐脈。

| Daily dose cohort | Bradycardia |
| --- | ---: |
| 10 mg | 0/6 |
| 30 mg | 3/41 |
| 90/100 mg, pooled in the paper | 6/55 |
| 250 mg | 2/9 |

この非無作為化の少数例集計を、個人の濃度に対応させたE–R曲線としては使えない。30 mg群には併用のβ遮断薬とジゴキシンに起因すると判断されたGrade 2事象も含まれる。観察期間や背景の違いもあり、用量群の比較から新しい投与間隔の発現率を予測しない。

心電図解析の原著では、初回投与後の心拍変化には明確な用量・曝露依存性がなく、定常状態では曝露に関連した低下があり、Day 15以降に安定した。つまり急性のピークだけでは説明しにくい遅れがある。([4](#ref-4))

この論文のQTcモデルの係数は公開されているが、それを心拍数モデルの係数として代用することはできない。今回確認した公開資料からは、心拍低下の\(\mathrm{EC}_{50}\)や遅延速度を推定できる個人別時系列と係数が揃わなかった。2026年の機序研究も、ゼブラフィッシュで核内ERシグナルの関与を支持するものであり、人で分割投与が徐脈を減らすことの証明ではない。([5](#ref-5))

したがって、**\(C_{\max}\)が下がることと、徐脈が減ることは切り離す。** 遅い反応が平均曝露に強く支配されるなら、同じ平均曝露のままピークだけを動かしても、心拍への影響はほとんど変わらない可能性もある。これは検証すべき仮説であり、今回のPK計算が示した事実ではない。

## 標的作用が維持されるともまだいえない {#_8}

エストロゲン受容体へのトレーサー取り込みを測るFES-PETでは評価可能14例のうち11例で90%を超える取り込み低下が報告されている。しかし、これだけでは濃度と作用の関係の傾きや\(\mathrm{EC}_{50}\)を推定できない。まして、隔日投与の48時間目に十分な作用が残るという根拠にはならない。FES取り込みの抑制は、臨床効果の閾値でもない。([3](#ref-3))、([6](#ref-6))

今回の公開集計では、濃度と心拍の同じ患者内での関係や、Day 15頃までの適応過程を同時に推定できない。したがって、ピークへの反応と遅い平均曝露への反応のどちらが支配的か、谷の低下が標的作用を変えるかは、今回のモデルでは分離されていない。

## 考察 {#_9}

単回投与の集計値から、ピークと終末相を両立する簡略モデルは構成できた。ただし、未使用の反復投与値には過大予測があり、絶対濃度の精密な予測としては不十分だった。その限界を残した条件付き比較では、同じ平均量の分割投与でピークが下がり、隔日投与では谷が下がった。

一方で、分割投与による徐脈の減少、隔日投与の作用維持、臨床的に最適なレジメンは示していない。公開集計値から進める計算と、個人別PK/PDがなければ進めない判断の境界が、この例では明確になる。

## データとコードの公開 {#article-availability}

解析はPython、NumPy、SciPy、pandas、Matplotlibで実行した。入力値・コード・集計表・図の生成手順を配布する。原著の図、個票、条件付きアクセス資料は再配布しない。


[解析コード・入力値・集計表・再実行手順](shared/giredestrant-interval-design/giredestrant-analysis.zip)

## 参照 {#article-references}

1. <span id="ref-1"></span>Roche. (2026, October 1). *Roche’s giredestrant combination significantly improved progression-free survival in ER-positive advanced breast cancer in phase III evERA data published in The New England Journal of Medicine* [Press release]. [https://www.roche.com/media/releases/med-cor-2026-10-01](https://www.roche.com/media/releases/med-cor-2026-10-01)
2. <span id="ref-2"></span>Malhi, V., Agarwal, P., Gates, M. R., Liu, L., Wang, J., De Bruyn, T., Lam, S., Eng-Wong, J., Perez-Moreno, P., Chen, Y.-C., & Yu, J. (2023). Optimizing early-stage clinical pharmacology evaluation to accelerate clinical development of giredestrant in advanced breast cancer. *Cancer Research Communications*, *3*(12), 2551–2559. [https://doi.org/10.1158/2767-9764.CRC-23-0324](https://doi.org/10.1158/2767-9764.CRC-23-0324)
3. <span id="ref-3"></span>Jhaveri, K. L., Bellet, M., Turner, N. C., Loi, S., Bardia, A., Boni, V., Sohn, J., Neilan, T. G., Villanueva-Vázquez, R., Kabos, P., García-Estévez, L., López-Miranda, E., Pérez-Fidalgo, J. A., Pérez-García, J. M., Yu, J., Fredrickson, J., Moore, H. M., Chang, C.-W., Bond, J. W., . . . Lim, E. (2023). Phase Ia/b study of giredestrant ± palbociclib and ± luteinizing hormone-releasing hormone agonists in estrogen receptor–positive, HER2-negative, locally Advanced/Metastatic breast cancer. *Clinical Cancer Research*, *30*(4), 754–766. [https://doi.org/10.1158/1078-0432.CCR-23-1796](https://doi.org/10.1158/1078-0432.CCR-23-1796)
4. <span id="ref-4"></span>Brooks, L., Dolton, M., Langenhorst, J., Yoshida, K., Lien, Y. T. (., Malhi, V., Li, C., Perez‐Moreno, P., Bond, J., Chen, Y., & Yu, J. (2023). Concentration QTc analysis of giredestrant: Overcoming QT/heart rate confounding in the presence of drug‐induced heart rate changes. *Clinical and Translational Science*, *16*(5), 823–834. [https://doi.org/10.1111/cts.13491](https://doi.org/10.1111/cts.13491)
5. <span id="ref-5"></span>Basu, S., Rosas Diaz, A. N., Narvaez-Paliza, J. M., Curtin, C., Kurella, S., Urias, M., More Verde, L., Patel, J. M., & Asnani, A. (2026). Selective estrogen receptor degraders induce bradycardia by modulating nuclear estrogen signaling. *JACC: Basic to Translational Science*, *11*(2), Article 101454. [https://doi.org/10.1016/j.jacbts.2025.101454](https://doi.org/10.1016/j.jacbts.2025.101454)
6. <span id="ref-6"></span>Lim, E., Yu, J., Li, C., Shah, M. D., Eng-Wong, J., Pérez-Moreno, P. D., & Jhaveri, K. (2026). Optimizing dose selection in oncology: The rationale for the clinical dose selection of giredestrant, an oral selective estrogen receptor degrader. *Expert Opinion on Investigational Drugs*, *35*(1), 19–28. [https://doi.org/10.1080/13543784.2026.2613290](https://doi.org/10.1080/13543784.2026.2613290)

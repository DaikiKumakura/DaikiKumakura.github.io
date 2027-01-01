## 背景と目的 {#article-introduction}

血漿中の薬物濃度が下がっても、腫瘍内の作用が同じ速さで弱くなるとは限らない。ただし、「腫瘍に多く入る薬だから投与間隔を延ばせる」ともいえない。必要なのは、腫瘍にどれだけ分布するかに加えて、濃度や作用がどの速さで変わるかという情報である。

経口の選択的エストロゲン受容体分解薬（SERD）であるimlunestrantには、血漿PopPK、ヒト腫瘍中濃度、術前生検の薬力学データが公開されている。それらを照合し、同じ1日平均量を分割・隔日投与する計算を行った。**血漿で起きる変化は計算できる一方、腫瘍への集積の報告だけでは、隔日投与の作用維持を予測できなかった。**

文献確認日は2026年10月20日。米国では2025年に特定のESR1変異を持つ進行・転移乳がんに単剤で承認され、2026年にはabemaciclibとの併用も承認された。以下は承認された400 mg 1日1回を比較の基準に置く公開情報の解析であり、実際の投与変更を提案するものではない。([1](#ref-1))、([2](#ref-2))

## 問いと用途 {#_1}

**QOI**は、1日平均400 mgを保ったまま投与間隔を変えると、血漿のピーク・投与前濃度と、血漿濃度より遅れて変化すると仮定した指標の最低値がどの程度変わるか、である。加えて、公開されたヒト腫瘍の測定から、その遅れを決められるかを問う。

**COU**は、公開モデルを用いた条件付きの比較と、次に必要な測定の整理である。腫瘍内の有効濃度、ER分解の維持率、奏効や無増悪生存期間を予測する解析ではない。200 mgを12時間ごと、800 mgを48時間ごとという条件も、空腹時・同一製剤・同一の吸収と時間非依存のPKを仮定した計算上の比較である。

## 血漿と腫瘍で公開されているものは異なる {#_2}

**表1．** 公開資料の範囲。

| Source | Available evidence | Not established here |
| --- | --- | --- |
| FDA and EMA assessments | Plasma PopPK coefficients, variability and dose-level summaries | New individual-level NLME fitting |
| EMBER-2 preoperative study | Tumor/plasma comparison and pre/post ER, PR and Ki-67 | Human tumor concentrations and ER recovery after interruption |
| Preclinical mechanistic studies | Animal tumor exposure and effect time courses | Human tumor elimination or alternate-day efficacy |

以下では、実測集計値からの用量と曝露の関係の推定、公表PopPKの再構成、未同定の時間定数を置いた感度解析を分ける。([FDA assessment report Table 19.2](https://www.accessdata.fda.gov/drugsatfda_docs/nda/2025/218881Orig1s000MultidisciplineR.pdf) ([3](#ref-3)))、([4](#ref-4))

## 用量と曝露の関係を集計値から推定する {#_3}

まず[EMA審査資料のTable 8](https://www.ema.europa.eu/en/documents/assessment-report/inluriyo-epar-public-assessment-report_en.pdf)のDay 15の実測集計PKを使った。AUCと\(C_{\max}\)では評価人数が異なる。

**表2．** Day 15の実測集計PK。

| Daily dose | Geometric mean \(\mathrm{AUC}_{0\text{–}24}\) (ng·h/mL), n | Geometric mean \(C_{\max}\) (ng/mL), n |
| --- | ---: | ---: |
| 200 mg | 894, 14 | 62.3, 19 |
| 400 mg | 2,480, 19 | 164, 21 |
| 600 mg | 3,390, 9 | 204, 18 |
| 800 mg | 3,670, 14 | 247, 15 |

\[
\log E_D=\alpha+\beta\log(D/400)
\]

を各指標に別々に当てはめる。\(E_D\)は用量\(D\)での群の幾何平均である。各群について\(s=\sqrt{\log(1+CV^2)/n}\)と置き、対数残差を\(s\)で割った値の二乗和を最小化した。重みは\(1/s^2\)であり、CVは百分率を100で割った割合を用いた。これは群内濃度指標の対数正規性と、群間の独立性を近似した作業用の重みである。

推定した用量指数\(\beta\)はAUCで**1.039**、\(C_{\max}\)で**1.009**だった。4群の集計値では、概ね用量比例という記述と整合する。ただし、これは集計値への記述的な重み付き回帰である。個人別NLMEや非線形性の検定ではなく、1回量800 mgの隔日投与を臨床的に検証した結果でもない。群間の違いがあり、各群の症例数も限られるため、この回帰から臨床的な信頼区間は示さない。

## 公表PopPKを再構成する {#poppk}

公表モデルは、吸収のトランジット構造を持つ2コンパートメントである。FDA資料の最終係数を使う際、\(V_c/F\)を8,120 Lのまま乳がん患者へ適用しないことが重要だった。進行・転移乳がんの集団には別の補正係数が設定されているため、今回は体重68.2 kgに固定して

\[
(V_c/F)_{\mathrm{mBC}}=8120(1-0.469)=4311.72\ \mathrm{L}
\]

とする。EMA資料にもこの集団で約4,310 Lと記載されている。

**表3．** 再構成に使った係数。

| Parameter | Value |
| --- | ---: |
| \(\mathrm{CL}/F\) | 166 L/h |
| \(Q/F\) | 256 L/h |
| \(V_c/F\), mBC | 4,311.72 L |
| \(V_p/F\) | 2,280 L |
| Mean transit time, MTT | 1.84 h |

今回の実装では3個の直列入力状態\(B_1,B_2,B_3\)を置き、\(k_{tr}=3/MTT\)とした。

\[
\dot B_1=-k_{tr}B_1,\quad
\dot B_j=k_{tr}(B_{j-1}-B_j)\quad(j=2,3),
\]
\[
\dot A_c=k_{tr}B_3-\frac{CL/F+Q/F}{V_c/F}A_c
+\frac{Q/F}{V_p/F}A_p,
\]
\[
\dot A_p=\frac{Q/F}{V_c/F}A_c-\frac{Q/F}{V_p/F}A_p,
\qquad C_p=\frac{1000A_c}{V_c/F}.
\]

投与時に\(B_1\)へ用量mgを加え、時間h、容積L、濃度ng/mLで計算する。見かけの係数を使うため、添付文書の絶対バイオアベイラビリティ約10%をもう一度掛けない。各区画の薬物量は、経口投与モデル上の計算値である。

これは公表された構造と係数に基づく再構成であり、元のNONMEMコードの再実行ではない。3状態の総平均滞在時間をMTTと定義する実装上の規約を明示し、同じMTTで入力状態数を1または4に変えた比較も配布表に残した。入力状態数1、3、4で400 mg QDの\(C_{\max}\)は130.6、138.4、140.5 ng/mL、隔日投与／QDのピーク比は1.361、1.395、1.402だった。今回の範囲では方向は同じだが、吸収構造まで臨床的に検証したことにはならない。

### 絶対値を点検する {#_4}

再構成モデルの終末半減期は**29.99 h**となり、公表値30 hと整合した。400 mg QDでの\(\mathrm{AUC}_{0\text{–}24}\)は**2,409.6 ng·h/mL**、\(C_{\max}\)は**138.4 ng/mL**だった。実測集計値2,480、164に対して、それぞれ0.972倍、0.844倍である。

![用量別の実測集計PK、記述的回帰、公表PKモデル再構成の比較](shared/imlunestrant-tumor-interval/figures/01-exposure-check.png)

**図1．** 実測集計PKと回帰・再構成モデルの比較。

200 mgと800 mgのAUCは実測集計値に対してそれぞれ1.35倍、1.31倍となり、すべての群の幾何平均を同じ精度で再現してはいない。また、公表モデルの推定には元の試験データも使われている。これは独立した外部検証ではなく、今回の実装と集計値の記述的な点検である。添付文書の集団平均や異なる群の幾何平均に近いことも、個人のPKが検証できた証拠にはしない。

## 同じ平均量のまま間隔を変える {#_5}

周期的な定常状態を求め、共通の48時間窓で比較した。

\[
AUC_{48}=\frac{48}{\tau}\frac{1000D}{CL/F}.
\]

線形・時間非依存PKで\(D/\tau\)が同じなら、48時間AUCは同じになる。これはモデルの性質であり、臨床的な同等性を示すものではない。

**表4．** 同じ平均量の周期定常状態。

| Hypothetical schedule | Plasma \(C_{\max}\) (ng/mL) | Plasma predose (ng/mL) | \(\mathrm{AUC}_{48}\) (ng·h/mL) |
| --- | ---: | ---: | ---: |
| 200 mg Q12h | 114.3 | 86.0 | 4,819.3 |
| 400 mg Q24h | 138.4 | 71.7 | 4,819.3 |
| 800 mg Q48h | 193.1 | 51.8 | 4,819.3 |

隔日投与では、平均濃度が同じでも高いピークと低い谷が生じた。なお、吸収が遅れるモデルでは血漿の厳密な最低値が投与前から少しずれる場合がある。表は投与前の値を示し、次の遅れ指標では間隔全体の最低値を求める。

## ヒト腫瘍中の「約15倍」は何を意味するか {#15}

EMBER-2では、200–800 mg QDで治療された10例のDay 15腫瘍中濃度が、**同日の投与前血漿濃度と比べて約15倍、範囲5–31倍**と報告されている。([5](#ref-5))

ここは注意が必要である。対応する図の腫瘍はµg/kg、血漿はµg/Lで示される。報告された集積の目安であって、非結合濃度の平衡分配係数ではない。腫瘍採取の最終投与後時刻も揃った時系列としては分からず、約15という値から腫瘍消失半減期は推定できない。範囲5–31も信頼区間ではない。[Preclinical/translational paper Fig. 3E](https://doi.org/10.1158/0008-5472.CAN-24-2608) ([6](#ref-6))

術前の生検ではERやKi-67の低下も観察された。

**表5．** 術前生検のERとKi-67変化。

| Daily dose | ER-evaluable participants | Geometric mean ER change (90% CI) | Geometric mean Ki-67 change in all evaluable participants |
| --- | ---: | ---: | ---: |
| 200 mg | 22 | −89% (−96 to −72) | −69% |
| 400 mg | 27 | −82% (−91 to −60) | −71% |
| 800 mg | 26 | −70% (−78 to −59) | −72% |

ERの低下は用量と単調に並ばず、200 mg群は後から追加された非無作為化コホートである。ここから低用量の優越性や濃度–作用の\(\mathrm{EC}_{50}\)を推定しない。また、これは未治療の早期乳がんでの約2週間の投与前後比較であり、承認対象の進行乳がんと同じ集団ではない。[EMBER-2 Table 2](https://pmc.ncbi.nlm.nih.gov/articles/PMC11609621/) ([5](#ref-5))

これらは「人の腫瘍へ薬物が到達し、生物学的変化が起きる」という裏付けになる。しかし、投与間隔を延ばしたときにERや増殖指標が戻る速さを測ったデータではない。

## 時間定数を決められないことを感度解析で確認する {#_6}

血漿に対して遅れて動く仮想の濃度指標\(X\)を置く。

\[
\dot X=k_e(C_p-X),\qquad t_{1/2,e}=\frac{\log2}{k_e}.
\]

これは血漿と同じ濃度単位を持つ**仮想の効果コンパートメント**である。総腫瘍濃度、遊離腫瘍濃度、ER残存量そのものではない。\(t_{1/2,e}\)も腫瘍からの消失半減期ではなく、血漿変化への平衡化半減期である。

2、12、48 hという値を仮定し、血漿濃度の変動がどの程度小さくなるかを比べた。これらはヒトデータから推定した値でも、マウスの結果を移植した値でもない。定数倍の集積係数を掛けても、同じ指標の投与条件間比ではその定数が消える。したがって「約15倍」を掛けるだけでは、間隔変更への答えは増えない。

![血漿濃度と、48時間の平衡化半減期を仮定した濃度指標](shared/imlunestrant-tumor-interval/figures/02-plasma-filter.png)

**図2．** 血漿濃度と仮想の遅れ指標。腫瘍PKの予測ではない。

遅い指標では血漿のピークと谷が平滑化される。この図の右側はヒト腫瘍PKの予測ではなく、仮定を変えると解釈が変わることを示す対照である。

### 公表された個体差も残す {#_7}

\(\mathrm{CL}/F\)、\(V_c/F\)、MTTの公表個体間CVは50.5%、69.1%、47.7%だった。これを\(\omega^2=\log(1+CV^2)\)で対数正規分布へ変換し、CLとVcの対数ランダム効果の相関0.618を残して1,024人を生成した。同じ仮想患者で全投与条件を比較する。

体重は68.2 kg、集団効果はmBCに固定した条件付き分布である。公表された\(F\)の機会間変動35.4%と残差誤差は再現していない。MTTと他のランダム効果は独立とし、固定効果の推定不確実性も伝播していない。実際の患者集団全体を代表する分布とは扱わない。

**表6．** 同じ仮想患者での隔日投与と毎日投与の比。

| Endpoint | Median | Virtual-individual 5th–95th percentiles |
| --- | ---: | ---: |
| Plasma \(C_{\max}\) | 1.392 | 1.191–1.652 |
| Plasma predose | 0.730 | 0.553–0.847 |
| Minimum hypothetical index: equilibration half-time 2 h | 0.728 | 0.546–0.847 |
| Same: 12 h | 0.821 | 0.695–0.905 |
| Same: 48 h | 0.947 | 0.911–0.972 |

![仮定する平衡化半減期による最低値の条件間比の変化](shared/imlunestrant-tumor-interval/figures/03-minimum-sensitivity.png)

**図3．** 平衡化半減期を変えた最低値の感度解析。

表のパーセンタイルは条件付きの患者間範囲であり、信頼区間や臨床の薬効予測区間ではない。仮想指標の比0.947も、ER分解や薬効を94.7%維持できるという意味ではない。

### 「緩衝される」ために必要なのは速さの情報 {#_8}

この線形フィルターに周期\(T\)の正弦波を入れると、その成分の振幅比は

\[
G(T)=\frac{1}{\sqrt{1+(2\pi/(Tk_e))^2}}
\]

となる。48時間周期の成分を4分の1以下にするには、平衡化半減期が約**20.51 h以上**必要になる。これは基本周波数の成分だけの数学的な条件であり、任意波形の振幅全体、腫瘍作用の必要条件、臨床的な許容基準ではない。

この計算が示すのは、集積の倍率とは別に、比較したい投与間隔に対する時間尺度を知らなければならないという点である。

## 考察 {#_9}

ヒトの投与前血漿と手術時腫瘍の測定は、腫瘍への集積を示す情報である。しかし、最終投与後の濃度低下やER回復の速度までは決まらない。総濃度と非結合濃度、ER量と増殖指標も同じ量ではない。

前臨床で最終投与後96時間まで作用が続いたという報告を、ヒトでのER回復速度の推定には使わなかった。培養細胞で処理中にER低下が続く結果も、薬剤除去後の回復曲線とは異なる。([6](#ref-6))、([7](#ref-7))

同じ平均量を隔日にまとめたときの血漿のピーク上昇と投与前濃度低下は計算できた。その差が腫瘍内でどれだけ緩衝されるかは公開ヒトデータから決まらず、集積倍率を根拠に隔日投与の作用維持を結論することはできなかった。

## データとコードの公開 {#article-availability}

解析はPython、NumPy、SciPy、pandas、Matplotlibで実行した。0.25 h刻みで周期解を評価し、細かい刻みと別の常微分方程式ソルバーによる解でも点検した。原著図や個人データは再配布せず、入力値・原コード・生成図表を配布する。


[解析コード・入力値・集計表・再実行手順](shared/imlunestrant-tumor-interval/imlunestrant-analysis.zip)

## 参照 {#article-references}

1. <span id="ref-1"></span>US Food and Drug Administration. (2025). *FDA approves imlunestrant for ER-positive, HER2-negative, ESR1-mutated advanced or metastatic breast cancer*. [https://www.fda.gov/drugs/resources-information-approved-drugs/fda-approves-imlunestrant-er-positive-her2-negative-esr1-mutated-advanced-or-metastatic-breast](https://www.fda.gov/drugs/resources-information-approved-drugs/fda-approves-imlunestrant-er-positive-her2-negative-esr1-mutated-advanced-or-metastatic-breast)
2. <span id="ref-2"></span>Eli Lilly and Company. (2026, September). *INLURIYO (imlunestrant) tablets* [Package insert]. U.S. Food and Drug Administration. [https://www.accessdata.fda.gov/drugsatfda_docs/label/2026/218881s001lbl.pdf](https://www.accessdata.fda.gov/drugsatfda_docs/label/2026/218881s001lbl.pdf)
3. <span id="ref-3"></span>US Food and Drug Administration. (2025). *INLURIYO (imlunestrant), NDA 218881: Multi-discipline review*. [https://www.accessdata.fda.gov/drugsatfda_docs/nda/2025/218881Orig1s000MultidisciplineR.pdf](https://www.accessdata.fda.gov/drugsatfda_docs/nda/2025/218881Orig1s000MultidisciplineR.pdf) [Table 19.2, PDF pp. 242–243.]
4. <span id="ref-4"></span>European Medicines Agency. (2025). *Inluriyo: EPAR public assessment report*. [https://www.ema.europa.eu/en/documents/assessment-report/inluriyo-epar-public-assessment-report_en.pdf](https://www.ema.europa.eu/en/documents/assessment-report/inluriyo-epar-public-assessment-report_en.pdf) [Tables 8–9 and population PK assessment.]
5. <span id="ref-5"></span>Neven, P., Stahl, N., Vidal, M., Martín, M., Kaufman, P. A., Harbeck, N., Hunt, K. K., Carter, S., Bidard, F.-C., Fasching, P. A., Aftimos, P., Wheatley, D., Hamilton, E., Aft, R., Kulkarni, S., Schmid, P., Bhave, M., Ismail-Khan, R., Karacsonyi, C., . . . Ciruelos, E. (2024). A preoperative window-of-opportunity study of oral SERD, imlunestrant, in newly diagnosed ER-positive, HER2-negative early breast cancer: Results from the EMBER-2 study. *Clinical Cancer Research*, *30*(23), 5304–5313. [https://doi.org/10.1158/1078-0432.CCR-24-2113](https://doi.org/10.1158/1078-0432.CCR-24-2113)
6. <span id="ref-6"></span>Bhagwat, S. V., Mur, C., Vandekopple, M., Zhao, B., Shen, W., Marugán, C., Capen, A., Kindler, L., Stephens, J. R., Huber, L., Castanares, M. A., Garcia-Tapia, D., Cohen, J. D., Bastian, J., Mattioni, B., Yuen, E., Baker, T. K., Rodriguez Cruz, V., Fei, D., . . . de Dios, A. (2024). Imlunestrant Is an oral, brain-penetrant selective estrogen receptor degrader with potent antitumor activity in ESR1 wild-type and mutant breast cancer. *Cancer Research*, *85*(4), 777–790. [https://doi.org/10.1158/0008-5472.CAN-24-2608](https://doi.org/10.1158/0008-5472.CAN-24-2608)
7. <span id="ref-7"></span>Sherman, S., Sandusky, Z. M., Russo, D., Zak, D., Nardone, A., Friel, D., Hermida-Prado, F., Heraud, C., Kuziel, G., Verma, A., Gaglia, G., Kabraji, S., Nguyen, Q.-D., Santagata, S., Fanning, S. W., & Jeselsohn, R. (2025). Imlunestrant a next-generation oral SERD overcomes ESR1 mutant resistance in estrogen receptor–positive breast cancer. *JCI Insight*, *10*(12), Article e188051. [https://doi.org/10.1172/jci.insight.188051](https://doi.org/10.1172/jci.insight.188051)

<span id="_10"></span>

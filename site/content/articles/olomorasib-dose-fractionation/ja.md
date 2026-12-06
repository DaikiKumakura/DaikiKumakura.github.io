Olomorasibを150 mgずつ1日2回（BID）投与する代わりに、100 mgずつ1日3回（TID）に分けると、同じ300 mg/日でも血中に入る量は増えるのか。それとも変わるのは主にピークと最低濃度なのか。公開された薬物動態（PK）データにモデルを当てはめて比較した。

公開データからは、少量分割による総曝露の増加ははっきりとは支持されなかった。一方、8時間ごとに分ける場合と、夜間に12時間空ける場合とでは、最低濃度の予測が異なった。用量に対する曝露の頭打ちと、服用間隔は分けて考える必要がある。

## 背景と目的 {#300-mg}

Olomorasib（LY3537982）はKRAS G12C阻害剤である。2026年に報告された単剤の第1相試験では、195人に50・100・150・200 mgをBIDで投与した。原著は、PKが50–150 mgで用量比例的に増え、150–200 mgの間では頭打ちになると記述している。終末半減期は約3時間とされる ([1](#ref-1))。併用開発でも、pembrolizumabとの第1/2相試験で50・100・150 mg BIDが評価されている ([2](#ref-2))。本記事は単剤のPKに限定する。

「頭打ち」という記述だけで吸収の飽和を仮定すると、少量分割に有利な結論が前提に入り込む。そこで、実測のAUCから比例モデルと飽和モデルを同じ条件で比較する。

解析の問い（question of interest, QOI）は、150 mg BIDと100 mg TIDで、1日の血中濃度–時間曲線下面積（AUC）・最高濃度（Cmax）・最低濃度（Cmin）がどう変わり、その予測が公開データからどこまで支持されるか、である。使用の文脈（context of use, COU）は、次のPK比較で調べる用量・間隔の仮説形成に限る。臨床の処方変更、薬効の維持、安全性の改善を予測する目的には使わない。

## 方法

### 使用データ {#_1}

原著の報告として、Supplementary Fig. 2のA・Bは、全用量の定常状態における平均血漿濃度と、12時間の曲線下面積（AUC12）を示している ([3](#ref-3))。同じ図のSource Dataから、Supplementary Fig. 2Aの平均濃度36点（4用量×9時点）と、Supplementary Fig. 2Bの定常状態AUC12の212件を抽出した ([4](#ref-4))。原著はAUCを非コンパートメント解析で算出している ([1](#ref-1))。濃度は血漿のng/mL、AUC12はng·h/mLである。図の目視による数値化ではなく、公開された数値を使った。80%の標的阻害を得る標的有効濃度（TEC80）に基づく帯はモデル由来であり、解析に使っていない。

以下の集計と推定は本記事の再集計である。

表1. 公開AUC12の用量別集計（BID）。AUC12は定常状態の12時間AUC（ng·h/mL）、CVは変動係数。

| BID dose (mg) | AUC records | AUC geometric mean | AUC median | Geometric CV (%) |
| --- | ---: | ---: | ---: | ---: |
| 50 | 16 | 589 | 658 | 47.4 |
| 100 | 37 | 1,393 | 1,329 | 62.9 |
| 150 | 146 | 1,855 | 1,899 | 57.9 |
| 200 | 13 | 2,096 | 1,974 | 72.4 |

件数は患者数ではない。212件の元IDラベルは201種類で、8種類が複数用量に現れる。同じIDと同じ用量の重複はなかった。原著本文の用量別開始患者数は15・33・134・13人（計195人）であり ([1](#ref-1))、PK表の件数16・37・146・13とは一致しない。投与量変更や採血時点を含む完全な対応情報はなく、IDを独立した患者として検証できたわけでもない。

幾何CVは、対数AUCの標本分散Vから√(exp(V)−1)として計算した。推定には公開されたAUC記録を用い、再標本化では同じ元IDを持つ記録をまとめて抽出する。用量群の患者背景や投与変更の影響を調整した因果比較にはしない。原著では、用量漸増期の初期21日間を終えた後、安全性評価と承認を経て患者内で増量できる設計だった ([1](#ref-1))。したがって、同じIDが別用量に現れること自体は設計と矛盾しない。ただし、この規定だけで公開PK表の全IDの対応や採血機会を確定したことにはならない。平均濃度曲線の各時刻の人数と標準偏差（SD）はこの公開値から得られず、個人濃度の非線形混合効果モデル（NLME）による推定も行わない。

### 用量–曝露モデル {#_2}

BIDの1回量Dに対して、次の2種類を当てはめた。M0は原点を通る比例モデル、M1は2パラメータの飽和モデルである。

\[
M_0:\quad AUC_{12}(D)=aD
\]
\[
M_1:\quad AUC_{12}(D)=\frac{A_{\max}D}{D_{50}+D}.
\]

各AUC12の対数を使い、対数残差の二乗和を最小にした。パラメータは、aが傾き（ng·h/mL/mg）、Amaxが曲線の上限（ng·h/mL）、D50が上限の半分に達する1回量（mg）である。M1は経験的な曲線であり、腸管の吸収機構を同定するモデルではない。用量群の件数が異なるため、記録の多い150 mg群の寄与も大きい。

### 時間曲線モデル {#_3}

濃度の時間変化には、吸収ラグ付きの1-コンパートメントモデルを用いた。k は消失速度定数、ka は1次の吸収速度定数である。

\[
\dot A_g=-k_a A_g,\qquad
\dot C=k_a A_g-kC.
\]

この式では濃度に換算した消化管量Agを用い、投与のラグ時間後にAUC12(D)×kを加える。見かけの分布容積や絶対バイオアベイラビリティは別々には推定していない。k・ka・ラグ時間は、150 mgの平均濃度9点に対数残差で当てはめた。濃度尺度も自由に推定するため、平均濃度曲線のAUC尺度と、個別AUCの幾何平均を同じ推定量として強制的に合わせていない。

他の用量では、k・ka・ラグ時間を固定し、濃度尺度だけを合わせ直した。この確認は、形の差を見るためのものである。

### 投与条件の周期計算と再標本化 {#tidtid}

24時間の周期的な定常状態を計算した。各投与の吸収は独立に繰り返され、投与頻度そのものが食事条件や吸収機構を変えないと仮定する。BID由来の用量–AUC曲線をTIDに使えることは、データから確認できていない。

比較した条件は、150 mg BID（0・12時間）、100 mg TID（0・8・16時間）、夜間を長くした100 mg TID（0・6・12時間、次の日まで12時間空く。以下100TID_6_6_12）、および100 mg BIDと200 mg BIDである。指標は24時間AUC（AUC24）、Cmax、Cminで、各モデルの150 mg BIDを1とした比で示す。Cminは24時間全体を探索した最小値の数値近似であり、任意の採血時刻や投与直前値ではない。結果は定常状態で各投与後の濃度推移を重ね合わせたものであり、初回投与からの移行期ではない。

不確実性は二つの方法で調べた。一つは、元IDラベルを単位に1,000回再標本化し、M1を再推定する方法である。同じラベルの用量違いを切り離さないための処理だが、元データの被験者識別や投与履歴が検証されたわけではない。最適化ではD50の上限を10,000,000 mgに置いた。もう一つは、M1の係数を点推定に固定し、用量モデルの対数残差を中心化して2,048組を再抽出し、条件付きの曝露倍率とする方法である。個体間変動（IIV）、投与時点間の差、測定誤差はこの倍率から分離できない。

形の感度解析では、原著の終末半減期の90%信頼区間の端（2.79 hと3.14 h）とモデル値、およびkaの0.5・1・2倍を用いた。前者は集団要約の推定精度、後者は任意の仮定変更であり、患者のIIVや同時95%予測区間ではない。

乱数は固定した（seed 20261024）。

## 結果

### 用量–曝露関係は比例と飽和を区別できなかった

表2. 用量–曝露モデルの当てはめ（対数AUC12、全212件）。

| Model | Estimated coefficients | Sum of squared log residuals |
| --- | --- | ---: |
| Proportional M0 | a = 12.452 ng·h/mL/mg | 62.867 |
| Saturating M1 | Amax = 14,587 ng·h/mL; D50 = 1,035 mg | 62.667 |

M1は1パラメータ多いが、残差二乗和の減少は0.32%だった。独立観測を前提とする有意差検定やAIC判定は行っておらず、この差だけで一方を選ばない。D50は観測範囲の50–200 mgより大きく、強い飽和を直接捉えた値とは言えない。原著の「150–200 mgで頭打ち」という記述と、本記事が比例モデルを排除できないことも矛盾ではない。前者は観測された曝露分布の記述で、後者は、異なる件数・背景を持つ用量群をこの2種類の式で比較したときの識別の弱さである。比例性が証明されたという意味でもない。

![実測の平均濃度と、個別AUC12記録から推定した用量–曝露関係。](shared/olomorasib-dose-fractionation/figures/data-and-models.png)

図1. 左は原著の平均血漿濃度（点と色線、ng/mL）。黒破線は150 mgの9点だけに当てはめた曲線で、個人濃度の実測ではない。右は公開AUC12の幾何平均（点、ng·h/mL）と、全AUC記録に当てはめたM0・M1の曲線。件数は表1に示した。

### 150 mgの平均曲線から推定した時間曲線は他用量の形と部分的に一致した

150 mgの平均曲線から、k = 0.218 /h、ka = 0.946 /h、ラグ時間 = 0.369時間を得た。モデルの消失半減期は3.18時間で、原著が報告した終末半減期の幾何平均2.96時間（90%信頼区間 2.79–3.14、N = 140）と完全には一致しない ([3](#ref-3))。9点の平均曲線を小さなモデルで近似した値であり、個人の終末相を再推定したものではない。

表3. 時間曲線モデルと平均濃度点の最大相対差（4用量、各9点）。

| Dose (mg) | Maximum relative difference from mean concentration points | Purpose |
| --- | ---: | --- |
| 50 | 38.8% | Shape check with rescaled concentration |
| 100 | 19.0% | Shape check with rescaled concentration |
| 150 | 20.9% | Used for estimation |
| 200 | 30.7% | Shape check with rescaled concentration |

他用量では濃度尺度だけを合わせ直したため、これは独立した絶対濃度の外部検証ではない。最大相対差が19.0–38.8%残るので、TIDの波形が実測で検証されたとは扱わない。

### 同じ1日量でも投与時刻により最低濃度の予測が逆転した

表4. 同じ1日量の投与条件ごとの24時間指標（各モデルの150 mg BIDを1とした比）。

| Model | Regimen | Daily dose (mg) | AUC24 ratio | Cmax ratio | Cmin ratio |
| --- | --- | ---: | ---: | ---: | ---: |
| linear | 150BID | 300 | 1.000 | 1.000 | 1.000 |
| linear | 100TID | 300 | 1.000 | 0.775 | 1.785 |
| linear | 100BID | 200 | 0.667 | 0.667 | 0.667 |
| linear | 200BID | 400 | 1.333 | 1.333 | 1.333 |
| linear | 100TID_6_6_12 | 300 | 1.000 | 0.892 | 0.835 |
| sat | 150BID | 300 | 1.000 | 1.000 | 1.000 |
| sat | 100TID | 300 | 1.044 | 0.810 | 1.864 |
| sat | 100BID | 200 | 0.696 | 0.696 | 0.696 |
| sat | 200BID | 400 | 1.279 | 1.279 | 1.279 |
| sat | 100TID_6_6_12 | 300 | 1.044 | 0.931 | 0.872 |

linearはM0、satはM1に対応する。150BIDは0・12時間、100TIDは0・8・16時間に投与する。

比例モデルでは同じ1日量のAUC24は等しい。飽和モデルの100TIDではAUC24比1.044、Cmax比0.810、Cmin比1.864となった。しかし夜間に長い間隔を置く100TID_6_6_12では、Cmin比は0.872だった。投与が3回であっても、時刻によって最低濃度が高くなるとは限らない。

![同じ300 mg/日の投与時刻と濃度指標の比較。](shared/olomorasib-dose-fractionation/figures/regimen-comparison.png)

図2. 左はM1の代表係数による周期曲線。右は均等TIDの150 mg BIDに対する比。TIDは実測されていない仮想条件である。

### 4%の曝露増加に対する再標本化は飽和モデル内に限った {#4auc}

100 mg TID対150 mg BIDのAUC比の再標本化分布は、中央値1.045、2.5–97.5パーセンタイル 1.000–1.155だった（1,000回）。1,000回中226回（22.6%）でD50が1,000,000 mgを超え、比例モデルに近い領域へ達した。

M1を選ぶと、同じ日量でのAUC比は代数的に、

\[
\frac{3AUC_{12}(100)}{2AUC_{12}(150)}
=\frac{D_{50}+150}{D_{50}+100}>1
\]

となる。比例モデルでは比が1である。したがって、曝露が増えるという方向自体がM1の仮定に含まれる。分布の下端が1を上回ることは、TIDの優位を示す証拠にならない。再標本化の分位範囲は、M1を固定した条件付きの幅であり、モデル選択の不確実性を含まない。

![M1の再標本化と、条件付き曝露倍率の分布。](shared/olomorasib-dose-fractionation/figures/uncertainty.png)

図3. 左は1,000回の再推定によるAUC比（100 mg TID対150 mg BID）。右は2,048組の条件付き曝露倍率を用いたAUC24の中央値と5・95パーセンタイル（P5–P95、ng·h/mL）で、係数は点推定に固定した。左は係数の推定、右は曝露のばらつきの例であり、同じ種類の不確実性ではない。

右図の倍率は全投与条件に共通なので、個人内の比では相殺される。2,048人分の独立した薬物動態を復元したわけでも、治療効果の個人差を示したわけでもない。

形の感度解析（半減期2.79 h・3.14 h・モデル値、kaの0.5・1・2倍の計9通り）では、均等TIDのCmin比は1.74–2.07、Cmax比は0.78–0.85、夜間を長くしたTIDのCmin比は0.85–0.88だった。いずれも150 mg BIDを1とした比である。今回の範囲では、吸収速度を変えても夜間12時間の条件を均等TIDと同じには扱えなかった。条件ごとの値は配布表にある。

## 考察 {#_4}

公開PKからは、「150 mg以上は吸収が頭打ちなのでTIDが有利」とは結論できなかった。比例モデルとM1は残差二乗和でほとんど区別できず（減少0.32%）、TIDのAUC増加は、M1を選んだ場合にだけ現れる約4%の差である。この差の方向は代数的に決まっており、データが検出した効果とは言えない。

TIDの利点が現れるかどうかは、服用時刻にも依存した。均等なTIDではCmin比が1.74–2.07、Cmax比が0.78–0.85だったのに対し、夜間を12時間空けるTIDでは、Cmin比が0.85–0.88にとどまった。この計算では、最低濃度の改善は投与回数よりも間隔の均等さに依存した。この結論は、BIDで得た用量–AUC関係をTIDへ移し、吸収が投与頻度で変わらないと仮定した計算に基づく。

さらに、olomorasibは共有結合性のKRAS G12C阻害剤である ([1](#ref-1))。血漿の半減期と標的占有が失われる速さは同じ量ではなく、本モデルには結合後の標的回復を入れていない。原著のTEC80もモデルに基づく値であり、本記事が再検証した臨床閾値ではない。Cminが上がるという計算だけでは、すでに十分な阻害がある条件で追加の薬効が生まれるかは決まらない。

今回の計算は薬効や安全性を予測していない。濃度差を薬効や毒性の改善へ読み替えることはできず、総曝露の頭打ちだけを理由に投与回数を増やす根拠にもならない。

## 限界

AUC12の件数は患者数ではなく、元IDの独立性は検証できていない。D50は観測範囲の外にあり、M1は吸収機構のモデルではない。形の検証は150 mgの平均9点への当てはめと、他用量での尺度の再調整に限られ、TIDの波形は実測されていない。感度解析の幅は、半減期の推定精度と任意のkaの変更を反映したものにとどまる。個体間変動、食事、服薬時刻の実際の揺らぎは含まれない。

## 結論

150 mg BIDを100 mg TIDへ分けても、公開された実測PKからは総曝露の増加を支持できなかった。M1ではAUC24が約4%（比1.044、再標本化の2.5–97.5パーセンタイル 1.000–1.155）増えるが、この方向はM1の仮定に含まれる。最低濃度は、8時間ごとの均等TIDで1.86倍（M1）に上がり、夜間を12時間空けるTIDでは0.87倍に下がった。これらは仮定を置いた曝露の比較であり、臨床効果の予測ではない。

## データとコードの公開状況 {#_5}

入力値、原著から抽出したPK数値、6種類の集計表、図3点、再実行コードを配布する。原著の元IDは別のブロック番号へ置き換え、PK以外の個人情報や元の全ワークブック・試験実施計画書は含めない。抽出値は原著のCC BY 4.0に従い、出典と変換を明記する ([License](https://creativecommons.org/licenses/by/4.0/))。

数値検査9件では、独立した常微分方程式（ODE）による投与イベント計算、周期積分、最小値とピークの格子幅、比例モデルの収支、倍率の相殺などを確認した。実装の一致はTIDの臨床検証を意味しない。元解析の資料確認日は2026年10月24日。原著の用量漸増規定、PK結果と標的占有に関する記述を2026年10月29日に再照合した。

[解析コード・入力値・集計表・再実行手順](shared/olomorasib-dose-fractionation/fractionation-analysis.zip)

## 参照 {#references}

<span id="ref-1"></span>
1. Murciano-Goroff, Y. R., Hollebecque, A., Heist, R. S., Cassier, P. A., Han, J.-Y., Kim, S. Y., Sabari, J. K., Tosi, D., Sacher, A., Burns, T. F., Shimizu, T., Reddy Ammakkanavar, N., Spira, A., Gomez-Roca, C., Patnaik, A., Cosman, R., Bodor, J. N., Nagasaka, M., You, A. X., . . . Koyama, T. (2026). Pan-tumor activity of olomorasib, a next-generation KRAS G12C inhibitor in KRAS G12C-mutant advanced solid tumors: A first-in-human study. *Nature Communications*, *17*(1), Article 3834. [https://doi.org/10.1038/s41467-026-69943-7](https://doi.org/10.1038/s41467-026-69943-7)

<span id="ref-2"></span>
2. Burns, T. F., Ammakkanavar, N. R., Hollebecque, A., Lee, D. H., Koyama, T., Cassier, P. A., Italiano, A., Han, J.-Y., Singhal, N., Takeuchi, S., Heist, R. S., Deming, D., Spira, A., Chu, Q., Sacher, A., Fujiwara, Y., Chisamore, M. J., You, A. X., McNeely, S. C., . . . Dragnev, K. H. (2026). Efficacy and safety of olomorasib in combination with pembrolizumab in treatment of patients with KRAS G12C-mutant advanced NSCLC. *Journal of Thoracic Oncology*, *21*(4), Article 103528. [https://doi.org/10.1016/j.jtho.2025.11.018](https://doi.org/10.1016/j.jtho.2025.11.018)

<span id="ref-3"></span>
3. Murciano-Goroff, Y. R., Hollebecque, A., Heist, R. S., Cassier, P. A., Han, J. Y., Kim, S. Y., et al. (2026). *Supplementary information for: Pan-tumor activity of olomorasib, a next-generation KRAS G12C inhibitor in KRAS G12C-mutant advanced solid tumors: A first-in-human study* [Supplementary material]. Nature Communications. [https://media.springernature.com/full/springer-static/esm/art%3A10.1038%2Fs41467-026-69943-7/MediaObjects/41467_2026_69943_MOESM1_ESM.pdf](https://media.springernature.com/full/springer-static/esm/art%3A10.1038%2Fs41467-026-69943-7/MediaObjects/41467_2026_69943_MOESM1_ESM.pdf) [File 41467_2026_69943_MOESM1_ESM.pdf.]

<span id="ref-4"></span>
4. Murciano-Goroff, Y. R., Hollebecque, A., Heist, R. S., Cassier, P. A., Han, J. Y., Kim, S. Y., et al. (2026). *Source data for: Pan-tumor activity of olomorasib, a next-generation KRAS G12C inhibitor in KRAS G12C-mutant advanced solid tumors: A first-in-human study* [Data set]. Nature Communications. [https://media.springernature.com/full/springer-static/esm/art%3A10.1038%2Fs41467-026-69943-7/MediaObjects/41467_2026_69943_MOESM4_ESM.xlsx](https://media.springernature.com/full/springer-static/esm/art%3A10.1038%2Fs41467-026-69943-7/MediaObjects/41467_2026_69943_MOESM4_ESM.xlsx) [File 41467_2026_69943_MOESM4_ESM.xlsx.]

MTAP欠失を持つ腫瘍でPRMT5を狙うVopimetostatと、RAS(ON)阻害剤Daraxonrasibの併用が開発されている。2026年6月の公開資料で気になったのは、奏効率だけではない。**Daraxonrasib 100 mgの併用時AUCが、単剤300 mgと同程度と説明されている**点である。[Public presentation, slide 20](https://www.sec.gov/Archives/edgar/data/1819133/000119312526260679/d158334dex992.htm) ([1](#ref-1))

用量は3分の1でも、曝露は3分の1とは限らない。ただし、この記載から「併用で曝露が3倍になる」「低用量でも同じ薬効がある」と直ちに進めることもできない。AUCを比べるには、区間、採血時点、集計方法、対象集団を揃える必要がある。

本記事では、公開集計値の定義を監査したうえで、**仮に同じ定常24時間AUCだった場合**の単剤と併用の曝露がそろう条件を計算した。さらに、公表ヒトPopPK係数を使い、同じAUCに合わせてもピークと最低濃度がどこまで違い得るかを調べた。4,096組の仮想個体による解析である。

## 何を判断したいか {#_1}

QOI（Question of Interest）は、比較可能なAUCという仮定の下で、併用時50、75、100、150 mg QDのDaraxonrasib曝露が、単剤300 mg QDの分布とどう重なるか、そしてAUCだけで濃度推移も絞れるか、とした。QDは1日1回を指す。

COU（Context of Use）は、公開資料に基づいてPK比較の仮説と次に必要な測定を整理する研究・学習用途である。治療や試験用量の決定には使わない。新規の個人別NLME推定や、検証済みの併用PBPKモデルの構築ではない。

## 4,106という数値の定義を確認する {#4106}

2026年6月8日の公開資料では、Vopimetostat 200 mg＋Daraxonrasib 100 mg、いずれもQDのdose level 1について、Daraxonrasib AUC 4,106 ng·h/mL、\(n = 13\)、CV 40.5%が示されている。見出しは膵癌と肺癌を含む集団であり、Vopimetostat 250 mg側の別PK集計ではない。[同資料のスライド13、19、20](https://www.sec.gov/Archives/edgar/data/1819133/000119312526260679/d158334dex992.htm)

表1．公表された併用PKの定義と未確認事項。

| Item | Publicly established | Unconfirmed |
| --- | --- | --- |
| Combination | Vopimetostat 200 mg + daraxonrasib 100 mg QD | Separate AUC at 250 mg |
| PK summary | AUC 4,106, \(n = 13\), CV40.5% | Arithmetic/geometric mean and CV definition |
| Measurement | Data extracted 2026-05-28 | AUC interval, sampling day, steady-state definition, whole blood/plasma or other matrix |
| Population | Pancreatic and lung cancer in the relevant section | Composition and individual covariates of 13 PK participants |
| Monotherapy comparison | Described as comparable to 300 mg alone | Individual comparison with a matched control group |

Daraxonrasibの米国添付文書には、幾何平均\(C_{\max}\) 365 ng/mL、AUC 3,760 ng·h/mLとある。ただし、その段落ではAUCの積分区間や正確な測定時点が明記されていない。したがって、4,106/3,760を確定した曝露比として、さらに用量補正してDDI倍率とすることは避けた。[US prescribing information 12.3](https://www.accessdata.fda.gov/drugsatfda_docs/nda/2026/220910Orig1s000Lbl.pdf) ([2](#ref-2))

2026年10月23日朝（JST）の確認時点では、同日米国東部時間7:30の説明会と10月25日のESMO発表が予告されている。以下はそれらの未発表結果を含めない、日付を固定した解析である。[10/16 presentation announcement](https://tangotx.gcs-web.com/news-releases/news-release-details/tango-therapeutics-present-updated-vopimetostat-rason) ([3](#ref-3))

## まず平均の種類だけを変えて計算する {#_2}

元資料の平均・CVの定義が未確認なので、二つの仮定を分けた。

一つは4,106を幾何平均、40.5%を幾何CVとする場合。もう一つは4,106を算術平均、40.5%をSD/平均とする場合である。いずれも対数正規分布を仮定し、後者では、

\[
\sigma^2=\log(1+CV^2),\qquad
GM=\frac{AM}{\sqrt{1+CV^2}}
\]

として幾何平均に変換した。算術平均という仮定では、GMは3,805.7 ng·h/mLになる。これは元データから平均の種類を特定した結果ではなく、未報告の定義を変えた感度解析である。

比較用にはFDA審査資料のヒトPopPK係数を再利用した。参照個体は65歳、70 kg、総ビリルビン8 µmol/L、既治療の膵癌で、\(\mathrm{CL}/F\)は53.8 L/h、定常相対\(F\)は\(1 - 0.357 = 0.643\)とする。[FDA審査資料の表59（PDFの242ページ）](https://www.accessdata.fda.gov/drugsatfda_docs/nda/2026/220910Orig1s000MultidisciplineR.pdf) ([4](#ref-4))

このモデルの100 mg QDの参照定常AUCは、

\[
AUC_{100,ss}=\frac{1000\times100\times0.643}{53.8}
\]

となる。集計値をこのAUCに対応させるための**条件付きスケール**を、

\[
K=\frac{GM_{combo}}{AUC_{100,ss}}
\]

と定義した。ここでは、併用AUCもモデルと同じ全血中の同一測定対象の曝露だと仮定するが、スライドからその点も確認できない。\(K\)には集団差、測定対象・条件差、未確認の定義差も入り得るため、臨床DDIの推定値とは呼ばない。

表2．集計方法による条件付き曝露スケール。

| Assumption | Assumed combination AUC GM | Conditional K | Calculated dose matching monotherapy 300 mg AUC |
| --- | ---: | ---: | ---: |
| GM + geometric CV | 4,106.0 | 3.44 (2.71–4.35) | 87.3 mg (69.0–110.5) |
| AM + SD/mean CV | 3,805.7 | 3.18 (2.52–4.03) | 94.2 mg (74.4–119.2) |

括弧は\(\log GM\pm t_{12,0.975}\sqrt{\log(1+CV^2)/13}\)から計算した近似的な位置の感度範囲である。AMからの変換では分散の推定誤差も単純化しており、原試験の信頼区間ではない。区間・集団・平均定義の不一致は、この範囲では解消されない。

計算上の曝露合わせ量は\(300/K\)である。87.3 mgや94.2 mgは処方量の提案ではない。50 mg、75 mgも仮想量で、承認錠剤を分割して作る指示ではない。添付文書は錠剤の分割を認めていない。[US prescribing information 2.2 , 3](https://www.accessdata.fda.gov/drugsatfda_docs/nda/2026/220910Orig1s000Lbl.pdf)

![集計方法を変えた場合の条件付きスケール。比較可能な定常24時間AUCを仮定する。](shared/vopimetostat-daraxonrasib-exposure/figures/conditional-scale.png)

図1：点は条件付き\(K\)、線は上記の近似的な位置の感度範囲。定義が未確認という問題まで含めた区間ではなく、同等性試験でもない。

## 同じAUCに合う二つのモデル {#auc}

量を消化管\(A_g\)、中央\(A_c\)、末梢\(A_p\)に分け、経口入力に0.305時間のラグを置く。

\[
\dot A_g=-k_aA_g,\qquad
\dot A_c=k_aA_g-\frac{CL+Q}{V_c}A_c+\frac{Q}{V_p}A_p,
\]
\[
\dot A_p=\frac{Q}{V_c}A_c-\frac{Q}{V_p}A_p,\qquad
C(t)=1000A_c/V_c.
\]

時間h、量mg、濃度ng/mL。濃度は全血中であり、血漿・非結合・腫瘍内濃度へ読み替えない。見かけのPK係数に対し、定常相対\(F\)を入力へ1回だけ適用した。

表3．再利用したPK係数と仮想個体の設定。

| Parameter or setting | Value or treatment |
| --- | --- |
| \(\mathrm{CL}/F\), \(V_c/F\), \(Q/F\), \(V_p/F\) | 53.8 L/h, 516 L, 26.1 L/h, 255 L |
| \(k_a\), Tlag | 0.735 /h, 0.305 h |
| \(k_a\) effect at ≤160 mg | 2.49-fold from the published categorical equation; no-effect scenario also calculated |
| \(\eta\) variances, CL, \(V_c\), \(k_a\) | 0.139, 0.168, 0.847 |
| CL–Vc \(\eta\) covariance | 0.0949; others assumed 0 |
| Draws and seed | 4,096 paired draws, 20261023 |
| Covariates and error | Fixed reference covariates, no residual error |

出典は同Table 59。相対\(F\)の初期時間関数が完全には確認できないため、今回は定常状態のみを比較する。個体別係数は\(\theta_i=\theta\exp(\eta_i)\)、\(\eta\)は上記の共分散を持つ正規分布とし、同じ\(\eta\)を全条件に与えた。これは実際の併用集団を復元したものではない。

二つの構造シナリオを置く。

1. **入力スケール型**：投与後の相対入力を\(K\)倍し、消失・分布係数は変えない。
2. **CLスケール型**：\(\mathrm{CL}/F\)を\(K\)で割り、入力・分布係数は変えない。

どちらでもAUCは\(K\)倍になる。しかし後者では消失の時間スケールも変わる。AUC一つからこの二つは区別できない。これは実際の\(F\)上昇やCYP阻害を同定したモデルではなく、**AUCだけでは決まらない波形を調べるための仮想構造**である。相対入力の倍率は絶対\(F\)ではない。

Vopimetostatの非臨床公開資料は、治療濃度でのCYP・輸送体DDIリスクを低いと予測している。これも臨床DDIがない証明ではないが、今回のAUCから「強いCYP3A阻害」と断定する根拠にもならない。[TNG462 nonclinical materials, PDF p. 15](https://www.tangotx.com/wp-content/uploads/TNG462-First-time-disclosure-ACS-August-2023.pdf) ([5](#ref-5))

## 100 mgのAUCが似ていても波形は似るとは限らない {#100-mgauc}

以下は4,106をGMと仮定した中心シナリオである。比の分母は同じ仮想個体の単剤300 mg QD。

表4．同じAUCスケールを持つ構造シナリオの曝露比。

| Combination daraxonrasib | \(\mathrm{AUC}_{24}\) ratio | Input-scale \(C_{\max}\) ratio | CL-scale \(C_{\max}\) ratio | Input-scale minimum ratio | CL-scale minimum ratio |
| --- | ---: | ---: | ---: | ---: | ---: |
| 50 mg QD | 0.573 | 0.668 | 0.397 | 0.545 | 1.07 |
| 75 mg QD | 0.859 | 1.00 | 0.596 | 0.818 | 1.61 |
| 100 mg QD | 1.15 | 1.34 | 0.794 | 1.09 | 2.14 |
| 150 mg QD | 1.72 | 2.00 | 1.19 | 1.64 | 3.22 |

表は個体内比の中央値。AUC比に個体差がないのは、全個体に同じ\(K\)を使い、線形収支で比を取るためである。臨床予測が精密だからではない。最低濃度は24時間内の最小値で、ラグがあるため服薬直前とは限らない。

100 mgのAUC比はどちらも1.15だが、\(C_{\max}\)比の中央値は入力型1.34に対しCL型0.794、最低濃度比は1.09に対し2.14となった。入力型の\(C_{\max}\)比の5–95パーセンタイルは1.21–1.50、CL型では0.616–1.03である。**AUCを等しくしても、ピーク濃度や最低濃度までそろうとは限らない。**

![二つの構造シナリオによる、単剤300 mgに対する個体内曝露比。](shared/vopimetostat-daraxonrasib-exposure/figures/paired-exposure.png)

図2：点は中央値、線は条件付き個体差の5–95パーセンタイル。\(K\)の位置の不確実性や、平均の種類の違いはこの線に混ぜていない。両モデルは可能性の例であり、真の波形を挟む上下限でもない。

## 集団の端を見ると候補の違いが見える {#_3}

平均だけでなく、単剤参照集団のAUCの5・95パーセンタイルを下回る／上回る割合も計算した。この参照範囲は薬効や毒性の閾値ではない。

表5．単剤参照分布の端を超える仮想個体割合。

| Combination dose | GM assumption: below P05 | GM assumption: above P95 | AM assumption: below P05 | AM assumption: above P95 |
| --- | ---: | ---: | ---: | ---: |
| 50 mg QD | 44.2% | 0.07% | 52.7% | 0.05% |
| 75 mg QD | 10.7% | 1.90% | 14.6% | 1.15% |
| 100 mg QD | 2.08% | 10.7% | 3.61% | 7.25% |
| 150 mg QD | 0.05% | 43.6% | 0.17% | 35.8% |

4,096個体の経験的な割合であり、下回ることを無効、上回ることを危険とは解釈しない。同じAUCになる二つの構造ではこの割合も一致する。濃度推移の不確実性は、この表だけでは見えない。

![同じAUCの二つの濃度波形と、単剤参照分布の端を超える割合。](shared/vopimetostat-daraxonrasib-exposure/figures/shape-and-tails.png)

図3：左は参照共変量、\(\eta = 0\)の定常波形。同じAUCなのは100 mg併用の二つのモデル同士であり、単剤300 mg参照のAUCとは異なる。右は平均の種類を変えたAUC分布の比較で、治療域や有害事象発生率を示す図ではない。

この仮定の下では、50 mgは参照より低いAUC側へ多く移り、150 mgは高い側へ多く移る。75 mgと100 mgは、その間を検討する候補になる。ただし、これは安全性・有効性を最適化した用量選択ではない。

## どの不確実性を計算に入れたか {#_4}

表6．感度分析に含めた不確実性と残る制約。

| Uncertainty | Calculation | Constraint |
| --- | --- | --- |
| Mean/CV definitions | Separate GM/GCV and AM/CV scenarios | Source definitions remain unconfirmed |
| Small-sample location | Approximate ranges from \(n = 13\) | Individual data, missingness and selection unknown |
| Individual variability | Paired published \(\eta\) distribution | No combination covariate distribution or individual K variation |
| Structural profiles | Input versus CL scaling | Does not cover every possible structure |
| Low-dose absorption | With and without \(k_a\) effect | Transferability to combination unknown |
| Dose–AUC relationship | At 100 mg, anchored exponents 0.8, 1 and 1.2 | Not measured combination exponents |

中心シナリオでは\(K\)を50–150 mgで一定にした。特に50 mgは添付文書が近似的な用量比例性を記す80–300 mgの範囲外である。用量指数の感度は、その外挿を検証済みにするものではない。

集計位置の近似範囲を使うだけでも、GM仮定の75 mgのAUC比は0.679–1.087となる。この幅を考えると、中心値から得た87.3 mgを精密な用量推定値として扱うことはできない。また、入力型100 mgで低用量\(k_a\)効果を外すと、\(C_{\max}\)比の中央値は1.34から1.15へ変わる。AUCだけでなく吸収構造の仮定も波形比較に影響する。

公表係数を再構成した単剤300 mgの参照\(C_{\max}\)は296.7 ng/mLで、ラベルの幾何平均365 ng/mLより低い。集団や集計時点も一致していないため、今回の波形を絶対濃度の検証済み予測とはしない。\(K\)の仮定範囲や個体差を増やしても、未確認のAUC定義や構造の問題は解消されない。

単回応答は独立のODE解、AUCは数値積分、参照分布の端は対数正規分布の解析解、極値は細かい時間格子と照合した。これは実装検証であり、併用患者での予測検証ではない。

## AUCの一致から入力と消失は分離できない {#auc_1}

公表された4,106には、区間・採血日・平均の定義が未確認という問題がある。今回の計算は、その不確かさを仮定として残したまま行っている。同じAUCに合う二つの構造が異なる波形を作るため、値を合わせても入力と消失のどちらが変わったかは決まらない。

また、200 mg側の情報をVopimetostat 250 mgへ移す根拠はなく、併用開始直後や中止後の回復も定常モデルの対象外である。非対照の早期試験の奏効には未確認奏効も含まれ、今回の曝露合わせから薬理学的な相乗効果や安全性改善は証明できない。([Public presentation, slide 15](https://www.sec.gov/Archives/edgar/data/1819133/000119312526260679/d158334dex992.htm))

## データとコードの公開状況 {#_5}

入力値、解析・検査コード、8点のCSV、図3点を配布する。原資料の図や個人別臨床データは再配布しない。資料確認日は2026年10月23日朝（JST）。図は本解析から作成した。


[解析コード・入力値・集計表・再実行手順](shared/vopimetostat-daraxonrasib-exposure/combination-analysis.zip)
## 参照 {#article-references}

1. <span id="ref-1"></span>Tango Therapeutics. (2026, June 8). *Vopimetostat and RAS(ON) combination data* [Presentation]. U.S. Securities and Exchange Commission. [https://www.sec.gov/Archives/edgar/data/1819133/000119312526260679/d158334dex992.htm](https://www.sec.gov/Archives/edgar/data/1819133/000119312526260679/d158334dex992.htm) [Slides 13, 15, 19 and 20.]
2. <span id="ref-2"></span>US Food and Drug Administration. (2026, August). *Rasonque (daraxonrasib): US prescribing information* [Package insert]. [https://www.accessdata.fda.gov/drugsatfda_docs/nda/2026/220910Orig1s000Lbl.pdf](https://www.accessdata.fda.gov/drugsatfda_docs/nda/2026/220910Orig1s000Lbl.pdf) [Sections 2.2, 3 and 12.3.]
3. <span id="ref-3"></span>Tango Therapeutics. (2026, October 16). *Tango Therapeutics to present updated vopimetostat + RAS(ON) combination data at European Society for Medical Oncology (ESMO) Congress 2026* [Press release]. [https://tangotx.gcs-web.com/news-releases/news-release-details/tango-therapeutics-present-updated-vopimetostat-rason](https://tangotx.gcs-web.com/news-releases/news-release-details/tango-therapeutics-present-updated-vopimetostat-rason)
4. <span id="ref-4"></span>US Food and Drug Administration. (2026). *Daraxonrasib: Multidisciplinary review, NDA 220910*. [https://www.accessdata.fda.gov/drugsatfda_docs/nda/2026/220910Orig1s000MultidisciplineR.pdf](https://www.accessdata.fda.gov/drugsatfda_docs/nda/2026/220910Orig1s000MultidisciplineR.pdf) [Table 59, PDF p. 242.]
5. <span id="ref-5"></span>Cottrell, K. (2023, August 16). *Discovery of TNG462: A highly potent and selective MTA-cooperative PRMT5 inhibitor synthetic lethal for MTAP deleted cancers* [Conference presentation]. ACS National Meeting. [https://www.tangotx.com/wp-content/uploads/TNG462-First-time-disclosure-ACS-August-2023.pdf](https://www.tangotx.com/wp-content/uploads/TNG462-First-time-disclosure-ACS-August-2023.pdf) [PDF p. 15.]

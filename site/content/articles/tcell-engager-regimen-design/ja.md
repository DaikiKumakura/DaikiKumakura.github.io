## 要旨 {#revision-section-1}

タルラタマブの公開母集団薬物動態（population pharmacokinetics、PopPK）モデルを再現し、初期投与、有効性の曝露–反応、サイトカイン放出症候群（cytokine release syndrome、CRS）の発現時期、維持投与の曝露を分けて調べた。公開情報から比較しやすいのは、投与条件を変えたときのPKである。一方、有効性やCRSまで結び付けるには、使う曝露指標と観察期間が元の解析と一致しているかを確認する必要がある。

本解析では、投与間隔を延ばし、投与量を比例して増やすと平均曝露は変わらず、ピーク濃度は上がり、トラフ濃度は下がった。この違いから、平均曝露を合わせるだけでは維持レジメンの同等性を判断できないことを示す。以下は公開資料を用いた研究・学習目的の再解析であり、治療や臨床試験の用量決定には使用しない。

## 背景と目的 {#_1}

タルラタマブはDLL3とCD3を標的とするT-cell engagerである。米国添付文書のレジメンは初回1 mg、Day 8とDay 15に10 mg、その後10 mgを2週ごと、各1時間の静脈内投与である ([1](#ref-1))。初期の段階的増量と、その後の維持投与では、考えるべき問いが異なる。

表1に解析の問いと範囲を示す。

<span id="table-1"></span>表1．解析の問いと範囲

| Question (QOI) | Metric used here | Scope of the judgment |
| --- | --- | --- |
| Is the recalculation of the public model sound? | \(C_{\mathrm{avg}}\), \(C_{\max}\) and \(C_{\mathrm{trough}}\) after the first dose, the first 10 mg dose and at steady state | Implementation consistency and differences from published summaries |
| What does "efficacy saturates" mean? | Cycle 1 \(C_{\mathrm{avg}}\) and the published \(E_{\max}\) model | Interpretation and scope of average exposure |
| How is CRS distributed across doses? | Number of patients with all-grade CRS by observation period | What the summary does and does not show |
| What changes when the maintenance interval is extended? | Steady-state average, peak and trough; within-patient ratios | PK trade-offs |

解析の利用範囲（COU）は、タルラタマブの公開モデルを使ったレジメン間の曝露比較である。別のDLL3標的薬に同じmg用量を適用すること、患者のリスク予測、Q3W/Q4Wの有効性・安全性の保証は範囲外とする。

## 方法 {#_2}

表2に使用資料と証拠の性質を示す。

<span id="table-2"></span>表2．使用資料と証拠の性質

| Source | Information used | Type of evidence |
| --- | --- | --- |
| FDA multidisciplinary review (2024), Tables 66–67 | Two-compartment PK, IIV, intervals for fixed effects | Published model estimates ([2](#ref-2)) |
| Original PopPK paper (2025) | 420 patients, 8,509 samples, model and role of covariates | Original analysis of patient data ([3](#ref-3)) |
| Original exposure–response paper (2025), FDA Table 71 | Efficacy model against Cycle 1 \(C_{\mathrm{avg}}\) | Published exposure–response estimates ([2](#ref-2), [4](#ref-4)) |
| DeLLphi-301 adverse-event management paper, Figure 2 | CRS counts by period in 133 patients | Published observational summary ([5](#ref-5)) |
| US label, Section 12.3, Table 17 | Mean concentrations with CV%, dosing conditions | Model-based published summaries ([1](#ref-1)) |

患者ごとの濃度、実投与時刻、CRS発現時刻、前処置・腫瘍量との対応は取得していない。今回の5,000人はモデルの個体間変動から生成した**仮想被験者**であり、臨床データではない。また、公表モデルの再計算と、新しい患者データによるNLME推定は別の作業である。本解析では後者を行っていない。

2026年10月3日に資料を確認した。添付文書の観察・管理条件は更新され得るため、過去の133例のCRS集計と現在の安全性集計を混ぜない。この記事は投与管理手順を説明するものではない。

### 公開PopPKモデルの再実装 {#poppk}

#### モデルと単位 {#_3}

中心・末梢コンパートメントの薬物量を\(A_c,A_p\)（mg）とすると、

\[
\frac{dA_c}{dt}=R_{in}(t)-\frac{CL+Q}{V_c}A_c+\frac{Q}{V_p}A_p,
\qquad
\frac{dA_p}{dt}=\frac{Q}{V_c}A_c-\frac{Q}{V_p}A_p.
\]

濃度は\(C=A_c/V_c\)。時間はday、流量はL/dayとする。計算上のmg/Lを1,000倍してng/mLへ変換した。1時間の投与を瞬時のbolusとして扱わず、有限時間の定速入力として実装した。

表3に公開モデルのパラメータを示す。

<span id="table-3"></span>表3．公開モデルのパラメータ

| Parameter | Reference value | Published 95% CI |
| --- | ---: | ---: |
| CL (L/day) | 0.649 | 0.616–0.682 |
| \(V_c\) (L) | 3.44 | 3.25–3.62 |
| \(Q\) (L/day) | 1.11 | 0.874–1.34 |
| \(V_p\) (L) | 5.06 | 4.40–5.71 |
| SD of \(\eta\) for CL | 0.437 | 0.364–0.510 |
| SD of \(\eta\) for \(V_c\) | 0.387 | 0.329–0.445 |
| Correlation of \(\eta_{\mathrm{CL}}\) and \(\eta_{V_c}\) | 0.535 | 0.314–0.755 |

出典はFDA Tables 66–67 ([2](#ref-2))。IIVの0.437と0.387は、同表の**標準偏差・相関表記**として使う。CVと解釈してlog-SDへ再変換しない。

\[
CL_i=0.649\exp(\eta_{CL,i}),\quad
V_{c,i}=3.44\exp(\eta_{Vc,i}),\quad
\begin{pmatrix}\eta_{CL,i}\\\eta_{Vc,i}\end{pmatrix}
\sim N\left(0,\begin{pmatrix}
0.437^2&0.535(0.437)(0.387)\\
0.535(0.437)(0.387)&0.387^2
\end{pmatrix}\right).
\]

5,000人を固定した乱数シード `20261005` で生成した。全員を参照共変量（73 kg、White、binding ADA陰性）に固定し、\(Q\)とVpは固定した。原著の体重・人種・ADAの共変量モデルを含む試験集団の再生成ではない。残差誤差は観測値の誤差であり、潜在曝露の分布には加えていない。

各仮想被験者について、すべての投与条件で曝露を計算した。独立に生成した2集団を比較するより、個体間差とレジメンによる変化を区別できる。

#### 数値計算の確認 {#_4}

解析解を行列指数関数による独立した解と照合し、単回投与の全AUCがDose/CLへ収束することを確認した。定常状態では\(C_{avg,ss}=Dose/(CL\tau)\)を使う。これらは実装の検証であり、臨床予測性能の検証を代替しない。

## 結果 {#revision-section-2}

### 公表された曝露の集計値との照合 {#revision-section-3}

図1に初期濃度推移を示す。



![公表PopPKから生成した初期濃度推移。帯は仮想被験者の5–95パーセンタイルであり、推定値の信頼区間ではない。](shared/tcell-engager-regimen-design/figures/01-pk.png)

*図1．初期濃度推移。帯は仮想被験者の5–95パーセンタイルであり、推定値の信頼区間ではない。*

表はng/mL。公表値は添付文書の**平均**、典型値は\(\eta = 0\)、仮想平均は参照共変量固定の集団に対する算術平均である。

表4に公表平均曝露との照合を示す。

<span id="table-4"></span>表4．公表平均曝露との照合

| Period | Metric | Published mean | Typical value | Virtual mean |
| --- | --- | ---: | ---: | ---: |
| First 1 mg dose, 7 days | \(C_{\mathrm{avg}}\) | 106 | 106.6 | 106.8 |
| Same | \(C_{\max}\) | 314 | 287.6 | 311.6 |
| Same | \(C_{\mathrm{trough}}\) | 49 | 51.0 | 51.8 |
| First 10 mg dose, 7 days | \(C_{\mathrm{avg}}\) | 1,100 | 1,106.4 | 1,109.4 |
| Same | \(C_{\max}\) | 3,190 | 2,927.1 | 3,168.0 |
| Same | \(C_{\mathrm{trough}}\) | 517 | 541.8 | 552.2 |
| Steady state 10 mg Q2W | \(C_{\mathrm{avg}}\) | 1,040 | 1,100.6 | 1,216.3 |
| Same | \(C_{\max}\) | 3,640 | 3,423.1 | 3,779.0 |
| Same | \(C_{\mathrm{trough}}\) | 472 | 548.2 | 664.2 |

初回ピークは仮想平均を使うと公表平均に近づく。一方、定常状態のトラフは一致しない。典型値でも公表平均より約16%、仮想平均では約41%高い。集団の共変量分布、モデル・集約方法の違いを再現していないため、すべての指標を一致させたとは言えない。

従って、実装は公開参照パラメータの計算として整合しているが、添付文書の集団曝露を完全再現したモデルとしては扱わない。以下では、主に**同一モデル・同一被験者内の相対変化**を比較する。絶対トラフの閾値判定には使わない。

### 有効性の曝露–反応 {#_5}

公表解析は、用量そのものではなく、モデル推定されたCycle 1平均濃度を説明変数にしている ([4](#ref-4))。

\[
p(E)=\frac{E_{max}E}{EC_{50}+E},\qquad E=C_{avg,\mathrm{first\ cycle}}.
\]

出版社の[原著Supplementary Table S1](https://pmc.ncbi.nlm.nih.gov/articles/PMC12616239/)で正式な推定値を確認した ([4](#ref-4))。ORRは\(E_{max}=0.339\)、\(EC_{50}=57.4\) ng/mL（95% CI 22.5–146）、DCRは\(E_{max}=0.650\)、\(EC_{50}=49.4\) ng/mL（95% CI 20.9–117）である。患者レベルデータなしに、新しい\(E_{\max}\)推定を行うことはしない。

図2に示す。

![ORRとDCRの公表Emaxモデル。淡色はEC50の公表区間端点だけを動かした感度分析であり、信頼帯・予測帯ではない。](shared/tcell-engager-regimen-design/figures/04-efficacy.png)

*図2．ORRとDCRの公表\(E_{\max}\)モデル。淡色は\(\mathrm{EC}_{50}\)の公表区間端点だけを動かした感度分析であり、信頼帯・予測帯ではない。*

\(E_{90}=9EC_{50}=444.6\) ng/mLは、モデル最大値の90%に到達するCycle 1 \(C_{\mathrm{avg}}\)である。DCRが90%になる濃度ではなく、同モデルでは\(0.9\times0.650=58.5\%\)に対応する。また、これを維持投与の\(C_{\mathrm{trough}}\)閾値へ置き換える根拠はない。

原著が報告した予測値を、今回の再計算値と区別して示す ([4](#ref-4))。

表5に原著モデルによる用量別の予測を示す。

<span id="table-5"></span>表5．原著モデルによる用量別の予測

| Target dose Q2W | Published predicted ORR | Published predicted DCR |
| --- | ---: | ---: |
| 3 mg | 26.2% | 52.0% |
| 10 mg | 31.4% | 60.8% |
| 100 mg | 33.6% | 64.5% |

これらは各用量に対応する**中央値の曝露で評価した原著モデル予測**であり、観察された奏効率でも、今回の仮想集団の平均奏効率でもない。\(p(\operatorname{mean}E)\)と\(\operatorname{mean}p(E)\)は非線形モデルでは一般に一致しない。

ORRの\(\mathrm{EC}_{50}\)はFDAテキスト抽出では確認できなかったが、出版社の補足PDFで57.4 ng/mLと確認できた。公表予測3点から逆算するのではなく、この正式推定値を使用した。ORRの\(E_{90}\)は516.6 ng/mLである。両モデルの\(\mathrm{EC}_{50}\)区間は広く、近似的な飽和位置を精密な閾値として扱わない。

10 mg近傍で飽和が見られることは、より高い用量の追加利益が小さいという公表解析の解釈と整合する。しかし、同じCycle 1平均曝露を作る別スケジュールの同等性を実証してはいない。まして、別のDLL3標的薬は結合能、半減期、分布、作用構造が異なるため、この濃度やmg用量を直接移植できない。

### 観察期間別のCRS {#crs}

DeLLphi-301の133例について、[原著Figure 2](https://pmc.ncbi.nlm.nih.gov/articles/PMC11775405/)の期間別集計を用いた ([5](#ref-5))。all-grade CRSであり、grade ≥2や≥3と混同しない。区間は各期間に対するWilson 95%区間を再計算した。

表6に観察期間別のCRS集計を示す。

<span id="table-6"></span>表6．観察期間別のCRS集計

| Observation period | Patients with CRS / 133 | Proportion | Wilson 95% interval |
| --- | ---: | ---: | ---: |
| C1D1–7 | 54 | 40.6% | 32.6–49.1% |
| C1D8–14 | 39 | 29.3% | 22.2–37.6% |
| C1D15–28 | 10 | 7.5% | 4.1–13.3% |

図3に示す。

![左は仮想被験者のピーク中央値、右は別の臨床集計のCRS割合とWilson区間。左右を患者ごとに対応付けた図ではない。](shared/tcell-engager-regimen-design/figures/02-crs.png)

*図3．左は仮想被験者のピーク中央値、右は別の臨床集計のCRS割合とWilson区間。左右は患者ごとに対応付けたものではない。*

参照モデルでは、初回1 mgから10 mgへ増量するとピークが増え、同じ10 mgの次投与でも残存薬物によってピークが増える。一方、臨床集計の期間別CRS割合は低下する。これは、投与全体を一つの単調増加する濃度–CRS関係だけで記述する前に、投与履歴と観察条件を検討する理由になる。

ただし、**この逆方向の変化だけから生物学的適応を証明できない**。同じ患者が複数期間に含まれ、最後の期間は14日間で、最初の2期間の7日間と長さが異なる。各実投与のリスク集合、前処置、腫瘍量の変化、中止・遅延、CRS再発も患者ごとには分からない。

したがって、3期間を独立した3群として差の有意性を計算せず、3点から耐性・適応パラメータを推定しない。54+39+10を「CRSを経験した患者数」として合計することもできない。原著の[Figure 2](https://pmc.ncbi.nlm.nih.gov/articles/PMC11775405/)は期間別に記述するための集計であり、個人の次投与のCRS確率を与えるモデルではない。

### 維持投与の平均と波形 {#_6}

比較対象は定常10 mg Q2W。仮想被験者ごとに同じCL・Vcを使い、次の4条件を比較した。

- 10 mg Q3W、10 mg Q4W：1回量を固定して間隔を延長。
- 15 mg Q3W、20 mg Q4W：単位時間当たり投与量を10 mg Q2Wに合わせる。

これらは計算上の反実仮想であり、推奨レジメンではない。比は各被験者の指標を自身の10 mg Q2Wで割った後に集約する。

表7に維持投与の患者内曝露比を示す。

<span id="table-7"></span>表7．維持投与の患者内曝露比

| Condition | \(C_{\mathrm{avg}}\) ratio | \(C_{\max}\) ratio [5–95%] | \(C_{\mathrm{trough}}\) ratio [5–95%] |
| --- | ---: | ---: | ---: |
| 10 mg Q2W | 1.000 | 1.000 | 1.000 |
| 10 mg Q3W | 0.667 | 0.923 [0.857–0.966] | 0.518 [0.434–0.580] |
| 10 mg Q4W | 0.500 | 0.888 [0.789–0.952] | 0.298 [0.206–0.377] |
| 15 mg Q3W | 1.000 | 1.385 [1.286–1.450] | 0.778 [0.651–0.870] |
| 20 mg Q4W | 1.000 | 1.776 [1.579–1.905] | 0.597 [0.412–0.753] |

図4に示す。

![維持投与の患者内曝露比。点は中央値、線はIIVによる5–95パーセンタイル。固定効果推定値の信頼区間ではない。](shared/tcell-engager-regimen-design/figures/03-maintenance.png)

*図4．維持投与の患者内曝露比。点は中央値、線は固定した個体間変動による5–95パーセンタイルであり、推定値の信頼区間ではない。*

投与間隔を延ばしても1回量を変えなければ、平均曝露とトラフ濃度は低下する。投与強度を合わせると、平均曝露はどのCLでも数学的に等しくなるが、ピークが上がり、トラフが下がる。Q4Wでは平均曝露を同じにしても、ピーク中央値は約1.78倍、トラフ中央値は約0.60倍となった。

この結果は、平均曝露を一致させた比較が問いを狭めることを示す。有効性が平均曝露に関連するという結果と、低濃度期間が許容されるという結果は同じではない。安全性も、有効性と同じ曝露指標で判断できるとは限らない。

#### 個体間変動と推定不確実性 {#_7}

上図の幅は固定した\(\Omega\)に基づくIIVであり、パラメータ推定の不確実性ではない。別にCL、\(V_c\)、\(Q\)、Vpの公表95% CI端点を組み合わせた16条件で比を再計算した。これはパラメータの同時分布を復元した信頼区間ではなく、端点の組合せによるストレステストである。

公表固定効果の範囲を動かしても、投与強度一定なら平均が保存され、ピークが上がりトラフが下がるという方向は維持された。モデル構造を線形2コンパートメントとしたこと、時間変化するCLや免疫反応を含めていないことによる構造的不確実性は、この感度分析には含まれない。

## 考察 {#_9}

公開PopPKを用いれば、個体間変動を含む同じ仮想被験者における投与条件間の曝露比較を再現可能な形で行える。ただし、公表集団の絶対曝露との不一致は残り、患者データに基づく新しいNLME推定を行ったことにはならない。

## 結論 {#revision-section-4}

今回の結果で最も直接的に支持されるのは、**投与強度を合わせても、ピーク濃度とトラフ濃度は変わる**という点である。有効性の飽和、投与ごとのCRS、維持投与の低濃度期間は、それぞれ異なる情報から評価する必要がある。維持間隔の同等性を判断するには、延長した間隔での曝露・有効性・安全性データが必要である。CRSの検討には、同じ患者の実投与・前処置・発現時刻を結び付けたデータを要する。

## データとコードの公開状況 {#_10}

[解析コード・入力集計・実行済みNotebook・結果表をダウンロード](shared/tcell-engager-regimen-design/tcell-engager-analysis.zip)。Python環境で `pip install -r requirements.txt` の後、`python analysis.py` を実行する。図は公表モデル・集計から独自作成した。Notebookは同じ解析を実行し、結果と図の出力を保存する。

## 参照 {#_11}

1. <span id="ref-1"></span>Amgen Inc. (n.d.). *IMDELLTRA (tarlatamab-dlle)* [Package insert]. DailyMed. [https://dailymed.nlm.nih.gov/dailymed/drugInfo.cfm?setid=1e7b6163-5d83-42ea-82c9-cf7620cdc782](https://dailymed.nlm.nih.gov/dailymed/drugInfo.cfm?setid=1e7b6163-5d83-42ea-82c9-cf7620cdc782) [Sections 2 and 12.3, Table 17; cited 2026 Oct 3.]
2. <span id="ref-2"></span>US Food and Drug Administration. (2024). *Tarlatamab multidisciplinary review*. [https://www.accessdata.fda.gov/drugsatfda_docs/nda/2024/761344Orig1s000MultidisciplineR.pdf](https://www.accessdata.fda.gov/drugsatfda_docs/nda/2024/761344Orig1s000MultidisciplineR.pdf) [Tables 66–67, printed pp. 294–295; Table 71, pp. 310–311.]
3. <span id="ref-3"></span>Kong, S., Minocha, M., Chen, P.-W., Martinez, P., Anderson, E. S., Parkes, A., Houk, B. E., & Lin, C.-W. (2025). Population pharmacokinetics of tarlatamab, a half-life extended DLL3-directed bispecific T-cell engager in patients with previously treated small cell lung cancer. *Clinical Pharmacokinetics*, *64*(5), 729–741. [https://doi.org/10.1007/s40262-025-01499-z](https://doi.org/10.1007/s40262-025-01499-z)
4. <span id="ref-4"></span>Chen, P.-W., Minocha, M., Kong, S., Jiang, T., Anderson, E. S., Parkes, A., Martinez, P., Houk, B. E., & Lin, C.-W. (2025). Tarlatamab exposure–efficacy and exposure–safety relationships to inform dose selection in patients with small cell lung cancer. *Clinical Cancer Research*, *31*(22), 4688–4697. [https://doi.org/10.1158/1078-0432.CCR-25-2134](https://doi.org/10.1158/1078-0432.CCR-25-2134) [Full text and supplementary materials](https://pmc.ncbi.nlm.nih.gov/articles/PMC12616239/).
5. <span id="ref-5"></span>Sands, J. M., Champiat, S., Hummel, H., Paulson, K. G., Borghaei, H., Alvarez, J. B., Carbone, D. P., Carlisle, J. W., Choudhury, N. J., Clarke, J. M., Gadgeel, S. M., Izumi, H., Navarro, A., Lau, S. C. M., Lammers, P. E., Huang, S., Hamidi, A., Mukherjee, S., & Owonikoko, T. K. (2025). Practical management of adverse events in patients receiving tarlatamab, a delta‐like ligand 3–targeted bispecific T‐cell engager immunotherapy, for previously treated small cell lung cancer. *Cancer*, *131*(3), Article e35738. [https://doi.org/10.1002/cncr.35738](https://doi.org/10.1002/cncr.35738) [Full text, Figure 2](https://pmc.ncbi.nlm.nih.gov/articles/PMC11775405/).

<span id="_8"></span>

## 要旨 {#article-abstract}

PK/PD、PopPK、PBPK、QSPは重なりを持つ異なる着眼点であり、高度さの四段階ではない。基礎文献、総説、公的資料を、問い・入力・出力・解釈の違いから比較した。架空の計算例では同じ濃度推移に対して異なる薬力学モデルを適用し、仮定したCL分布から条件付きの濃度のばらつきを示した。モデル構造、個人差、推定法は別の選択であり、信頼性は名称ではなく観測・仮定・使用目的で評価する必要がある。

文献確認日：2026年10月9日。定義の基礎となる文献と、最近の総説・ガイドラインを読み、使い分けを整理する。図は本記事で作成したもので、数値例は架空の薬物を用いた説明用のシミュレーションである。

## 背景と目的 {#article-introduction}

薬のモデルについて調べると、PK/PD、PopPK、PBPK、QSPという言葉が出てくる。どれも投与量や効果を考えるために使われ、微分方程式で書かれることも多い。そのため、似たモデルに違う名前を付けているように見えるかもしれない。

ただし、四つの用語はそれぞれ異なる側面を指す。**PK/PDは投与・曝露・応答を結ぶ枠組み、PopPKは集団の薬物動態と個人差を扱う方法、PBPKは生理学を使った薬物動態の表現、QSPは薬物作用と生体システムを結ぶ定量的な方法**と考えると整理しやすい。互いに接続でき、境界にも重なりがある。単純なものから高度なものへ進む四段階ではない。

本稿では、定義だけでなく、何を判断するために使い、どのデータを入力し、結果のどこを見るかまで整理する。実装の全手順を網羅するマニュアルではなく、解析計画や報告を読むための見取り図である。

## PKとPDとモデル分類の重なり {#pkpd}

**PK（pharmacokinetics、薬物動態）**は、投与した薬物の濃度が、時間とともにどう変わるかを扱う。吸収、分布、代謝、排泄をまとめたADMEがその背景にある。測る濃度も、血漿中、全血中、組織中、非結合型など、問いによって違う。

**PD（pharmacodynamics、薬力学）**は、薬物への曝露と作用・応答の関係を扱う。受容体の占有、バイオマーカーの変化、腫瘍の変化、副作用などが対象になる。ただし、標的に結合した割合と、患者の臨床的利益は同じものではない。

「体が薬に何をするか」がPK、「薬が体に何をするか」がPDという言い方は入口として便利だ。ただし、実際には薬が生体の状態を変え、その状態が薬物動態を変えることもある。PKとPDの間に一方向の矢印しかないとは限らない。Juskoの機序に基づくPK/PD総説 ([1](#ref-1))は、その接続を考える基礎になる。

**表1　モデル名称と主な着眼点**

| Term | Meaning | Main emphasis |
|---|---|---|
| PK/PD, also PKPD or PK-PD | Pharmacokinetic/pharmacodynamic modeling | Dosing, concentration, response and time |
| PopPK | Population pharmacokinetics | Typical PK, variability and covariates |
| PBPK | Physiologically based pharmacokinetic modeling | Concentrations through organs, blood flow, metabolism and transport |
| QSP | Quantitative systems pharmacology | Interactions among drug action, pathways, cells, regulation and disease |

この表は主な着眼点を整理したもので、排他的な分類ではない。PBPKにPDをつなげることも、QSPの曝露を通常のPKモデルで計算することもある。

**表2　目的・入力・解析結果の比較**

| Approach | Main purpose | Example inputs | Example outputs |
|---|---|---|---|
| PK/PD | Exposure–response, delays and dosing effects | Dose history, concentrations, timed biomarkers/efficacy/safety | Exposure–response relationships, response trajectories and uncertainty |
| PopPK | Explain concentration variability and compare exposure/regimens | Individual dose and sampling times, concentrations, weight, organ function and concomitant drugs | Typical CL/V, variability, covariates and exposure distributions |
| PBPK | Predict exposure under altered physiology or interactions | Physicochemical properties, binding, enzyme/transporter experiments, physiology and clinical PK | Blood/tissue concentrations, interaction ratios, predictions and sensitivity |
| QSP | Examine disease–drug interactions, combinations and response heterogeneity | Binding/pathway/cell experiments, disease biology, PK, biomarkers and clinical outcomes | Mechanistic hypotheses, response dynamics, virtual-population results and sensitivity |

入力と出力は代表例で、全てが必須という意味ではない。個人別データと集約値、in vitroと臨床データ、当てはめ用と検証用を混同しないことが共通の出発点になる。

![投与・曝露・応答の一般的なPK/PDの流れ、PK部分の生理学を詳しくするPBPK、薬物作用と生体システムを詳しくするQSPを三行で示す。](shared/pkpd-pbpk-qsp/figures/model-relationships.png)

**図1．名前が指す着眼点。** 本記事の模式図。上段は一般的な投与から応答への流れ、下二段は主な表現対象を示す。上下の順は優劣や複雑さを表さず、厳密な包含関係も主張しない。標的による薬物消失など、PKとPDが相互に結び付く場合もある。PopPKによる個人差の表現は、PK構造に重ねる別の軸として扱う（図3）。

## PK/PD：濃度と応答の関係を時間まで含めて考える {#pkpd_1}

### 目的と使うデータ {#_1}

例えば「同じ総投与量でも投与間隔を変えると応答はどう変わるか」「濃度のピークより遅れてバイオマーカーが変わるのはなぜか」が問いになる。投与履歴と濃度に加え、応答の測定時刻、投与前の値、患者背景が必要だ。応答は連続値だけでなく、イベントの有無や発生時刻として扱うこともある。

同じ被験者のPKとPDが対応していれば曝露と応答の個人内の関係を調べやすい。別試験や集約値を接続する場合は、集団や測定条件の違いが追加の仮定になる。PKを先に推定してからPDへ接続するか、同時に推定するかも選択肢であり、前者ではPKパラメータの推定誤差をPDの推定や予測にどう反映するかを考える。

### 解析するもの：直接作用と遅延の例 {#_2}

例えば、単回静脈内投与の後の濃度を、1コンパートメントのモデルで書くと

\[
C(t)=\frac{D}{V}\exp\left(-\frac{CL}{V}t\right)
\]

となる。\(D\)は投与量、\(V\)は分布容積、\(CL\)はクリアランスだ。ここでは瞬時の静脈内投与、一定のパラメータ、線形の消失を仮定している。このモデルのコンパートメントは、必ずしも特定の臓器ではない。

これに、濃度に対して飽和する応答をつなぐ。

\[
E(C)=\frac{C}{EC_{50}+C}.
\]

この説明例では最大応答を1とし、\(EC_{50}\)は最大応答の半分となる濃度だ。応答が濃度にすぐ追従するなら、\(E(C(t))\)がそのまま応答になる。一方、応答する物質の生成・消失に時間がかかるなら、濃度が下がってから応答が最大になることもある。UptonとMouldのPDモデル解説 ([2](#ref-2))では、このような直接作用、遅延、応答変数の生成と消失（ターンオーバー）などが扱われている。

簡単な遅延の例として、ベースラインからの変化を正規化した\(R\)を

\[
\frac{dR}{dt}=k_{\mathrm{out}}\{E(C(t))-R\},\qquad R(0)=0
\]

とする。この式は、薬物によって生成が促進され、消失も続く応答を、変化分について正規化した例として読める。受容体占有や臨床効果を直接表すと決めたわけではない。

例えば、ある物質の量\(B\)を\(dB/dt=k_{\mathrm{in}}\{1+sE(C)\}-k_{\mathrm{out}}B\)と書き、投与前の基準値を\(B_0=k_{\mathrm{in}}/k_{\mathrm{out}}\)、生成促進の大きさを\(s>0\)とする。\(R=(B/B_0-1)/s\)と変換すれば上の式になる。したがって\(R=0\)は**基準値からの変化がない**という意味で、物質量や生理応答がゼロという意味ではない。遅延は曲線を単に横へずらしたものでもなく、生成・消失と初期条件から生じる。

架空の投与量100 mg、分布容積10 L、クリアランス1 L/h、\(EC_{50}=2\) mg/L、\(k_{\mathrm{out}}=0.05\) h\(^{-1}\)で計算した。

![一つの架空のPK曲線に、濃度へ直ちに追従する応答と、生成と消失に伴う遅延を持つ応答をつないだ時間経過。](shared/pkpd-pbpk-qsp/figures/same-pk-different-pd.png)

**図2．同じ濃度推移に対する二つの応答。** 単回投与後0–48時間、1本のPK曲線に二つのPDを接続したシミュレーション。応答は正規化した任意単位。観測データへの推定や実薬の予測ではない。図・数値は`model_demo.py`、出力は`results/trajectories.csv`と`results/summary.json`。

**表3　架空のPK/PD例での応答ピーク**

| Response assumption | Peak time | Maximum response, arbitrary units |
|---|---:|---:|
| Immediate concentration response | 0.00 h | 0.833 |
| Turnover delay | 20.95 h | 0.381 |

時刻は0.05時間刻みの計算格子から求めた。この表は、PDの仮定だけで応答の大きさと時刻が変わることを示す。どちらが正しいかは、応答の実測と生物学的な情報で確かめる必要がある。

**遅延や生理学的な機序を入れたPK/PDモデルも存在する。** PK/PDを「単なる曲線当てはめ」、QSPを「機序があるモデル」と対比するのは粗い。機序に基づくPK/PDからシステムを扱うモデルへの間には連続性がある。

### 結果の読み方と判断の範囲 {#_3}

応答曲線が測定値に合うかだけでなく、ピークの時刻、回復、反復投与時の蓄積や履歴依存を見たい。\(EC_{50}\)と最大効果を同時に推定できる濃度範囲があるか、遅延を区別できる測定時点があるかも確認する。用量範囲が狭いと、異なる式が同じように当てはまることがある。

曝露と応答の関連は、それだけで曝露を変えたときの因果効果を保証しない。病態がクリアランスと転帰の両方を変える可能性、治療中止や欠測、併用治療も検討する。モデルが扱ったバイオマーカーの改善を、未検証の臨床利益へ置き換えない。

## PopPK：誰の濃度がなぜ違うのか {#poppk}

### 目的と使うデータ {#_4}

PopPKでは、集団の典型的な薬物動態と、その周りにある個人差を推定する。「体重や臓器機能で曝露がどれだけ変わるか」「同じ投与条件で、どの程度のばらつきが予測されるか」「個別の採血結果からその人のPKをどこまで推定できるか」が問いになる。方法の基礎はMouldとUptonのPKモデル解説 ([3](#ref-3))を参照できる。

濃度だけを集めればよいわけではない。濃度が、誰の、どの投与に対して、いつ測られたかを結び付ける。

**表4　PopPK解析に用いるデータ**

| Data | Preanalysis question |
|---|---|
| Participant, study, arm and visit identifiers | Can within-person repetition be separated from between-person variability? |
| Actual dose, route, time and infusion duration | How are interruptions, deviations and adherence represented? |
| Sampling times, concentrations, units and assays | Are times and values aligned, units harmonized and samples comparable? |
| Weight, organ function, concomitant drugs and background | Which timepoint supplies each covariate, including time-varying values? |
| Below-quantification values, missingness and exclusions | What supports their treatment without equating undetected values with zero? |

一人あたりの採血が少ない疎なデータも、集団全体の採血時点が必要な範囲を覆えば利用できる。ただし、全員が同じようなトラフ時点だけなら、吸収や分布の速さなどは推定しにくい。「PopPKだから少ないデータでも何でも決まる」わけではない。

### 解析するもの：構造・共変量・変動 {#_5}

よく使われる非線形混合効果モデル（NLME）の例として、個人\(i\)のクリアランスを

\[
CL_i=CL_{70}\left(\frac{WT_i}{70\ \mathrm{kg}}\right)^\theta\exp(\eta_i),\qquad \eta_i\sim N(0,\omega^2)
\]

と書ける。\(CL_{70}\)は基準体重での典型値、\(WT_i\)は体重、\(\theta\)は体重との関係を表す係数、\(\eta_i\)はこの関係だけでは説明しきれない個人差だ。対数正規分布の例なので、\(CL_{70}\)は基準体重での中央値に対応し、必ずしも算術平均ではない。

測定値には、個人のPKだけでは説明できない残差もある。例えば\(Y_{ij}=C_i(t_{ij})(1+\varepsilon_{ij})\)のような比例誤差を使う場合もあるが、適切な誤差モデルは濃度域や測定法に依存する。個体間変動、同じ人の投与機会間の変動、残差変動を区別したい。残差は測定誤差だけでなく、モデルの省略や投与時刻の不確かさも含み得る。

ここで、体重係数を0.75、\(CL_{70}=1\) L/h、\(\omega=0.25\)と**仮定**し、図2と同じ架空の100 mg投与、固定した\(V=10\) Lで濃度分布を計算した。

![体重50、70、100 kgという固定した条件ごとに、仮定したクリアランスの個人差から生じる濃度の中央値と10–90パーセンタイルを示す。](shared/pkpd-pbpk-qsp/figures/population-variability.png)

**図3．典型値と集団内のばらつき。** 線は体重を条件とした濃度の中央値、帯は条件付き分布の中央80%。対数正規のクリアランス分布から解析的に計算した。推定したパラメータの信頼区間でも、観測を含むVPCでもない。残差誤差、体重による\(V\)の変化、パラメータ推定の不確実性は入れていない。実測患者数はなく、実薬の体重補正を支持する例でもない。

**表5　仮定したCL分布による濃度分布**

| Fixed weight | Typical CL, L/h | Median concentration at 24 h, mg/L | 10th–90th percentiles, mg/L |
|---|---:|---:|---:|
| 50 kg | 0.777 | 1.549 | 0.766–2.583 |
| 70 kg | 1.000 | 0.907 | 0.366–1.752 |
| 100 kg | 1.307 | 0.435 | 0.133–1.027 |

出力：`population_demo.py`、`results/population-summary.csv`。条件ごとの典型値が違っても、分布は重なっている。典型的な患者の一本の線だけでは、この違いを伝えられない。ただし、分布の重なりだけで共変量が重要でないと判断することもできない。

### 結果の読み方 {#_6}

Nguyenらのモデル評価総説 ([4](#ref-4))を踏まえると、次の観点を組み合わせたい。一つのきれいな図や目的関数の改善だけで判断しない。

**表6　PopPKの結果と解釈上の注意**

| Output | Evaluation focus | Misinterpretation |
|---|---|---|
| Typical parameters and uncertainty | Identification, correlations and instability | A typical value applies to everyone |
| Covariate-related exposure change | Magnitude, uncertainty and observed covariate range | Association alone determines dose changes |
| Residuals and predictions versus observations | Systematic discrepancies by time, concentration and group | Individual fit guarantees population prediction |
| Visual predictive check, VPC | Compare observed distributions with simulations reproducing observation/dose design | Any band of simulated curves is a VPC |
| Individual estimates and shrinkage | Pull toward the covariate-conditional typical value, \(\eta = 0\), when individual information is weak | Individual estimates are error-free observations |

個人推定値が集団の典型値へ強く引き寄せられる場合（shrinkageが大きい場合）は、個人推定値を使った相関や診断が歪み得る。個人情報が乏しいことを踏まえ、集団予測やシミュレーションによる評価なども見る。患者や時点を増やせば常に同じ改善が得られるわけではない。

### 判断できることと限界 {#_7}

対象集団での曝露分布や、投与条件・患者背景による曝露の変化を評価する根拠になる。ただし、用量変更が必要かを判断するには、曝露の変化だけでなく有効性・安全性との関係や許容範囲が必要だ。未測定の集団や背景範囲への外挿も別途検討する。FDAのPopPKガイダンス ([5](#ref-5))も、用途に沿ったデータ収集と解析を扱っている。

濃度が高い人を見つけること、その理由を説明すること、その人の用量を変えるべきだと判断することは、三つの別の段階になる。

## PBPK：どの臓器で何が濃度を変えるか {#pbpk}

### 目的と使うデータ {#_8}

薬物の性質と生体の性質を組み合わせ、未測定の条件で濃度がどう変わるかを検討する。薬物の物性・結合、代謝・輸送の実験値、臓器容積・血流・酵素量などに、利用可能な臨床PKを接続する。

**表7　PBPKで用いる情報の層**

| Layer | Example data | Evaluation focus |
|---|---|---|
| Drug | Solubility, permeability, unbound fraction, metabolism/transport rates | Experimental conditions and in vitro–in vivo scaling |
| Physiology | Organ volumes, flows, enzymes/transporters and age distributions | Population relevance, correlations and disease effects |
| Measured PK | Dose-, route- and interaction-specific concentrations | Separate construction/calibration from verification |

### 解析するもの：生理学に基づく物質収支 {#_9}

PBPKでは、臓器の容積、血流量、薬物の組織への移行、結合、代謝酵素、輸送体などを使って薬物の移動や消失を表す。通常のPKモデルの「末梢コンパートメント」に、臓器名を付けただけでは、生理学に基づくモデルになるとは限らない。

例えば、消失を持たない組織への移行が血流によって制限されると仮定すれば、単純化した物質収支は

\[
V_T\frac{dC_T}{dt}=Q_T\left(C_A-\frac{C_T}{K_{p,T}}\right)
\]

と書ける。\(V_T\)は組織容積、\(Q_T\)は血流、\(C_A\)は動脈血中濃度、\(C_T\)は組織濃度、\(K_{p,T}\)は組織と血液の平衡分配係数である。同じ濃度基準を使い、静脈側の血中濃度を\(C_T/K_{p,T}\)で近似している。消失する臓器、膜透過が律速となる薬物、血球への分配を別に扱う場合などには、別の項や構造が必要になる。

PBPKの狙いは、薬物の性質と生体の性質を区別し、条件が変わったときに何が変わるかを考えることだ。例えば酵素阻害薬との併用、小児の生理学、臓器機能の変化などが濃度へ及ぼす影響を検討する。ただし、その用途に必要な機序とデータが入っていることが前提になる。

FDAのPBPK報告ガイダンス ([6](#ref-6))は、生理学、集団、薬物の特性を組み合わせる解析として説明し、臨床PKデータの代わりに受け入れるかは用途と結果の質に応じた個別判断としている。PBPKという名前があるだけで外挿が保証されるわけではない。

また、PBPKは全臓器を細かく書くことが必須ではない。問いに必要な部分を残す簡略化もあるし、未知のパラメータを実測データから推定することもある。「PBPKは全て文献値で決める」「普通のPKは全て臨床データで決める」という分け方も正確ではない。Juskoの総説 ([1](#ref-1))とPBPKの適格性評価に関する総説 ([7](#ref-7))が、こうした構造と評価を考える参考になる。

PBPKが組織濃度を計算できても、その濃度から有効性や安全性が自動的に決まるわけではない。必要ならPDや病態のモデルを接続する。これがPBPK/PDやPBPKとQSPの統合につながる。

### 結果の読み方と判断の範囲 {#_10}

血中濃度の時間経過だけでなく、AUC（濃度–時間曲線下面積）、最大濃度\(C_{\max}\)、併用前後の比、対象集団の分布を用途に合わせて見る。例えば酵素阻害の外挿なら、関係する代謝経路と阻害機序が表現されているか、検証した併用条件が予測したい条件に近いかを問う。単一の「予測が何倍以内」という基準を、全用途へ機械的に当てはめない。

使う計算基盤の性能と、個別の薬物モデルの性能、さらに今回の用途への適用性は分けて考える。血中濃度に合っても、観測のない組織濃度や代謝経路の内訳が一意に決まるとは限らない。影響の大きい未知パラメータについて、感度と不確実性を調べる。ここまでを支える公開文献は、PBPKの適格性評価・報告に関する総説 ([7](#ref-7))を参照できる。

## QSP：薬が入ると生体の仕組みがどう変わるか {#qsp}

### 目的と使うデータ {#_11}

同じ曝露で応答が違う背景、複数の標的を併用する理由、疾患の状態が薬物作用を変える機序などを検討する。結合やシグナルの実験、細胞機能、動物・ヒトの病態、PK、時点を伴うバイオマーカー、臨床転帰を、問いに必要な範囲で組み合わせる。

異なる実験系や種、測定尺度をつなぐため、単位・条件・変換の仮定を記録する。複数資料が同じ患者や実験に由来するなら、独立した根拠として二重に数えない。データの種類が多いことと、各パラメータを精密に推定できることは同じではない。

### 解析するもの：薬理と病態の接続 {#_12}

QSPは、薬理作用と生体の機序を定量的に組み合わせ、経路・細胞・組織・病態などの相互作用を扱う。例えば、薬が標的に作用した後、シグナルが変わり、細胞の状態が変わり、疾患の応答へつながる過程を考える。

2026年9月のWangらの総説 ([8](#ref-8))は、機序に基づく生物学と定量薬理学の統合としてQSPを整理し、用量・投与条件、併用、バイオマーカーによる層別化などの用途を紹介している。QSPは一つの決まった方程式や推定アルゴリズムの名前ではない。

例えば、T細胞を介する薬物作用を考えるなら、次のような関係がモデルの候補になる。

**表8　T細胞を介する薬物作用の概念例**

| Relationship | Analytical role | Relevant evidence |
|---|---|---|
| Exposure and target binding | Entry to pharmacological action | Concentrations, binding and target abundance |
| Immune–tumor-cell interaction | Antitumor response | Cell counts, activation and killing over time |
| Activation, cytokines and regulation | Amplification and control | Timed biomarkers and background differences |
| Tumor growth and treatment | Observable disease change | Pretreatment and on-treatment dynamics |

これは本記事の概念例であり、特定の薬剤について検証されたQSPモデルではない。挙げた全ての機序を必ず入れる必要もない。機序を増やすほど、パラメータ、データの整合、識別可能性の問題も増える。

QSPに何を含めるかには、研究者間で幅がある。2019年のQSP論考 ([9](#ref-9))も、PK/PDやPBPKとの重なりと定義の幅を論じている。分子の変数が一定数以上あればQSP、という境界はない。説明したい相互作用と、評価可能な仮説が何かを示す方が有用だ。

そのため、QSPは計算だけで完結するとは限らない。モデルから仮説や追加実験を考え、得られた測定で機序やパラメータを見直す、計算と実験の往復も重要になる。

仮想患者や仮想集団を作る場合も、パラメータをばらつかせれば実際の患者集団を再現したことにはならない。どの観測に合うように作ったか、患者背景の相関をどう扱ったか、独立データで何を確認したかが重要になる。

### 結果の読み方と判断の範囲 {#_13}

較正（calibration）は、使ったデータに合わせてパラメータや仮想集団を調整することだ。同じデータへの再現は、独立した検証とは区別する。候補の機序を減らしても判断が変わらないか、別の構造や許容されるパラメータでも同じ結論か、観測していない応答だけが大きく変わらないかを調べたい。

仮想集団の割合を臨床の反応率として読むなら、集団の構成や重みを根拠あるデータに対応させる必要がある。仮想患者数を増やすだけでは、この問題もモデルの誤りも解消しない。最近の実例として、elranatamabのQSP研究 ([10](#ref-10))は仮想集団を用いて臨床の応答へ接続しているが、そこでの設定や評価を別薬剤へそのまま適用できるわけではない。

機序仮説や未測定条件での違いを検討し、次に集めるデータを絞る材料になる。一方、臨床結果の数値を意思決定に使うには、その用途での検証が要る。「生物学的に詳しい」ことを、そのまま臨床予測の正確さと同一視しない。

## モデルの構造と個人差・推定方法は別の軸 {#_14}

ここまでの四つを、一つの排他的な分類にすると混乱しやすい。

**PopPK（population pharmacokinetics、母集団薬物動態）**は、集団における薬物動態とその個人差、共変量との関係などを扱う。**NLME（nonlinear mixed-effects model、非線形混合効果モデル）**は、集団のパラメータと個体のランダム効果などを組み合わせる統計的なモデルの枠組みだ。濃度や応答をどう表現するかと、個人差をどう扱い推定するかは、関連するが別の問いである。Mould and Upton ([11](#ref-11))、FDAのPopPKガイダンス ([5](#ref-5))が基礎になる。

1コンパートメントのPK/PDをNLMEで推定することもできる。PBPKのパラメータに集団の分布を与えることも、QSPを集団データに合わせることもできる。ただし、仮想集団をシミュレーションすることと、個人別データから混合効果モデルを推定することは同義ではない。

**Pharmacometrics**は、薬物や疾患、個人差を定量的に扱い、解析・シミュレーションを判断へつなげる広い領域であり、NLMEやPopPKだけの別名ではない。分野や組織ごとの呼び方には幅がある。QSPとpharmacometricsの接続を論じる最近の論考 ([12](#ref-12))もあり、固定された職種やモデル名で分断するより、データと問いを接続することが重要になる。

## 考察 {#_15}

どれを使うかは、複雑さへの好みより、何を判断したいかで決めたい。

**表9　問いに応じたモデルの組合せ**

| Question | Possible starting approach | Evidence to examine |
|---|---|---|
| Explain observed-dose/population concentrations and variability | PopPK, linked to PK/PD if needed | Sampling, covariates, variability and diagnostics |
| Explain response delays or compare intervals | Mechanism-based PK/PD | Response time series, delay hypotheses and intended-use validation |
| Predict unmeasured interactions or physiology | PBPK with relevant mechanisms | Enzymes/transporters, physiology and nearby empirical conditions |
| Examine multiple pathways, cells or combinations | QSP linked to PK/PBPK exposure | Mechanistic evidence, calibration, sensitivity and independent verification |
| Disease changes both exposure and response | Linked PK/PD/disease model | Feedback, confounding and unobserved states |

これは唯一の正解表ではない。例えば薬物相互作用を実測した集団ではPopPKから情報が得られるし、投与間隔の比較をQSPで行うこともある。同じ薬剤でも、問いが変われば適切なモデルは変わる。

### 用途に見合う検証 {#_16}

2026年1月29日にStep 4で採択されたICH M15最終ガイドライン ([13](#ref-13))は、モデルに基づく医薬品開発（model-informed drug development、MIDD）に用いる方法として母集団PK/PD、PBPK、QSPなどを挙げ、単独でも組み合わせてもよいとしている。各地域での実施状況は別に確認する必要があるが、共通の考え方として、問いとモデルの役割・範囲を明確にし、判断への影響と誤った判断の結果に見合う評価を行うことが示されている。

QSPの報告については、2026年4月のISoP QSP SIGのプレプリント ([14](#ref-14))が、透明性と用途に応じた報告の枠組みを提案している。これは規制当局の新しい公式ガイダンスではない。最新資料でも、モデル名だけで信頼性を決めず、何を判断するためのモデルかを説明する点が中心になる。

## 結論 {#article-conclusion}

図2の計算例では、同じ濃度推移に異なる応答が対応した。臓器や経路を詳しく書くことだけでも、その応答が正しくなるわけではない。PK/PD、PBPK、QSPという名前の違いより、各構造がどの観測で支えられているかが、この例での予測の範囲を決めている。

## データとコードの公開状況 {#_17}

`python model_demo.py`で図とCSVを生成し、`python -m unittest test_demo.py -q`で検査する。Python、NumPy、SciPy、Matplotlibを使用した。乱数や患者データは使わない。計算例はPK/PDの基本的な接続を説明するもので、PBPKやQSPの実薬モデルの構築・推定・検証を行った解析ではない。薬剤の用量や治療判断の根拠にはならない。

図3とその表は`python population_demo.py`で生成し、全検査は`python -m unittest discover -p 'test_*.py' -q`で実行する。ここでは集団分布を仮定して計算しただけで、個人別データからNLMEを推定していない。


[図表と計算コードをダウンロード](shared/pkpd-pbpk-qsp/model-demo.zip)

## 参照 {#article-references}

1. <span id="ref-1"></span>Jusko, W. J. (2013). Moving from basic toward systems pharmacodynamic models. *Journal of Pharmaceutical Sciences*, *102*(9), 2930–2940. [https://doi.org/10.1002/jps.23590](https://doi.org/10.1002/jps.23590)
2. <span id="ref-2"></span>Upton, R., & Mould, D. (2014). Basic concepts in population modeling, simulation, and Model‐Based drug development: Part 3—Introduction to pharmacodynamic modeling methods. *CPT: Pharmacometrics & Systems Pharmacology*, *3*(1), 1–16. [https://doi.org/10.1038/psp.2013.71](https://doi.org/10.1038/psp.2013.71)
3. <span id="ref-3"></span>Mould, D., & Upton, R. (2013). Basic concepts in population modeling, simulation, and Model‐Based drug Development—Part 2: Introduction to pharmacokinetic modeling methods. *CPT: Pharmacometrics & Systems Pharmacology*, *2*(4), 1–14. [https://doi.org/10.1038/psp.2013.14](https://doi.org/10.1038/psp.2013.14)
4. <span id="ref-4"></span>Nguyen, T. H. T., Mouksassi, M., Holford, N., Al‐Huniti, N., Freedman, I., Hooker, A. C., John, J., Karlsson, M. O., Mould, D. R., Pérez Ruixo, J. J., Plan, E. L., Savic, R., van Hasselt, J. G. C., Weber, B., Zhou, C., Comets, E., Mentré, F., & . (2017). Model evaluation of continuous data pharmacometric models: Metrics and graphics. *CPT: Pharmacometrics & Systems Pharmacology*, *6*(2), 87–109. [https://doi.org/10.1002/psp4.12161](https://doi.org/10.1002/psp4.12161)
5. <span id="ref-5"></span>US Food and Drug Administration. (2022, February). *Population pharmacokinetics: Guidance for industry*. [https://www.fda.gov/regulatory-information/search-fda-guidance-documents/population-pharmacokinetics](https://www.fda.gov/regulatory-information/search-fda-guidance-documents/population-pharmacokinetics) [Final guidance.]
6. <span id="ref-6"></span>US Food and Drug Administration. (2018, September). *Physiologically based pharmacokinetic analyses: Format and content. Guidance for industry*. [https://www.fda.gov/regulatory-information/search-fda-guidance-documents/physiologically-based-pharmacokinetic-analyses-format-and-content-guidance-industry](https://www.fda.gov/regulatory-information/search-fda-guidance-documents/physiologically-based-pharmacokinetic-analyses-format-and-content-guidance-industry) [Final guidance.]
7. <span id="ref-7"></span>Shebley, M., Sandhu, P., Emami Riedmaier, A., Jamei, M., Narayanan, R., Patel, A., Peters, S. A., Reddy, V. P., Zheng, M., de Zwart, L., Beneton, M., Bouzom, F., Chen, J., Chen, Y., Cleary, Y., Collins, C., Dickinson, G. L., Djebli, N., Einolf, H. J., . . . Rowland, M. (2018). Physiologically based pharmacokinetic model qualification and reporting procedures for regulatory submissions: A consortium perspective. *Clinical Pharmacology & Therapeutics*, *104*(1), 88–110. [https://doi.org/10.1002/cpt.1013](https://doi.org/10.1002/cpt.1013)
8. <span id="ref-8"></span>Wang, W., Ratushny, A. V., Chang, S., Cheng, Y., Gong, J. Q. X., Gulati, A., Hansson, E., Kulesza, A., Reali, F., Sandefur, C., Schmidt, B. J., Singh, F. A., Susilo, M. E., Zaph, S., & Shtylla, B. (2026). Quantitative systems pharmacology (QSP): Bridging biology and mechanism with clinical drug development decisions. *The Journal of Clinical Pharmacology*, *66*(9), Article e70289. [https://doi.org/10.1002/jcph.70289](https://doi.org/10.1002/jcph.70289)
9. <span id="ref-9"></span>Bradshaw, E. L., Spilker, M. E., Zang, R., Bansal, L., He, H., Jones, R. D., Le, K., Penney, M., Schuck, E., Topp, B., Tsai, A., Xu, C., Nijsen, M. J., & Chan, J. R. (2019). Applications of quantitative systems pharmacology in Model‐Informed drug discovery: Perspective on impact and opportunities. *CPT: Pharmacometrics & Systems Pharmacology*, *8*(11), 777–791. [https://doi.org/10.1002/psp4.12463](https://doi.org/10.1002/psp4.12463)
10. <span id="ref-10"></span>Poels, K. E., Elmeliegy, M., Hibma, J., Wang, D., Musante, C. J., & Shtylla, B. (2025). Leveraging quantitative systems pharmacology modeling for elranatamab regimen optimization in relapsed or refractory multiple myeloma. *npj Systems Biology and Applications*, *11*(1), Article 102. [https://doi.org/10.1038/s41540-025-00585-z](https://doi.org/10.1038/s41540-025-00585-z)
11. <span id="ref-11"></span>Mould, D., & Upton, R. (2012). Basic concepts in population modeling, simulation, and Model‐Based drug development. *CPT: Pharmacometrics & Systems Pharmacology*, *1*(9), 1–14. [https://doi.org/10.1038/psp.2012.4](https://doi.org/10.1038/psp.2012.4)
12. <span id="ref-12"></span>Kapitanov, G. I., Earp, J. C., Gadkar, K., Jin, J. Y., Joshi, A., Kondic, A. G., Musante, C. J., Shtylla, B., Trame, M. N., & van der Graaf, P. H. (2025). Bridging the gap: Integrating quantitative systems pharmacology and pharmacometrics in drug development. *Clinical Pharmacology & Therapeutics*, *119*(4), 830–833. [https://doi.org/10.1002/cpt.70191](https://doi.org/10.1002/cpt.70191)
13. <span id="ref-13"></span>International Council for Harmonisation. (2026, January 29). *General principles for model-informed drug development: M15* [Step 4 final guideline]. [https://database.ich.org/sites/default/files/ICH_M15_Step4_Final_Guideline_2026_0129.pdf](https://database.ich.org/sites/default/files/ICH_M15_Step4_Final_Guideline_2026_0129.pdf)
14. <span id="ref-14"></span>Zaph, S., Shtylla, B., Chang, S., Cheng, Y., Gong, J. Q. X., Gulati, A., et al. (2026, April 9). *Best practices on QSP model reporting for regulatory use: Perspectives from ISoP QSP SIG Working Group* (arXiv:2604.07811v1) [Preprint]. arXiv. [https://arxiv.org/abs/2604.07811v1](https://arxiv.org/abs/2604.07811v1)

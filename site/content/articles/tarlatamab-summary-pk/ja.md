## 要旨 {#_1}

公開された薬物動態（pharmacokinetics、PK）の表から数理モデルを作れば、投与間隔を変えたときの濃度を計算できる。しかし、濃度曲線が描けることと、その予測を意思決定に使えることは同じではない。

本稿では、DLL3を標的とするT-cell engagerであるタルラタマブ（tarlatamab）を題材に、公開されたPKの集約値から2コンパートメントモデルを推定する。公表済みのPopPKパラメータを入力するだけではなく、観測に由来する集約値を当てはめの対象にし、何がデータによって決まり、何が仮定に依存するかを調べる。

今回の結果では、6個の集約値を約10%以内の誤差で説明できた。一方、クリアランスや末梢分布に関する不確実性は大きく、同じ用量で投与間隔を延長したときのトラフ濃度には幅が残った。平均濃度の相対変化と、トラフ濃度の予測を分けて評価する必要がある。

## 背景と目的 {#1}

タルラタマブでは、初回に1 mg、8日目に10 mg、15日目以降に10 mgを2週間間隔で、各1時間かけて静脈内投与する用法が示されている ([1](#ref-1))。 初期の段階的増量と、その後の維持投与は、異なる問いとして扱う必要がある。

初期には、曝露の立ち上がりとサイトカイン放出症候群（cytokine release syndrome、CRS）の発現時期が問題になる。維持期には、平均曝露、最高濃度、次回投与直前の濃度が、投与間隔によってどう変わるかが問題になる。一つのPK指標だけで両者を代表させるのは難しい。

**Question of interest（QOI）**は次の3点とする。

1. 公開PK集約値を2コンパートメントモデルで説明できるか。その際、4つのパラメータをどの程度識別できるか。
2. 同じ10 mgをQ2W、Q3W、Q4Wで投与した場合、定常状態の最高・平均・トラフ濃度はどう変わるか。
3. その曝露差を、公開された有効性・CRSの情報まで結び付けて解釈できるか。

**Context of use（COU）**は、公開情報に基づく研究・学習目的のモデル再構築とシナリオ比較である。患者ごとの用量調整、承認用法の変更、Q3W・Q4Wの有効性や安全性の保証には使用しない。

## 方法 {#2}

主解析には、PMDA電子添文のCycle 2 Day 1・15のPK表から、最高濃度、AUC、投与前濃度の6値を使用した ([1](#ref-1))。 表1の「Pre-dose concentration」（投与前濃度）は、審査報告書の対応する[原資料の表23](https://www.pmda.go.jp/drugs/2025/P20250114001/112292000_30600AMX00310_A100_1.pdf#page=24)では「投与前濃度」と明記されている ([2](#ref-2))。 したがって、本解析では当該投与日の投与直前に対応させた。投与後14日目の濃度へ置き換えると、当てはめの時点がずれる。

表1に推定に用いた公開PK集約値を示す。

<span id="table-1"></span>表1．推定に用いた公開PK集約値

| Time point | Metric | Geometric mean (CV%) | \(n\) | Unit |
| --- | --- | --- | --- | --- |
| Cycle 2 Day 1 | Pre-dose concentration | 0.288 (48) | 16 | µg/mL |
| Cycle 2 Day 1 | \(C_{\max}\) | 2.8 (38) | 19 | µg/mL |
| Cycle 2 Day 1 | \(\mathrm{AUC}_{0\text{–}336\,\mathrm{h}}\) | 242 (41) | 18 | h·µg/mL |
| Cycle 2 Day 15 | Pre-dose concentration | 0.309 (47) | 12 | µg/mL |
| Cycle 2 Day 15 | \(C_{\max}\) | 2.65 (41) | 18 | µg/mL |
| Cycle 2 Day 15 | \(\mathrm{AUC}_{0\text{–}336\,\mathrm{h}}\) | 298 (48) | 15 | h·µg/mL |

濃度とAUCは幾何平均、括弧内はCV%である。人数は指標ごとに異なる。半減期6.21日はCycle 2 Day 15に報告された中央値であり、幾何平均のPK指標とは統計量が異なる ([1](#ref-1))。 本稿では半減期を当てはめに含めず、解釈上の確認に使った。

なお、ここにあるのは個々の患者の濃度ではない。同じ患者から得られた各指標の対応関係、投与延期、共変量、欠測の詳細は取得できない。公開された母集団PK解析では420例・8509検体が使われているが、本稿の情報量は6個の集約値である ([3](#ref-3))。 元のNLME解析を再現したとは呼ばない。


### モデルと推定方法 {#3}

中心・末梢コンパートメントの薬物量をそれぞれ \(A_c,A_p\) とする。線形消失を持つ2コンパートメントモデルを用いた。

\[
\begin{aligned}
\frac{dA_c}{dt}&=R_{\mathrm{in}}(t)-\frac{CL+Q}{V_c}A_c+\frac{Q}{V_p}A_p,\\
\frac{dA_p}{dt}&=\frac{Q}{V_c}A_c-\frac{Q}{V_p}A_p.
\end{aligned}
\]

\[
\begin{aligned}
C(t)&=\frac{A_c(t)}{V_c},\\
R_{\mathrm{in}}(t)&=\frac{D}{T_{\mathrm{inf}}},\\
T_{\mathrm{inf}}&=\frac{1}{24}\ \mathrm{day}.
\end{aligned}
\]

入力速度は点滴中だけ与え、それ以外は0とする。時間は日、薬物量はmg、容積はLなので、\(C(t)\) のmg/Lは数値としてµg/mLと等しい。AUCは日から時間へ変換して公開値と比較した。

初回投与を \(t=0\) とし、投与時点を0、7、14、28、42日とした。Cycle 2 Day 1・15は、それぞれ28・42日に対応する。投与前濃度は新しい投与を加える前、最高濃度は点滴終了時、AUCはその投与から14日間の積分として計算した。遅延や中断のない計画どおりの投与履歴を仮定している。

固定された線形系なので、区間ごとの行列指数を使って状態を更新した。実装の確認には、別の数値積分器 `solve_ivp` を使った。推定されたパラメータでの薬物量の差は \(8.6 \times 10^{-13}\) mg、AUCの差は \(2.9 \times 10^{-12}\) µg·day/mLであり、数値積分の違いは以下の推定結果を説明する大きさではなかった。

#### 集約値に対する目的関数 {#_2}

報告されたCVを小数に直し、幾何平均の対数標準誤差を次で近似した。

\[
s_j=\sqrt{\frac{\log(1+CV_j^2)}{n_j}}.
\]

パラメータは対数スケールで推定し、重み付き対数残差平方和を最小化した。

\[
J(\theta)=\sum_j\left\{\frac{\log Y_j^{\mathrm{model}}(\theta)-\log Y_j^{\mathrm{obs}}}{s_j}\right\}^{2}.
\]

\[
\theta=(CL,V_c,V_p,Q).
\]

これは、各集約値の誤差を独立な正規分布として扱う作業上の近似である。同じ患者から計算された\(C_{\max}\)とAUCには相関があり得るが、その共分散は公開されていない。また、集団の幾何平均と「代表的な一つのパラメータ集合から計算した値」は一般に一致しない。ここで推定するのは集約値を近似する代表モデルであり、母集団の典型パラメータやIIVそのものではない。

外部比較用の値は \(CL=0.649\) L/day、\(V_c=3.44\) L、\(V_p=5.06\) L、\(Q=1.11\) L/dayである ([4](#ref-4))。 これらを固定したり、目的関数へペナルティとして加えたりしていない。

## 結果 {#4}

図1は公表集約値とモデルの照合を示す。

![公開されたPK集約値とモデル予測。投与前濃度・最高濃度・AUCを別の軸で表示](shared/tarlatamab-summary-pk/figures/01-observed-fit.png)

**図1.** 点は公開幾何平均、×はモデル予測。誤差棒は報告CVと人数から対数スケールで近似した幾何平均の95%区間であり、患者間の95%範囲ではない。単位が異なるAUCを濃度と同じ軸へ重ねていない。

表2にパラメータ推定値と公開モデルとの比較を示す。

<span id="table-2"></span>表2．パラメータ推定値と公開モデルとの比較

| Parameter | Estimate here | Public PopPK value (for comparison) | Unit |
| --- | --- | --- | --- |
| CL | 0.845 | 0.649 | L/day |
| \(V_c\) | 4.075 | 3.44 | L |
| \(V_p\) | 10.162 | 5.06 | L |
| \(Q\) | 0.792 | 1.11 | L/day |

公開集約値に対する最大絶対相対誤差は 10.0%だった。

表3に集約値への当てはまりを示す。

<span id="table-3"></span>表3．集約値への当てはまり

| Time point | Metric | Public value | Model prediction | Relative error | Unit |
| --- | --- | --- | --- | --- | --- |
| C2D1 | Pre-dose concentration | 0.288 | 0.281 | -2.6% | µg/mL |
| C2D1 | \(C_{\max}\) | 2.8 | 2.714 | -3.1% | µg/mL |
| C2D1 | \(\mathrm{AUC}_{0\text{–}336\,\mathrm{h}}\) | 242 | 257.800 | +6.5% | h·µg/mL |
| C2D15 | Pre-dose concentration | 0.309 | 0.321 | +3.7% | µg/mL |
| C2D15 | \(C_{\max}\) | 2.65 | 2.754 | +3.9% | µg/mL |
| C2D15 | \(\mathrm{AUC}_{0\text{–}336\,\mathrm{h}}\) | 298 | 268.342 | -10.0% | h·µg/mL |

30個の異なる初期値からの最適化は、いずれも成功と判定され、同じ最小目的関数に到達した。1コンパートメントの目的関数は 16.49、2コンパートメントでは 1.70だった。今回の集約値への当てはまりは2コンパートメントで改善したが、6値に4パラメータを当てはめている。独立誤差の仮定もあるため、この差だけでモデル構造を確定したとは言えない。

![推定モデルの濃度時間曲線と公開集約値。投与前濃度は新しい投与の直前に対応](shared/tarlatamab-summary-pk/figures/02-time-course.png)

**図2.** 線は推定モデルから計算した代表曲線。観測として重ねたのは、Cycle 2の投与前濃度と最高濃度の集約値だけである。線上の多数の時点に観測データが存在するわけではない。公開図の平均濃度曲線から数値を読み取る処理は行っていない。

### 最適化の収束と識別性は別の問題 {#_3}

各パラメータを固定し、残りを再推定するプロファイル解析を行った。

![4パラメータのプロファイル目的関数。最適値からの増加量を表示](shared/tarlatamab-summary-pk/figures/03-profiles.png)

**図3.** 横軸は対数スケール。破線の3.84は1自由度の尤度比でよく用いられる参考値であり、今回の近似・小標本・探索境界の下で厳密な95%区間を保証するものではない。縦軸は0–12に限定している。

Vcには比較的鋭い最小値がある。一方、CLは低い値の方向、\(Q\)は高い値の方向で目的関数が十分増加しない。Vpにも広い範囲が残る。最適化が安定していても、各パラメータがデータから強く決まったわけではない。

推定モデルの終末半減期は約 19.0日だった。公開NCAの中央値6.21日と同じ値ではない。NCAの観測窓、集団の要約統計量、モデルの長時間の漸近相は同じ対象を測っていないため、両者の差だけでモデルを棄却することも、一致しない半減期を無視することも適切ではない。今回の集約値だけで終末相が十分同定されたとは扱わない。

### 投与日を一つ除いたときの予測精度 {#hold-out}

Cycle 2の一方の投与日の3値を除き、残った3値だけで4パラメータを再推定した。

表4に投与日を除いたときの予測誤差を示す。

<span id="table-4"></span>表4．投与日を除いたときの予測誤差

| Time point removed | Metric | Prediction error |
| --- | --- | --- |
| C2D1 | Pre-dose concentration | -4.2% |
| C2D1 | \(C_{\max}\) | -6.5% |
| C2D1 | \(\mathrm{AUC}_{0\text{–}336\,\mathrm{h}}\) | +19.3% |
| C2D15 | Pre-dose concentration | +6.8% |
| C2D15 | \(C_{\max}\) | +7.2% |
| C2D15 | \(\mathrm{AUC}_{0\text{–}336\,\mathrm{h}}\) | -15.1% |

AUCの予測誤差は約15–19%に広がった。これは情報を減らした場合の不安定さを示す診断である。当てはめに使う集約値がパラメータより少なく、予測値はどの最適解を選ぶかにも左右される。独立した患者や試験での予測性能は評価していない。

### 同じ10 mgでの投与間隔比較 {#5-10-mg}

Q2W、Q3W、Q4Wを、それぞれ14、21、28日間隔として比較した。いずれも1回量は10 mgであり、投与強度は維持していない。定常状態は、多数回投与で近似する代わりに、1周期後に薬物量が同じ状態へ戻る条件から直接計算した。

表5に1回量固定の投与間隔比較を示す。

<span id="table-5"></span>表5．1回量固定の投与間隔比較

| Regimen | \(C_{\max}\) (µg/mL) | \(C_{\mathrm{avg}}\) (µg/mL) | \(C_{\mathrm{trough}}\) (µg/mL) | \(C_{\max}\) ratio | \(C_{\mathrm{avg}}\) ratio | \(C_{\mathrm{trough}}\) ratio |
| --- | --- | --- | --- | --- | --- | --- |
| 10 mg Q2W | 2.814 | 0.846 | 0.381 | 1.000 | 1.000 | 1.000 |
| 10 mg Q3W | 2.651 | 0.564 | 0.218 | 0.942 | 0.667 | 0.573 |
| 10 mg Q4W | 2.575 | 0.423 | 0.141 | 0.915 | 0.500 | 0.371 |

濃度の単位はµg/mL、比は10 mg Q2Wに対する値である。表は代表モデルの点推定値であり、個々の患者の予測ではない。

線形PKでは、1周期の物質収支から次式が成り立つ。

\[
C_{\mathrm{avg}}^{ss}=\frac{D}{CL\tau}.
\]

同じ用量、同じ患者のCLを仮定した相対比較では、

\[
\begin{aligned}
\frac{C_{\mathrm{avg,Q3W}}^{ss}}{C_{\mathrm{avg,Q2W}}^{ss}}&=\frac{14}{21}=\frac{2}{3},\\
\frac{C_{\mathrm{avg,Q4W}}^{ss}}{C_{\mathrm{avg,Q2W}}^{ss}}&=\frac{14}{28}=\frac{1}{2}.
\end{aligned}
\]

となる。この比は、Vpや\(Q\)が不明確でも変わらない。ただし絶対的な平均濃度にはCLの不確実性が残る。安定しているのは、線形・時間不変のCLを仮定した場合の**間隔による比**である。

#### 不確実性を予測へ伝播する {#_4}

当てはめた6個の予測値を中心に、上記の対数標準誤差で集約値を生成し、300回再推定した。これは患者の再標本化でもIIV推定でもない。モデル構造を固定し、集約値の誤差は互いに独立と仮定したパラメトリック・ブートストラップである。

![投与間隔と曝露比。線は点推定、帯は条件付きbootstrapの2.5–97.5パーセンタイル](shared/tarlatamab-summary-pk/figures/04-maintenance.png)

**図4.** 帯は構造モデル、投与履歴、独立誤差、パラメータ探索範囲を固定した条件付きの幅。将来の患者集団の95%予測区間ではない。\(C_{\mathrm{avg}}\)比の帯が線に重なるのは、上の物質収支により比が代数的に固定されるためである。

表6に条件付き再推定による曝露比の範囲を示す。

<span id="table-6"></span>表6．条件付き再推定による曝露比の範囲

| Regimen | Metric | Point estimate of ratio | Conditional 2.5–97.5% range |
| --- | --- | --- | --- |
| 10 mg Q3W | \(C_{\max}\) | 0.942 | 0.715–0.954 |
| 10 mg Q3W | \(C_{\mathrm{trough}}\) | 0.573 | 0.395–0.665 |
| 10 mg Q4W | \(C_{\max}\) | 0.915 | 0.573–0.934 |
| 10 mg Q4W | \(C_{\mathrm{trough}}\) | 0.371 | 0.171–0.498 |

探索範囲はCL 0.05–5 L/day、\(V_c\) 0.3–30 L、\(V_p\) 0.1–300 L、\(Q\) 0.01–20 L/dayとした。300回のうち、CLが下限へ到達した割合は6.3%、\(Q\)が上限へ到達した割合は4.0%だった。 境界に到達した反復を除外せず集計したが、得られた範囲は探索境界に左右されるため、臨床判断に使える95%信頼区間とは扱わない。

同じ投与日の3指標に共通の相関を仮定した感度分析も行った。

表7に指標間相関の仮定による感度分析を示す。

<span id="table-7"></span>表7．指標間相関の仮定による感度分析

| Assumed correlation between metrics | CL | \(V_c\) | \(V_p\) | \(Q\) | Q4W/Q2W trough ratio |
| --- | --- | --- | --- | --- | --- |
| 0 | 0.845 | 4.075 | 10.162 | 0.792 | 0.371 |
| 0.5 | 0.872 | 4.090 | 8.664 | 0.764 | 0.352 |
| 0.8 | 0.899 | 4.137 | 7.787 | 0.755 | 0.338 |

相関0.5・0.8は実測推定値ではなく、欠けている共分散の影響を調べる仮定である。投与日間の相関はこの感度分析でも0に置いている。今回のデータだけから適切な相関構造を選べない点は残る。

#### 平均曝露を維持する場合の比較条件 {#_5}

ここまでは1回量を10 mgに固定した比較だった。別の問いとして、投与強度 \(D/\tau\) を保つ仮想シナリオも計算した。10 mg Q2Wに対し、15 mg Q3W・20 mg Q4Wとすれば、線形PKでは平均曝露が等しくなる。

表8に投与強度一定の仮想レジメン比較を示す。

<span id="table-8"></span>表8．投与強度一定の仮想レジメン比較

| Hypothetical regimen | \(C_{\max}\) ratio | \(C_{\mathrm{avg}}\) ratio | \(C_{\mathrm{trough}}\) ratio |
| --- | --- | --- | --- |
| 10 mg Q2W | 1.000 | 1.000 | 1.000 |
| 15 mg Q3W | 1.413 | 1.000 | 0.859 |
| 20 mg Q4W | 1.830 | 1.000 | 0.741 |

表はすべて10 mg Q2Wに対する代表モデルの比である。15・20 mgのスケジュールは比較のための仮定であり、承認レジメンや用量提案ではない。

![平均曝露を維持した仮想シナリオでの最高・平均・トラフ濃度比](shared/tarlatamab-summary-pk/figures/05-equal-intensity.png)

**図5.** パラメータ点推定に基づく構造上の比較。平均曝露が同じでも、投与間隔を延ばすと最高濃度は上がり、トラフ濃度は下がる。この図にbootstrapの幅は示しておらず、最高・トラフの比には図4と同じ推定上の制約がある。

つまり「投与間隔を延ばす」を評価するときには、1回量を固定するのか、平均曝露を維持するのかを先に決める必要がある。平均曝露を維持できることだけでは、ピークに関係する安全性や投与間隔後半の薬効まで維持されるとは判断できない。レジメンの比較条件を明示すること自体が、モデルを判断に使うための第一歩となる。

## 考察 {#6-crs}

### 有効性の「平坦部」に対応する曝露指標 {#_6}

FDA資料に示されたDCRの\(E_{\max}\)関係は、初回サイクルの平均濃度を説明変数とし、\(E_{\max}=0.650\)、\(EC_{50}=49.4\) ng/mLとしている ([4](#ref-4))。

\[
P(\mathrm{DCR})=E_{\max}\frac{E}{EC_{50}+E}.
\]

この式では最大効果の90%・95%に対応する曝露は、それぞれ \(9EC_{50}=444.6\) ng/mL、\(19EC_{50}=938.6\) ng/mLとなる。これはDCRが90%・95%という意味ではない。

また、ここでの \(E\) は**初回サイクルの平均濃度**である。維持期の\(C_{\mathrm{trough}}\)へこの閾値を直接当て、「閾値を超えたのでQ4Wでも有効」と判断することはできない。公表された曝露–反応（exposure–response、E–R）解析と今回の集約PK解析は、対象集団・曝露指標・推定方法が異なる ([5](#ref-5))。 単位が同じでも、説明変数を交換してよいわけではない。

### CRSの低下と投与履歴 {#crs}

DeLLphi-301の10 mgコホートでは、初回・8日目・15日目の投与後の期間にCRSを報告した患者数は、それぞれ54/133、39/133、10/133である ([6](#ref-6))。 初回量が小さいにもかかわらず、初期の発現割合が高い。

この集計から、「血中濃度が上がるほどCRSが増える」という一変数の関係だけで投与回ごとの差を説明するのは難しい。一方、発現割合の低下をそのまま免疫適応の機序の証明とすることもできない。前投薬、管理体制、投与歴、患者状態、同じ患者での再発の扱いなどを分離できないからである。

本稿では、3つの投与回別集計を独立な患者データとして扱うCRSモデルを新たに当てはめていない。集計点から仮説を提示することと、患者ごとの曝露・発現時間に基づいてリスクを予測することを区別した。E–RやCRSへの接続は、公開情報の解釈と必要データの整理にとどめる。

### DeLLphi-309の実測との照合

2026年11月18日追記。無作為化第II相試験DeLLphi-309では、小細胞肺がんの252人を10 mg Q2W、20 mg Q3W、30 mg Q4Wに割り付けた。学会主催者が公表した2026年5月7日カットオフの結果では、盲検独立中央判定による確認奏効率は順に40%、31%、27%。定常状態のトラフは3群でおおむね同程度と報告された。比較は記述的で、正式な統計仮説は事前に設定されていない ([7](#ref-7))。

試験の2つの延長間隔では、投与頻度と1回量が同時に変わる。そこで、等用量強度の15 mg Q3Wと20 mg Q4Wで本稿が出した維持期の比を、線形PKのもとでそれぞれ20/15倍と30/20倍し、試験の投与量に合わせた。

**表S1.** 10 mg Q2Wを基準とした定常状態の濃度比とDeLLphi-309の公表奏効率。

| DeLLphi-309 maintenance regimen | Model peak ratio | Model mean ratio | Model trough ratio | Reported response rate |
| --- | ---: | ---: | ---: | ---: |
| 10 mg Q2W | 1.00 | 1.00 | 1.00 | 40% |
| 20 mg Q3W | 1.88 | 1.33 | 1.15 | 31% |
| 30 mg Q4W | 2.75 | 1.50 | 1.11 | 27% |

表S1では、投与間隔を延ばしても増量によりモデルのトラフは低下しない。学会発表の「おおむね同程度」という記述と方向は両立するが、群別の数値やばらつきはこの発表資料から確認できず、モデルの外部検証には使えない。ピークと平均濃度はモデルでは上昇する。維持期のトラフが近いことから、奏効の同等性や初回投与時のCRSのリスクまでは判断できない。

## 結論 {#7-qoi}

表9に解析の問いと支持される範囲を示す。

<span id="table-9"></span>表9．解析の問いと支持される範囲

| Question | What can be supported here | What cannot be supported |
| --- | --- | --- |
| Can the public PK be explained? | A representative model explained the six summary values within about 10% | Recovering the original PopPK parameters and IIV, or reproducing individual concentrations |
| What is the effect of the interval? | Under linear PK, the average-concentration ratio is 2/3 for Q3W and 1/2 for Q4W | Using absolute concentrations or troughs as precise patient predictions |
| Can this be linked to efficacy and CRS? | Showed the need to separate exposure metrics and dosing history | Guaranteeing maintained efficacy or reduced CRS with Q3W or Q4W |

PK指標間の共分散と、同じ患者の投与・採血・CRS時刻は得られていない。維持期トラフと増量時ピークを集団平均だけで結ぶことはできず、集約値を精密に補間してもこの不足は解消しない。今回の制約は、数値計算の精度より、値の定義と情報量にあった。

## データとコードの公開状況 {#_7}

[Download analysis code, input CSV and result tables](https://daikikumakura.github.io/writing/shared/tarlatamab-summary-pk/tarlatamab-analysis.zip)。乱数シードは20261003。30通りの初期値からの推定、プロファイル解析、300回のブートストラップ、投与日を一つ除いた場合の予測誤差、共分散に関する感度分析、独立した常微分方程式ソルバーとの照合を一つのスクリプトで実行できる。患者レベルデータは含まない。

ZIPを展開したフォルダで、次を実行する。入力は `data/observations.csv`、出力は `results/`・`figures/` に保存される。

```bash
python -m pip install -r requirements.txt
python analysis.py
```

## 参照 {#_8}

1. <span id="ref-1"></span>Pharmaceuticals and Medical Devices Agency. (2026, May). *IMDELLTRA electronic package insert* [English translation of title; in Japanese] [Package insert]. [https://www.pmda.go.jp/PmdaSearch/iyakuDetail/112292_4291477D1029_1_04](https://www.pmda.go.jp/PmdaSearch/iyakuDetail/112292_4291477D1029_1_04) [Section 16.1.1, Table 1; cited 2026 Oct 3.]
2. <span id="ref-2"></span>Pharmaceuticals and Medical Devices Agency. (2024, November 26). *IMDELLTRA review report* [English translation of title; in Japanese]. [https://www.pmda.go.jp/drugs/2025/P20250114001/112292000_30600AMX00310_A100_1.pdf](https://www.pmda.go.jp/drugs/2025/P20250114001/112292000_30600AMX00310_A100_1.pdf) [Table 23, PDF p. 24.]
3. <span id="ref-3"></span>Kong, S., Minocha, M., Chen, P.-W., Martinez, P., Anderson, E. S., Parkes, A., Houk, B. E., & Lin, C.-W. (2025). Population pharmacokinetics of tarlatamab, a half-life extended DLL3-directed bispecific T-cell engager in patients with previously treated small cell lung cancer. *Clinical Pharmacokinetics*, *64*(5), 729–741. [https://doi.org/10.1007/s40262-025-01499-z](https://doi.org/10.1007/s40262-025-01499-z)
4. <span id="ref-4"></span>US Food and Drug Administration. (2024). *Tarlatamab multidisciplinary review*. [https://www.accessdata.fda.gov/drugsatfda_docs/nda/2024/761344Orig1s000MultidisciplineR.pdf](https://www.accessdata.fda.gov/drugsatfda_docs/nda/2024/761344Orig1s000MultidisciplineR.pdf) [Tables 66–67, printed pp. 294–295; Table 71, pp. 310–311.]
5. <span id="ref-5"></span>Chen, P.-W., Minocha, M., Kong, S., Jiang, T., Anderson, E. S., Parkes, A., Martinez, P., Houk, B. E., & Lin, C.-W. (2025). Tarlatamab exposure–efficacy and exposure–safety relationships to inform dose selection in patients with small cell lung cancer. *Clinical Cancer Research*, *31*(22), 4688–4697. [https://doi.org/10.1158/1078-0432.CCR-25-2134](https://doi.org/10.1158/1078-0432.CCR-25-2134) [Full text and supplementary materials](https://pmc.ncbi.nlm.nih.gov/articles/PMC12616239/).
6. <span id="ref-6"></span>Sands, J. M., Champiat, S., Hummel, H., Paulson, K. G., Borghaei, H., Alvarez, J. B., Carbone, D. P., Carlisle, J. W., Choudhury, N. J., Clarke, J. M., Gadgeel, S. M., Izumi, H., Navarro, A., Lau, S. C. M., Lammers, P. E., Huang, S., Hamidi, A., Mukherjee, S., & Owonikoko, T. K. (2025). Practical management of adverse events in patients receiving tarlatamab, a delta‐like ligand 3–targeted bispecific T‐cell engager immunotherapy, for previously treated small cell lung cancer. *Cancer*, *131*(3), Article e35738. [https://doi.org/10.1002/cncr.35738](https://doi.org/10.1002/cncr.35738) [Full text, Figure 2](https://pmc.ncbi.nlm.nih.gov/articles/PMC11775405/).
7. <a id="ref-7"></a> International Association for the Study of Lung Cancer. (2026, September 12). *Extended-interval tarlatamab dosing shows consistent activity and safety in previously treated small cell lung cancer* [Press release reporting WCLC 2026]. [https://www.iaslc.org/iaslc-news/press-release/extended-interval-tarlatamab-dosing-shows-consistent-activity-and-safety](https://www.iaslc.org/iaslc-news/press-release/extended-interval-tarlatamab-dosing-shows-consistent-activity-and-safety)

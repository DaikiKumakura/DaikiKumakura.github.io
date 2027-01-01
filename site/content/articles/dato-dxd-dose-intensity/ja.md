## 要旨 {#article-abstract}

Dato-DXdの公開PopPKモデルの式を独自に実装し、84日間の総投与量を揃えた三つの投与間隔を比較した。6 mg/kg・21日間隔に対し4 mg/kg・14日間隔では、後半のADC平均濃度0.972倍、DXd平均濃度1.004倍、DXdピーク濃度0.770倍となった。有限期間AUCは後半平均と異なり、投与回ごとに経過時間を保持する別のモデルでは、ADC全体の濃度推移は同じでもDXdの予測が変わった。条件付き外挿の結果であり、有効性維持や毒性低下を示すものではない。

文献確認日：2026年10月18日。公開PopPKモデルの式と推定済みパラメータを用いた独立の数値計算であり、患者別濃度の再推定ではない。臨床で検証された投与法と、ここで置く数理的な比較条件を区別する。

## 背景と目的 {#article-introduction}

抗体薬物複合体（ADC）では、ADC本体と、そこから放出されたペイロードの両方を測定する。同じ量を同じ期間に投与しても、この二つの濃度推移が同じように変わるとは限らない。

TROP2を標的とするdatopotamab deruxtecan（Dato-DXd）を例に、公開PopPKモデル ([1](#ref-1))から6 mg/kg・21日間隔、4 mg/kg・14日間隔、2 mg/kg・7日間隔を計算した。後二つは本記事の数理的な比較であり、推奨する治療法ではない。

**4 mg/kg・14日間隔では、6 mg/kg・21日間隔に対してADCの後半平均濃度が0.972倍、DXdの平均濃度が1.004倍、DXdのピークが0.770倍となった。** 平均を近づけても、ピークや投与前濃度まで揃うわけではない。この違いを毒性・薬効へ読み替える前に、モデルの生成項と比較期間を確認する。

## 方法 {#article-methods}

### 問いと使用範囲 {#_1}

**表1　解析の問いと使用範囲**

| Item | Definition |
| --- | --- |
| QOI | With equal total input and comparison periods, how do fractionated schedules change intact-ADC and released-DXd AUC, means, peaks and predose concentrations? How does extrapolating an empirical formation term affect interpretation? |
| COU | Research comparison of exposure metrics and model assumptions requiring verification for different intervals. Results alone do not select doses, change treatment or optimize efficacy/toxicity. |
| Analysis | Conditional simulations with estimated fixed effects, without new estimation, individual-patient reanalysis or population-risk prediction. |

誤った外挿をすると、ある濃度指標の低下を安全性改善と取り違えるおそれがある。そのため、共通の比較期間、量の収支、単位、生成項の意味を先に確認する。

### 公開資料と確認範囲 {#_2}

**表2　公表資料と使用範囲**

| Source | Information obtained | Use |
| --- | --- | --- |
| Hong et al. 2025 PopPK paper ([1](#ref-1)) | Estimates, 90% CIs and covariates in [Tables 1–2, Equations 8–15 and Figure 4](https://doi.org/10.1002/psp4.70118) | Structural/covariate equations and numerical consistency within the model |
| Supplementary NONMEM code | Hour/day conversion, formation factors and molecular weights | Independent Python implementation; original code is not redistributed |
| [Original Supplementary Table S1](https://doi.org/10.1002/psp4.70118) | First infusion 90 minutes, subsequent infusions 30 minutes | Dose-event definitions |
| 2026 NSCLC E–R paper ([2](#ref-2)) | Endpoint-specific exposure definitions and limitations | Why outcomes are not directly extrapolated to new intervals |
| Prescribing information ([3](#ref-3)) | Reference 6 mg/kg every three weeks and weight-based cap | Distinguish the reference from hypothetical regimens |

PopPK原著は729例、ADC本体9,036点、DXd 9,012点を用いている ([1](#ref-1))。本記事が取得したのは公表モデルと集計結果であり、この患者別測定値ではない。元の患者背景の同時分布も再現していない。モデル開発データの投与間隔は全て3週間隔であり、今回の14日・7日間隔は投与間隔について開発範囲外である（[原著Supplementary Table S1](https://doi.org/10.1002/psp4.70118)）。

ここでのDXdは、ADCに結合していない遊離DXd、すなわち**unconjugated DXd**である。血漿蛋白に結合していない濃度という意味のunboundとは異なる。また、血漿DXdを腫瘍内や細胞内の活性薬物濃度と同一視しない。

### 単位とパラメータ {#_3}

原著の要約にはDXdのCLを2.66 L/dayとする記載があるが、[Table 2, Equation 14 and supplementary code](https://doi.org/10.1002/psp4.70118)は**2.66 L/h**としている。補足コードではADCのCL、\(Q\)、\(V_{\max}\)だけを24で割り、DXdのCLは割っていない。今回もその組合せに従った。

時間をh、薬物量をµg、容積をLで統一する。濃度µg/Lはng/mLと数値的に等しい。ADC本体は図表でµg/mLへ換算する。

**表3　モデルパラメータと実装単位**

| Parameter | Value | Unit |
| --- | ---: | --- |
| ADC linear CL | 0.386 / 24 | L/h |
| ADC central and peripheral volumes | 3.06, 2.88 | L |
| ADC \(Q\) | 0.422 / 24 | L/h |
| Nonlinear elimination \(V_{\max}\) | 8,410 / 24 | µg/h |
| \(K_m\) | 4,490 | ng/mL |
| DXd CL | 2.66 | L/h |
| DXd volume | 25.1 | L |
| Formation factor from dose 2 onward | 0.696 | Dimensionless |
| Formation-factor decay \(\beta\) | 0.259 | h⁻¹, supplementary-code time scale |
| \(\alpha\) and initial payload:intact ratio | 0.25, 4 | Dimensionless |

基準背景は66 kg、男性、62歳、アルブミン 38 g/L、腫瘍径合計66 mm、AST 22 U/L、総ビリルビン 0.4 mg/dL、地域は米国とした。個体間変動\(\eta\)は0である。これは試験集団の平均的な曲線ではない。主解析は体重90 kg未満なので、臨床の540 mg上限は作用しない。

### ADC本体とDXdのモデル {#adcdxd}

ADCの中央量を\(A_{1}\)、末梢量を\(A_{2}\)、DXd量を\(A_{3}\)とする。

\[
C_1=A_1/V_c,\quad C_2=A_2/V_p,\quad C_3=A_3/V_{DXd}
\]

\[
R_{elim}(t)=CL\,C_1+\frac{V_{max}C_1}{K_m+C_1}
\]

\[
\dot A_1=R_{in}(t)-R_{elim}(t)-Q(C_1-C_2),\qquad
\dot A_2=Q(C_1-C_2)
\]

\[
\dot A_3=R_{elim}(t)\,PIR(t)\frac{493.5}{150000}-CL_{DXd}C_3
\]

PIRは原著コードのpayload:intact比である。ADC消失量をそのままDXdの質量へ足すのではなく、比と分子量換算を掛ける。

\[
PIR(t)=4f_{cycle}\left[0.25+0.75\exp\{-0.259\,TSLD(t)\}\right]
\]

原著では\(f_{cycle}=1\)が初回cycle、0.696がそれ以後で、TSLDは直近投与からの時間である。生体内の全てのADC分子について、実際のDARを直接追跡しているわけではない。

体重・アルブミンを変える計算では、原著の共変量式を用いる。例えば、基準背景の他の項を固定すると、

\[
CL_{ADC}\propto(WT/66)^{0.75}(ALB/38)^{-0.788},\qquad
CL_{DXd}\propto(WT/66)^{0.298}(ALB/38)^{0.343}
\]

となる。両方の曝露を同じ方向に動かす共変量式ではない。共変量との関連を、アルブミンを操作したときの因果効果とは解釈しない。

## 結果 {#article-results}

### 同じ総投与量による84日比較 {#84}

**表4　84日未満の投与と総量**

| Schedule | Doses before day 84 | Total dose |
| --- | ---: | ---: |
| 6 mg/kg every 21 days | 4 | 24 mg/kg |
| 4 mg/kg every 14 days | 6 | 24 mg/kg |
| 2 mg/kg every 7 days | 12 | 24 mg/kg |

84日時点の次の投与は含めず、その直前で評価する。66 kgでは、どの条件も総量1,584 mgとなる。比較は\(\mathrm{AUC}_{0\text{–}84}\)と、共通の42–84日間の平均濃度・ピーク、84日投与前濃度とした。42–84日は後半の比較区間であり、厳密な定常状態を証明した区間ではない。

14日間のAUCと21日間のAUCを、そのまま同じ指標として比較しない。平均濃度は各共通区間のAUCを、その区間の長さで割って計算する。

![同じ総投与量でのADC本体と遊離DXdの濃度推移。基準背景、η=0、投与ごとに時間因子を更新した条件。](shared/dato-dxd-dose-intensity/figures/01-profiles.png)

**図1　代表条件の濃度推移。** 個体間変動\(\eta\)は0。投与ごとに生成の時間因子を更新した。

**表5　後半曝露と84日投与前濃度の比**

| Schedule | ADC mean days 42–84 | DXd mean days 42–84 | ADC peak days 42–84 | DXd peak days 42–84 | ADC predose day 84 | DXd predose day 84 |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| 6 mg/kg q21d | 1.000 | 1.000 | 1.000 | 1.000 | 1.000 | 1.000 |
| 4 mg/kg q14d | 0.972 | 1.004 | 0.705 | 0.770 | 1.715 | 1.384 |
| 2 mg/kg q7d | 0.944 | 1.026 | 0.431 | 0.566 | 3.025 | 1.943 |

全て同じ背景条件の6 mg/kg・21日間隔に対する比。母集団平均比や臨床的な同等性の検定ではない。

**表6　84日までの累積AUC比**

| Schedule | ADC \(\mathrm{AUC}_{0\text{–}84}\) ratio | DXd \(\mathrm{AUC}_{0\text{–}84}\) ratio |
| --- | ---: | ---: |
| 6 mg/kg q21d | 1.000 | 1.000 |
| 4 mg/kg q14d | 0.950 | 0.955 |
| 2 mg/kg q7d | 0.893 | 0.924 |

開始から84日間のDXd累積AUCは14日間隔で0.955倍、7日間隔で0.924倍へ低下した。後半42–84日の平均がほぼ維持・微増することを、全期間の曝露維持へ一般化しない。2回目の投与で生成係数が0.696へ切り替わる時点も、投与間隔ごとに異なる。

投与を小分けにすると両分析対象のピークが下がり、投与前濃度は上がった。一方、ADC本体の平均濃度は14日間隔で2.8%、7日間隔で5.6%低下したのに対し、DXd平均濃度はそれぞれ0.4%、2.6%増えた。『小分けにすれば全ての曝露が下がる』という結果ではない。

### 有限期間AUCの量的な分解 {#auc}

総投与量が同じでも、84日までに体から消失した量は同じとは限らない。7日間隔では最後の投与から84日までの時間が短く、体内に残るADCも多い。

\[
D_{total}=CL\,AUC_{0-84}+M_{nonlinear,0-84}
+A_1(84)+A_2(84)
\]

したがって、同じ総量・CLの二条件では、

\[
\Delta AUC_{0-84}
=-\frac{\Delta M_{nonlinear,0-84}}{CL}
-\frac{\Delta M_{remaining,84}}{CL}
\]

と分解できる。これは今回のモデルの量の収支から得られる恒等式であり、新しい生物学的な仮説ではない。

![ADCの有限期間AUC差を、非線形消失量の差と84日時点の残量の差に分解した結果。](shared/dato-dxd-dose-intensity/figures/03-auc-accounting.png)

**図2　ADC AUC差の分解。** 非線形消失量と84日時点の残量による成分を区別した。

**表7　有限期間ADC AUC差の構成成分**

| Schedule | ADC \(\mathrm{AUC}_{0\text{–}84}\) difference | Nonlinear-elimination component | Remaining-mass component |
| --- | ---: | ---: | ---: |
| 6 mg/kg q21d | 0.0 | -0.0 | -0.0 |
| 4 mg/kg q14d | -126.3 | -53.8 | -72.5 |
| 2 mg/kg q7d | -272.2 | -103.5 | -168.7 |

基準からの差、単位はµg·day/mL。二つの成分の和がAUC差に一致する。残量の影響を無視して、有限期間AUCの低下を全て消失経路の変化に帰属させない。

これらは84日までの積分値であり、最後の投与後に残る曝露を全て含む\(\mathrm{AUC}_{\infty}\)ではない。線形消失だけの対照では、残量に対応する将来AUCを加えると、全条件で総投与量/CLに一致することも検査した。

### 残存ADCからのDXd生成をどう計算するか {#adc}

公表式は患者内で一つのTSLDを使う。新しく投与すると、残存ADCからのDXd生成にも同じ投与直後の因子が適用される。21日間隔のデータに適合した式であっても、残存ADCの重なりが大きい7日間隔で、同じ近似が保たれるかは別の問題である。

そこで、各投与由来のADCを中央・末梢区画に分けて保持し、投与回ごとに経過時間を記録する拡張を作った。非線形消失は合計濃度で計算し、各投与由来の中央量に比例して割り当てる。2回目以降の係数0.696は患者共通のままとし、減衰因子だけを投与由来別にする。

\[
R_{DXd}^{cohort}(t)=
\frac{493.5}{150000}\sum_i
\left[CL\,C_{1,i}+\frac{V_{max}C_{1,i}}{K_m+\sum_jC_{1,j}}\right]
4f_{cycle}\left[0.25+0.75e^{-\beta(t-t_i)}\right]
\]

**この拡張は未推定・未検証であり、真のDARモデルと主張しない。** 元の経験式の外挿に含まれる仮定を調べるための対照である。ADC本体の合計PKは公表式と代数的に同じだが、DXdの予測は変わり得る。

![公表式に沿った投与ごとの更新と、投与由来別の時間を保持する未検証拡張の比較。各方式はその方式自身の21日間隔で規格化した。](shared/dato-dxd-dose-intensity/figures/02-clock-ratios.png)

**図3　投与後の経過時間の扱いによる曝露比。** 各方式自身の21日間隔を基準に規格化した。

**表8　生成時刻の扱いによる後半DXd曝露比**

| Schedule | DXd mean, published reset | DXd mean, dose-specific | DXd peak, published reset | DXd peak, dose-specific |
| --- | ---: | ---: | ---: | ---: |
| 6 mg/kg q21d | 1.000 | 1.000 | 1.000 | 1.000 |
| 4 mg/kg q14d | 1.004 | 1.000 | 0.770 | 0.750 |
| 2 mg/kg q7d | 1.026 | 1.002 | 0.566 | 0.506 |

基準の21日間隔自体のDXd平均濃度は、公表式で0.7180 ng/mL、未検証拡張で0.7162 ng/mLだった。両方式は元から同じ絶対予測ではなく、未検証拡張を再校正していない。表・図ではモデルごとに、そのモデルで計算した基準値に対する比を算出してして比較している。

平均濃度はどちらの計算でも基準に近い一方、ピーク低下の程度は変わった。これは公表式のピーク予測をそのまま頻回投与へ移す際に、残存ADCの扱いも確認すべきことを示す。どちらが患者濃度に近いかは、この計算だけでは決まらない。

2方式の差を患者の予測区間や、生物学的に妥当な上下限とは呼ばない。低ピークという方向が同じでも、その低下率を臨床毒性の低下率へ読み替えない。

### 数値検算と感度分析 {#_4}

**表9　数値実装と原著結果の照合**

| Check | Result |
| --- | --- |
| Solve equivalent hour/day equations | Maximum metric relative difference \(6.3 \times 10^{-11}\) |
| Change integration precision and maximum step | Maximum metric relative difference \(2.3 \times 10^{-10}\) |
| ADC and payload mass accounting | Maximum relative difference \(3 \times 10^{-15}\) |
| Four weight/アルブミン-endpoint conditions in [original Figure 4](https://doi.org/10.1002/psp4.70118) | Maximum relative-effect discrepancies: ADC 0.51%, DXd 3.23% |

[原著Figure 4](https://doi.org/10.1002/psp4.70118)の値は、固定効果の分散共分散から抽出したパラメータによる予測の中央値であり、今回の単一固定効果の計算と厳密に同じ対象ではない。この照合は公表モデルとの実装上の整合性確認であって、患者濃度を用いた独立の外部検証ではない。

10の構造・生成パラメータを公表90% CIの上下限へ一つずつ動かした。共分散を用いた同時変動ではないため、得られた範囲は予測の90%区間ではない。

**表10　固定効果を一つずつ変えた曝露比の範囲**

| Schedule | ADC mean ratio, days 42–84 | DXd mean ratio, days 42–84 | DXd peak ratio, days 42–84 |
| --- | --- | --- | --- |
| 4 mg/kg q14d | 0.955–0.981 | 1.004–1.005 | 0.763–0.780 |
| 2 mg/kg q7d | 0.910–0.962 | 1.024–1.028 | 0.552–0.587 |

公表式の投与ごとの更新を使う、1パラメータずつの感度解析。外挿規則を変更した不確実性は、この範囲には含まれない。

体重45・66・85 kg、アルブミン 28・38・45 g/Lの9背景でも同じ比較を行い、CSVへ保存した。これは患者の同時分布を模した仮想集団ではない。個体間変動を都合のよい独立分布で補って、目標達成率や毒性確率を算出することはしていない。

## 考察 {#2026er}

2026年のNSCLC解析では、OSに初回cycleのAUC、PFSにcycleごとの\(\mathrm{AUC}_{\tau}\)、ORRにCavが用いられた。安全性でも、事象によってADCの\(\mathrm{AUC}_{1}\)、ADCのCav、DXdのCavが異なっていた ([2](#ref-2))。

今回の42–84日平均は、事象が起きたcycleまでの平均曝露と同じではない。また、投与間隔を変えると1 cycleの長さも変わる。異なる期間のAUCを直接E–R式へ入れれば、単なる期間の違いを曝露効果と取り違える可能性がある。

したがって、ここから「口内炎が何%減る」「有効性が維持される」とは計算しない。血漿DXdのピーク低下が、どの有害事象のどの曝露指標に対応するかも、別途確認が必要である。

## 結論 {#_5}

同じ投与強度で小分けにすると、後半42–84日の平均曝露を大きく変えずにピークと投与前濃度が変わった。ただし、ADCとDXdの平均は同じ割合で動かず、DXdのピーク変化率は生成項の扱いにも依存した。

頻回投与では、残存ADCに投与直後の因子を適用する近似が入る。この近似を頻回投与の観測で検証したわけではない。したがって、今回得られたのは公表式を投与間隔の異なる条件へ外挿した結果であり、有効性維持や安全性改善の証拠ではない。

## データとコードの公開状況 {#article-availability}

図・計算コード・派生数値表は独自に作成した。原著本文・図・NONMEM原本・患者別データは再配布しない。

[計算コード・数値表・再実行手順](shared/dato-dxd-dose-intensity/dato-dxd-simulation.zip)

## 参照 {#_6}

1. <span id="ref-1"></span>Hong, Y., Peigné, S., Pan, Υ., Friberg Hietala, S., McLaughlin, A., Tajima, N., Uema, D., Zebger‐Gong, H., Tang, Z., Zhou, D., Abutarif, M., & Garimella, Τ. (2025). Population pharmacokinetic analysis of datopotamab deruxtecan (Dato‐ DXd ), a TROP2 ‐Directed Antibody‐Drug conjugate, in patients with advanced solid tumors. *CPT: Pharmacometrics & Systems Pharmacology*, *14*(12), 2149–2160. [https://doi.org/10.1002/psp4.70118](https://doi.org/10.1002/psp4.70118)
2. <span id="ref-2"></span>Hong, Y., Mc Laughlin, A. M., Pan, Y., Hietala, S. F., Peigné, S., Chargualaf, M., Tang, Z., Zhou, D., Tajima, N., Abutarif, M., & Garimella, T. (2026). Exposure‐Response analyses of datopotamab deruxtecan (Dato‐ DXd ), a TROP2 ‐Directed Antibody‐Drug conjugate, in advanced Non‐small cell lung cancer. *Clinical Pharmacology & Therapeutics*, Article cpt.70477. [https://doi.org/10.1002/cpt.70477](https://doi.org/10.1002/cpt.70477)
3. <span id="ref-3"></span>*DATROWAY (datopotamab deruxtecan-dlnk)* [Package insert]. (n.d.). DailyMed. [https://dailymed.nlm.nih.gov/dailymed/drugInfo.cfm?setid=2950227c-6230-4ca4-a135-46e44d9424a0](https://dailymed.nlm.nih.gov/dailymed/drugInfo.cfm?setid=2950227c-6230-4ca4-a135-46e44d9424a0) [US prescribing information; cited 2026 Oct 18.]

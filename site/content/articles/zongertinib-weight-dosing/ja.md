## 背景と目的 {#article-introduction}

Zongertinibの米国での推奨用量は、90 kg未満では120 mg、90 kg以上では180 mgを1日1回である。体重に合わせる設計だが、全員の曝露を同じにする設計ではない。

公開PopPKとFDAの用量比較表から、この違いを計算した。120 mg固定では体重増加とともにAUCが下がり、2段階用量は高体重側の低下を補う。一方、90 kgの境界には用量の段差が残る。連続的な体重補正を数理的対照にすると体重に沿う傾きは消えるが、個体差は消えない。

この記事は、**曝露を揃えるという目的に対して、何が揃い、何が残るか**を調べる。新しい患者データによるモデル推定や、承認用法の変更提案ではない。

## 90 kgという境界の背景 {#90-kg}

ZongertinibはHER2（ERBB2）TKD活性化変異を持つ非扁平上皮非小細胞肺癌の経口阻害薬である。米国では2025年に承認され、2026年2月には適応が拡大された。体重による120／180 mgの用法は2026年7月改訂のラベルでも維持されている。([1](#ref-1))、([2](#ref-2))

FDAの初回審査では、低曝露群のORRと高体重患者の曝露低下が論点になり、180 mgへの曝露を参照群に近づける計算と便益・リスクを踏まえて90 kgが選ばれた。以下の計算は、その臨床判断を数学だけで置き換えるものではない。([3](#ref-3))（PDF 358・361頁）

**表1．比較の問いと条件。**

| Item | Definition |
| --- | --- |
| Question | How do fixed dosing, two bands at 90 kg and continuous weight adjustment change steady-state AUC distributions and concentrations near the boundary? |
| Intended use | Audit of exposure design using a public model; not individual prescribing or trial-dose selection |
| Reference | Typical-individual AUC at 70 kg and 120 mg QD, every 24 hours |
| Common conditions | Age, race and formulation effects fixed; interoccasion variability, IOV, and measurement error excluded |
| Virtual individuals | 4096 per weight stratum, sharing random effects across dose designs; no patient weight-frequency distribution assumed |

## FDAの用量比較表から体重の指数を逆算する {#_1}

公表PopPKは、零次入力と一次吸収を逐次組み合わせた2コンパートメントモデルである。主な係数は次のとおりだった。(([3](#ref-3))（PDF 297–298頁）)

**表2．再構成に使ったPopPK係数。**

| Quantity | Published value | Treatment in this calculation |
| --- | ---: | --- |
| \(\mathrm{CL}/F\) | 7.22 L/h | Fixed-effect coefficient |
| \(V_c/F\), \(V_p/F\) | 82.6, 48.2 L | Fixed-effect coefficients |
| \(Q/F\) | 3.55 L/h | Fixed-effect coefficient |
| Zero-order duration D1, first-order \(k_a\) | 1.03 h, 1.22 h⁻¹ | Auxiliary concentration reconstruction |
| MAT, MATfr | 1.85 h, 0.443 | Published absorption parameters; variability implementation described below |
| Weight exponent for CL and \(Q\) | 0.75 | Fixed in the original model |
| Weight exponent for \(V_c\) and \(V_p\) | 1.0 | Fixed in the original model |
| IIV CV for CL, \(V_c\) and MAT | 0.244, 0.285, 0.415 | Converted from CV to log variance |
| CL–Vc correlation | 0.601 | Retained in virtual-individual generation |

定常状態の1日AUCは、同じ製剤・背景条件なら、

\[
AUC_{0-24,ss}(w,D)=\frac{D}{CL_{70}(w/70)^{0.75}}.
\]

したがって、70 kg・120 mgに対する比は、

\[
r(w,D)=\frac{AUC(w,D)}{AUC(70,120)}
=\frac{D}{120}\left(\frac{w}{70}\right)^{-0.75}.
\]

この比には、共通のCL基準値、製剤\(F\)、吸収速度は残らない。AUCを調べる主な問いは、この簡潔な式で扱える。[FDA審査資料のFigure 19](https://www.accessdata.fda.gov/drugsatfda_docs/nda/2025/219042Orig1s000MultidisciplineR.pdf)の共変量比較では、70 kg・62歳・non-Asian・SDDまたはSDD iCF製剤が基準とされている。本稿のAUC比では共通の背景効果が消える一方、後述の補助的な波形計算では、それらの共変量の効果を表す倍率を1に固定し、\(\mathrm{CL}/F = 7.22\)を70 kgの基準係数に置く。原資料の背景補正まで再現した絶対濃度とはしない。

FDA Table 89には、体重33.6–122 kgでの120 mgの比13点と、75–122 kgでの180 mgの比8点が、整数%で掲載されている。120 mgの行だけを用いて、

\[
\log r_k=-a\log(w_k/70)
\]

の係数を最小二乗で逆算すると、\(a=0.74796\) だった。120 mg表との最大差は0.495パーセントポイント、照合に残した180 mg表との最大差は0.456ポイントだった。([3](#ref-3))（PDF 361頁）

**これはモデル由来の丸められた表の逆算であり、臨床データから0.75乗則を新規推定した結果ではない。** 180 mg表の照合も、同じモデル内部の数値監査であって外部検証ではない。以降の主解析には、公表された固定指数0.75を使う。この逆算に臨床的な信頼区間は付けない。

## 三つの用量設計を比較する {#_2}

\[
D_{fixed}(w)=120,
\]
\[
D_{step}(w)=
\begin{cases}
120 & w<90,\\
180 & w\ge90,
\end{cases}
\]
\[
D_{continuous}(w)=120\left(\frac{w}{70}\right)^{0.75}.
\]

三つ目は体重に伴うAUC変化を打ち消す数理的な対照で、承認用法ではない。例えば90 kgでは144.9 mgとなり、60 mg錠を整数個で使う現行製剤ではそのまま実行できない。低体重側の減量や高体重側の増量を提案するものでもない。

![体重に対する典型AUC比を、固定120 mg、90 kgで切り替える120/180 mg、連続体重補正で比較する。](shared/zongertinib-weight-dosing/figures/01-weight-exposure.png)

**図1．** 基準は70 kg・120 mgの典型個体。白抜き点はFDAのモデル計算表であり、実測AUCではない。線は今回の式による計算。破線の段差は用量規則に由来する。

**表3．典型個体の体重と用量設計別AUC比。**

| Weight | Fixed 120 mg | Two-band regimen | Continuous adjustment |
| --- | ---: | ---: | ---: |
| 70 kg | 1.000 | 1.000 | 1.000 |
| 89.9 kg | 0.829 | 0.829 | 1.000 |
| 90 kg | 0.828 | 1.242 | 1.000 |
| 110 kg | 0.712 | 1.069 | 1.000 |

110 kgでの低下は2段階用量によって補われる。一方、89.9 kgと90 kgの比較では、体重差は小さくても、用量が120から180 mgへ変わるため、AUC比は約1.499倍に上がる。これは**別々の定常状態条件の比較**である。体重が一時的に0.1 kg変わった患者へ直ちに用量変更すべきだ、という時間依存のルールを検証したわけではない。

また、連続補正で比が1になるのは、投与量とCLの体重指数を同じにしたためである。シミュレーションで見つけた新しい薬理作用ではない。

## 体重を補正しても個体差は残る {#_3}

仮想患者では、

\[
CL_i=CL_{70}\left(\frac{w}{70}\right)^{0.75}e^{\eta_{CL,i}},
\quad \eta_{CL,i}\sim N(0,\omega_{CL}),
\]
\[
\omega_{CL}=\log(1+0.244^2)
\]

とした。公表CVを、そのまま対数分散として代入しない。

体重ごとに同じ4096組の個体差を用意し、全用量設計に同じ組を与えた。患者が実際にどの体重層へ何人いるかは公開された同時分布から再現できないため、全体平均や全患者での改善率は計算しない。

比較の目安として、基準の典型AUCの0.8倍未満と1.25倍超の割合を調べた。**この範囲は治療域でも、効果・毒性の閾値でも、用法間の生物学的同等性基準でもない。** 曝露分布の移動を可視化するために置いた目盛りである。

![体重別に、基準の典型AUCの0.8倍未満と1.25倍超になる条件付き割合を示す。](shared/zongertinib-weight-dosing/figures/02-exposure-tails.png)

**図2．** CLの公表IIVから計算した対数正規分布の理論割合。主解析の4096人のシミュレーションと別に、滑らかな線を解析式で描いた。投与機会間変動（IOV）は0とした。実際の患者全体の割合や臨床リスクを表す図ではない。

**表4．4096人の仮想患者から得た条件付きAUC分布。**

| Weight and design | Median AUC ratio [5th–95th percentile] | Below 0.8 | Above 1.25 |
| --- | --- | ---: | ---: |
| 70 kg, 120 mg | 1.001 [0.673–1.492] | 17.8% | 17.4% |
| 89.9 kg, two bands | 0.830 [0.558–1.237] | 43.8% | 4.6% |
| 90 kg, two bands | 1.244 [0.836–1.854] | 3.5% | 49.2% |
| 110 kg, fixed 120 mg | 0.713 [0.480–1.063] | 67.9% | 0.9% |
| 110 kg, two bands | 1.070 [0.720–1.595] | 11.3% | 26.1% |
| 110 kg, continuous | 1.001 [0.673–1.492] | 17.8% | 17.4% |

連続補正でも、第5–95パーセンタイルの範囲は約0.67–1.49残った。体重の寄与を消しても、同じ体重内にあるCLの個体差は消えないからである。上表の5–95%は**仮想患者間の幅であり、推定値の信頼区間ではない**。

IOVについては、公表モデルにMATの変動と、Box–Cox変換を使う相対\(F\)の変動が含まれている。しかし元の実行実装をそのまま使っていないため、適当な正規乱数で置き換えず、両方を0に固定した。上表は患者・投与機会・背景をすべて合わせた臨床曝露分布ではなく、限定した条件での幅である。

## 90 kgに近い切替点を数学だけで作ると {#90-kg_1}

120 mgと180 mgの二つだけから、基準AUCに対する対数距離が小さい方を選ぶ対照を考える。

\[
D^*(w)=\arg\min_{D\in\{120,180\}}|\log r(w,D)|.
\]

切替点では両用量の対数距離が等しいので、

\[
w^*=70\times1.5^{1/(2a)}.
\]

\(a=0.75\) では **91.7 kg** となる。90 kgに近いが、これをFDAが使った意思決定関数の再現とは呼ばない。基準70 kg、候補120／180 mg、対数距離というこちらの条件から導いた値であり、有効性・安全性・製剤規格などの評価は含まない。

指数を仮定として0.5／0.75／1.0へ変えると、切替点は105.0／91.7／85.7 kgとなった。元モデルが0.75を固定している以上、丸められた用量比較表を何点追加しても、この構造仮定の妥当性を新たに証明できるわけではない。この感度幅も、指数の推定信頼区間ではない。

## 濃度曲線は補助的な再構成として見る {#_4}

濃度曲線には、零次入力を吸収区画へ与え、その後の一次吸収・2区画分布を計算した。

\[
\frac{dA_g}{dt}=u(t)-k_aA_g,\qquad
u(t)=\begin{cases}D/D_1 & 0\le t<D_1,\\0 & D_1\le t<24,\end{cases}
\]
\[
\frac{dA_c}{dt}=k_aA_g-\frac{CL+Q}{V_c}A_c+\frac{Q}{V_p}A_p,
\quad
\frac{dA_p}{dt}=\frac{Q}{V_c}A_c-\frac{Q}{V_p}A_p,
\quad C=\frac{A_c}{V_c}.
\]

CL・\(Q\)には体重の0.75乗、両容積には1乗を使い、基準の見かけの係数を表の値に置いた。見かけの\(\mathrm{CL}/F\)等を使うので、絶対\(F = 0.76\)を投与量へもう一度掛けない。MAT個体差についてはD1を同じ倍率で伸ばし、\(k_a\)を逆倍率で変える再構成とした。

**吸収時間の解釈には、未解決の差がある。** この実装では零次入力が続いている間も一次吸収が進むため、入力時間の1次モーメントは \(D_1/2+1/k_a=1.335\) hとなる。一方、公表MATは1.85 hで、数値としては \(D_1+1/k_a\) に近い。元の実行コードと命名規約を確認できていないため、両者を同じ平均吸収時間とは扱わない。図3は補助的な独自再構成であり、公表モデルの吸収形状を検証済みの濃度予測ではない。AUCの主な結論はこの差に依存しないが、ピーク濃度とピークに達する時刻の解釈は制限される。

![左に境界前後の周期定常状態濃度、右に体重指数を変えたときの数理的切替体重を示す。](shared/zongertinib-weight-dosing/figures/03-boundary.png)

**図3．** 左は個体差0での補助的な再構成例。公表MATとの時間モーメントの差は未解消。縦軸は70 kg・120 mgの平均濃度で規格化。右は対数AUC距離だけを最小化する切替点で、承認用法変更の提案ではない。

計算上の基準個体のAUCは31.0 µmol·h/L、\(C_{\max}\)は2.56 µmol/Lだった。ラベルの集団幾何平均34、3.0とは同一ではない。基準共変量の扱い、患者・投与機会の集約、吸収実装も異なるため、この照合を独立した外部検証とは扱わない。([4](#ref-4))

## 考察 {#_5}

FDA資料にはORRとの正の曝露–反応傾向がある。一方、DORやPFSを含むすべての指標で同じ関係が示されたわけではなく、曝露域の両端は注意して解釈するよう記載されている。(([3](#ref-3))（PDF 317・358・361頁）)

今回のモデル由来AUCを既存E–Rへ代入して、連続補正の方が効く、90 kg直前では効果が足りない、といった予測は行わない。0.8／1.25という便宜的な目盛りを、そのまま奏効率や有害事象の発現率に換算する根拠もない。

IOV、患者背景、実投与歴と転帰の同時分布は、このモデル比較に含まれていない。したがって、曝露の体重依存性が小さいという結果を、臨床的に望ましい用法の順位へ置き換えることはできない。

## 計算の検証と限界 {#_6}

入力値・出典頁・コード・集計表を保存した。`analysis/run_analysis.py` で表の逆算、体重層ごとの4096人の計算、感度分析、図3点を再生成する。`python -m unittest discover -s analysis -p "test_*.py" -q` で検査する。

モデル由来の表との照合、90 kgを含む境界条件、対数距離による切替式、用量比例性、独立したODE解との一致、CV変換・相関など9件のテストが通った。0.05時間刻みの数値AUCと量収支によるAUCとの最大相対差は0.00019%だった。これらは計算の検証であり、実患者での予測性能検証ではない。

実行結果は `outputs/tables/`、逆算係数は `outputs/fit.json`、検査値は `outputs/verification.json` にある。個人別の実測データ、完全なNONMEM実装、IOV込みの患者背景分布を取得したとは扱わない。元資料の画像は転載せず、配布物は独自コード・転記した数値・独自図表に限定する。




## データとコードの公開 {#article-availability}

[解析コード・入力値・集計結果・再実行手順](shared/zongertinib-weight-dosing/zongertinib-analysis.zip)

## 参照 {#article-references}

1. <span id="ref-1"></span> US Food and Drug Administration. (2026, February 26). *FDA grants accelerated approval to zongertinib for unresectable or metastatic non-squamous non-small cell lung cancer*. [https://www.fda.gov/drugs/resources-information-approved-drugs/fda-grants-accelerated-approval-zongertinib-unresectable-or-metastatic-non-squamous-non-small-cell](https://www.fda.gov/drugs/resources-information-approved-drugs/fda-grants-accelerated-approval-zongertinib-unresectable-or-metastatic-non-squamous-non-small-cell)
2. <span id="ref-2"></span> Boehringer Ingelheim Pharmaceuticals Inc. (2026, July). *HERNEXEOS (zongertinib tablets)* [Package insert]. DailyMed. [https://dailymed.nlm.nih.gov/dailymed/drugInfo.cfm?setid=d3fabf12-354e-4e5c-b5de-20fdb579b783](https://dailymed.nlm.nih.gov/dailymed/drugInfo.cfm?setid=d3fabf12-354e-4e5c-b5de-20fdb579b783) [Section 2.2.]
3. <span id="ref-3"></span> US Food and Drug Administration. (2025). *HERNEXEOS (zongertinib), NDA 219042: Multi-discipline review*. [https://www.accessdata.fda.gov/drugsatfda_docs/nda/2025/219042Orig1s000MultidisciplineR.pdf](https://www.accessdata.fda.gov/drugsatfda_docs/nda/2025/219042Orig1s000MultidisciplineR.pdf) [Table 79, Figure 19 and Table 89; PDF pp. 297–298, 317, 358 and 361.]
4. <span id="ref-4"></span> Boehringer Ingelheim Pharmaceuticals Inc. (2026, February). *HERNEXEOS (zongertinib tablets)* [Package insert]. U.S. Food and Drug Administration. [https://www.accessdata.fda.gov/drugsatfda_docs/label/2026/219042s001lbl.pdf](https://www.accessdata.fda.gov/drugsatfda_docs/label/2026/219042s001lbl.pdf) [Section 12.3.]

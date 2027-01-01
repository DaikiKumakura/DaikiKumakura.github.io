Inavolisibでは、腎機能に応じて開始用量を下げる。では、用量を下げてAUCを近づければ、濃度のピークや次の投与直前の濃度も近づくのだろうか。

公開されたPopPKモデルと腎機能障害試験を使って計算すると、AUC、ピーク、トラフの変化は一致しなかった。同じ1日量を分割する場合も、AUCは変わらず、ピークとトラフが逆方向に動く。ただし、この濃度差から高血糖の減少や薬効維持を予測するには、別の検証が必要だった。

## 背景と今回の問い {#_1}

InavolisibはPI3Kα阻害薬で、変異型p110αの分解も誘導する。PIK3CA変異を持つHR陽性・HER2陰性の進行乳癌に対するpalbociclib・fulvestrantとの併用では、INAVO120の全生存期間の結果が2025年に報告された。ここで行うのは、その臨床効果の再解析ではなく、腎機能別の曝露を公開情報から整理する解析である ([1](#ref-1))。

確認した米国添付文書は2026年4月改訂版である。通常は9 mgを1日1回、中等度腎機能障害では6 mgを1日1回、重度では3 mgを1日1回とされている。腎機能の分類はCKD-EPIによるeGFRで、中等度は30以上60未満、重度は30未満（mL/min）である。重度の記載は2024年の初回審査後に更新されているため、古い資料の「重度では未検討」を現在の説明には使わない ([2](#ref-2))。、([3](#ref-3))

ここで問うのは、腎機能別の曝露増加を用量で補正したとき、AUC・ピーク・トラフがどこまで揃うか、さらに同じ1日量の分割で何が変わるかである。解析は公開資料を使った研究とPK条件の比較に限る。個人の投与量や臨床試験の用量を決めるためには使わない。

## 公表モデルと専用試験を分けて読む {#_2}

今回使った情報は二つある。

一つは、336人・3,863観測に基づく既存のPopPKモデルである。3コンパートメント、一次吸収・線形消失で、腎機能が\(\mathrm{CL}/F\)、体重と人種が\(V_c/F\)、製剤が吸収速度に入る。個人別の濃度を取得して再推定したものではなく、審査資料の推定済み係数を再利用した ([4](#ref-4))。

もう一つは、単回6 mgを投与したGP44944試験の集計値である。中等度7人、重度8人、正常腎機能11人の計26人が参加し、腎機能障害群は対応する正常対照と比較されている。二つの比較の対照群を、互いに独立した別集団とは扱わない ([5](#ref-5))。

表1　専用腎機能障害試験の集計値 ([5](#ref-5))。

| Comparison | \(\mathrm{AUC}_{0\text{–}\infty}\) geometric mean ratio (90% CI) | \(C_{\max}\) geometric mean ratio (90% CI) |
|---|---:|---:|
| Moderate / normal | 1.73 (1.49–2.02) | 1.11 (0.992–1.25) |
| Severe / normal | 2.23 (1.59–3.12) | 1.33 (0.914–1.92) |

AUCの増加ほどにはピークが増えていない。この違いを無視して、腎機能の効果を全濃度への一律の掛け算にすると、濃度推移の説明を誤る。

なお、旧モデルの連続共変量は**MDRD式のeGFR**で、観測範囲は41.8–218 mL/minだった。一方、専用試験の分類は**2021 CKD-EPI式**である。旧データの腎障害カテゴリー集計はさらにCrCLに基づく。指標を混ぜて、仮に選んだeGFR 45や20を試験群の平均値としてモデルに代入することはしなかった。専用試験の群平均eGFRも今回の公開情報では確認できていない ([6](#ref-6))。

## 3コンパートメントモデルの実装 {#3}

吸収部位を \(A_g\)、中央・二つの末梢区画の量を \(A_c,A_{p1},A_{p2}\) とした。

\[
\begin{aligned}
\dot A_g&=-k_aA_g,\\
\dot A_c&=k_aA_g-\frac{CL+Q_1+Q_2}{V_c}A_c
                +\frac{Q_1}{V_{p1}}A_{p1}+\frac{Q_2}{V_{p2}}A_{p2},\\
\dot A_{p1}&=\frac{Q_1}{V_c}A_c-\frac{Q_1}{V_{p1}}A_{p1},\\
\dot A_{p2}&=\frac{Q_2}{V_c}A_c-\frac{Q_2}{V_{p2}}A_{p2},\\
C(t)&=1000\,A_c(t)/V_c.
\end{aligned}
\]

投与時に \(A_g\) へmg単位の用量を加える。量はmg、時間はh、容積はLとし、最後の1,000倍で濃度をng/mLに変換する。以下のCL・容積・分布クリアランスは、経口投与の**見かけの値**を表す。絶対バイオアベイラビリティ0.76を、さらに用量へ掛けることはしない。

表2　PopPKモデルの再利用係数 ([4](#ref-4), [6](#ref-6))。

| Coefficient | Value |
|---|---:|
| \(\mathrm{CL}/F\) | 8.83 L/h |
| \(V_c/F\), \(V_{p1}/F\), \(V_{p2}/F\) | 155, 68.1, 31.4 L |
| Q1/F, Q2/F | 7.50, 0.142 L/h |
| \(k_a\), phase III formulation | 0.917 h⁻¹ |
| Renal effect on CL | \((\text{MDRD eGFR}/86)^{0.441}\) |
| Interindividual variances of \(\log(\mathrm{CL})\), \(\log(V_c)\), \(\log(k_a)\), \(\log(V_{p1})\) | 0.0822, 0.0671, 0.632, 1.85 |
| Covariance of \(\log(\mathrm{CL})\) and \(\log(V_c)\) | 0.0608 |

出典はFDA Table 48とEMA Table 6。体重は65 kg、非アジア人の参照条件、Phase III製剤に固定し、他の共分散は0とした。これは対象患者の人口構成を再現した集団ではない。基準のMDRD eGFR 86も、専用試験の正常群の平均値ではない。

線形モデルなので、投与間隔を \(\tau\)、システム行列を \(K\)、投与ベクトルを \(bD\) とすると、定常状態の投与直後の状態は

\[
x_{ss}(0^+)=(I-e^{K\tau})^{-1}bD
\]

で求められる。長い期間を細かい刻みで反復計算する代わりに、この式から1投与間隔の濃度を計算した。

参照条件9 mg・24時間間隔の典型値はAUCが**1,019 h·ng/mL**、\(C_{\max}\)が**66.46 ng/mL**だった。現行米国添付文書の集団幾何平均は1,010 h·ng/mLと69 ng/mLであり、概ね同じ大きさにある。ただし、固定した参照条件の典型値と患者集団の幾何平均は異なる。近さだけをもって外部検証の完了とはしない ([2](#ref-2))。

## 専用試験から推定できるのは相対的な見かけのCL {#cl}

同一用量・線形PKであれば、\(AUC=D/(CL/F)\) である。専用試験のAUC比を \(R\) とし、吸収・分布は変えず、腎障害の効果を\(\mathrm{CL}/F\)だけに集約する近似を置くと、

\[
\frac{(CL/F)_{RI}}{(CL/F)_{N}}=\frac{1}{R}
\]

となる。集計AUC比から推定した相対\(\mathrm{CL}/F\)は、中等度**0.578（0.495–0.671）**、重度**0.448（0.321–0.629）**である。括弧内は公表AUC比の90% CIを逆数変換した区間で、個体間ばらつきではない。

この比で公表モデルの\(\mathrm{CL}/F\)だけを変えた。したがって、これは**AUCに校正した条件付きの腎機能モデル**であり、吸収・分布・生理学的変化を新たに同定したPopPKモデルやPBPKモデルではない。元の腎機能のべき乗補正と専用試験の補正を二重には適用しない。

![専用試験のAUC・Cmax比と、CLのみ変更したモデルのCmax比](shared/inavolisib-renal-dose/figures/01-renal-ratios.png)

**図1．** 点と区間は専用試験の集計値と90% CI、×はAUC比だけで校正したモデルの典型\(C_{\max}\)比。中等度では1.048、重度では1.065となった。観測\(C_{\max}\)比の点推定とは異なるが、いずれも公表90% CI内に入る。ただし比較しているのは条件付き典型値と調整された集団比であり、吸収や分布が不変だと立証できたわけではない。\(C_{\max}\)を合わせるための追加パラメータは推定していない。

## 用量補正後もAUC・ピーク・トラフは一致しない {#auc}

公表された個体間分散・共分散から4,096組の乱数を生成し、同じ組を各条件に使った。これは実患者のマッチングではなく、同じ仮想患者について条件間のPKを比較するシミュレーションである。腎障害群でも同じ分散構造が使えると仮定し、残差誤差、腎機能の時間変化、服薬忘れは含めていない。

以下は、参照9 mg QD、中等度6 mg QD、重度3 mg QDを比較した結果である。専用試験の単回投与比を反復投与に適用するため、線形性と腎機能効果の時間不変性を仮定した。3 mgは現行用量であるが、添付文書に記載された用量比例性の範囲は6–12 mgであり、低用量での線形性も今回の仮定に含まれる。

表3　用量補正後の仮想集団の曝露。区間は5–95パーセンタイル。

| Condition | Median \(\mathrm{AUC}_{24}\) [5th–95th percentile], h·ng/mL | \(C_{\max}\), ng/mL | \(C_{\min}\), ng/mL |
|---|---:|---:|---:|
| Reference 9 mg QD | 1,015 [632–1,623] | 65.3 [40.6–103.3] | 24.4 [13.3–43.7] |
| Moderate 6 mg QD | 1,171 [729–1,872] | 63.7 [40.1–100.2] | 35.5 [20.9–60.3] |
| Severe 3 mg QD | 755 [470–1,207] | 38.8 [24.5–61.1] | 24.7 [14.8–41.1] |

表の全区間は条件付き仮想集団の5–95パーセンタイルであり、信頼区間ではない。個人別データ、背景因子の同時分布、各腎障害群でのモデル妥当性は復元していない。

![腎機能別の補正用量におけるAUC・ピーク・トラフのpaired比](shared/inavolisib-renal-dose/figures/02-adjusted-exposure.png)

**図2．** 同じ乱数の参照9 mg QDに対する比。AUC比は中等度1.153、重度0.743となる。個人のCL乱数を両条件で共通にしたため、AUC比の個体差は式の上で相殺される。区間が狭いことは、臨床的な不確実性が小さいという意味ではない。

重度3 mgでは、AUCは参照より低い一方、同じ仮想患者内で求めたトラフ濃度比の中央値は**1.009倍**だった。中等度6 mgではピークが**0.973倍**でも、トラフは**1.458倍**となる。CLの低下によって濃度の下がり方が緩やかになるため、総曝露と投与直前濃度が同じ比率にはならない。

専用試験の推定誤差も別に示す。用量補正後のAUC比は単に \(R\times D/9\) で求められる。

表4　単回試験のAUC比と90% CIを用量補正した値。

| Condition | Dose-adjusted AUC ratio | Transformed reported GMR 90% CI |
|---|---:|---:|
| Moderate 6 mg / reference 9 mg | 1.153 | 0.993–1.347 |
| Severe 3 mg / reference 9 mg | 0.743 | 0.530–1.040 |

これは単回試験から定常状態へ線形に外挿した区間であり、その外挿仮定の不確実性は含まない。重度群の点推定だけから「投与量が不足している」とは言えない。ここではAUCを一致させること自体を臨床目標とする根拠も、有効曝露の下限も設定していない。

## 同じ6 mg/日を分割したらどうなるか {#6-mg}

中等度の条件付きモデルで、6 mgを24時間ごとに投与する条件と、3 mgを12時間ごとに投与する仮想条件を比較した。後者は承認レジメンではなく、投与回数の効果を分けて見るための計算条件である。

定常状態の1日AUCは

\[
AUC_{24,ss}=1000\,\frac{24D}{\tau(CL/F)}
\]

となる。\(D\)をmg、\(\mathrm{CL}/F\)をL/h、\(\tau\)をhとしたとき、\(\mathrm{AUC}_{24}\)の単位はh·ng/mLである。線形PKでは両条件のAUCは一致する。一方、ピークとトラフは一致しない。

![同じ6 mg/日の1日1回と2回分割の定常状態濃度と同じ仮想患者で求めた濃度比](shared/inavolisib-renal-dose/figures/03-equal-intensity.png)

**図3．** 左は典型条件の濃度、右は4,096組での3 mg BID / 6 mg QDの比。BIDは12時間間隔を厳密に守った仮定であり、実際の服薬可能性は評価していない。

表5　中等度腎機能障害の条件付きモデルでの等日量比較。

| Metric | Median 3 mg BID / 6 mg QD [5th–95th percentile] |
|---|---:|
| \(\mathrm{AUC}_{24}\) | 1.000 [1.000–1.000] |
| \(C_{\max}\) | 0.854 [0.807–0.906] |
| \(C_{\min}\) | 1.178 [1.124–1.264] |

ピークは中央値で約15%低下し、トラフは約18%上昇した。腎機能試験のAUC比を90% CIの両端へ変えて計算すると、ピーク比中央値は0.835–0.871だった。これは腎機能効果の感度分析であり、BIDの臨床効果の信頼区間ではない。公表CLの95% CIを単独で動かした計算や、旧腎機能べき乗係数の感度分析も配布表に含めた。係数間の共分散がないため、全パラメータを含む予測区間にはしていない。

## ピーク低下を高血糖の改善とは呼べない {#_3}

公開審査資料では、幅広い用量を含むPhase IのGO39374でGrade 2以上の高血糖と曝露の関連が報告されている。一方、9 mgを用いたPhase IIIのWO41554では、同じ関連は確認されなかった。曝露範囲、登録時の血糖・HbA1c条件、有害事象への対応が異なる。2026年のINAVO120安全性解析でも、開始時の血糖背景と早期の高血糖管理が扱われている ([6](#ref-6), [7](#ref-7))。

今回確認した公開審査資料には、高血糖の最終回帰係数と共変量を含む完全な式は掲載されず、別報告書の表が参照されている。図から非調整曲線だけを読み取って、BIDで発症率が何%になるかを計算することはしなかった。

さらに、QD投与下で\(C_{\max}\)とAUCが相関していたデータだけでは、どちらが高血糖の変化を説明するかは分けにくい。BIDはその関係を変える。ピークを下げてもトラフは上がるため、「曝露を下げずに安全になる」という結論には進めない。今回の比較は定常状態の濃度に限り、開始初週の曝露・血糖推移や高血糖の発現時点は予測していない。血糖回復の時定数や腫瘍内作用の持続も、ここでは推定していない。

## 腎機能別AUCの補正後にも濃度差は残る {#_4}

AUCを近づけても、ピークとトラフまで一致するわけではなかった。同じ1日量の分割でも両者は逆方向に動き、この差を高血糖の減少や薬効維持へ換算する関係は今回のデータから推定できていない。

重度腎機能障害での3 mgの計算には、非透析の専用試験で得た集計比をがん患者のPopPKへ移す仮定がある。元のPopPKには重度群が含まれていない。透析や腎機能の急変、吸収・分布まで変わる場合を表すモデルではなく、承認用量を置き換える根拠にはならない。

## データとコードの公開状況 {#_5}

計算は `analysis/run_analysis.py`、数値は `outputs/results.json` と `outputs/tables/` に保存した。乱数シードは20261021、4,096組。公表係数を用い、相対\(\mathrm{CL}/F\)は集計AUC比から換算した。、個人別濃度のNLME推定は行っていない。線形モデルの行列解を独立のODE・数値積分と照合し、用量比例性、定常状態AUC、分割条件の等日量を検査した。原資料の画像・論文本文は配布物へ含めていない。

資料確認日：2026年10月21日。

[解析コード・入力値・集計表・再実行手順](shared/inavolisib-renal-dose/inavolisib-analysis.zip)

## 参照 {#article-references}

1. <span id="ref-1"></span>Jhaveri, K. L., Im, S.-A., Saura, C., Loibl, S., Kalinsky, K., Schmid, P., Loi, S., Thanopoulou, E., Shankar, N., Jin, Y., Stout, T. J., Clark, T. D., Song, C., Juric, D., & Turner, N. C. (2025). Overall survival with inavolisib in PIK3CA -mutated advanced breast cancer. *New England Journal of Medicine*, *393*(2), 151–161. [https://doi.org/10.1056/NEJMoa2501796](https://doi.org/10.1056/NEJMoa2501796)
2. <span id="ref-2"></span>Genentech. (2026, April). *ITOVEBI (inavolisib)* [Package insert]. [https://www.gene.com/download/pdf/itovebi_prescribing.pdf](https://www.gene.com/download/pdf/itovebi_prescribing.pdf) [Sections 2.3, 2.5 and 12.3.]
3. <span id="ref-3"></span>US Food and Drug Administration. (2026). *Supplemental approval letter for NDA 219249, supplement 004*. [https://www.accessdata.fda.gov/drugsatfda_docs/appletter/2026/219249Orig1s004ltr.pdf](https://www.accessdata.fda.gov/drugsatfda_docs/appletter/2026/219249Orig1s004ltr.pdf)
4. <span id="ref-4"></span>European Medicines Agency. (2025). *Itovebi: Public assessment report*. [https://www.ema.europa.eu/en/documents/assessment-report/itovebi-epar-public-assessment-report_en.pdf](https://www.ema.europa.eu/en/documents/assessment-report/itovebi-epar-public-assessment-report_en.pdf) [Table 6; pp. 32–33.]
5. <span id="ref-5"></span>(2025). 2025 CPDD Abstract Booklet. *Clinical Pharmacology in Drug Development*, *14*(S1), 1–140. [https://doi.org/10.1002/cpdd.1588](https://doi.org/10.1002/cpdd.1588)
6. <span id="ref-6"></span>US Food and Drug Administration. (2024). *Inavolisib: Multidisciplinary review, NDA 219249*. [https://www.accessdata.fda.gov/drugsatfda_docs/nda/2024/219249Orig1s000MultidisciplineR.pdf](https://www.accessdata.fda.gov/drugsatfda_docs/nda/2024/219249Orig1s000MultidisciplineR.pdf) [Tables 46–48; pp. 197–199, 211–214.]
7. <span id="ref-7"></span>Im, S.-A., Kalinsky, K., Jhaveri, K., Loibl, S., Turner, N., Saura, C., Schmid, P., Loi, S., Hamilton, E., Karadurmus, N., Wang, S., Awan, A., Ciruelos, E., Chung, C.-F., Thanopoulou, E., Shankar, N., Lim, S., Jin, Y., Song, C., & Juric, D. (2026). Safety analyses of the INAVO120 randomised phase III trial of inavolisib or placebo with palbociclib–fulvestrant in patients with PIK3CA-mutated, hormone receptor-positive, HER2-negative, endocrine-resistant advanced breast cancer. *ESMO Open*, *11*(6), Article 107735. [https://doi.org/10.1016/j.esmoop.2026.107735](https://doi.org/10.1016/j.esmoop.2026.107735)

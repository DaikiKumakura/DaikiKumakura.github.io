## 要旨 {#article-abstract}

公表されたレポトレクチニブの自己誘導を組み込んだ母集団薬物動態（PopPK）モデルを用い、160 mgの1日1回投与を7・14・21日続けてから1日2回へ移る仮想条件を比較した。7日・21日導入の28日AUCは14日導入の1.123倍・0.886倍だったが、Day 29投与直前濃度は近かった。条件付き仮想集団と感度分析でも調べた範囲ではAUCの増減は主解析と同じだった一方、ピーク比較は食事条件と観測窓に依存した。患者別データの再推定や臨床効果の検証ではなく、導入履歴を区別する曝露指標の検討である。

文献確認日：2026年10月11日。公表された推定済みパラメータを使ったシミュレーションであり、患者別データの再推定ではない。論文の報告、この記事の計算、そこからの解釈を区別する。

## 背景と目的 {#article-introduction}

レポトレクチニブは、ROS1融合陽性の非小細胞肺癌やNTRK融合陽性の固形腫瘍に用いられるROS1/TRK阻害薬である。最初の14日間を160 mgの1日1回投与とし、その後1日2回へ増量する。薬の代謝を担うCYP3Aの自己誘導によって、投与開始後にクリアランスが増える薬剤である ([1](#ref-1), [2](#ref-2))。今回使うのは、その変化を時間と濃度で表す経験的PopPKモデルであり、CYP3A酵素の生成・分解を直接計算するモデルではない。最終用量だけでなく、そこへ至るまでの投与履歴にも意味がある。

では、導入期間を7日や21日に変えると、どこに違いが現れるのか。

**今回の条件では、28日間の累積曝露に違いが残る一方、28日終了時のトラフはほぼ同じになった。** ただし、これを早期増量の利益や遅い増量の安全性と読むことはできない。曝露指標ごとに見えるものが違うことと、候補を比較する際に必要な観測を整理する。

## 問いと結果を使う範囲 {#_1}

**表1　解析の問いと使用範囲**

| Item | Definition |
|---|---|
| **Quantity of interest** | How do 28-day AUC, intervening peaks and end-of-period trough change when 160 mg once daily continues for seven, 14 or 21 days before twice-daily dosing? How much does the comparison depend on interindividual variability, fixed effects and food assumptions? |
| **Context of use** | Exploratory exposure comparison with a public model, to clarify exposure metrics and sampling periods for research on lead-in regimens. These results alone do not select clinical doses, predict individual adverse events or determine whether to conduct a comparative trial. |

解析の目的は、候補の違いを区別する曝露指標と観測時点を示すことである。薬効と安全性を同時に測った比較データがなければ、曝露の違いからレジメンの優劣までは決まらない。

## 方法 {#article-methods}

### 使用資料と確認範囲 {#_2}

**表2　公開資料と使用範囲**

| Material | Use here | Not used |
|---|---|---|
| Du et al. 2025 PopPK paper ([1](#ref-1)), [Table 2](https://doi.org/10.1002/psp4.70036) | Final estimates and reported interindividual variability | Original individual concentrations or patient-specific estimates |
| Data S3 of that paper | Cross-check absorption lag, concentration units, autoinduction and patient/healthy-volunteer distinction | NONMEM refitting |
| Du et al. 2025 exposure–response analysis ([3](#ref-3)) | Check original exposure metrics and how extrapolation here differs | Extrapolated ORR, PFS or adverse-event probabilities for other regimens |
| 2026 TRIDENT-1 safety analysis ([4](#ref-4)) | Check adverse events and failure to escalate during the lead-in | Reconstruction of individual events from aggregate data |

補足資料はEurope PMCの公開配布から取得した。原著の文章や図は転載せず、以下の図と計算コードは独自に作成した。患者別データがないため、モデルを新しく推定した解析でも、患者濃度に対する外部検証でもない。

### 自己誘導の実装 {#_3}

成人の患者、体重70 kg、経口投与を基準にした。まず空腹時投与を基準とし、その後に別の食事カテゴリーを比較する。吸収は一次吸収とラグ、分布は2区画で表す。

\[
\frac{dA_g}{dt}=-k_aA_g
\]
\[
\frac{dA_c}{dt}=k_aA_g-\frac{CL(t)}{V_c}A_c-Q\left(\frac{A_c}{V_c}-\frac{A_p}{V_p}\right),\qquad
\frac{dA_p}{dt}=Q\left(\frac{A_c}{V_c}-\frac{A_p}{V_p}\right)
\]

投与された量のうちFの割合を、ラグ時間の後に吸収区画へ加える。量の単位はmg、濃度はng/mLなので、\(C(t)=1000A_c/V_c\)となる。

投与直前濃度を\(C_{\rm pre}\)として、自己誘導を次の式で計算する ([1](#ref-1))。

\[
CL(t)=CL_0\exp\left\{
I_{\max}\frac{C_{\rm pre}}{EC_{50}+C_{\rm pre}}
\frac{t}{TC_{50}+t}
\right\}
\]

\(C_{\rm pre}\)は投与イベントごとに更新し、次の投与まで保持する。\(t\)は初回投与からの経過時間で、増量時にゼロへ戻さない。ここでの\(EC_{50}\)は**自己誘導モデルの定数であり、抗腫瘍効果の濃度閾値ではない**。

**表3　共変量を基準値に固定した患者に用いたパラメータ**

| Parameter | Value | Unit and meaning |
|---|---|---|
| \(CL_0\) | 7.1 | L/h, before autoinduction |
| \(V_c\), \(V_p\) | 19.8, 221 | L, patient central and peripheral volumes |
| \(Q\) | 4.98 | L/h, intercompartmental clearance |
| \(k_a\), F | 0.0541, 0.52 | 1/h and dimensionless; fasted |
| Absorption lag | 0.421 | h |
| \(I_{\max}\) | 1.59 | Dimensionless term inside the CL exponent |
| \(EC_{50}\), \(TC_{50}\) | 77, 47.2 | ng/mL and h |

値は[原著Table 2](https://doi.org/10.1002/psp4.70036)の最終推定値を使用した。補足のコントロールストリームに書かれた推定開始値とは区別する。\(I_{\max}=1.59\)は「CLが最大1.59倍」の意味ではなく、濃度と時間が十分大きい場合の倍率は\(\exp(1.59)\)となる。

本文の式をPythonへ移植し、投与直前濃度を正確なイベント時刻で保持した。一方、原著NONMEMの`$PK`はレコードごとに評価され、コードの記載順ではCLを計算してから投与時の濃度保持値を更新する。元の観測レコードとNONMEM実行環境は使用していないため、**元プログラムの完全再現とは主張しない**。主解析では最新の投与直前濃度を使い、時間項を連続的に更新する。感度分析では、CLを投与イベント間で固定する条件と、投与レコードのみを置いて「前回の保持濃度でCL計算→今回の濃度を保持」という順序にした条件を追加した。後者も、観測レコードを含む元の実行の再現ではない。

## 結果 {#article-results}

### 基準となる患者像で比べた三つの投与履歴と曝露 {#_4}

初回投与を時刻0とした。7日導入なら168 h、14日なら336 h、21日なら504 hから1日2回にする。したがって、増量を始めるのはそれぞれDay 8・15・22である。28日間の評価は0〜672 h、期間終了時のトラフは**Day 29の投与直前**を指す。

**表4　投与履歴と28日曝露**

| Lead-in | Total dose over 28 days (mg) | \(\mathrm{AUC}_{0\text{–}28}\) days (ng·h/mL) | Predose Day 29 (ng/mL) |
|---|---:|---:|---:|
| 7 days | 7,840 | 201,065 | 251.1 |
| 14 days | 6,720 | 178,977 | 251.0 |
| 21 days | 5,600 | 158,500 | 250.0 |

増量が早い候補は、28日間の総投与量も多い。14日導入に対して7日導入は16.7%多く、21日導入は16.7%少ない。これは総量を揃えて投与間隔だけを変える比較ではない。導入期間と、その結果として変わる総量を合わせて比較している。

![導入期間別の血漿濃度とクリアランス](shared/repotrectinib-escalation/figures/01-timecourse.png)

**図1。** 体重70 kgの成人に空腹時投与したときの、固定効果による計算値。青は7日、灰色は14日、橙は21日導入。患者観測値や信頼区間は描いていない。出力：`analysis/run_analysis.py`、`outputs/tables/typical.csv`。

### 累積曝露と後半のトラフ {#_5}

7日導入の28日AUCは、14日導入に対して1.123倍だった。21日導入では0.886倍だった。一方、Day 29投与直前濃度の比は、それぞれ1.0002と0.9959である。同じ1日2回投与を続ける後半では濃度差が小さくなるが、それ以前に積み上がった曝露の差はAUCに残る。

**後半のトラフが近いことは、導入期間の曝露が同じだったことを意味しない。** 導入条件を比較する目的なら、後半の1点だけでは途中の違いを捉えにくい。

最初の7日間のピークは三条件で同じだった。ここまでは投与履歴が同一なので、同じになること自体は新しい発見ではなく、実装の確認である。

また、Day 8〜21のピークだけを比較すると、21日導入では増量後が観測窓に入らない。この指標だけから「遅い増量はピークを抑えられる」と判断するのは不適切である。増量後72時間のピークも別に計算した。

**表5　暦日と増量イベントを揃えたピーク**

| Lead-in | Days 8–21 peak (ng/mL) | Peak within 72 h after each escalation (ng/mL) | Maximum over days 0–28 (ng/mL) |
|---|---:|---:|---:|
| 7 days | 396.7 | 395.3 | 396.7 |
| 14 days | 377.9 | 373.4 | 377.9 |
| 21 days | 309.3 | 364.1 | 370.3 |

増量後の窓は、各条件で異なる暦日に位置する。自己誘導と蓄積の進み方も異なるため、ここも同じ状態からの用量比較ではない。暦日を揃えた指標と、増量イベントからの時間を揃えた指標を併記する必要がある。

### 同じ仮想患者内の比較 {#_6}

公表されたCL、中心分布容積、区画間CL、吸収速度、Fの個体間変動を用い、256人の条件付き仮想集団を作った。体重と食事条件は固定し、同じ患者のランダム効果を三条件で共有した。末梢分布容積のランダム効果は補足コードに従ってゼロとした。

**表6　同一仮想患者内の曝露比**

| Lead-in | Metric | Median ratio | 5th–95th percentiles |
|---|---|---:|---|
| 7 days | 28-day AUC | 1.125 | 1.110–1.147 |
| 7 days | Days 8–21 peak; pre-escalation only for the 21-day lead-in | 1.049 | 1.035–1.058 |
| 7 days | Predose Day 29 | 1.000 | 1.000–1.003 |
| 7 days | Peak within 72 h after each escalation | 1.057 | 1.043–1.073 |
| 21 days | 28-day AUC | 0.884 | 0.865–0.897 |
| 21 days | Days 8–21 peak; pre-escalation only for the 21-day lead-in | 0.799 | 0.712–0.905 |
| 21 days | Predose Day 29 | 0.996 | 0.984–1.000 |
| 21 days | Peak within 72 h after each escalation | 0.975 | 0.969–0.982 |

![同一仮想患者内の曝露比](shared/repotrectinib-escalation/figures/02-paired.png)

**図2。** 14日導入に対する同一仮想患者内の比。中央は各条件の増量後72時間のピークで、増量前だけを見る窓の偏りを避けた。点は中央値、線は5〜95パーセンタイル。三パネルは同じ横軸範囲。これはパラメータ推定の95%信頼区間でも、実際の患者集団での予測区間でもない。出力：`outputs/tables/paired.csv`。

28日AUCの増減はこの条件付き集団でも維持された。ただし、固定した食事・体重、独立のランダム効果という仮定の上の結果である。実患者の患者背景の同時分布や、治療中の食事変更、休薬・減量を再現したものではない。残差誤差も加えていない。

### 仮定を変えた比較 {#_7}

固定効果を、[原著Table 2](https://doi.org/10.1002/psp4.70036)の公表95%区間の下限・上限へ一つずつ動かした。パラメータ間の推定共分散がないため、これらを独立にサンプリングした「推定不確実性の分布」は作らなかった。

**表7　固定効果を一つずつ変更した曝露比**

| Lead-in | Metric | Minimum–maximum ratio against 14 days |
|---|---|---|
| 7 days | 28-day AUC | 1.119–1.128 |
| 7 days | Days 8–21 peak; pre-escalation only for 21 days | 1.027–1.069 |
| 7 days | Predose Day 29 | 1.000–1.000 |
| 21 days | 28-day AUC | 0.881–0.890 |
| 21 days | Days 8–21 peak; pre-escalation only for 21 days | 0.800–0.836 |
| 21 days | Predose Day 29 | 0.995–0.997 |

![固定効果パラメータを一つずつ変更した場合の曝露比](shared/repotrectinib-escalation/figures/03-sensitivity.png)

**図3。** 点は基準のパラメータ、線は一つずつ変更した20条件の最小〜最大。複数パラメータが同時に動く場合を含まず、出力の信頼区間ではない。出力：`outputs/tables/sensitivity.csv`。

より注意が必要だったのは食事カテゴリーである。各カテゴリーの公表Fと吸収速度を使うと、AUCの増減は主解析と同じだったが、**Day 8〜21のピークの比較は同じではなかった**。

**表8　食事カテゴリー別の曝露比**

| Model food category | 7-day AUC ratio | 21-day AUC ratio | 7-day Days 8–21 peak ratio | 21-day Days 8–21 peak ratio |
|---|---:|---:|---:|---:|
| fasted | 1.123 | 0.886 | 1.050 | 0.818 |
| fed | 1.109 | 0.901 | 1.058 | 0.995 |
| modified | 1.105 | 0.904 | 1.032 | 1.000 |
| unknown | 1.102 | 0.906 | 1.000 | 1.000 |

unknownは食事条件が不明な観測のためのモデルカテゴリーであり、意図して設定できる食事条件ではない。カテゴリー間の差を、個人の食事を変える介入効果とも解釈しない。

投与イベントごとにCLを固定する別実装では、AUC比は7日・21日導入の順に1.123、0.886だった。CL計算と濃度更新を補足コードの記載順にし、投与レコードだけを置いた条件では1.122、0.887だった。今回の条件では両者とも主解析に近い。一方、自己誘導を除く診断用の計算では1.183、0.821になった。後者は別の推定済みモデルではなく、**自己誘導の項が比較にどれだけ関与するかを見る計算上の対照**である。出力：`outputs/tables/scenarios.csv`。

この結果から言えるのは、調べた条件でAUCの増減が主解析と一致したことまでである。未測定のPDや、別の自己誘導機序のモデルまで含めて頑健だとは言えない。

### 観測時点と投与履歴の区別 {#_8}

**表9　採血時点ごとの予測濃度**

| Candidate sampling time for the typical patient | 7 days (ng/mL) | 14 days (ng/mL) | 21 days (ng/mL) |
|---|---:|---:|---:|
| Predose Day 15 | 265.8 | 128.5 | 128.5 |
| Predose Day 22 | 256.4 | 255.3 | 124.3 |
| Predose Day 29 | 251.1 | 251.0 | 250.0 |

今回のモデルでは、Day 15・22投与直前とDay 29投与直前で、候補間の差の見え方が異なった。これらは採血設計を最適化した結果ではなく、**どの時期の情報を落とすと、投与履歴の違いが見えなくなるかを示す候補時点**である。

この表は投与直前の濃度であり、吸収相のピークを表していない。採血回数や時点の最適化、必要症例数も計算していない。投与・食事・休薬履歴の誤差を含めた比較とは区別される。

### 数値実装の検算 {#_9}

計算はPython、NumPy、SciPy、Matplotlibで実行した。投与量、非負の薬物量、吸収区画・中心・末梢・消失量の物質収支を確認した。自己誘導をゼロにした場合は、独立に作った線形モデルの行列指数解と照合した。主解析は4次Runge–Kutta法、別の検算はSciPyの適応刻みソルバーを用いた。

6件の数値テストは通過した。基準条件のAUCと期間終了時トラフのソルバー間相対差は最大\(2.1 \times 10^{-8}\)%、物質収支の誤差は最大\(4.1 \times 10^{-12}\) mgだった。刻み半減でも両指標の差は小さかった。仮想集団では小さい分布容積による不安定性を避けるため、全員を含めて計算刻みを制限した。出力：`outputs/verification.json`。

## 考察 {#article-discussion}

安全性の時間情報も外せない。2026年のTRIDENT-1解析では、めまいの発現までの中央値は7日で、472人中66人は当初の1日1回から1日2回へ増量していなかった ([4](#ref-4))。この集計は早期増量が有害だと証明するものではないが、導入期間に起きる出来事を「増量後の定常曝露」だけで扱えないことを示す。

公開E–R解析は、ORRに最初の56日間の平均曝露、PFS・安全性に時間依存の累積平均曝露を用いている ([3](#ref-3))。本記事の28日AUCやピークを、そのまま同じ予測式へ入れることはできない。ここでは奏効率や有害事象確率を計算していない。

これらは数値実装の検算であり、患者の濃度や臨床イベントに対する検証ではない。原著の集団平均、EBEに基づく曝露、添付文書の代表値は、体重・食事・患者背景の条件が異なる。共変量を基準値に固定した患者の計算をそこへ無理に合わせて「再現成功」とは判定していない。

残る限界は、個人別観測値と投与履歴がないこと、パラメータの推定共分散がないこと、元のNONMEM計算を再実行していないこと、別の増量時点に対する臨床的検証がないことである。7日・21日導入は研究上の仮想条件であり、推奨投与法ではない。

## 結論 {#article-conclusion}

導入レジメンの違いを後半のトラフだけで読むと、初期の累積曝露を見落とす。ただし、初期曝露を増やす価値があるかは、薬効と安全性の時間経過を含めた別の問いである。今回の解析は、その比較で必要な指標と観測期間を切り分けるところまでとした。

## データとコードの公開状況 {#article-availability}

公開推定値を用いた計算コード、数値表、再実行手順を配布する。患者別濃度データや元のNONMEM実行は含まない。

[計算コード・数値表・再実行手順](shared/repotrectinib-escalation/repotrectinib-simulation.zip)

## 参照 {#_10}

1. <span id="ref-1"></span>Du, S., Hu, Z., Shen, J., Hamuro, L., Lam, J., Lu, M., Zhu, L., Roy, A., & Kondic, A. (2025). A novel empirical autoinduction model to characterize the population pharmacokinetics and recommend dose for repotrectinib in adult and adolescents with advanced solid tumors harboring ALK, ROS1, or NTRK1‐3 rearrangements. *CPT: Pharmacometrics & Systems Pharmacology*, *14*(7), 1179–1190. [https://doi.org/10.1002/psp4.70036](https://doi.org/10.1002/psp4.70036)
2. <span id="ref-2"></span>US Food and Drug Administration. (n.d.). *Drug trials snapshots: AUGTYRO*. [https://www.fda.gov/drugs/drug-trials-snapshots/drug-trials-snapshots-augtyro](https://www.fda.gov/drugs/drug-trials-snapshots/drug-trials-snapshots-augtyro) [Original-approval snapshot; cited 2026 Oct 28.]
3. <span id="ref-3"></span>Du, S., Hu, Z., Shen, J., Zhu, L., Roy, A., Lam, J., Lu, M., Kondic, A., & Hamuro, L. (2025). Exposure–response analysis of repotrectinib to support the dose recommendation for patients with ROS1 ‐Positive NSCLC or NTRK ‐Positive solid tumors. *CPT: Pharmacometrics & Systems Pharmacology*, *14*(12), 1993–2005. [https://doi.org/10.1002/psp4.70102](https://doi.org/10.1002/psp4.70102)
4. <span id="ref-4"></span>Drilon, A., Cho, B. C., Camidge, D. R., Nagasaka, M., Besse, B., Solomon, B., Goto, K., Wolf, J., Popat, S., Felip, E., Yang, N., de Langen, A. J., Lu, S., Velcheti, V., Lin, A. L., Calvet, C. Y., Li, L., Tschaika, M., Afsar, S., . . . Lin, J. J. (2026). Characterization and clinical management of adverse events following treatment with repotrectinib: A TRIDENT-1 analysis. *The Oncologist*, *31*(6), Article oyag137. [https://doi.org/10.1093/oncolo/oyag137](https://doi.org/10.1093/oncolo/oyag137)

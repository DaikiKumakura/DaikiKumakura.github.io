## 要旨 {#revision-section-1}

大腸がん試験の公開部分集団で、早期の腫瘍変化が、その後の生存予測に追加情報を与えるかを調べた。学習に使わなかった患者での識別能はわずかに改善したが、改善幅の区間は改善なしを含み、較正にも弱さが残った。この結果は追加の予測研究を検討する根拠にはなるが、生存の代替指標や治療判断の規則を支持するものではない。

## 背景と目的 {#revision-section-2}

問いは、早期腫瘍計測が、ベースラインの臨床因子と腫瘍量だけを使う場合に比べ、学習に使わなかった患者の全生存期間の予測を改善するかである。用途は、早期モニタリングを予測研究の対象として検討するための評価であり、治療切替、用量変更、因果的媒介、生存の代替指標としての適格性は扱わない。

各患者で最も小さくなった腫瘍値を、いつ測られたかを問わず治療開始時からの生存予測に使うと、予測時点では得られなかった情報を利用してしまう。長く生存した患者ほど反応を記録する機会も増える。本解析では予測時点を16週に固定し、それ以前の計測だけを予測因子に用いた。

## 方法 {#revision-section-3}

### データと整合性の確認 {#revision-section-4}

frailtypack 3.8.1に収録された `colorectal` と `colorectalLongi` は、転移性大腸がんで逐次化学療法と併用化学療法を比較したFFCD 2000–05試験から無作為に抽出された150人の部分集団である。Chiouらの資料では、当該データの時間単位が年であることと、保存された年齢区分を確認できる。今回は配布された部分集団の二次解析であり、無作為化試験全体の再解析ではない ([1](#ref-1), [2](#ref-2))。

整合性の確認結果を表1に示す。

<span id="table-1"></span>表1．データの整合性と解析上の扱い

| Audit item | Finding and consequence |
| --- | --- |
| Participants | 150, with 906 longitudinal measurements and 289 survival/recurrent-event intervals |
| Terminal outcome | 121 deaths and 29 right-censored participants before exclusions |
| Record linkage | Participant IDs and stored clinical categories agreed across files |
| Time inconsistency | One measurement followed recorded death; exclude the affected participant in the primary analysis |
| Tumor scale | Box–Cox transformed, lambda 0.3; 34 measurements at a censoring floor |
| Endpoint | Overall survival; new-lesion records are not a qualified PFS definition |
| Age dictionary | Use stored <60, 60–69 and >69 years; preserve the discrepancy with the package help file |

時間の不整合も年齢区分も、黙って修正しなかった。感度分析では、時間が不整合な計測だけを除き、当該参加者は残した。配布する付属資料に患者単位の記録は含めず、取得・書出しスクリプトで公式配布元から取得する。ソフトウェアのライセンスだけで、元の臨床データの利用権すべてが確認できるわけではない。

### ランドマークの定義と予測因子 {#revision-section-5}

主解析のランドマークは16週とし、1年を52.1775週として換算した。対象は、ランドマークより後まで生存・観察され、ベースライン腫瘍計測と、時刻0より後かつ16週以前の計測が少なくとも1件ある参加者である。整合性による除外後、主解析には128人が入り、その後の死亡は101人だった。したがって対象集団は、無作為化された全参加者ではなく、この観察条件を満たす部分集団である。

同じ参加者を用いて二つのCoxモデルを比較し、推定にはsurvivalパッケージを使った ([3](#ref-3))。予測因子を表2に示す。

<span id="table-2"></span>表2．ランドマーク時点で利用できる予測因子

| Model | Predictors available by the landmark |
| --- | --- |
| Clinical | Treatment arm, two age-category indicators, WHO status ≥1, previous resection, baseline transformed tumor burden |
| Clinical + early change | Clinical predictors plus last early tumor value minus baseline and the time of that measurement |

同じ変化量でも、早期の計測と16週に近い計測では観察窓が異なるため、計測時点も予測因子にした。拡張モデルは観測された特徴量を使うモデルであり、機序的な腫瘍増殖抑制モデルではない。少数の早期計測だけでは、個人ごとの増殖率と殺細胞率の推定は正当化できない。

主解析の1人では、最後の計測が下限で打ち切られていた。変換前の非負の腫瘍値に対応する下限−1/0.3と、記録された丸め後の下限−3.33を用いて、範囲を限定した感度分析を行った。これは近似的な感度分析であり、打切りを扱う縦断尤度ではない。すべてのベースライン・追跡計測の下限打切りを処理するものでもない。腫瘍値をmmやRECISTの変化率として解釈しない。

### 検証と不確実性 {#revision-section-6}

患者単位の5分割を、固定した乱数シードで10回繰り返した。各Coxモデルとベースラインハザードは学習側で推定し、評価患者の将来の計測を予測因子に使わなかった。学習に使わなかった患者での反復予測を患者ごとに平均したため、評価対象は交差検証によるアンサンブルであり、最終的に一度だけ推定したモデルの性能ではない。

評価指標はconcordance、1年時点の打切り逆確率重み付け（inverse probability of censoring weighting、IPCW）Brier score、較正とした。学習分割で推定した1年時点の打切り生存確率は最低0.963で、事前設定した下限0.20を上回った。平均予測の評価では、打切り分布の推定値も反復間で平均した。これは反復cross-fittingによるIPCW評価の近似である。

平均した予測値を固定し、患者単位の対応付きブートストラップを1,000回行って区間を求めた。この区間は再推定に伴う不確実性を含まず、前向きの外部検証で得られる区間でもない。

## 結果 {#revision-section-7}

### 測定頻度と学習に使わなかった患者での予測 {#revision-section-8}

早期の計測密度を図1、学習に使わなかった患者での性能を図2、較正を図3に示す。主解析の指標は表3にまとめた。

![早期腫瘍計測の密度。個人ごとの計測の少なさが動態モデルの推定を制約する。](shared/tumor-dynamics-survival/figures/early-sampling.png)

*図1．公開試験部分集団の早期腫瘍計測密度。少数の個人内計測が動態モデルの推定を制約する。本記事の解析。*

![学習に使わなかった患者での識別能と確率予測スコア。臨床因子のみのモデルと早期変化を加えたモデルの比較。](shared/tumor-dynamics-survival/figures/heldout-performance.png)

*図2．推定に使わなかった患者で評価した一致度（concordance）と1年IPCW Brier score。区間は平均した交差検証予測を固定したもので、モデル再推定の不確実性を含まない。本記事の解析。*

<span id="table-3"></span>表3．主解析でモデルの推定に使わなかった患者の予測性能

| Primary result | Clinical | Clinical + early change |
| --- | ---: | ---: |
| Held-out concordance | 0.532 | 0.581 |
| One-year IPCW Brier score, lower is better | 0.2543 | 0.2492 |
| Held-out calibration slope | 0.266 | 0.464 |

Concordanceの差は+0.049で、条件付き95%区間は−0.005から+0.106だった。Brier scoreの差は−0.0051、区間は−0.0272から+0.0172だった。どちらの区間も0を含んだ。拡張モデルの較正傾きは0.464（0.081–0.847）であり、1をかなり下回る傾きは、モデルの推定に使わなかった患者間のリスク差を過大に見積もった可能性を示す。

![ランドマーク適格集団における学習に使わなかった患者の生存確率の較正。](shared/tumor-dynamics-survival/figures/heldout-calibration.png)

*図3．ランドマーク適格集団での、その後の生存予測の較正。患者を分離した反復分割の予測を平均した。本記事の解析。*

全データで推定した拡張モデルでは、変換後の腫瘍量の増加が生存の悪化と関連した。しかし、その関連だけで有用な予測が得られたとは言えない。Schoenfeld残差による検定では、モデル全体の比例ハザード性からの逸脱は検出されなかった（臨床因子モデルの\(p = 0.58\)、拡張モデルの\(p = 0.76\)）。検定力には限界があり、この結果でモデルの妥当性が保証されるわけではない。

### 感度分析 {#revision-section-9}

ランドマークと整合性の扱いを変えた結果を表4に示す。

<span id="table-4"></span>表4．ランドマーク時点と不整合な測定記録の扱いを変えた感度分析

| Landmark or integrity sensitivity | Participants / deaths | Clinical C | Extended C | Clinical Brier | Extended Brier |
| --- | ---: | ---: | ---: | ---: | ---: |
| Week 12 | 116 / 91 | 0.551 | 0.588 | 0.2531 | 0.2469 |
| Week 16, primary | 128 / 101 | 0.532 | 0.581 | 0.2543 | 0.2492 |
| Week 24 | 123 / 97 | 0.514 | 0.550 | 0.2479 | 0.2308 |
| Week 16, retain participant but drop inconsistent row | 129 / 102 | 0.531 | 0.572 | 0.2542 | 0.2485 |

ランドマークを変えると、適格性と利用可能な情報が変わる。24週の結果は、計測を遅くまで待つ方が臨床方針として優れる証拠ではない。下限値の感度分析では、主解析と同じ分割を使い、拡張モデルのBrier scoreの変化は0.000001未満だった。この小ささは今回の限定した数値上の仮定に対する結果であり、選択バイアスを除いたり、腫瘍尺度を検証したりするものではない。

## 考察 {#revision-section-10}

早期腫瘍変化には、その後の生存との関連が残り、学習に使わなかった患者でのスコアはわずかに改善した。ただし、不確実性と較正の弱さにより、それ以上の予測上の主張は支持できない。少数の縦断計測と、計測が行われる過程そのものも、推定した腫瘍量の推移の解釈を制約する。

## 結論 {#revision-section-11}

学習に使わなかった患者では、臨床因子モデルに早期腫瘍変化を加えても予測性能の改善は小さく、改善なしを含む区間と較正の弱さが残った。生存の代替指標や治療判断の規則を支持する結果ではない。

元の試験が無作為化されていても、ランドマークで選択された部分集団の二次解析が、治療方針の因果比較になるわけではない。腫瘍変化と生存の両方について治療効果が分かっても、腫瘍変化が生存の代替指標になるとは限らず、このデータには用量・曝露・腫瘍・生存をつなぐためのPKと投与履歴もない。

## データとコードの公開状況 {#revision-section-12}

[コード・集計結果・実行済みNotebookをダウンロードする](shared/tumor-dynamics-survival/tumor-dynamics-survival-companion.zip)。

付属資料には取得スクリプト、Rの推定コード、集計表、図、実行済みNotebookを含む。患者単位のCSVや非公開の企画資料は含めない。取得、Rでの書出し、`analyze.R`の順に実行する。数値計算にはR 4.5.1とsurvival 3.8-3を用いた。[付属資料の実行説明](shared/tumor-dynamics-survival/README.md)に手順を示す。

## 参照 {#revision-section-13}

1. <span id="ref-1"></span>frailtypack developers. (n.d.). *frailtypack* (Version 3.8.1) [Computer software and data set documentation]. CRAN. [https://search.r-project.org/CRAN/refmans/frailtypack/html/colorectalLongi.html](https://search.r-project.org/CRAN/refmans/frailtypack/html/colorectalLongi.html) [Longitudinal dataset documentation. The acquired source archive and extracted files are identified by SHA-256 in the companion acquisition record.]
2. <span id="ref-2"></span>Chiou, S. H., Xu, G., Yan, J., & Huang, C.-Y. (2023). Regression modeling for recurrent events possibly with an informative terminal event using R package reReg. *Journal of Statistical Software*, *105*(5). [https://doi.org/10.18637/jss.v105.i05](https://doi.org/10.18637/jss.v105.i05)
3. <span id="ref-3"></span>Therneau, T. M. (n.d.). *survival: A package for survival analysis in R* (Version 3.8-3) [Computer software]. CRAN. [https://cran.r-project.org/package=survival](https://cran.r-project.org/package=survival) [Package documentation.]

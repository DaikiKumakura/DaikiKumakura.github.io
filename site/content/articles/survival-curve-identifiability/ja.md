## 背景と目的

臨床試験の生存時間の結果は、群ごとの Kaplan–Meier（KM）曲線とハザード比（HR）で報告されることが多い ([1](#ref-1))。論文の KM 曲線と at-risk 数から個々の患者のデータを近似的に復元する方法（Guyot 法）があり ([2](#ref-2))、R パッケージ IPDfromKM として実装されている ([3](#ref-3))。復元したデータは、メタ解析や試験間比較、患者レベルのモデルの構築に使われる。

では、集団の KM 曲線から、患者間の違い（異質性）と用量反応はどこまで決まるのか。本稿はこの問いについて、仮想計算で一般的な構造を示し、患者ごとのデータと共変量が公開されている結腸がん術後補助療法のランダム化比較試験 1 件で、その構造を実データ上で確かめた。結論は「曲線から決まる量」と「決まらない量」の区別であり、特定の薬剤の用量を示すものではない。

## 要旨

集団の生存関数は、患者ごとの生存関数を患者特性の分布で平均したものであり、観測できるのはこの平均だけである。個人の HR が 0.6 で一定かつガンマ分布の frailty（患者ごとの見えないリスクの違い）を持つ集団と、frailty を持たず個人の HR が 0.60 から 36 か月で 0.81 まで上がる集団は、同じ集団生存曲線を与えた。R パッケージ survival に含まれる結腸がん術後補助療法の試験データ（死亡 929 例）では、観察群の 3 年生存率がリンパ節転移 4 個以下で 0.745、4 個を超える患者で 0.414 と大きく異なった。一方、レバミゾールとフルオロウラシル併用（Lev+5FU）群の観察群に対する HR は、5 つの共変量で調整しても 0.696 から 0.697 へほとんど変わらなかった（906 例）。KM 曲線の座標と at-risk 数から IPDfromKM で復元した個票は、生存率の差が最大 0.0051、HR が 0.690（同じ 2 群の元データで 0.689）で集団曲線をほぼ完全に再現したが、共変量の列は持たない。$E_{\max}$ モデルの仮想試験（最高用量 100）では、対照と 1 用量群の比較から \(\mathrm{ED}_{50}\)（最大効果の半分を与える用量）は原理的に決まらなかった。総数 600 例の対照と 2 用量群でも、100 回の反復で \(\mathrm{ED}_{50}\) の 95% プロファイル尤度範囲が探索範囲 1〜2,000 の内側で閉じた例はなく、上側が 500 未満で閉じたのは 14 回だった。曲線を正確に復元できることと、患者の分布や用量反応が決まることは別の問題である。

## 方法

### 集団の生存関数と患者のモデル

患者特性を $z$、その集団での分布を $p(z)$、特性 $z$ の患者の生存関数を $S(t\mid z)$ とする。集団の生存関数は

$$
S(t)=\int S(t\mid z)\,p(z)\,dz \tag{1}
$$

であり、KM 曲線はこの $S(t)$ の推定値である。式 (1) の右辺の組合せは、左辺から一つに決まらない。具体例として次の二つの仕組みを比べた。

仕組み (i) では、患者 $i$ のハザードを $h_i(t)=\lambda_0 Z_i\,\mathrm{HR}^{a}$ とする。$a$ は治療群で 1、対照群で 0 をとり、$Z_i$ は平均 1、分散 $\theta$ のガンマ分布に従う frailty である。このとき集団の生存関数は $S_a(t)=\left(1+\theta\,\mathrm{HR}^a\lambda_0 t\right)^{-1/\theta}$ となり、集団で見た HR は

$$
\mathrm{HR}_{\mathrm{marg}}(t)=\mathrm{HR}\,\frac{1+\theta\lambda_0 t}{1+\theta\,\mathrm{HR}\,\lambda_0 t} \tag{2}
$$

となる。frailty の大きい患者が早く亡くなり、残った患者の構成が群間で変わるため、個人の HR が一定でも集団の HR は時間とともに 1 へ近づく ([4](#ref-4), [5](#ref-5))。仕組み (ii) では、すべての患者が同じハザードを持ち、対照群のハザードは (i) の集団ハザード、治療群との HR は式 (2) の $\mathrm{HR}_{\mathrm{marg}}(t)$ とする。(ii) の生存関数は構成上 (i) の集団生存関数と一致する。数値は $\lambda_0=0.05$/月、$\theta=1$、$\mathrm{HR}=0.6$ とし、各群 300 例、12〜36 か月の一様打ち切りで両方の仕組みから仮想データを生成した（乱数シード 20261204）。

### データ

R パッケージ survival 3.8-6 ([6](#ref-6)) の `colon` データを使った。結腸がん（Stage B/C）切除後の術後補助療法の試験で、観察、レバミゾール（Lev）、Lev+5FU の 3 群を比べている ([7](#ref-7), [8](#ref-8))。パッケージの説明によると、データは Moertel らの 1995 年の最終報告 ([9](#ref-9)) に最も近い版である ([6](#ref-6))。死亡の記録（`etype = 2`）929 例を対象とした。共変量は、リンパ節転移が 4 個を超えるか（`node4`）、局所進展度、分化度、手術から登録までの期間、腸閉塞の 5 変数とし、共変量を含む HR は 5 変数に欠測のない 906 例で推定した。表 1 の HR は 3 群を含む Cox 比例ハザードモデル（R の `coxph`、同順位は Efron 法）から Lev+5FU 対観察の係数を取り出したもので、95% 信頼区間は Wald 法による。

### 個票の復元

観察群と Lev+5FU 群それぞれについて、元データの KM 曲線のすべての段差の座標と、365 日ごとの at-risk 数を入力とし、IPDfromKM 0.1.10 で個票を復元した。これは図から座標を誤差なく読み取れた場合に相当する理想的な入力である。復元の確認のため、Guyot 法を簡略化した独自の Python 実装でも同じ入力から復元し、結果を照合した。比較には、0〜2,500 日の格子 501 点での生存率の差の最大値、2,500 日までの制限付き平均生存時間（RMST）、HR を用いた。HR は観察群と Lev+5FU 群の 2 群だけ（619 例）の Cox モデルで、元データと復元データを同じ条件で比べた。

### 用量反応の識別

用量 $d$ の群のハザードを $\lambda_0\exp\{-E_{\max}\,d/(\mathrm{ED}_{50}+d)\}$ とする仮想試験を設定した（$\lambda_0=0.05$/月、$E_{\max}=0.7$、$\mathrm{ED}_{50}=50$、12〜36 か月の一様打ち切り）。対照と 1 用量群（用量 0 と 100、各 300 例）、対照と 2 用量群（0、25、100、各 200 例）を比べた。$\mathrm{ED}_{50}$ を固定し、$\lambda_0$ と制約を置かない $E_{\max}$ について最大化したプロファイル尤度を、1〜2,000 の対数格子 120 点で計算した。プロファイル逸脱度が 3.841（自由度 1 の $\chi^2$ 分布の 95% 点）以下となる範囲を 95% プロファイル尤度範囲とした。図は 1 回の生成（シード 20261204）を示す。加えて 100 回の反復（シード 20261205、格子 60 点）で、範囲の下側が閉じた回数（$\mathrm{ED}_{50}=1$ で逸脱度が 3.841 を超える）と、上側が 2,000 未満および 500（最高用量の 5 倍）未満で閉じた回数を数えた。反復では最小値を格子上で求めたため、閉じたとする判定は控えめになる。反復した設計は、総数 600 例の対照と 2 用量群、総数 2,400 例の対照と 2 用量群（0、25、100、各 800 例）、総数 600 例の対照と 4 用量群（0、10、25、50、100、各 120 例）である。

## 結果

### 同じ集団曲線を生む二つの仕組み

仕組み (i) と (ii) から生成した仮想データの KM 曲線は、群ごとに同じ集団生存曲線のまわりに重なった（図 1A）。個人レベルの HR は、(i) では 0.6 で一定、(ii) では 0、12、24、36 か月で 0.600、0.706、0.767、0.808 と上がった（図 1B）。二つの仕組みは治療が患者にどう効くかについて異なる主張をするが、集団の生存曲線では区別できない。

![仕組み (i) と (ii) から生成した KM 曲線が同じ集団生存曲線に重なり、個人レベルの HR は (i) で一定、(ii) で上昇することを示す 2 枚の図。](shared/survival-curve-identifiability/figures/figure1.png)

**図 1.** 同じ集団生存曲線を与える二つの仮想的な仕組み。(A) 仕組み (i)（ガンマ frailty、個人の HR 一定、灰色の実線）と仕組み (ii)（frailty なし、時間とともに変わる HR、黒の破線）から各群 300 例を生成した KM 曲線。細い線が対照群（Control）、太い線が治療群（Treated）。青の点線は両者に共通する理論上の集団生存曲線。(B) 個人レベルの HR。(ii) の HR は式 (2) の集団 HR に等しい。$\lambda_0=0.05$/月、$\theta=1$、$\mathrm{HR}=0.6$。

### 集団曲線が隠す患者間の違い

`colon` の観察群では、3 年生存率がリンパ節転移 4 個以下の 228 例で 0.745、4 個を超える 87 例で 0.414、合わせた 315 例で 0.653 だった。Lev+5FU 群では同じ順に 0.809（225 例）、0.557（79 例）、0.743（304 例）だった（図 2）。集団の曲線は、予後の大きく異なる二つの集団の加重平均である。

![観察群と Lev+5FU 群それぞれで、群全体とリンパ節転移 4 個以下・4 個超の KM 曲線を示す 2 枚の図。](shared/survival-curve-identifiability/figures/figure2.png)

**図 2.** `colon` の死亡を評価項目とした KM 曲線。(A) 観察群、(B) Lev+5FU 群。実線は群全体、破線はリンパ節転移 4 個以下（`node4 = 0`）、点線は 4 個を超える（`node4 = 1`）患者。

それでも Lev+5FU 群の観察群に対する HR は、共変量で調整してもほとんど変わらなかった（表 1）。

**表 1.** Lev+5FU 群の観察群に対する HR。

| Model | Patients | HR | 95% CI |
| --- | ---: | ---: | --- |
| Treatment only | 929 | 0.690 | 0.546–0.870 |
| Treatment only | 906 | 0.696 | 0.550–0.879 |
| Treatment + 5 covariates | 906 | 0.697 | 0.551–0.883 |

注：3 群（観察、Lev、Lev+5FU）を含む Cox 比例ハザードモデルの Lev+5FU 対観察の係数。Efron 法、Wald 法の 95% 信頼区間（CI）。5 covariates は `node4`、局所進展度、分化度、手術から登録までの期間、腸閉塞。906 例は 5 変数に欠測のない患者。

### 復元で戻るものと戻らないもの

IPDfromKM で復元した個票は、両群とも患者数とイベント数が元データと一致した（観察群 315 例・168 件、Lev+5FU 群 304 例・123 件）。生存率の差の最大値は観察群 0.0051、Lev+5FU 群 0.0021、2,500 日までの RMST は観察群 1,666.5 日（元データ 1,666.7 日）、Lev+5FU 群 1,861.4 日（元データ 1,862.2 日）だった（図 3）。2 群の Cox モデルによる HR は、復元データで 0.690（95% CI 0.547–0.871）、元データで 0.689（0.546–0.869）だった。独自実装と IPDfromKM の生存率の差は、最大で観察群 0.0074、Lev+5FU 群 0.0003 だった。

![元データと IPDfromKM の復元データの KM 曲線がほぼ重なることを示す図。](shared/survival-curve-identifiability/figures/figure3.png)

**図 3.** 元データ（太い灰色の線）と IPDfromKM による復元データ（細い黒の破線）の KM 曲線。上の組が Lev+5FU 群、下の組が観察群（Observation）。入力は元データの KM 曲線の全段差の座標と 365 日ごとの at-risk 数。

復元データの列は時間、イベントの有無、群の 3 つだけである。図 2 の層別や表 1 の調整は、復元データからは再現できない。

### 用量群を加えたときの用量反応

対照と 1 用量群の比較では、プロファイル逸脱度は $\mathrm{ED}_{50}$ のすべての値で 0 だった（図 4）。1 用量では、尤度は $E_{\max}d/(\mathrm{ED}_{50}+d)$ という一つの量を通じてしか用量に依存せず、$E_{\max}$ に制約がなければ、どの $\mathrm{ED}_{50}$ にも同じ値を与える $E_{\max}$ が存在するためである。対照と 2 用量群（総数 600 例）では最小が $\mathrm{ED}_{50}=24.4$ にあったが、逸脱度の最大は探索範囲内で 3.11 で、95% の範囲は閉じなかった。

![対照と 1 用量群では平坦、対照と 2 用量群でも 3.841 に届かない ED50 のプロファイル逸脱度。](shared/survival-curve-identifiability/figures/figure4.png)

**図 4.** 仮想試験における $\mathrm{ED}_{50}$ のプロファイル逸脱度（1 回の生成）。実線は対照と 1 用量群（各 300 例）、破線は対照と 2 用量群（各 200 例）。水平線は 3.841、垂直の点線は真の値 $\mathrm{ED}_{50}=50$。横軸は対数。

100 回の反復の結果を表 2 に示す。総数 600 例の対照と 2 用量群では、下側が閉じたのは 35 回、上側が 500 未満で閉じたのは 14 回で、両側とも閉じた例はなかった。総数を 2,400 例にすると両側が閉じたのは 37 回、同じ 600 例で用量群を 4 つにすると 3 回だった。

**表 2.** 100 回の反復で 95% プロファイル尤度範囲が閉じた回数。

| Design | Patients per arm | Lower side closed | Upper side closed below 500 | Upper side closed below 2,000 | Both sides closed (1–2,000) |
| --- | ---: | ---: | ---: | ---: | ---: |
| Control + 2 doses (0, 25, 100) | 200 | 35 | 14 | 18 | 0 |
| Control + 2 doses (0, 25, 100) | 800 | 90 | 45 | 47 | 37 |
| Control + 4 doses (0, 10, 25, 50, 100) | 120 | 58 | 9 | 10 | 3 |

注：真の値は $\mathrm{ED}_{50}=50$、$E_{\max}=0.7$。探索範囲 1〜2,000、対数格子 60 点。Lower side closed は $\mathrm{ED}_{50}=1$ でプロファイル逸脱度が 3.841 を超えた回数。

## 考察

図 1 は、集団の KM 曲線と HR が患者のモデルを一つに決めないことを示す。個人で一定の効果と時間とともに弱まる効果は、患者の異質性の程度によって同じ曲線を与えうる。集団の HR が時間とともに 1 へ近づく曲線を見ても、効果の減衰と frailty による選択は区別できない ([4](#ref-4), [5](#ref-5))。逆に、(i) の個人 HR 0.6 も、frailty の分布を仮定しない限りランダム化試験のデータから推定できる量ではない ([4](#ref-4))。

`colon` では、予後の大きく異なる層があるのに、共変量で調整しても HR はほとんど変わらなかった（表 1）。この一致は、患者集団が均一であることの根拠にならない（図 2）。HR は共変量を加えると値が変わりうる指標であり（非併合可能性、non-collapsibility）、予後の強い共変量を省くと推定は 1 の側へ偏る ([10](#ref-10))。その差の大きさは効果の大きさ、イベントの割合、共変量の予後への影響に依存し、この試験では小さかったが、ほかの試験でも同じとは限らない。また、調整後の HR も観測した 5 変数で条件付けた HR にすぎず、観測していない違いは残る。

復元は、集団曲線が持つ情報をほぼ失わずに取り出す（図 3）。ただし、集団曲線にない情報は作らない。復元データを患者レベルのモデルに入れても、患者の分布や個人の効果は、モデルの仮定で決まる部分が残る。

用量反応については、1 用量の比較は用量反応の形について情報を持たない（図 4）。用量群を加えても、600 例の規模では $\mathrm{ED}_{50}$ の範囲は両側では閉じなかった（表 2）。上側が閉じにくいのは、$\mathrm{ED}_{50}$ が最高用量を大きく超えると用量反応が直線に近づき、$E_{\max}$ との組で区別しにくくなるためで、探索の上限を 500 に下げても閉じた回数は大きく変わらなかった。用量探索試験では、用量反応の形を事前に一つに決めず複数の候補モデルを検定と推定に使う方法（MCP-Mod）が用いられる ([11](#ref-11))。この結果は、$E_{\max}$ モデル、指数分布、ここで選んだ用量と効果の大きさという仮想設定に依存する。用量の幅を広げる、曝露量を測る、事前情報を用いるといった条件で結果は変わりうるが、本稿ではそれらを計算していない。

本稿の限界は次のとおりである。個票の復元は理想的な入力によるもので、実際の図から座標を読み取る誤差は評価していない。実データは 1 試験だけである。`colon` には、`nodes`（転移リンパ節の数）と `node4` が一致しない記録が、両変数が記録された 911 例中 12 例（解析対象の 906 例では 888 例中 12 例）ある。パッケージの説明はどちらが正しいか不明としており ([6](#ref-6))、本稿では `node4` をそのまま使った。用量反応の計算は単純な仮想モデルに基づく。

## 結論

集団の KM 曲線と HR は、同じ曲線を与える複数の患者モデルと両立する。このため、患者特性の分布、個人レベルの効果とその時間変化、用量反応は曲線だけでは決まらない。公開個票データでは、リンパ節転移の数による大きな予後の違いが、集団曲線と調整前後でほぼ同じ HR の背後にあった。曲線から復元した個票は集団曲線を正確に再現するが、患者特性は戻らない。用量反応には用量の対比が必要で、本稿の $E_{\max}$ モデルの設定では、2 用量群・600 例でも $\mathrm{ED}_{50}$ の範囲は両側で閉じなかった。

## データとコードの公開状況

`colon` データは R パッケージ survival（LGPL (>= 2)）に含まれ、R から直接読み込める。解析コードは `colon.R`（R 4.5.3、survival 3.8-6、IPDfromKM 0.1.10）、`analysis.py`、`fig4_replicates.py`（Python 3.12、numpy、scipy、pandas、matplotlib、lifelines 0.30.3）である。`colon.R`、`analysis.py`、`fig4_replicates.py` の順に実行すると、図 1〜4、表 1・2 の数値、`results.json`、`fig4_replicates.json` が再生成される。`guyot_check.py` は IPDfromKM の結果を照合するための独自実装で、`analysis.py` から呼び出され、照合結果は `results.json` に出力される。乱数シードは 20261204 と 20261205。これらのコード、計算結果の JSON、実行手順の README は[配布アーカイブ](shared/survival-curve-identifiability/survival-curve-identifiability-companion.zip)に含めた。データは同梱せず、`colon.R` が R パッケージから読み込む。

## 参照

<a id="ref-1"></a>1. Kaplan, E. L., & Meier, P. (1958). Nonparametric estimation from incomplete observations. *Journal of the American Statistical Association*, *53*(282), 457–481. [https://doi.org/10.1080/01621459.1958.10501452](https://doi.org/10.1080/01621459.1958.10501452)

<a id="ref-2"></a>2. Guyot, P., Ades, A., Ouwens, M. J., & Welton, N. J. (2012). Enhanced secondary analysis of survival data: Reconstructing the data from published Kaplan-Meier survival curves. *BMC Medical Research Methodology*, *12*(1), Article 9. [https://doi.org/10.1186/1471-2288-12-9](https://doi.org/10.1186/1471-2288-12-9)

<a id="ref-3"></a>3. Liu, N., Zhou, Y., & Lee, J. J. (2021). IPDfromKM: Reconstruct individual patient data from published Kaplan-Meier survival curves. *BMC Medical Research Methodology*, *21*(1), Article 111. [https://doi.org/10.1186/s12874-021-01308-8](https://doi.org/10.1186/s12874-021-01308-8)

<a id="ref-4"></a>4. Aalen, O. O., Cook, R. J., & Røysland, K. (2015). Does Cox analysis of a randomized survival study yield a causal treatment effect? *Lifetime Data Analysis*, *21*(4), 579–593. [https://doi.org/10.1007/s10985-015-9335-y](https://doi.org/10.1007/s10985-015-9335-y)

<a id="ref-5"></a>5. Hernán, M. A. (2010). The hazards of hazard ratios. *Epidemiology*, *21*(1), 13–15. [https://doi.org/10.1097/EDE.0b013e3181c1ea43](https://doi.org/10.1097/EDE.0b013e3181c1ea43)

<a id="ref-6"></a>6. Therneau, T. (2026). *A package for survival analysis in R* (Version 3.8-6) [Computer software]. CRAN. [https://CRAN.R-project.org/package=survival](https://CRAN.R-project.org/package=survival)

<a id="ref-7"></a>7. Laurie, J. A., Moertel, C. G., Fleming, T. R., Wieand, H. S., Leigh, J. E., Rubin, J., McCormack, G. W., Gerstner, J. B., Krook, J. E., & Malliard, J. (1989). Surgical adjuvant therapy of large-bowel carcinoma: An evaluation of levamisole and the combination of levamisole and fluorouracil. The north central cancer treatment group and the mayo clinic. *Journal of Clinical Oncology*, *7*(10), 1447–1456. [https://doi.org/10.1200/JCO.1989.7.10.1447](https://doi.org/10.1200/JCO.1989.7.10.1447)

<a id="ref-8"></a>8. Moertel, C. G., Fleming, T. R., Macdonald, J. S., Haller, D. G., Laurie, J. A., Goodman, P. J., Ungerleider, J. S., Emerson, W. A., Tormey, D. C., Glick, J. H., Veeder, M. H., & Mailliard, J. A. (1990). Levamisole and fluorouracil for adjuvant therapy of resected colon carcinoma. *New England Journal of Medicine*, *322*(6), 352–358. [https://doi.org/10.1056/NEJM199002083220602](https://doi.org/10.1056/NEJM199002083220602)

<a id="ref-9"></a>9. Moertel, C. G., Fleming, T. R., Macdonald, J. S., Haller, D. G., Laurie, J. A., Tangen, C. M., Ungerleider, J. S., Emerson, W. A., Tormey, D. C., Glick, J. H., Veeder, M. H., & Mailliard, J. A. (1995). Fluorouracil plus levamisole as effective adjuvant therapy after resection of stage III colon carcinoma: A final report. *Annals of Internal Medicine*, *122*(5), 321–326. [https://doi.org/10.7326/0003-4819-122-5-199503010-00001](https://doi.org/10.7326/0003-4819-122-5-199503010-00001)

<a id="ref-10"></a>10. GAIL, M. H., WIEAND, S., & PIANTADOSI, S. (1984). Biased estimates of treatment effect in randomized experiments with nonlinear regressions and omitted covariates. *Biometrika*, *71*(3), 431–444. [https://doi.org/10.1093/biomet/71.3.431](https://doi.org/10.1093/biomet/71.3.431)

<a id="ref-11"></a>11. Bretz, F., Pinheiro, J. C., & Branson, M. (2005). Combining multiple comparisons and modeling techniques in Dose‐Response studies. *Biometrics*, *61*(3), 738–748. [https://doi.org/10.1111/j.1541-0420.2005.00344.x](https://doi.org/10.1111/j.1541-0420.2005.00344.x)

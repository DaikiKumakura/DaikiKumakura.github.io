## 背景と目的

in vivo CAR-T は、T 細胞に CAR 遺伝子を運ぶベクターを患者に直接投与し、体内で CAR-T 細胞を作らせる治療である。アフェレーシス、体外での細胞製造、リンパ球除去化学療法が要らない。2025 年から 2026 年にかけて最初の臨床データが相次いで出たが、どれも 1 用量あたり数例の第 1 相用量漸増試験である。用量漸増試験の目的の一つは第 2 相の推奨用量を決めることだが、6 例の用量群で 6/6 が奏効したとき、その用量が「十分」かどうか、もっと上の用量で奏効率が上がるかどうかは、どこまで言えるのか。

本稿は、公表された in vivo CAR-T の数値を一次資料で確認し、その数値だけを使って三つの計算をした。各用量群の Clopper–Pearson の正確な 95% 信頼区間、6 例ずつの 2 用量群で奏効率の差を検出できる確率、用量について単調なベイズモデルで推奨用量がどこまで絞れるかである。

## 対象と確認範囲

候補にした 4 製品について、学会抄録・論文・企業発表の原文で用量別の数値を確かめた（表 1）。ニュース記事だけに出ている数値は使っていない。

表 1. 確認した一次資料と用量別データの有無

| Product (target, vector) | Primary source checked | Dose-level data | Used here |
| --- | --- | --- | --- |
| LB2501 (CD19/CD20, lentiviral) | Press release and EHA 2026 recap slides filed with the SEC; NCT07002112 ([1](#ref-1), [2](#ref-2)) | DL1 \(n = 6\) (4 at \(2 \times 10^{8}\) TU, 2 at \(5 \times 10^{8}\) TU), DL2 \(n = 6\) (\(1 \times 10^{9}\) TU) | ORR, CR, CRS, CAR-T expansion by dose |
| ESO-T01 (BCMA, lentiviral) | Nature Medicine phase 1 paper, abstract ([3](#ref-3)) | Single dose \(0.2 \times 10^{9}\) TU, \(n = 5\) | Confidence interval only |
| CT1182 (CD19/CD20, lentiviral) | Company press release via PR Newswire ([4](#ref-4)) | 6 patients pooled over \(1.2 \times 10^{8}\)–\(7.2 \times 10^{8}\) TU | Confidence interval only |
| KLN-1010 (BCMA, lentiviral) | Company press release (reprint); ASH 2025 abstract ([5](#ref-5), [6](#ref-6)) | 18 patients dosed; no responses by dose level | Not used |

注：ORR は objective response rate（奏効率）、CR は complete response（完全奏効）、CRS は cytokine release syndrome（サイトカイン放出症候群）、TU は transducing units（形質導入単位）、DL は dose level（用量レベル）。

用量別の奏効を確認できたのは LB2501 だけだった。Legend Biotech が米国証券取引委員会（SEC）に提出した EHA 2026 の要約スライド（抄録 LB5006 の発表内容）によると、2026 年 4 月 1 日の締め切りまでに 12 例が投与され、DL1 の 6 例のうち 4 例が \(2 \times 10^{8}\) TU、2 例が \(5 \times 10^{8}\) TU、DL2 の 6 例は全例 \(1 \times 10^{9}\) TU だった ([2](#ref-2))。奏効率は DL2 で 6/6、全体で 6/12 と書かれており ([1](#ref-1), [2](#ref-2))、投与例数を分母とするこの 2 つの ORR の差し引きで、DL1 は 0/6 とした。資料は反応評価可能例数を明記していないため、12 例全員が評価可能で、DL1 の 6 例と DL2 の 6 例に分かれるという前提を置いている。DL1 の内訳（\(2 \times 10^{8}\) TU で 0/4、\(5 \times 10^{8}\) TU で 0/2）もこの前提から決まる。予定されている DL3 は \(2 \times 10^{9}\)〜\(4 \times 10^{9}\) TU で、締め切り時点では投与されていない ([2](#ref-2))。CRS は DL1 で 33.3%（2/6）、DL2 で 100%（6/6）、すべてグレード 1〜2 だった。qPCR で CAR-T の増殖を認めたのは DL1 で 5/6、DL2 で 6/6 だった ([2](#ref-2))。スライドによると、追跡期間の中央値は DL2 で 2.3 か月（範囲 2.0〜4.5 か月）、全体で 4.0 か月（2.0〜7.9 か月）だった ([2](#ref-2))。

ESO-T01 は \(0.2 \times 10^{9}\) TU の 1 用量だけで、5 例中 4 例が奏効し、うち 3 例が厳格な完全奏効だった ([3](#ref-3))。試験は 2025 年に早期に中止され、以後の登録は行われなかった ([3](#ref-3))。CT1182 は 6 例中 3 例が CR、2 例が PR（部分奏効）だったが、\(1.2 \times 10^{8}\)〜\(7.2 \times 10^{8}\) TU の範囲をまとめた数値で、用量別の内訳はない。開始用量で CR が出たことだけが書かれている ([4](#ref-4))。KLN-1010 は 18 例に投与され、評価可能な全例で奏効したとされるが、用量別の内訳も評価可能例の数も発表にない ([5](#ref-5))。ASH 2025 の抄録は最初の 3 例の結果で、用量別の数値はない ([6](#ref-6))。そのため KLN-1010 は計算に使わなかった。用量の単位（TU/患者、IU/kg）とベクターが製品ごとに異なるので、製品をまたいだ用量の比較はしない。

## 方法

すべての割合に Clopper–Pearson の 95% 信頼区間を付けた。LB2501 の DL1 と DL2 の比較には Fisher の正確検定（両側）を使った。

用量差の検出力は、6 例ずつの 2 用量群に対して、低い用量の真の奏効率 $p_L$ と高い用量の真の奏効率 $p_H$ の組み合わせごとに、片側 5% の Fisher の正確検定が有意になる確率を、二項分布の全組み合わせを数え上げて求めた。

ベイズモデルは二つ使った。一つ目は対数用量についてのロジスティック型の \(E_{\max}\) モデルである。

$$
p(d)=\frac{p_{\max}}{1+\exp\{-b(\log_{10}d-\log_{10}\mathrm{ED}_{50})\}},\quad b>0 \tag{1}
$$

$d$ は TU 単位の用量、$p_{\max}$ は最大奏効率、$\mathrm{ED}_{50}$ は $p_{\max}$ の半分に達する用量、$b$ は傾きである。事前分布は $p_{\max}\sim\mathrm{Beta}(1,1)$、$\log_{10}\mathrm{ED}_{50}\sim N(9,1^2)$、$b\sim\mathrm{LogNormal}(\log 4, 0.75^2)$ とした。$b>0$ が単調性の仮定である。尤度は \(2 \times 10^{8}\) TU で 0/4、\(5 \times 10^{8}\) TU で 0/2、\(1 \times 10^{9}\) TU で 6/6 の二項分布の積で、事前分布から 200 万組を引いて尤度で重み付けした（乱数シード 20261206）。

推奨用量の候補を、\(2 \times 10^{8}\)、\(5 \times 10^{8}\)、\(1 \times 10^{9}\)、\(2 \times 10^{9}\)、\(3 \times 10^{9}\)、\(4 \times 10^{9}\) TU の格子の中で、奏効率が \(4 \times 10^{9}\) TU（DL3 の上限）での奏効率から 10 ポイント以内に入る最小の用量と定義し、各用量がそれに当たる事後確率を求めた。「全例奏効が続いた場合」として、DL3 の代表値 \(3 \times 10^{9}\) TU で 6/6 が奏効した仮想の 6 例を加えた計算もした。

二つ目は関数形を置かない単調モデルで、DL1（まとめて 0/6）、DL2（6/6）、DL3（未投与）の奏効率に $0\le p_1\le p_2\le p_3\le 1$ の一様な事前分布を置いた。事前分布の感度は、\(E_{\max}\) モデルで $\mathrm{ED}_{50}$ の事前 SD を 2 にした場合、傾きを $\mathrm{LogNormal}(\log 2, 1^2)$ にした場合、$\mathrm{ED}_{50}$ の事前中心を \(5 \times 10^{8}\) TU にした場合で確かめた。

## 6 例の用量群の信頼区間

LB2501 の奏効率は DL1 で 0/6（95% 信頼区間 0〜45.9%）、DL2 で 6/6（54.1〜100%）だった（図 1A）。DL2 の区間 54.1〜100% は、Legend のスライドが示した値と一致する ([2](#ref-2))。DL2 の CR は 5/6（35.9〜99.6%）だった。DL1 と DL2 の奏効の差は Fisher の正確検定で両側 \(p = 0.0022\) で、6 例ずつでも、奏効しない用量と奏効する用量の境目は検出できている。

一方、6/6 という結果は、真の奏効率が 54% でも 2.5% の確率で起きる。真の奏効率が 60% なら 4.7%、80% なら 26.2%、90% なら 53.1% である。6/6 は「奏効率が高い」ことの証拠にはなるが、80% と 95% を区別する力はない。ESO-T01 の 4/5（28.4〜99.5%）と CT1182 の 5/6（35.9〜99.6%）も、区間の幅は同程度に広い。

安全性も同じ事情にある。CRS は DL1 で 2/6（4.3〜77.7%）、DL2 で 6/6（54.1〜100%）で、用量とともに増えたように見えるが、Fisher の正確検定の両側 \(p\) は 0.061 だった。CAR-T の増殖は 5/6 対 6/6 で、\(p = 1.0\) である。プレスリリースは、増殖を認めた割合（DL2 で 100%〔6/6〕、DL1 で 83%〔5/6〕）を挙げて「用量依存的な増殖」と述べている ([1](#ref-1))。しかし発生率の差は上のとおり \(p = 1.0\) で、用量との関係を示す根拠になるのは、DL2 の最大 CAR-T コピー数の中央値（109,117.5 copies/µg DNA）が DL1（1,068.0）より大きいという量の差のほうである ([2](#ref-2))。

## 全例奏効が続くときの検出力

推奨用量を DL2 にするか DL3 にするかを決めるには、DL2 より上の用量で奏効率が上がるかどうかを知る必要がある。6 例ずつの 2 群を片側 5% の Fisher の正確検定で比べると、低い用量が 6/6 なら \(p\) 値は 1 で、どんな結果でも差は出ない。低い用量の奏効が 2/6 以下でないと、高い用量が 6/6 でも \(p < 0.05\) にならない（3/6 なら \(p = 0.091\)）。

真の奏効率を置いて検出力を数えると、80% 対 100% で 1.7%、70% 対 90% で 4.1%、60% 対 100% で 17.9%、50% 対 100% でも 34.4% だった（表 2）。DL2 の真の奏効率が 95% 信頼区間の下限の 54% でも、DL3 が 100% のときの検出力は 27.0% で、60% なら 17.9%、70% なら 7.0%、80% なら 1.7% に下がる。さらに、観測どおり DL2 が 6/6 なら片側 \(p\) は 1 で、DL3 の結果によらず差は検出できない。

表 2. 6 例ずつの 2 用量群で片側 5% の Fisher の正確検定が差を検出する確率

| True ORR, lower dose | True ORR, higher dose | Power |
| --- | --- | --- |
| 0.5 | 1.0 | 34.4% |
| 0.6 | 1.0 | 17.9% |
| 0.7 | 0.9 | 4.1% |
| 0.7 | 1.0 | 7.0% |
| 0.8 | 1.0 | 1.7% |
| 0.9 | 1.0 | 0.1% |

注：二項分布の全組み合わせを数え上げた厳密な値。

## ベイズ単調モデルで推奨用量はどこまで絞れるか

\(E_{\max}\) モデルの事後分布で、\(1 \times 10^{9}\) TU（DL2）の奏効率の中央値は 0.74（90% 信用区間 0.43〜0.94）、\(3 \times 10^{9}\) TU では 0.86（0.54〜0.98）だった（図 1B）。観測は 6/6 だが中央値が 0.74 にとどまるのは、\(5 \times 10^{8}\) TU で 0/2 だったことと単調な曲線の形のため、\(1 \times 10^{9}\) TU が曲線の立ち上がりの途中にある可能性が残るからである。

推奨用量の候補（\(4 \times 10^{9}\) TU の奏効率から 10 ポイント以内に入る最小の用量）の事後確率は、\(1 \times 10^{9}\) TU が 0.52、\(2 \times 10^{9}\) TU が 0.39、\(5 \times 10^{8}\) TU が 0.050、\(3 \times 10^{9}\) TU が 0.027、\(2 \times 10^{8}\) TU が 0.009 だった（表 3）。DL1 の用量はほぼ除外できたが、DL2 と DL3 の下限のどちらが十分かは五分五分に近い。\(1 \times 10^{9}\) TU の奏効率が 0.8 以上である事後確率は 0.35、\(3 \times 10^{9}\) TU の奏効率が \(1 \times 10^{9}\) TU より 10 ポイント以上高い事後確率は 0.41 だった。

表 3. 推奨用量の候補の事後確率（\(E_{\max}\) モデル）

| Dose (TU) | Observed DL1–DL2 | + hypothetical DL3 6/6 at \(3 \times 10^{9}\) TU |
| --- | --- | --- |
| \(2 \times 10^{8}\) | 0.009 | 0.001 |
| \(5 \times 10^{8}\) | 0.050 | 0.018 |
| \(1 \times 10^{9}\) | 0.52 | 0.54 |
| \(2 \times 10^{9}\) | 0.39 | 0.42 |
| \(3 \times 10^{9}\) | 0.027 | 0.016 |
| \(4 \times 10^{9}\) | <0.001 | <0.001 |

注：推奨用量の候補は、格子上で奏効率が \(4 \times 10^{9}\) TU での奏効率から 10 ポイント以内に入る最小の用量。

DL3 の 6 例も全例奏効したと仮定すると、\(1 \times 10^{9}\) TU の奏効率の中央値は 0.82（0.57〜0.97）、\(3 \times 10^{9}\) TU では 0.93（0.75〜0.99）に上がった。しかし推奨用量の候補の事後確率は \(1 \times 10^{9}\) TU で 0.54、\(2 \times 10^{9}\) TU で 0.42 とほとんど動かず、\(3 \times 10^{9}\) TU が \(1 \times 10^{9}\) TU より 10 ポイント以上高い事後確率は 0.43 だった（表 3）。全例奏効の用量群を一つ足しても、どちらの用量も 100% 近くで頭打ちになり、二つの用量の差についての情報はほとんど増えない。

関数形を置かない単調モデルでも結果は同じ向きだった。DL2 の奏効率の中央値は 0.80（90% 信用区間 0.53〜0.95）、DL3 は 0.92（0.69〜0.99）、DL3 が DL2 より 10 ポイント以上高い事後確率は 0.43 で、DL3 で 6/6 を加えても 0.45 だった。DL3 の奏効率の事後分布は、単調性の制約で DL2 より上に押し上げられているだけで、DL3 のデータがない段階では事前分布の形がそのまま出る。事前分布を変えた三通りの感度計算でも、\(1 \times 10^{9}\) TU が推奨用量の候補である事後確率は観測データで 0.49〜0.53、DL3 の 6/6 を加えて 0.54〜0.55 だった。推奨用量の候補の定義を \(4 \times 10^{9}\) TU から 5 ポイント以内に厳しくすると、観測データで \(1 \times 10^{9}\) TU が 0.34、\(2 \times 10^{9}\) TU が 0.50、DL3 の 6/6 を加えて 0.34 と 0.56 で、やはり二つの用量のあいだで決まらなかった。

![左は LB2501 の用量別の奏効率・CR・CRS・CAR-T 増殖と、ESO-T01 と CT1182 の奏効率の点推定と 95% 信頼区間。右は Emax モデルによる LB2501 の用量と奏効確率の事後中央値と 90% 帯で、観測データだけの場合と、3×10⁹ TU で 6/6 の仮想例を加えた場合。](shared/invivo-cart-six-patient-dose-cohorts/figures/figure1.png)

図 1. A：観測された割合と Clopper–Pearson の 95% 信頼区間。白丸は DL1、黒丸は DL2 と他製品。右端は件数。CT1182 は \(1.2 \times 10^{8}\)〜\(7.2 \times 10^{8}\) TU をまとめた値。B：LB2501 の \(E_{\max}\) モデルによる奏効確率の事後中央値（線）と 90% 信用帯（帯）。実線は観測データ（\(2 \times 10^{8}\) TU で 0/4、\(5 \times 10^{8}\) TU で 0/2、\(1 \times 10^{9}\) TU で 6/6、黒四角）、破線は \(3 \times 10^{9}\) TU で 6/6 の仮想の 6 例（白菱形）を加えた場合。\(E_{\max}\) モデルは DL1 の 2 用量を分けて扱う（単調モデルは DL1 をまとめて 0/6 とした）。曲線は格子の上限の \(4 \times 10^{9}\) TU までで、\(1 \times 10^{9}\) TU より上はデータのない範囲への外挿である。灰色は予定されている DL3 の範囲。

## 考察

6 例の用量群が答えられるのは、「この用量で奏効がほとんどないか、かなりあるか」という問いである。LB2501 の DL1 の 0/6 と DL2 の 6/6 は、この意味で明確な違いを示した。答えられないのは、奏効率がすでに高い用量の間で、上の用量がさらに良いかどうかである。全例奏効の群は信頼区間の下限が 54% にとどまり、二群比較では差を出す余地がない。ベイズモデルで単調性を仮定しても、全例奏効の群を足すたびに上の用量も下の用量も 100% 近くに引き寄せられるだけで、推奨用量は DL2 と DL3 の下限のあいだで決まらなかった。

推奨用量を絞るために効くのは、奏効の有無より情報の多い指標である。LB2501 の DL1 では 5/6 で CAR-T が増殖したのに奏効はなかった ([2](#ref-2))。増殖の大きさ（最大コピー数）、腫瘍の縮小率、奏効の持続期間を用量に対して連続量のまま解析すれば、奏効率が頭打ちになった後でも用量間の違いを測れる可能性がある。安全性の側では、CRS が DL1 の 2/6 から DL2 の 6/6 に増えており（全例グレード 1〜2）、上の用量を選ぶ理由が奏効で示せない以上、CRS の頻度と重さが用量選択の比重を占めることになる。

製品をまたぐ比較は、本稿ではしていない。ESO-T01 は \(0.2 \times 10^{9}\) TU、CT1182 は \(1.2 \times 10^{8}\) TU から CR を出しており、LB2501 の DL1（\(2 \times 10^{8}\)〜\(5 \times 10^{8}\) TU）で奏効がなかったことと数字だけを並べると矛盾して見える。しかしベクターの外被、標的、疾患、TU の定量法が違い、TU の数値は製品間で同じ尺度ではない。

## 限界

数値はすべて企業の発表資料、学会発表の要約スライド、論文の抄録から取った。LB2501 の EHA 抄録の本文と ESO-T01 の論文の本文は読めていない。LB2501 の DL1 の奏効数は、全体と DL2 の数値からの差し引きで求め、反応評価可能例数が資料に明記されていないため、投与 12 例全員が評価可能と仮定した。データ締め切りは 2026 年 4 月 1 日で、DL2 の追跡は約 2 か月と短く、奏効の持続は評価していない。ベイズモデルの結論は、推奨用量の候補の定義（DL3 上限から 10 ポイント以内）と、\(3 \times 10^{9}\) TU を DL3 の代表値とした仮定に依存する。事前分布の感度は三通りしか調べていない。用量群は順に登録された 3+3 デザイン（バックフィルあり）で、患者背景は群間で異なる（例えば DL2 は DL1 より腫瘍量の中央値が大きい ([2](#ref-2))）。

## 結論

LB2501 の 6 例ずつの用量群は、0/6 と 6/6 の境目を明確に示したが、6/6 の DL2 の真の奏効率は 54〜100% のどこにあってもおかしくない。DL2 が全例奏効した時点で、DL3 との奏効率の差は 6 例の群では検出できず（片側 \(p\) は常に 1）、DL2 の真の奏効率を 60〜80% と置いても検出力は 2〜18% にとどまる。DL3 でも 6/6 が続いた場合、単調なベイズモデルでも \(1 \times 10^{9}\) TU が推奨用量の候補である事後確率は 0.54 にとどまった。奏効率だけでは推奨用量は絞れず、用量の選択は CAR-T の増殖量や腫瘍縮小などの連続量と、CRS の頻度に頼ることになる。

## データとコードの公開状況

入力は表 1 の一次資料の数値で、コード中に記載した。`stats.py` が信頼区間、Fisher の正確検定、検出力、ベイズモデルを計算して `stats.json` を出力し、`figures.py` が図 1 を作る。Python 3.12.4、numpy 2.2.6、scipy 1.14.0、matplotlib 3.9.1 を使った。乱数シードは 20261206。コード、計算結果、実行手順は[配布アーカイブ](shared/invivo-cart-six-patient-dose-cohorts/invivo-cart-six-patient-dose-cohorts-companion.zip)に含めた。

## 参照

1. <a id="ref-1"></a>Legend Biotech Corporation. (2026, June 15). *Legend Biotech establishes clinical proof-of-concept for LB2501, a potential first-in-class in vivo CD19/CD20 dual-targeting CAR-T, in relapsed/refractory B-cell non-Hodgkin lymphoma* [Press release]. Form 6-K, Exhibit 99.1, U.S. Securities and Exchange Commission. https://www.sec.gov/Archives/edgar/data/1801198/000117184326004120/exh_991.htm (Form 6-K filed 2026-06-15, accession no. 0001171843-26-004120)
2. <a id="ref-2"></a>Legend Biotech Corporation. (2026, June 15). *EHA 2026 recap* [Presentation slides]. Form 6-K, Exhibit 99.2, U.S. Securities and Exchange Commission. https://www.sec.gov/Archives/edgar/data/1801198/000117184326004120/exh_992.htm (Form 6-K filed 2026-06-15, accession no. 0001171843-26-004120)
3. <a id="ref-3"></a>An, N., Wang, D., Zhang, P., Zhang, J., Parone, P., Hu, J., Bao, Y., Xu, L., Ruan, H., Wan, Y., Wen, X., Gao, Y., & Li, C. (2026). In vivo generation of anti-BCMA CAR-T cells in relapsed or refractory multiple myeloma: A phase 1 study. *Nature Medicine*, *32*(4), 1257–1266. https://doi.org/10.1038/s41591-026-04244-6
4. <a id="ref-4"></a>CARsgen Therapeutics. (2026, November 22). *CARsgen presents first clinical data on its in vivo CAR-T product candidate CT1182* [Press release]. PR Newswire. https://www.prnewswire.com/news-releases/carsgen-presents-first-clinical-data-on-its-in-vivo-car-t-product-candidate-ct1182-302947651.html
5. <a id="ref-5"></a>Kelonia Therapeutics. (2026, June 1). *Kelonia Therapeutics presents updated first-in-human data from phase 1 inMMyCAR study of KLN-1010 in vivo BCMA CAR-T therapy at the 2026 American Society of Clinical Oncology (ASCO) Annual Meeting* [Press release]. Business Wire; text checked on the BioSpace reprint, as the Business Wire page could not be retrieved. Date is that of the BioSpace reprint. https://www.biospace.com/press-releases/kelonia-therapeutics-presents-updated-first-in-human-data-from-phase-1-inmmycar-study-of-kln-1010-in-vivo-bcma-car-t-therapy-at-the-2026-american-society-of-clinical-oncology-asco-annual-meeting
6. <a id="ref-6"></a>Harrison, S., Ho, P. J., Lim, S.-L., Talam, S., Pahl, H., Dingar, D., Currence, S., Quigley, T., & Spencer, A. (2025). Minimal residual disease (MRD)-negative outcomes following a novel, in vivo gene therapy generating anti–B-cell maturation antigen (BCMA) chimeric antigen receptor (CAR)-T cells in patients with relapsed and refractory multiple myeloma (RRMM): Preliminary results from inMMyCAR, the first-in-human phase 1 study of KLN-1010 [Abstract LBA-1]. *Blood*, *146*(Suppl. 2), Article LBA-1. https://doi.org/10.1182/blood-2025-LBA-1

メソテリン（MSLN）を標的とするT-cell engager（TCE）は、細胞表面の標的だけでなく培地中の可溶性MSLNにも出会う。標的細胞の性質を変えなくても、可溶性抗原の量が違えば、同じ濃度で得られる反応が変わる可能性がある。

公開されたH226細胞の実験を使い、可溶性MSLNが0・50 ng/mLのデータだけでモデルを推定し、500 ng/mLの濃度反応曲線を予測した。2分子とも、可溶性抗原を無視するモデルより誤差は小さくなった。ただし、500 ng/mLでの\(\mathrm{EC}_{50}\)は実測曲線への記述的な当てはめより高く予測され、とくに一方の分子では差が残った。

[English version](tce-soluble-msln-en.html)

## 可溶性抗原が多い条件を予測する

**QOI：可溶性MSLNが0・50 ng/mLの反応から、500 ng/mLでのTCE濃度反応を予測できるか。**

**COU：同じ非臨床実験系で、可溶性抗原を無視した濃度設定がどの程度外れるかを調べる。患者の血中値から投与量やレジメンを決める用途には使わない。**

Snellらは、MSLNに対して二価のNM28-2746と、一価のNM28-1872を比較している。今回の対象は[原著のFigure 4a](https://pmc.ncbi.nlm.nih.gov/articles/PMC10339761/#f0004)のH226だけである。同じ図にあるC86細胞の値は使わず、抗原発現量による細胞の選別も解析しない。可溶性抗原が曲線を右へずらすこと自体は、原著ですでに示されている。ここで検証するのは、低い2条件から高い未使用条件への予測である ([1](#ref-1))。

| Item | Conditions used |
| --- | --- |
| Target cells | H226 |
| Molecules | NM28-2746 and NM28-1872 |
| Co-culture | Human PBMCs; E:T 30:1 |
| Measurement | LDH cytotoxicity at 40 hours |
| TCE concentrations | Untreated plus ten concentrations; fivefold dilutions from 50 nM |
| Soluble MSLN used for fitting | 0 and 50 ng/mL |
| Prediction target | All concentrations at 500 ng/mL |

## 原図の観測点だけを読む

2分子×3条件×11点で、平均観測点66点を数値化した。各分子で推定に22点、予測評価に11点を使う。濃度は実験法の希釈系列から設定し、縦軸は画像のピクセルと0・100%の目盛りから換算した。原図の滑らかな当てはめ曲線を観測データとして読み取ってはいない ([1](#ref-1))。

[原著のFigure 4a](https://pmc.ncbi.nlm.nih.gov/articles/PMC10339761/#f0004)は、少なくとも2実験のうち代表的な1実験の平均とSDを示す。各条件の元の反復数は明記されていない。今回使う66点は独立したドナー66人のデータではなく、図の平均値である。[原著のFigure 4b](https://pmc.ncbi.nlm.nih.gov/articles/PMC10339761/#f0004)の\(\mathrm{EC}_{50}\)は複数実験をまとめた値なので、4aの個別曲線への当てはまりと同一視しない。

未処置点は推定と誤差計算に含めた。対数軸の図では0を表示できないため描画のみ省いている。わずかに負になる読み取り値も0へ切り詰めず保存した。

## \(\mathrm{EC}_{50}\)だけが可溶性抗原で動くモデル

TCE濃度を \(C\) nM、可溶性MSLNを \(S\) ng/mLとして、反応を次式で表す。

\[
E(C,S)=b+E_{\max}\frac{C^h}{EC_{50}(S)^h+C^h}
\]

\[
EC_{50}(S)=EC_{50}(0)\left(1+\frac{S}{K_{\mathrm{app}}}\right)
\]

\(b\) は基線、\(E_{\max}\) は基線からの反応幅、\(h\) はHill係数である。\(\mathrm{EC}_{50}\)はこの反応幅の半分に達する濃度で、絶対的な50%の細胞傷害の濃度とは区別する。\(K_{\mathrm{app}}\) はこの実験の曲線のずれを記述するng/mL単位の経験的な係数で、結合実験で得たKDではない。可溶性抗原が基線・最大反応・Hill係数を変えず、\(\mathrm{EC}_{50}\)だけを変えると仮定している。

比較対象は、\(EC_{50}\)を可溶性抗原に関係なく共通とするモデルとした。どちらも0・50 ng/mLだけを等しい重みの最小二乗で推定する。500 ng/mLの値は、係数推定にも開始値の選択にも使わない。図をすでに閲覧できる後ろ向きの条件除外評価であり、前向きに盲検化した実験ではない。

## 500 ng/mLの曲線はどこまで合うか

![低い2条件で推定した曲線と500 ng/mLへの予測](shared/tce-soluble-msln/figures/soluble-antigen-forecast.svg)

**図1．** 点はH226の観測平均。緑は可溶性抗原による\(\mathrm{EC}_{50}\)の移動、橙は移動を含まないモデル。右列の500 ng/mLでは、点を使って線を引き直していない。

| Molecule | Model | Training-condition RMSE | Prediction RMSE at 500 ng/mL |
| --- | --- | ---: | ---: |
| NM28-2746 | No antigen-dependent shift | 8.16 | 23.74 |
| NM28-2746 | \(\mathrm{EC}_{50}\) shift | 3.01 | 4.77 |
| NM28-1872 | No antigen-dependent shift | 10.39 | 24.30 |
| NM28-1872 | \(\mathrm{EC}_{50}\) shift | 2.31 | 5.96 |

二乗平均平方根誤差（RMSE）は細胞傷害率のパーセントポイントで表す。基線と上限だけを平均的に合わせるより、可溶性MSLNによる濃度のずれを入れる方が、未使用条件の曲線を小さい誤差で予測した。

| Molecule | \(\mathrm{EC}_{50}(0)\) | Hill coefficient | Kapp | Predicted \(\mathrm{EC}_{50}(500)\) |
| --- | ---: | ---: | ---: | ---: |
| NM28-2746 | 0.001033 nM | 0.980 | 11.54 ng/mL | 0.04581 nM |
| NM28-1872 | 0.07296 nM | 1.683 | 8.32 ng/mL | 4.458 nM |

この表は0・50 ng/mLから推定したモデルの値である。同じKappの式で記述できたことから、同じ結合機構や臨床での競合を証明したとは言えない。

## 予測された\(\mathrm{EC}_{50}\)にはずれが残る

予測の後に、各条件の観測曲線へ独立にHill式を当てはめ、診断用の\(\mathrm{EC}_{50}\)を求めた。この当てはめは500 ng/mLの予測には戻していない。

![予測したEC50と条件ごとの記述的当てはめ](shared/tce-soluble-msln/figures/potency-extrapolation.svg)

| Molecule | Predicted \(\mathrm{EC}_{50}\) at 500 ng/mL | Descriptive fit at that condition |
| --- | ---: | ---: |
| NM28-2746 | 45.81 pM | 35.46 pM |
| NM28-1872 | 4,458 pM | 2,583 pM |

曲線全体のRMSEが小さくなっても、必要濃度の中心を完全には再現していない。とくにNM28-1872では、共通Hill係数と\(\mathrm{EC}_{50}\)の単純な移動だけでは500 ng/mLの形を十分説明できなかった。濃度設定に使うとき、曲線全体の誤差と、設定しようとする反応域の位置は分けて評価する必要がある。

## 読み取り幅を変えても比較は変わるか

各点の縦位置を±1.5ピクセルの一様分布で動かし、再推定と予測を100回繰り返した。軸の較正は固定している。

| Molecule | Prediction RMSE range without shift | Prediction RMSE range with \(\mathrm{EC}_{50}\) shift |
| --- | ---: | ---: |
| NM28-2746 | 22.73–24.44 | 3.81–5.76 |
| NM28-1872 | 23.25–25.40 | 5.30–6.91 |

この読み取り感度では、可溶性抗原を含むモデルの誤差は小さいままだった。ただし、この幅は生物学的な信頼区間ではない。原著のSD、実験間・ドナー間のばらつき、軸の較正誤差は再現していない。仮想患者の分布にも使わない。

今回のデータでは、細胞と培養条件を固定しても、可溶性MSLNを無視すると高い抗原条件の反応予測が外れた。一方、0・50 ng/mLからの単純な外挿も、分子によって\(\mathrm{EC}_{50}\)を高く見積もる。可溶性抗原の量を入れることと、その係数を別の実験系や患者へ移すことは異なる。この解析が支持するのは、H226のこの40時間アッセイ内での条件間予測までである。

## データとコードの公開状況

再実行コードには原図の取得先・ハッシュ、観測点のピクセル座標、濃度系列、推定・予測・読み取り感度分析を含む。図は公開観測値から新しく描いたもので、原図の転載ではない。本文の数値は`outputs/results.json`、条件別予測と全感度計算は`outputs/tables/`に保存した。

[解析コードと集計出力](shared/tce-soluble-msln/tce-soluble-msln-analysis.zip)

## 参照

1. <span id="ref-1"></span>Snell, D., Gunde, T., Warmuth, S., Chatterjee, B., Brock, M., Hess, C., Johansson, M., Simonin, A., Spiga, F. M., Weinert, C., Kirk, N., Bassler, N., Campos Carrascosa, L., Flückiger, N., Heiz, R., Wagen, S., Giezendanner, N., Alberti, A., Yaman, Y., . . . Urech, D. (2023). An engineered T-cell engager with selectivity for high mesothelin-expressing cells and activity in the presence of soluble mesothelin. *OncoImmunology*, *12*(1), Article 2233401. [https://doi.org/10.1080/2162402X.2023.2233401](https://doi.org/10.1080/2162402X.2023.2233401) Original source: CC BY-NC 4.0. Changes: experimental mean-marker digitization, model fitting, withheld-condition prediction, reading sensitivity and new figures.

## Cite this article

Kumakura D. Predicting a soluble-mesothelin condition withheld from T-cell engager model fitting. Personal research article. 2026. Retrospective reanalysis of public aggregate experimental data.

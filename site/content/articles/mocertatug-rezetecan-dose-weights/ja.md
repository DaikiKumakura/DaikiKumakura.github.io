## 背景と目的

モセルタツグ・レゼテカン（mocertatug rezetecan、Mo-Rez、開発コード GSK5733584）は、B7-H4 を標的とする抗体薬物複合体（ADC）で、トポイソメラーゼ I 阻害薬を搭載している。第 1 相の BEHOLD-1 試験の第 1b 相では、プラチナ抵抗性卵巣がん（PROC）の患者を 2.8、4.8、5.8 mg/kg（3 週ごと）の 3 用量に無作為に割り付けた。2026 年の欧州臨床腫瘍学会（ESMO）で報告された更新解析（データ締め切り 2026 年 6 月 30 日）では、確定奏効率（ORR）は 36%、57%、62% で、5.8 mg/kg が拡大部分の推奨用量とされた ([1](#ref-1))。同じ発表の報道によると、Grade 3 以上の治療関連有害事象（TRAE）は 22%、49%、71% だった ([2](#ref-2))。

奏効率は用量とともに上がるが、上がり方は 4.8 mg/kg から先で小さくなる。毒性は用量段階ごとにほぼ同じ幅（27 ポイント、22 ポイント）で増え、用量 1 mg/kg あたりではむしろ増え方が大きくなる。最良の用量は、奏効一つと重い毒性一つをどう交換するかで変わる。本稿は、その交換の重みをどこまで変えると選ぶ用量が入れ替わるかを計算し、さらに各群 45 例前後という標本の大きさで、その答えがどれだけ揺れるかを調べた。

同じ B7-H4 を標的とする ADC について、本サイトには AZD8205 と PARP1 阻害薬の投与順序を前臨床の実験計画から識別できるかを扱った記事がある。そちらは別の薬の前臨床の問いで、本稿は臨床の無作為化用量比較の数値から用量の選択を扱う。

## 方法

### データ

主な入力は ESMO 2026 の抄録 LBA41 である ([1](#ref-1))。奏効は無作為化された患者（2.8 mg/kg 45 例、4.8 mg/kg 46 例、5.8 mg/kg 45 例）の確定奏効数 16、26、28 例を使った。Grade 3 以上の TRAE について、抄録が示すのは全用量の 64/135 例と 5.8 mg/kg の 32/45 例だけである。残る 32/90 例の 2.8 mg/kg と 4.8 mg/kg への配分は、安全性解析対象が各用量 45 例で、22% と 49% だったとする報道に従い ([2](#ref-2))、10/45 例と 22/45 例とした。この配分の合計は抄録の 64 例と一致するが、配分そのものは抄録で確かめていない。

### 効用と切り替わりの重み

用量 $d$ の効用を、奏効率 $p_d$ と Grade 3 以上の TRAE の割合 $q_d$ から次のように定めた。

$$
U_d(w) = p_d - w\,q_d \tag{1}
$$

$w$ は、Grade 3 以上の TRAE 一つを奏効いくつ分の損失とみなすかを表す無次元の重みである。$w=0$ なら奏効だけで選び、$w=1$ なら重い毒性一つと奏効一つを同じ重さで扱う。二つの用量 $i<j$ の効用が等しくなる重みは $w_{ij}=(p_j-p_i)/(q_j-q_i)$ で、これより小さい $w$ では高い用量が、大きい $w$ では低い用量が選ばれる。この境界の重みは差の比なので、分母の毒性の差が 0 に近い標本では極端な値をとる。

### 標本変動

奏効と毒性の割合は Clopper–Pearson の正確な 95% 信頼区間で示した。標本変動を入れるため、用量と指標ごとに一様事前分布の下での事後分布 \(\mathrm{Beta}(1 + x,\ 1 + n - x)\) から 20 万組を引き（乱数シード 20261206）、$w$ を 0 から 1.5 まで 0.01 刻みで動かして、式 (1) の効用が最大になる用量の割合を数えた。これを「その用量が選ばれる確率」と呼ぶ。同じ患者の奏効と毒性の相関は公表されていないので、二つの指標と 3 群を独立に扱った。境界の重みの事後分布は、その 2 用量で高い用量の毒性が多い標本（4.8 対 5.8 mg/kg で 98.3%、2.8 対 4.8 mg/kg で 99.6%）に限って比を計算し、その分位点で示した。比の分布は裾が重いので、95% 区間は広がりの目安として扱う。

## 結果

### 用量ごとの奏効と毒性

表 1. 用量ごとの確定奏効率と Grade 3 以上の TRAE（データ締め切り 2026 年 6 月 30 日）

| Dose (mg/kg Q3W) | Confirmed ORR, n/N (%) [exact 95% CI] | Grade ≥3 TRAE, n/N (%) [exact 95% CI] |
| --- | --- | --- |
| 2.8 | 16/45 (35.6) [21.9, 51.2] | 10/45 (22.2) [11.2, 37.1] |
| 4.8 | 26/46 (56.5) [41.1, 71.1] | 22/45 (48.9) [33.7, 64.2] |
| 5.8 | 28/45 (62.2) [46.5, 76.2] | 32/45 (71.1) [55.7, 83.6] |

注：ORR は確定奏効率（治験担当医の RECIST 1.1 判定）、TRAE は治療関連有害事象、Q3W は 3 週ごと。2.8 と 4.8 mg/kg の TRAE の例数は、抄録の合計と報道の割合から求めた。安全性解析対象を各用量 45 例とした点も、5.8 mg/kg 以外は報道に依存する。

奏効率の正確な信頼区間は、抄録が示した区間と小数第 1 位まで一致した ([1](#ref-1))。4.8 mg/kg から 5.8 mg/kg への上積みは奏効率 5.7 ポイントで、Grade 3 以上の TRAE は 22.2 ポイント増えた。2.8 mg/kg から 4.8 mg/kg では、奏効率 21.0 ポイントに対して TRAE 26.7 ポイントだった（表 1、図 1 の左）。

### 重みで切り替わる用量

点推定値では、5.8 mg/kg が最良になるのは $w<0.26$ の場合に限られる。$0.26<w<0.79$ では 4.8 mg/kg、$w>0.79$ では 2.8 mg/kg が最良になる（2.8 mg/kg と 5.8 mg/kg だけを比べた場合の境界は 0.55）。5.8 mg/kg を選ぶことは、重い毒性一つを奏効 0.26 個分より軽く見ることに相当する。言い換えると、4.8 mg/kg から 5.8 mg/kg に上げて奏効が一つ増えるごとに、Grade 3 以上の TRAE が約 3.9 件増える（22.2/5.7）。

### 標本変動を入れた選択の確率

表 2. 重み \(w\) ごとに各用量が選ばれる確率

| \(w\) | 2.8 mg/kg | 4.8 mg/kg | 5.8 mg/kg |
| --- | --- | --- | --- |
| 0 | 0.001 | 0.29 | 0.71 |
| 0.1 | 0.006 | 0.37 | 0.63 |
| 0.25 | 0.03 | 0.48 | 0.49 |
| 0.5 | 0.17 | 0.57 | 0.26 |
| 0.75 | 0.42 | 0.49 | 0.09 |
| 1.0 | 0.64 | 0.34 | 0.02 |

注：各用量・各指標の Beta 事後分布から 20 万組を引き、式 (1) の効用が最大の用量の割合を数えた。

毒性を全く考えない $w=0$ でも、5.8 mg/kg が選ばれる確率は 0.71 にとどまった。これは 5.8 mg/kg の奏効率が 4.8 mg/kg より高い事後確率（0.71）とほぼ同じ値で、$w=0$ では 2.8 mg/kg がほとんど選ばれないためである。奏効率だけで見ても 2 用量の順位は確定していない。5.8 mg/kg が最も選ばれやすいのは $w$ が約 0.25 以下の範囲で（$w=0.25$ では 0.49 対 0.48 でほぼ同じ）、0.26〜0.79 では 4.8 mg/kg が最も選ばれやすかった。ただし 4.8 mg/kg の選ばれる確率は最大でも 0.57（$w=0.49$）で、どの重みでも一つの用量に確率が集中しなかった（表 2、図 1 の右）。

4.8 mg/kg と 5.8 mg/kg が入れ替わる重みそのものの不確実性も大きい。毒性が増える標本に限って事後分布から求めた境界の重みの中央値は 0.25、95% 区間は −0.94〜2.42 だった（負の値は、その標本で 5.8 mg/kg の奏効率が 4.8 mg/kg より低いことを表す）。2.8 mg/kg と 4.8 mg/kg の境界は中央値 0.79、95% 区間 0.01〜3.18 だった。

![左は 3 用量の Grade 3 以上の治療関連有害事象の割合（横軸）と確定奏効率（縦軸）を正確な 95% 信頼区間付きで示し、右は重み w を 0 から 1.5 まで動かしたときに各用量が選ばれる確率を線種で区別して示した。](shared/mocertatug-rezetecan-dose-weights/figures/figure1.png)

図 1. 左：用量ごとの Grade 3 以上の治療関連有害事象（TRAE）の割合と確定奏効率（ORR）（点推定値と Clopper–Pearson の正確な 95% 信頼区間。黒丸 2.8 mg/kg、白四角 4.8 mg/kg、黒三角 5.8 mg/kg）。2.8・4.8 mg/kg の TRAE の例数は抄録の合計と報道の割合から配分した値で、横の誤差棒を破線で示した。右：重み \(w\) に対して各用量が式 (1) の効用（\(\mathrm{ORR} - w \times \text{Grade 3 以上の TRAE}\)）を最大にする確率（点線 2.8 mg/kg、破線 4.8 mg/kg、実線 5.8 mg/kg）。灰色の縦線は点推定値で用量が切り替わる \(w\)（0.26 と 0.79）。入力はデータ締め切り 2026 年 6 月 30 日の値 ([1](#ref-1), [2](#ref-2))。

### 以前のデータ締め切りとの比較

2025 年 11 月 12 日締め切りの解析では、18 週以上の追跡がある 103 例で確定奏効率は 11/35、18/34、21/34 例だった ([3](#ref-3))。報道された Grade 3 以上の TRAE の割合 19%、42%、64% ([4](#ref-4)) を組み合わせると（分母が報告されていないので点推定値だけ）、境界の重みは 4.8 対 5.8 mg/kg で 0.40、2.8 対 4.8 mg/kg で 0.94 だった。追跡が延びて毒性の割合が増えた分だけ、5.8 mg/kg を選べる重みの範囲は 0.40 未満から 0.26 未満へ狭まった。

## 考察

奏効率と Grade 3 以上の TRAE の 2 指標だけで評価するなら、5.8 mg/kg が最良になるのは、奏効率の差が実在し、重い毒性を奏効の 4 分の 1 程度より軽く見る場合に限られる。奏効率の差は 5.7 ポイントで、5.8 mg/kg の方が高い事後確率は 0.71 にとどまり、差の実在も確定しない。試験の主要評価項目は確定奏効率で ([1](#ref-1))、用量の選択は奏効率を重く見る判断と整合する。

ただし、式 (1) の効用は奏効と毒性しか含まない。抄録は 5.8 mg/kg で奏効期間の中央値 12.2 か月、無増悪生存期間（PFS）の中央値 11.1 か月を報告しており、4.8 mg/kg の 6.9 か月と 8.3 か月より長かった ([1](#ref-1))。奏効率の差が小さくても、持続性の差を効用に入れれば 5.8 mg/kg を選べる重みの範囲は広がりうる。反対に、報道によると TRAE による減量は 5.8 mg/kg で 47%、4.8 mg/kg で 16% だった一方、TRAE による中止は 2%（1 例）と 7%（3 例）だった ([2](#ref-2))。5.8 mg/kg の患者の約半数は途中から低い用量で治療されており、「5.8 mg/kg 群」の成績は減量を含む方針の成績である。以前の締め切りの PROC で最も多い Grade 3 以上の有害事象は好中球減少（27%）で ([3](#ref-3))、Grade 3 以上を一律に数える指標は、毒性の重さの違いを区別しない。どちらも式 (1) の重みを一つの数で表す限界であり、本稿の数値は「奏効率と Grade 3 以上の TRAE だけで見るなら」という条件付きの答えである。

第 3 相の用量の記述は、資料の時点で異なる。110RO の抄録は、PROC と子宮内膜がんの両方の第 3 相試験で 5.8 mg/kg を評価するとしている ([3](#ref-3))。2026 年 11 月の報道も、5.8 mg/kg が PROC と子宮内膜がんにわたる五つの国際第 3 相プログラムに選ばれたと書いている ([2](#ref-2))。一方、2026 年 6 月の報道は、5.8 mg/kg を PROC、4.8 mg/kg を子宮内膜がんに選んだと書いている ([4](#ref-4))。子宮内膜がんの第 1b 相は 2.8 と 4.8 mg/kg だけを比べており ([3](#ref-3))、5.8 mg/kg の無作為化データはない。本稿の計算は PROC だけを対象にしている。

## 限界

本稿は学会抄録と報道の要約値だけを使い、患者ごとのデータを使っていない。2.8 と 4.8 mg/kg の Grade 3 以上の TRAE の例数は報道の割合に依存する。残る 32 例の配分を 9 例と 23 例に変えると境界の重みは 0.29 と 0.67、11 例と 21 例に変えると 0.23 と 0.94 になる（4.8 対 5.8 mg/kg、2.8 対 4.8 mg/kg の順）。奏効の解析対象（無作為化例）と毒性の解析対象（投与例）は 4.8 mg/kg で 1 例異なる。奏効と毒性を独立に扱ったが、同じ患者で奏効と毒性がどう重なるかは公表されておらず、相関があれば選ばれる確率は変わる。一様事前分布と線形の効用は一つの選択である。用量と反応に単調性の制約を課していないため、標本によっては 5.8 mg/kg の奏効率が 4.8 mg/kg を下回り、境界の重みが負になる。

## 結論

BEHOLD-1 の PROC で、点推定値の上では、Grade 3 以上の TRAE 一つを奏効 0.26 個分より重く見ると最良の用量は 5.8 mg/kg から 4.8 mg/kg へ、0.79 個分より重く見ると 2.8 mg/kg へ入れ替わる。各群 45 例前後の標本変動を入れると、奏効だけで選んでも 5.8 mg/kg が選ばれる確率は 0.71 で、4.8 mg/kg との境界の重みの 95% 区間は −0.94〜2.42 と広い。奏効率と重い毒性の割合だけでは 4.8 mg/kg と 5.8 mg/kg を区別できず、5.8 mg/kg の選択は奏効の持続性など、この二つ以外の情報への依存が大きい。

## データとコードの公開状況

入力は抄録と報道の数値で、出典とともにコード中に記載した。`utility.py` が正確な信頼区間、境界の重み、選ばれる確率を計算して `utility.json` を出力し、`figures.py` が図 1 を作る。Python 3.12、numpy、scipy、matplotlib を使った。乱数シードは 20261206。コード、計算結果、実行手順は[配布アーカイブ](shared/mocertatug-rezetecan-dose-weights/mocertatug-rezetecan-dose-weights-companion.zip)に含めた。

## 参照

1. <a id="ref-1"></a>Salutari, V., Lheureux, S., Lim, M. C., Ray-Coquard, I. L., Van Dongen, M. G., McKean, W. B., Lee, J.-Y., Moreno Garcia, V., Miller, R. E., Van Gorp, T., Frenel, J.-S., Ang, J. E., Liu Burström, L. L., Jalkanen, K., Shah, S. D., Bakirtzi, E., Zildjian, S., Kaisermann, M. C., & Oaknin, A. (2026). LBA41 Mocertatug rezetecan (Mo-Rez) in patients with platinum-resistant ovarian cancer (PROC): Updated results with longer follow-up from the global BEHOLD-1 study [Abstract]. *Annals of Oncology*, *37*, S2498–S2499. [https://doi.org/10.1016/j.annonc.2026.10.034](https://doi.org/10.1016/j.annonc.2026.10.034)
2. <a id="ref-2"></a>OncLive Staff. (2026, November 10). *Longer follow-up of BEHOLD-1 shows durable responses with Mo-Rez in platinum-resistant ovarian cancer*. OncLive. [https://www.onclive.com/view/longer-follow-up-of-behold-1-shows-durable-responses-with-mo-rez-in-platinum-resistant-ovarian](https://www.onclive.com/view/longer-follow-up-of-behold-1-shows-durable-responses-with-mo-rez-in-platinum-resistant-ovarian)
3. <a id="ref-3"></a>Ray-Coquard, I. L., McKean, W. B., Dongen, M. V., Lee, J.-Y., Moreno Garcia, V., Salutari, V., Bedard, P. L., Boni, V., Miller, R., Lee, J.-W., Lim, M. C., Frenel, J.-S., Shah, S. D., Gonzalez Carreras, F. J., Riccio, A., Zildjian, S., Kaisermann, M. C., Veneris, J., Lheureux, S., & Oaknin, A. (2026). 110RO Mocertatug rezetecan (Mo-Rez), a B7-H4-targeted antibody–drug conjugate (ADC), in platinum-resistant ovarian cancer (PROC) and endometrial cancer (EC): Additional data from BEHOLD-1 study [Abstract]. *ESMO Open*, *11*, Article 108157. [https://doi.org/10.1016/j.esmoop.2026.108157](https://doi.org/10.1016/j.esmoop.2026.108157)
4. <a id="ref-4"></a>Flaherty, C. (2026, June 17). *Mocertatug rezetecan drives rapid, deep responses in platinum-resistant ovarian and recurrent/advanced endometrial cancer*. OncLive. [https://www.onclive.com/view/mocertatug-rezetecan-drives-rapid-deep-responses-in-platinum-resistant-ovarian-and-recurrent-advanced-endometrial-cancer](https://www.onclive.com/view/mocertatug-rezetecan-drives-rapid-deep-responses-in-platinum-resistant-ovarian-and-recurrent-advanced-endometrial-cancer)

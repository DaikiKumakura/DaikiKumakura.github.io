T-cell engager（TCE）のCD3結合を弱くすると、サイトカインを減らしながら細胞傷害シグナルを保てる場合がある。ただし、弱い分子ほどサイトカインが少ないだけなら、候補を選ぶ理由にならない。

FOLR1・CEACAM5を標的とする公開実験から、濃度ごとの活性指標とTNFαを読み取った。活性指標にはT細胞依存性細胞傷害（TDCC）の測定値を用いた。同じ実験条件の高親和性CD3分子を基準に、細胞傷害シグナルをどれだけ残すかという条件も加えて比較する。結果は、標的側の親和性、比較基準、疎な濃度点のつなぎ方によって変わった。

## 問いと使う範囲 {#_1}

CD3親和性を下げた分子に、活性指標を保ちながらTNFαを抑える濃度域があるかを調べる。候補分子とin vitro試験の濃度範囲を比較するための解析である。

臨床の用量・CRS確率・治療上の安全域を求める解析ではない。原著の代表的な培養実験から、候補選択に使う基準がどこまで安定するかを調べる。

サイトカインはTNFαを代表指標として用いる。CRSはサイトカイン放出症候群を指す。IL-6やIFNγでも同じ候補順位になるかは、今回の解析では検証していない。正常組織への毒性を合わせた総合的な順位でもない。

## 同じ親和性ラベルでも標的側の条件が違う {#_2}

Abdelmotalebらの研究では、関連するCD3結合クローンをhigh・intermed・low・vlowとして比較している。組換えヒトCD3に対するKDは、それぞれ1.56・29.1・41.0・82.4 nMである。これらは当該分子の名称であり、別の薬剤にも共通する親和性分類ではない ([1](#ref-1))。

今回使ったのは[原著のFigure 1・2・5・6](https://doi.org/10.1080/19420862.2025.2584374)の細胞傷害シグナル・TNFαパネルである。

**表1．** 解析対象の標的側親和性と原著図。TA：標的抗原（tumor antigen）。

| Target and line | Tumor-antigen \(K_D\) | Label | Original figure |
| --- | ---: | --- | --- |
| FOLR1, SK-OV-3 | Approximately 57 nM | TA high | Figure 1 |
| FOLR1, SK-OV-3 | Approximately 1,000 nM | TA low | Figure 2 |
| CEACAM5, LS-180 | Approximately 0.1 nM | TA high | Figure 5 |
| CEACAM5, LS-180 | Approximately 5.5 nM | TA low | Figure 6 |

培養は末梢血単核細胞（PBMC）と標的細胞のE:T（エフェクター細胞と標的細胞の比）=10:1。5,000 pMを上限に、10倍ずつ希釈した濃度系列が使われている。各図は技術的二重測定の平均を示し、2人のPBMCドナーを用いた実験の代表図と記載されている。図の点を2ドナーの統合平均と解釈したり、濃度点数を生物学的反復数に数えたりはしない ([1](#ref-1))。

## AUCEを殺細胞率に読み替えない {#auce}

細胞傷害は、傷害を受けた細胞から放出されるプロテアーゼをCytoTox-Gloで測定した値で評価した。TNFαとともに24・48・72時間の測定から、効果曲線下面積（area under the curve of effect, AUCE）へまとめられている。AUCEは各濃度における反応を時間方向に積分する考え方で、血中薬物濃度のAUCとは異なる ([1](#ref-1), [2](#ref-2))。

図の細胞傷害シグナルAUCEには大きな背景がある。そのまま最大値で割ると、細胞傷害シグナルが弱い分子でも背景信号によって「細胞傷害シグナルを保った」ように見えてしまう。

そこで、各曲線の最低濃度の信号を背景の近似値として引いた。さらに、同じ標的・TA親和性の条件内で、CD3 highの最大観測増分を共通の基準にした。

\[
r_{m,e}(C)=
\frac{Y_{m,e}(C)-Y_{m,e}(C_{\min})}
{\max_CY_{\mathrm{high},e}(C)-Y_{\mathrm{high},e}(C_{\min})}
\]

\(m\) はCD3分子、\(e\) は細胞傷害シグナルTDCCまたはTNFαを表す。二つの指標はそれぞれ別の分母で基準化する。各分子自身の最大値で割ってはいない。参照分子の最大観測値と最低濃度値は同じ条件内の全候補で共有されるため、参照の読取誤差は候補の相対値へ共通に伝わる。相対値1.03のような小差を、参照分子に対する優越性の証拠とはしない。

細胞傷害シグナルの相対値0.8は、80%の細胞が死んだという意味ではない。CD3 highで観測した最大信号増分の80%である。同様にTNFαの0.25は、この実験の基準信号の25%であり、CRSリスク25%ではない。

最低濃度は無処置対照ではないため、ここにも仮定がある。また、TA highとTA lowでは分母が変わる。別条件の相対値をそのまま比べて、絶対的な細胞傷害シグナルの優劣を決めることはできない。

\(C_{\min}\) は指標ごとの最低表示濃度を使う。CEACAM5では細胞傷害シグナルが0.05 pM、TNFαが0.5 pMから表示されており、両者を組み合わせる濃度域は0.5 pM以上に限定した。

## 観測点から候補濃度域を求める {#_3}

原著の実線は使わず、シンボルから183座標・32系列を数値化した。この中には低濃度・低信号で重なった点の表示位置の近似も含む。系列別の原値をすべて明瞭に回収したわけではなく、配布CSVに読取状態を残した。

[原著のFigure 5A](https://doi.org/10.1080/19420862.2025.2584374)のCD3 intermed・500 pMは、個別の青い観測シンボルを確認できず除外した。実線上に値を置いて補ってはいない。独立した読取確認で見つかった他の座標誤りは訂正してから再計算した。

主解析では、濃度の対数上で隣り合う読取値を直線でつなぎ、次の二条件を同時に満たす範囲を求めた。

\[
r_{\mathrm{TDCC}}(C)\geq\alpha,
\qquad r_{\mathrm{TNF}}(C)\leq\beta
\]

例として \(\alpha=0.8\)、\(\beta=0.25\) を置く。どちらも実験のスクリーニング条件であり、臨床的に検証された境界ではない。細胞傷害シグナル条件を0.5・0.7・0.8・0.9、TNFα条件を0.1・0.25・0.5へ動かす感度分析も行った。

補間するのは両指標が観測されている濃度範囲内だけとし、範囲外へは延長しない。候補濃度域とは別に、両指標の表示点がそろった実験濃度で条件を満たした数も記録した。

![4条件における細胞傷害シグナル信号とTNFα信号の関係](shared/tce-affinity-cytokine-window/figures/01-observed-tradeoffs.png)

**図1．** 4条件における細胞傷害シグナル信号とTNFα信号の関係。横軸は背景差分後の相対TDCC、縦軸は相対TNFα。四角は両指標の読取点が同じ濃度でそろう箇所。濃度の小さい順に線をつなぎ、濃度の対数上での補間を表す。破線の右下が例示した条件を満たす領域。色はCD3クローンで、TA high/lowは標的側の親和性を表す。

## サイトカインの低さだけでは候補は残らない {#_4}

**表2．** 観測濃度内の最大相対TDCC。

| Condition | CD3 intermed | CD3 low | CD3 vlow |
| --- | ---: | ---: | ---: |
| FOLR1, TA high | 1.03 | 0.53 | 0.25 |
| FOLR1, TA low | 0.56 | 0.17 | 0.12 |
| CEACAM5, TA high | 0.90 | 0.72 | 0.36 |
| CEACAM5, TA low | 0.93 | 0.59 | 0.32 |

表の値は観測範囲内の最大相対TDCC。`analysis/run.py` が出力する `normalized-points.csv` から計算した。CD3 highは各条件の基準なので1となる。1を超える値も許し、上限1に切り詰めていない。

vlowはTNFαが低い一方、今回の細胞傷害シグナル0.8という条件には届かない。lowも、基準を0.8から0.7や0.5へ変えたときに候補へ入る条件がある。したがって「最もサイトカインが低い分子」を選ぶだけでは、残したい細胞傷害シグナルを暗黙に捨てることになる。

同じ細胞傷害シグナル0.8へ初めて到達する濃度で、CD3 highとintermedを比較すると次のようになった。

**表3．** 同じ相対細胞傷害シグナルへ初めて達する濃度とTNFα。

| Condition | High concentration, pM | High relative TNFα | Intermed concentration, pM | Intermed relative TNFα |
| --- | ---: | ---: | ---: | ---: |
| FOLR1, TA high | Approximately 30 | 0.92 | Approximately 37 | 0.26 |
| FOLR1, TA low | Approximately 1,100 | 0.69 | Not reached | — |
| CEACAM5, TA high | Approximately 33 | 0.28 | Approximately 1,500 | 0.31 |
| CEACAM5, TA low | Approximately 190 | 0.36 | Approximately 1,500 | 0.13 |

これらは補間値であり、その濃度で直接測定した値ではない。CEACAM5・TA highのintermedは500 pMの細胞傷害シグナル点を除外しているため、50〜5,000 pMの広い区間をつないだ結果である。この行からintermedが不利だと確定することはできない。この区間では観測が疎であり、分子間比較の根拠が限られる。

## 一つの境界だけで合否を固定しない {#_5}

細胞傷害シグナル0.8以上・TNFα0.25以下の例では、主解析で幅を持つ濃度域が残ったのはCEACAM5・TA lowのintermedだった。範囲は約1,500〜5,000 pMで、表示点のそろった濃度では5,000 pMの1点が条件を満たした。5,000 pMは観測上限であり、その先で条件が途切れることを示す上限値ではない。

FOLR1・TA highのintermedは細胞傷害シグナル0.8に達した時点のTNFαが約0.26で、例示した0.25のわずか上にある。この差を根拠に候補から落とすのは、粗い図の読取りに対して強すぎる判断になる。

![intermedの候補濃度域と同じ相対細胞傷害シグナルでの比較](shared/tce-affinity-cytokine-window/figures/02-screening-windows.png)

**図2．** intermedの候補濃度域と同じ相対細胞傷害シグナルでの比較。左はintermedに対して主解析で残った濃度域。黒点は両指標の表示点がそろう実験濃度で条件を満たしたもの。noneは今回の境界と補間方法で幅を持つ領域がないという意味で、細胞傷害シグナルがないという意味ではない。右は前表の同じ細胞傷害シグナル0.8での比較。

読取座標を縦方向に±2 pixelの範囲で動かす128通りの計算では、FOLR1・TA highのintermedに領域が残ったのは32通り、CEACAM5・TA lowのintermedは128通りだった。これは読取位置を変えた場合の結果であり、成功確率や生物学的な信頼区間ではない。系列の取り違えやドナー間変動を、この操作で評価することもできない。

## Hillモデルを使うと判断が変わる箇所 {#hill}

補間の代わりに、背景からの増分を小さなHillモデルでも近似した。

\[
\hat r(C)=a\left[
\frac{C^h}{EC_{50}^h+C^h}
-\frac{C_{\min}^h}{EC_{50}^h+C_{\min}^h}
\right]
\]

傾き \(h\) は0.5・1・2へ固定し、それぞれ増分係数 \(a\) と\(\mathrm{EC}_{50}\)の二つを最小二乗で推定した。ここでも領域の探索は観測濃度内だけとする。\(\mathrm{EC}_{50}\)はこの経験式の形状パラメータであり、細胞傷害機構の定数ではない。

この式は単調な増加を仮定する。高濃度で観測値が下がる場合やhook effectは表せないため、観測点をつなぐ方法と同じ結果になるとは限らない。

**表4．** 補間とHill形状による候補濃度域の幅。

| Condition and CD3 molecule | Point interpolation | Hill \(h = 0.5\) | Hill \(h = 1\) | Hill \(h = 2\) |
| --- | ---: | ---: | ---: | ---: |
| FOLR1, TA high, intermed | 0 | 0.04 | 0.13 | 0.12 |
| CEACAM5, TA high, intermed | 0 | 0.01 | 0.34 | 0.63 |
| CEACAM5, TA low, intermed | 0.52 | 0.46 | 0.71 | 0.96 |

数値は領域幅を \(\log_{10}(C_{\mathrm{upper}}/C_{\mathrm{lower}})\) で表したもの。0.52は約3.3倍の濃度幅に相当する。0は幅のある領域が残らないことを表す。

滑らかな式を使うことで、補間では残らなかった領域が現れる。これはHillモデルの方が正しいことを示さない。96個の感度用フィットのうち29個では\(\mathrm{EC}_{50}\)が観測濃度範囲外となった。特に反応が弱い系列や飽和を確認できない系列で、精密な\(\mathrm{EC}_{50}\)を得たとは扱えない。

逆に、\(\mathrm{EC}_{50}\)が観測範囲内に入っただけでも識別できたとは言えない。個々の推定値を親和性の優劣の根拠にせず、候補領域のモデル依存性を確認するために使った。

![補間・Hill形状・比較基準による候補濃度域の変化](shared/tce-affinity-cytokine-window/figures/03-assumption-sensitivity.png)

**図3．** 補間・Hill形状・比較基準による候補濃度域の変化。4条件×4分子について領域幅を比較した。Common high-TA referenceは、同じ標的のTA high・CD3 highをTA lowにも共通の基準として使った感度分析。TA highとTA lowの図で同じドナーが使われたかは確認できないため、両者の差をTA親和性の因果的な効果量とは読めない。背景を最低2濃度の小さい方へ変更した結果も示す。

## 考察 {#discussion}

弱いCD3結合を評価するには、何を等しくして比べたかが重要になる。同じ濃度でサイトカインが低くても、細胞傷害シグナルが同時に低ければ単に全体の作用が弱い可能性がある。今回の表3は相対細胞傷害シグナルをそろえて比べたが、その濃度は補間値であり、細胞傷害シグナルとTNFαを別々の参照増分で基準化している。したがって、そこで得た比は臨床の治療指数や絶対量での安全域ではない。

標的側のKDも、それだけで候補順位を決める量ではない。原著の分子は標的抗原へ二価、CD3へ一価で結合する2+1形式であり、単価のKDに加えてavidity、抗原量、エピトープ、細胞背景が関わる ([1](#ref-1))。FOLR1とCEACAM5の間では標的と細胞株も違う。四つの条件の差を、標的側KDだけの因果効果へ還元することはできない。

原著は培養曲線だけでなく、[Figure 7の正常空腸オルガノイド](https://doi.org/10.1080/19420862.2025.2584374)と[Figure 4・8・10のマウス試験](https://doi.org/10.1080/19420862.2025.2584374)でも活性とサイトカインを調べている ([1](#ref-1))。これは今回のTNFα閾値が正常組織傷害や生体内安全性を検証済みだという意味ではない。例えばFigure 10では忍容性のためCD3 highの用量が他の分子より低く、同じ用量での単純比較ではない。今回の解析はそれらの動物・正常組織データを適合にも順位付けにも使っていない。

また、AUCEでまとめると時間変化の違いは一つの積算値へ圧縮される ([2](#ref-2))。早期に大きく反応する場合も、反応が後期まで持続する場合も、AUCEは同じ値を取り得る。TNFαだけを代表にしたこと、表示された代表ドナーの曲線であること、参照と背景の読取誤差が共通に伝わることは、候補域が疎な観測へどれだけ依存するかという今回の問いに直結する。Hill式の滑らかさで、こうした未測定の違いを埋めることはできない。

## 候補濃度域は境界と疎な観測に依存する {#_6}

FOLR1・TA highのintermedは、細胞傷害シグナル0.8に達する点でTNFαが約0.26と低かった。ただし、この値は今回置いた0.25という境界に近く、主解析の補間では幅のある濃度域は残らなかった。Hill形状を仮定した場合にだけ狭い域（対数幅0.04〜0.13）が現れた。

CEACAM5では判読できない点も残った。疎な観測をつなぐ方法によって候補域が変わるため、見えなかった領域を滑らかなHill曲線で埋めても、観測が増えたことにはならない。今回の濃度域は、親和性の弱い分子を一律に優先する基準や、臨床の濃度閾値としては扱えない。

## データとコードの公開状況 {#_7}

[読取座標・全条件の結果・解析コードをダウンロード](shared/tce-affinity-cytokine-window/tce-affinity-cytokine-window-analysis.zip)

```bash
python analysis/download_sources.py
python analysis/digitize.py
python analysis/run.py
python -m unittest discover -s tests
```

原資料は[CC BY-NC 4.0](https://creativecommons.org/licenses/by-nc/4.0/)。本解析では図を数値化し、新しい比較図・推定・感度分析を作成した。原著本文、補足資料、原図そのものは配布ZIPへ含めていない。記録した乱数シードは2026102607である。

## 参照 {#article-references}

1. <span id="ref-1"></span>Abdelmotaleb, O., Schneider, A., Waldhauer, I., Sam, J., Hofer, T., Lechmann, M., Freimoser-Grundschober, A., Giusti, A. M., Essig, K., Nikic, T., Steinacher, L., Gassner, C., Märsch, S., Bransi, A., Odermatt, A., Brünker, P., Colombetti, S., & Klein, C. (2025). Optimizing efficacy and safety of T cell bispecific antibodies: The interdependence of CD3 and tumor antigen binder affinities in FOLR1 and CEACAM5 2 + 1 TCBs. *mAbs*, *17*(1), Article 2584374. [https://doi.org/10.1080/19420862.2025.2584374](https://doi.org/10.1080/19420862.2025.2584374)
2. <span id="ref-2"></span>Van De Vyver, A., Eigenmann, M., Ovacik, M., Pohl, C., Herter, S., Weinzierl, T., Fauti, T., Klein, C., Lehr, T., Bacac, M., & Walz, A.-C. (2021). A novel approach for quantifying the pharmacological activity of T-cell engagers utilizing in vitro time course experiments and streamlined data analysis. *The AAPS Journal*, *24*(1), Article 7. [https://doi.org/10.1208/s12248-021-00637-2](https://doi.org/10.1208/s12248-021-00637-2)

<span id="_8"></span>

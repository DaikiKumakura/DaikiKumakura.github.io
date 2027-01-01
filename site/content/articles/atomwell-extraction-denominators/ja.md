Atomwellの発表スレッドで気になったのは、モデルの大きさより、学習に使う実験データを論文からどう取り出したかだった。Navvye Anandは2026年10月19日UTCの投稿で、抽出品質の評価と採点基準にも触れている ([1](#ref-1))。

人手のデータと大規模言語モデル（large language model; LLM）の抽出が一致したとき、その一致を正解の代わりにできるだろうか。さらに、一致した行だけで予測モデルを比べた結果は、取り出したデータ全体にも通用するのだろうか。

## 対象と確認範囲

Bindwellの技術ブログには、Datawellと受託研究機関（contract research organization; CRO）のデータを同じ論文・タンパク質配列・化合物・測定種別で照合し、10,972件中、値が完全一致した8,566件を学習データの比較に用いたとある。別に、抽出器を評価する20論文×3反復のLLM採点と、親和性モデルを比較する1,885件の評価もある。これらは分母も目的も異なる ([2](#ref-2))。

本記事は公開された2つの件数から、選択割合と、一致だけでは決まらない量を計算する。元の抽出行や正解ラベルは照合しておらず、Atomwellも実行していない。測定誤差による予測上限は既存の[別記事](affinity-noise-ceiling.html)で扱った。ここでの対象は、原文の値を正しく写せたかという抽出の評価である。

## 78.1%の分母は共通に取り出せた行

表1に件数の再計算を示す。\(8{,}566 \div 10{,}972\)は78.1%、差の2,406件は21.9%になる。

表1. 公表された照合件数から計算した一致と不一致。

| Status | Count | Percentage of 10,972 matched measurements |
| --- | ---: | ---: |
| Exact-value agreement | 8,566 | 78.1% |
| Values disagree | 2,406 | 21.9% |

この78.1%は、両方が対応付けられる形で抽出した行の中での一致率である。一方だけが抽出した行も、両方が見落とした行も、この分母には入らない。したがって、元論文にある測定を何割回収したかという再現率には換算できない。

抽出の適合率は取り出した項目のうち正しい項目の割合、再現率は対象項目のうち正しく取り出した項目の割合であり、分母が異なる ([3](#ref-3))。数値が合うことと、単位・対象・条件まで合うことも別である。単位をそろえた後の値だけを採点するのか、測定記録全体を採点するのかを決めなければ、正解数自体が定まらない。

## 同じ答えでも両方が間違う

ここからは原著の推定値ではなく、識別できる範囲の導出である。各行に、原文と照合して決められる一つの正解値があると仮定する。生物学的な真値ではなく、抽出対象として定義した値である。二つの抽出器をAとBと呼ぶ。

一致した行では、AとBは一緒に正しいか、一緒に誤る。不一致の行では、両方が同時に正しいことはない。ただし、誤った数値には二通り以上ありうるので、両方が誤る場合は残る。

一致した8,566行のうち正しい行数を $c$、不一致の2,406行のうちAだけが正しい行数を $a$、Bだけが正しい行数を $b$ とする。成立条件は $0\leq c\leq 8{,}566$、$a\geq0$、$b\geq0$、$a+b\leq2{,}406$ である。各抽出器の正解率は

$$
p_A=\frac{c+a}{10{,}972},\qquad p_B=\frac{c+b}{10{,}972}
$$

となる。$p_A$ と $p_B$ は、この照合済み集合内の割合に限る。表2の四つの割当は、いずれも同じ78.1%の一致率と両立する。

表2. 一致件数を変えずに構成できる正解率。実測結果ではない。

| Assignment of correctness | A accuracy | B accuracy |
| --- | ---: | ---: |
| All agreements correct; neither correct on disagreements | 78.1% | 78.1% |
| Both wrong on agreements and disagreements | 0% | 0% |
| All agreements correct; only A correct on disagreements | 100% | 78.1% |
| All agreements correct; only B correct on disagreements | 78.1% | 100% |

表の割当はすべて同じ一致件数を生む。両者が原文を正しく写した場合も、同じ箇所を誤読したり同じ単位換算を誤ったりした場合も、集計上は一致になる。

不一致の21.9%についても、Aの誤り率とは呼べない。どちらが正しいか、双方が誤ったかをまだ区別していないからである。少なくとも片方が誤った行の割合にはなるが、誤りを各抽出器へ配分する情報はない。

## 一致行だけの比較が答える問い

一致行を共通ラベルとして使えば、どちらかのデータだけを正解にする問題は避けやすい。ただし、評価対象は「二つの抽出が一致した測定」に変わる。その集合での優劣を、照合された全10,972件の優劣へ延長するには、除外した行の情報が要る。

この違いは、損失の重み付き平均として書ける。二つの予測モデルXとYを、一貫した尺度の平均二乗誤差で比べるとする。一致群でのXの誤差からYの誤差を引いた値を $\Delta_A$、不一致群での差を $\Delta_D$ と定義する。原文照合などで両群の評価ラベルが決まった場合、全照合集合の誤差差は

$$
\Delta_{\mathrm{all}}=q\Delta_A+(1-q)\Delta_D,\qquad q=\frac{8{,}566}{10{,}972}
$$

である。一致群でXが良いなら $\Delta_A<0$ となる。全体で順位が逆転する条件は

$$
\Delta_D>\frac{q}{1-q}|\Delta_A|\approx3.56|\Delta_A|
$$

となる。3.56は公表件数から計算した重みの比であり、実際のモデル間誤差を推定した値ではない。実際に順位が逆転するとも述べていない。不一致群の誤差が未測定のままなら、一致群の結果だけで全体の順位は決まらないという意味である。なお、これは上記の平均二乗誤差の分解であり、群ごとに分母が変わる\(R^{2}\)を同じ重みで平均する式ではない。

同じ制約は、一方だけが抽出した行を含む母集団へ広げると、さらに強くなる。今回の78.1%は照合集合内の重みであり、全文献の測定に対する被覆率ではない。

## 考察

一致は、正解の確定と同じ役割を持たない。それでも共通に評価できる集合を作る意味はある。問題になるのは、そこで得られた比較がどこまでを対象とするかである。一致行を選ぶことによって評価が良くなるか悪くなるかも、集計件数だけでは決められない。難しい行が落ちる場合もあれば、誤った値が落ちる場合もある。

原文への忠実性を知るには、合っていない行だけでなく、合っている行も原文と照合する必要がある。不一致行だけの裁定では、共通の誤りが残る。一方、抽出の再現率を知るには、両者の抽出結果から独立に定めた対象項目が必要になる。この二つは、同じ人手確認でも答える問いが違う。

公開件数から確認できたのは、10,972件から8,566件へ選んだことと、選択後も一致件数からは決まらない量である。Atomwellの予測性能、Datawellの正解率、原文に含まれる全測定の回収率は今回の計算では決まらない。78.1%という値は、正解率の代用品にせず、どの集合で比較したかを示す数値として読むのが妥当である。

## データとコードの公開状況

公表件数から表1・表2と重みの比を作る[Pythonコード](shared/atomwell-extraction-denominators/analysis.py)、[集計結果](shared/atomwell-extraction-denominators/results/summary.json)、[論理例のCSV](shared/atomwell-extraction-denominators/results/logical-cases.csv)、[再実行手順](shared/atomwell-extraction-denominators/REPRODUCE.md)を公開した。標準ライブラリのみを使う。元の抽出記録や採点基準は再配布していない。

## 参照 {#references}

<span id="ref-1"></span>
1. Anand, N. [@navvye]. (2026, October 19). *Announcement of Atomwell and its extraction evaluation* [Post; X thread]. X. [https://x.com/navvye/status/2112219726474564019](https://x.com/navvye/status/2112219726474564019) [Cited 2026 Nov 01.]

<span id="ref-2"></span>
2. Anand, N., & Goel, R. (2026, October 18). *The bitter lesson for biology* [Technical blog]. Bindwell. [https://bindwell.com/posts/the-bitter-lesson-for-biology](https://bindwell.com/posts/the-bitter-lesson-for-biology) [Cited 2026 Nov 01.]

<span id="ref-3"></span>
3. Schilling-Wilhelmi, M., Ríos-García, M., Shabih, S., Gil, M. V., Miret, S., Koch, C. T., Márquez, J. A., & Jablonka, K. M. (2025). From text to insight: Large language models for chemical data extraction. *Chemical Society Reviews*, *54*(3), 1125–1150. [https://doi.org/10.1039/D4CS00913D](https://doi.org/10.1039/D4CS00913D)

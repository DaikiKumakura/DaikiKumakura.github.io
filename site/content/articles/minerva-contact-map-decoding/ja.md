接触地図の濃いところを結べば、RNAの構造になるのだろうか。Minervaは、ゲノム言語モデルを使って原核生物の非コード領域の共進化を調べる研究である。新しいRNA候補を探すという話に目が向くが、公開実装にはもう一つ、地図から構造を選び出す工程がある ([1](#ref-1))。

この工程を小さな人工例で調べた。同じ地図から、一つずつ高いスコアを選ぶ方法は1対を、組合せ全体のスコアを最大にする方法は2対を選んだ。違いは予測モデルを替えた結果ではない。**同じ出力をどう構造へ変換するかで、採用する塩基対が変わる**という話である。

## 対象と確認範囲

2026年11月1日に、公式READMEとRNA構造変換コードを確認した。対象はバージョン0.2.2、commit `900fb32a427f2ebed601569257877167ea45c9ed`である。Minervaのモデル重みを読み込んだり、ゲノムから候補を発見し直したりはしていない。原著プレプリントの全文をここで独立に検証したものでもなく、RNA機能の実証数は論じない。

READMEによれば、モデルの入力は単純なDNA文字列に限られない。コード領域をアミノ酸、非コード領域を塩基、向きを専用トークンで表す混合表現を使う。出力にも塩基対、タンパク質、反復を扱う異なる地図がある。以下はそのうち`base_pairing`の後処理に限る ([2](#ref-2))。

公式の`call_base_pairs`など4関数の定義を取り出し、内容を変えずに人工地図へ実行した。重いモデルや描画モジュールは読み込まず、NumPyでの処理だけを確認した。別に書いた小実装とも、4つの閾値で結果を照合した。

## 各位置に割り当てる塩基対の候補

確認した実装は、まず地図と転置の要素ごとの最大値を取って対称化する。自己対と近すぎる位置を除き、各位置について最も高い相手を候補にする。標準設定の位置差は3以上、採用スコアの閾値は0.6である ([3](#ref-3))。

その後の`match_candidates`は、閾値以上の候補をスコアの高い順に調べ、どちらの位置もまだ使われていなければ採用する。この貪欲法では、各位置が参加できる塩基対は一つまでとなる。閾値0.6は実装の設定値であり、真の塩基対である確率が60%という校正を、本稿が確認したわけではない。

これで「一つの位置は高々一つの相手と対になる」という制約は守れる。一方、先に採った対のために、後の二つの候補を同時に失うことがある。各辺の順位と、組合せ全体の順位は同じではない。

## 高い一対と少し低い二対

8位置の人工配列`GGAAAACC`に、表1の重みを置いた。位置は0から数え、表にない重みは0、地図は対称とする。この配列と数値は説明用に作ったもので、Minervaの予測ではない。

**表1. 人工地図に置いた正の候補重み**

| Position pair | Base pair | Weight |
| --- | --- | ---: |
| 0–6 | G–C | 0.9 |
| 0–7 | G–C | 0.8 |
| 1–6 | G–C | 0.8 |

3本はすべて各位置の最大候補を集める工程を通り、閾値0.6以上になる。したがって、この例では候補を絞る段階での違いを混ぜず、その後の組合せの選び方を比較できる。

貪欲法は、最初に0–6を取る。すると0–7は位置0を、1–6は位置6を使うため、両方とも取れない。結果は1対、重みの和は0.9になる。

比較のため、候補3本の全8通りの部分集合を列挙し、位置を重複使用しない組合せの中で重みの和を最大にした。選ばれたのは0–7と1–6で、合計は1.6である。二つの塩基対は入れ子になっており、偽結び目を作らない。

![同じ人工接触地図から貪欲法は1対を、最大重みの組合せは入れ子の2対を選ぶ](shared/minerva-contact-map-decoding/figures/decoding.png)

図1. 人工地図と二つの選択結果。左の濃淡は人工的に設定した重みであり、確率ではない。右2図の弧は位置の組を示すだけで、分子の三次元形状や自由エネルギーを表さない。配列・地図は固定した。

標準の閾値を含む4条件で計算した結果を表2に示す。公式関数の出力と独自実装の貪欲法は全条件で一致した。

**表2. 閾値と選ばれる組合せ**

| Threshold | Greedy position pairs | Weight sum | Maximum-weight position pairs by enumeration | Weight sum |
| ---: | --- | ---: | --- | ---: |
| 0.60 | 0–6 | 0.9 | 0–7 and 1–6 | 1.6 |
| 0.80 | 0–6 | 0.9 | 0–7 and 1–6 | 1.6 |
| 0.90 | 0–6 | 0.9 | 0–6 | 0.9 |
| 0.91 | None | 0.0 | None | 0.0 |

閾値を上げれば二つの方法の出力が一致することもある。ただし、その一致は、落とした候補が生物学的に誤りだった証明にはならない。本例では入力を作ったので数値の意味が分かるが、実際の地図で0.8をどう解釈できるかは、モデルと評価の問題として残る。

## 最大重みは物理的な正解ではない

この計算が示したのは、確認した貪欲な後処理が、候補の重みの和を常に最大にするわけではないことだけである。最大重みの解が、実際のRNAにより近いとは示していない。

ここでは重みを足す目的関数を、比較のために選んだ。ループ、積み重なり、塩濃度、温度、分子間相互作用を含む自由エネルギーを計算していない。重みが校正された確率であっても、依存する塩基対の確率をただ足すことが、分子全体の最も確からしい構造を与えるとは限らない。本例の1.6も0.9も、物理的な安定性の単位を持たない。

また、実装の`canonical_fraction`は、選んだ対のうちWatson–Crick型またはG–U型が占める割合を調べる診断であり、その値で対を除去する処理ではない。構造が表示できることと、塩基の適合性や物理的な妥当性を別に確かめることは分けて読む必要がある ([3](#ref-3))。

## 構造にする範囲も選んでいる

混合入力の中では、一つのゲノム位置と一つのトークン位置も同じではない。アミノ酸に置き換えたコード領域を含むため、地図の位置をそのまま塩基座標と読むことはできない。公式の`call_structures`は、連続した塩基トークン領域ごとに分けて構造を作る ([2](#ref-2), [3](#ref-3))。

これは実装が採る解析単位であり、転写開始点・終結点を実験で同定したことにはならない。原核生物ではコード領域をまたぐ転写産物も考えられる。地図を構造へ変えるときには、どの範囲を一つのRNA候補とみなしたかが、結果の解釈に入る。

本検証は、8位置・正の3候補という小例に限る。実際のMinerva出力で貪欲法と他の解法がどれほど異なるか、どちらが実験構造をよく回収するかは測っていない。モデルの共進化予測の精度も評価していない。

それでも、地図から構造へ移る間に判断があることは確認できた。候補の作り方、閾値、相手の競合、解析するRNAの範囲を固定して初めて、「この構造を予測した」という比較の対象が定まる。共進化の地図は有用な入力だが、それ自体が一意のRNA構造や機能検証を与えるわけではない。

## データとコードの公開状況

[独自の計算コード](shared/minerva-contact-map-decoding/analysis.py)、[結果CSV](shared/minerva-contact-map-decoding/results/decoding.csv)、[結果JSON](shared/minerva-contact-map-decoding/results/results.json)、[図の生成コード](shared/minerva-contact-map-decoding/make_figure.py)、[再実行手順](shared/minerva-contact-map-decoding/REPRODUCE.md)を公開する。計算はPython 3.12.4の標準ライブラリで動き、乱数は使っていない。公式4関数との照合はNumPyを使って行い、[照合記録](shared/minerva-contact-map-decoding/upstream-verification.json)を添えた。モデル重み・実測構造・原著図の再配布は含まない。

## 参照

1. <span id="ref-1"></span>Li, D. B., Brixi, G., Kim, A. S., Fiamenghi, M. B., Driscoll, C. L., Evans, S. A., Gao, A., Ivanova, N. N., Kyrpides, N. C., Deisseroth, K., Wilkinson, M. E., Fischbach, M. A., & Hie, B. L. (2026, September 23). *Coevolutionary mining of prokaryotic non-coding elements with a genome language model* [Preprint]. openRxiv. [https://doi.org/10.64898/2026.09.22.753630](https://doi.org/10.64898/2026.09.22.753630) Full preprint not independently re-evaluated here.
2. <span id="ref-2"></span>Minerva developers. (2026). *Minerva README* (Version 0.2.2) [Software documentation]. GitHub. [https://github.com/garykbrixi/minerva/blob/900fb32a427f2ebed601569257877167ea45c9ed/README.md](https://github.com/garykbrixi/minerva/blob/900fb32a427f2ebed601569257877167ea45c9ed/README.md) [Commit 900fb32a427f2ebed601569257877167ea45c9ed; cited 2026 Nov 1.]
3. <span id="ref-3"></span>Minerva developers. (2026). *rna_structure.py* [Computer software source]. GitHub. [https://github.com/garykbrixi/minerva/blob/900fb32a427f2ebed601569257877167ea45c9ed/minerva/rna_structure.py](https://github.com/garykbrixi/minerva/blob/900fb32a427f2ebed601569257877167ea45c9ed/minerva/rna_structure.py) [Commit 900fb32a427f2ebed601569257877167ea45c9ed; Git blob 7d97d12bf8d909c0bbd7e74025cae789e29a0bd7; cited 2026 Nov 1.]

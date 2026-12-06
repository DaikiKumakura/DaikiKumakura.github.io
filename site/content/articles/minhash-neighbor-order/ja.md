Lashは、集合や配列を小さく要約するゲノムスケッチのツールで、圧縮したMinHashの一種であるHyperMinHashも実装する ([1](#ref-1), [2](#ref-2))。ここでは架空の記号集合を用い、通常のMinHashで似ている候補を順位付けするときの誤差を計算する。

## 同じ順列で二つの候補を比べる

比較元を {0, 1, 2}、候補Aを {0, 1, 2, 3}、候補Bを {0, 1, 4} とする。共通要素数を和集合の要素数で割るJaccard類似度は、Aが3/4、Bが2/4。各回で5記号の順序を一様に選び、その順序を全員で共有する。各集合の先頭要素が比較元の先頭要素と一致した回数を集計する。各候補の一致確率はJaccard類似度になるが、二つの一致は同じ順列を使うため独立ではない。

120通りを全列挙すると、Aだけ一致が42、Bだけ一致が12、両方が48、どちらも一致しない場合が18。独立に順列を引く回数を増やし、AとBの一致回数の差の分布をこの4通りから計算した。Aの一致回数がBより少ないと厳密な逆転、等しいと同率になる。

| Permutations | Strict reversal | Tie |
| ---: | ---: | ---: |
| 1 | 10.000% | 55.000% |
| 4 | 11.150% | 22.591% |
| 16 | 3.604% | 4.421% |
| 64 | 0.052% | 0.050% |

1回から4回に増やすと同率は減るが、厳密な逆転だけを数えると増える。逆転か同率になる確率は65.000%から33.741%に下がる。この例では、順位の比較に逆転と同率の両方を記録する意味がある。順列回数は保持するスケッチ成分数を表し、実装のメモリ使用量ではない。この計算はLashやHyperMinHashの実装精度を測定していない。

## データとコードの公開状況

[再計算用ZIP](shared/minhash-neighbor-order/companion.zip)の `python analysis.py` で順列と差の分布を再計算できる。入力は架空の整数集合で、Python標準ライブラリを使う。

## 参照

1. <a id="ref-1"></a> Lash contributors. (n.d.). *Lash source repository* [Computer software]. GitHub. [https://github.com/jianshu93/lash](https://github.com/jianshu93/lash)
2. <a id="ref-2"></a> Yu, Y. W., & Weber, G. M. (n.d.). HyperMinHash: MinHash in LogLog space. *IEEE Transactions on Knowledge and Data Engineering*. [https://pmc.ncbi.nlm.nih.gov/articles/PMC10824537/](https://pmc.ncbi.nlm.nih.gov/articles/PMC10824537/) [Full text.]

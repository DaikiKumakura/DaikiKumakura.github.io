## 同じ速度を異なる仕組みで説明する

最大比増殖速度に対する比は、基質濃度をSとするMonod式で **S / (Kₛ + S)**、菌体量をX、環境収容力をKとするロジスティック式で **1 − X / K** となる。

| 条件 | 最大速度に対する比 |
|---|---:|
| Monod式、S = Kₛ | 1/2 |
| Monod式、S = 3 Kₛ | 3/4 |
| ロジスティック式、X = K/2 | 1/2 |
| ロジスティック式、X = 3 K/4 | 1/4 |

二つの定数は単位が異なる。一方は基質濃度の尺度、もう一方は集団の大きさの尺度を定める。

## どの観測で区別できるか

菌体量が同じでも、Sが変わればMonod式の予測は変わる。パラメータを固定した基本的なロジスティック式は同じ速度を予測する。菌体量と基質濃度を併せて観測すると、単一の増殖曲線に当てはまる複数の説明を区別できる場合がある。[構造的識別可能性](structural-identifiability-ja.html)も参照。

## 参考文献

- [Monod (1949). The growth of bacterial cultures.](https://doi.org/10.1146/annurev.mi.03.100149.002103)
- [Zwietering et al. (1990). Modeling of the bacterial growth curve.](https://pubmed.ncbi.nlm.nih.gov/16348228/)

代謝物が蓄積すると増殖が抑えられるモデルでは、同じ外部条件で平衡点が複数あり得る。博士論文で扱ったモデル ([1](#ref-1)) を起点に、代謝物と基質の比が平衡で一定になる場合の正平衡条件を調べた。

## 平衡条件を一本の曲線にする

基質濃度を $R$、平衡における代謝物と基質の濃度比を $q>0$ とする。正平衡で必要な基質濃度の下限を $R_c$ とし、$z=s(R-R_c)>0$ とおく。$s>0$ は阻害が効く濃度尺度の逆数である。一次元に整理した平衡条件は $G(z)=L$、ただし $G(z)=z(K_0+B\exp(-z))$ である。$K_0>0$ は阻害が強い極限で残る係数、$B>0$ は基質濃度の下限での上乗せ、$L>0$ は供給に比例する定数とする。

導関数は $G'(z)=K_0+B\exp(-z)(1-z)$。負の寄与の大きさを決める $(z-1)\exp(-z)$ は $z=2$ で最大 $\exp(-2)$ を取る。したがって $B\leq e^2K_0$ なら $G$ は狭義単調増加で、正の根は一つ。$B>e^2K_0$ なら極大と極小が一つずつあり、$L$ が両極値の間にあるときに限って相異なる正の根が三つある。端点では一組の根が重なり、相異なる根は二つとなる。

## 数値例

台帳の例を無次元化し、$q=(0.1+\sqrt{0.41})/2$、$R_c=0.2(1+q)$、$s=q$、$K_0=1$、$B=19\exp(-qR_c)$、$L=17.1q$ とした。各単調区間を二分法で探索した。結果は下表のとおり。正平衡の候補の個数を数える計算であり、どの候補に軌道が収束するかは元の動力学の安定性解析を要する。

| Quantity | Value |
| --- | ---: |
| Local maximum | 7.405 |
| Supply level | 6.330 |
| Local minimum | 5.255 |
| Positive roots (dimensionless z) | 0.616, 2.243, 6.094 |

## データとコードの公開状況

[再現用ZIP](shared/microbial-equilibrium-multiplicity/companion.zip)の `python analysis.py` で数値例を再計算できる。

## 参照

1. <a id="ref-1"></a> Kumakura D. Functional specialization and phenotypic plasticity: a mathematical modeling approach to microbial growth dynamics [dissertation]. Hokkaido University; 2025. [DOI](https://doi.org/10.14943/doctoral.k16276).

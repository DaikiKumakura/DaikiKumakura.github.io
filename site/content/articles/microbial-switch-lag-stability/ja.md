機能配分が環境に追随する増殖モデルを出発点とする ([1](#ref-1))。平衡からの微小なずれを表す仮想例で、応答時間だけを変えると安定性がどう変わるかを計算する。

## 即時応答と有限時間の応答

無次元時間で、状態のずれを $x$、その平滑化された応答を $y$、機能配分のずれを $p$ とする。負帰還系を $x'=-x-kp$、$y'=x-y$、$\tau p'=y-p$ とおく。$k>0$ は帰還の強さ、$\tau>0$ は配分の応答時間である。原点はどの $\tau$ でも平衡である。$\tau=0$ の即時応答では $p=y$ となり、固有値は $-1\pm i\sqrt{k}$ なので安定である。

有限応答では特性多項式は $(s+1)^2(\tau s+1)+k$。係数はすべて正であり、ラウス・フルビッツ判定で残る条件は $(2\tau+1)(\tau+2)>\tau(1+k)$ である。$k=9$ なら左辺と右辺の差は $2\tau^2-5\tau+2=2(\tau-0.5)(\tau-2)$。応答時間が0.5と2の間で不安定になる。

**表1.** $k=9$ の安定性判定。時刻と係数は無次元。

| Response time | Stability determinant | Local behavior |
| ---: | ---: | --- |
| 0.25 | 0.875 | Stable |
| 0.50 | 0.000 | Imaginary pair |
| 1.00 | -1.000 | Unstable |
| 2.00 | 0.000 | Imaginary pair |
| 3.00 | 5.000 | Stable |

境界では固有値の一対が虚軸上にあり、残る根は負である。この線形例では、応答が遅くなるにつれて安定性が失われ、さらに遅くすると回復する。係数は仮想値であり、元の増殖モデルや非線形の周期軌道については追加の解析が必要となる。

## データとコードの公開状況

[再現用ZIP](shared/microbial-switch-lag-stability/companion.zip)に含まれる `python analysis.py` で表1と境界条件を検算できる。

## 参照

1. <a id="ref-1"></a> Kumakura, D. (2025). *Functional specialization and phenotypic plasticity: A mathematical modeling approach to microbial growth dynamics* [Doctoral dissertation, Hokkaido University]. [https://eprints.lib.hokudai.ac.jp/repo/huscap/all/95430/Daiki_Kumakura.pdf#page=21](https://eprints.lib.hokudai.ac.jp/repo/huscap/all/95430/Daiki_Kumakura.pdf#page=21) [Model equations.]

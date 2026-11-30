基質を消費して代謝物を作る培養では、基質が減り続けても代謝物は途中で増加しうる。微生物増殖モデルの博士論文 ([1](#ref-1)) を背景に、生成速度が低下する場合のピーク回数だけに問いを絞る。

## 減少する生成速度と比例除去

無次元の濃度 $M$ と時刻 $t$ に対し、$M'=P(t)-kM$ とおく。$k>0$ は一定で、$P$ は正で厳密に減少する微分可能な生成速度とする。増減が切り替わる境界は $P/k$ である。$D=M-P/k$ と置くと $D'=-kD-P'/k$ となる。積分因子を使うと $e^{kt}D$ は厳密に増加するので、$D$ がゼロを横切るなら負から正への一度だけである。$M'=-kD$ だから、内部極値は最大で一つであり、その極値はピークになる。この議論だけではピークの存在までは保証しない。

## ピークが現れる初期値

仮想例では $k=1$、$P(t)=e^{-t}$ とする。このとき $M(t)=(M(0)+t)e^{-t}$ で、導関数の符号は $1-M(0)-t$ の符号に一致する。$M(0)<1$ なら内部ピークは $1-M(0)$ に現れる。$M(0)\geq1$ なら最大は開始時である。

**表1.** 仮想の無次元例。解析解を時刻0〜10の0.001刻みの計算と照合した。

| Initial metabolite | Internal maximum time | Peak including time zero |
| ---: | ---: | ---: |
| 0.0 | 1.0 | 0.368 |
| 0.5 | 0.5 | 0.607 |
| 1.0 | None | 1.000 |
| 1.5 | None | 1.500 |

この結論は生成速度が低下し、除去係数が一定という仮定に依存する。実測の濃度に複数のピークがあるなら、少なくともこの二つの前提を同時に置く説明では再現できない。本例は菌体量や残存基質を推定するものではない。

## データとコードの公開状況

[再現用ZIP](shared/batch-metabolite-peak/companion.zip)で `python analysis.py` を実行すると表1を再現できる。

## 参照

1. <a id="ref-1"></a> Kumakura D. Functional specialization and phenotypic plasticity: a mathematical modeling approach to microbial growth dynamics [dissertation]. Hokkaido University; 2025. [DOI](https://doi.org/10.14943/doctoral.k16276).

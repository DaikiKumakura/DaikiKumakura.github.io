培養曲線を六つの相に分ける方法では、細胞密度 $N$ の増加速度や加速度の極値が相の目印になる。博士論文の図2では、$N'$ が正から負に移る点が、正と負の定常相を分ける ([1](#ref-1))。同じモデルで初期基質量だけを下げると、この境界が消える条件を調べた。

## 細胞密度が最初から減る条件

基質量を $R$、増殖に配分する割合を $p$、代謝物量 $M$ で決まる正の環境収容力を $K(M)$ とする。論文の式では、$N'/N=\mu a_1 R p(1-N/K(M))-d$。$d$ は死滅率である。基質の流入がない場合、消費によって $R(t)\leq R(0)$ となる。$0\leq p\leq1$、$N\geq0$ だから、正の $N$ について次の上界を得る。

$$
N'/N\leq\mu a_1 R(0)-d.
$$

右辺が負なら、$N$ は全時刻で厳密に減り、図2の正の定常相の終点に当たる符号反転も起きない。この不等式は十分条件である。右辺が正の場合は、配分や密度の効果まで見なければ増殖の有無は決まらない。

## 図3の設定で初期基質量だけを変える

図3の流入ゼロの係数を用いた。数値はモデルの尺度であり、時刻は分である。$\mu=1$、$a_1=0.00025$、$d=0.01$ なので、不等式の境界は $R(0)=40$。図3と同じ $R(0)=100$ と、$R(0)=20$ を比較した。初期細胞密度は0.1、初期代謝物量は0とした。モデルの3式を四次ルンゲ・クッタ法で2,000分まで解き、各格子点で右辺から $N'$ を評価した。

**表1.** 刻み0.25分での結果。境界時刻は符号反転が検出された後側の格子点。

| Initial substrate | Max. cell density | First positive-to-nonpositive boundary (min) | Cell density at 2,000 min |
| ---: | ---: | ---: | ---: |
| 100 | 1.24264 | 356.75 | 0.16270 |
| 20 | 0.10000 | None | 0.00000354 |

刻みを0.5分にすると、100の例の境界は357.0分と検出された。20の例では解析上の減衰率の下限が毎分0.005なので、2,000分で $N$ は $0.1e^{-10}$、すなわち約0.00000454以下と計算できる。数値解もこの範囲に収まる。増殖が起きなければ、観察を延ばしてもこの相境界は現れない。培養一般の分類や、実験での生存期間を推定した結果ではない。

## データとコードの公開状況

[再現用ZIP](shared/microbial-growth-phase-boundaries/companion.zip)の `python analysis.py` で表1と刻み幅の比較を再計算できる。

## 参照

1. <a id="ref-1"></a> Kumakura, D. (2025). *Functional specialization and phenotypic plasticity: A mathematical modeling approach to microbial growth dynamics* [Doctoral dissertation, Hokkaido University]. [https://eprints.lib.hokudai.ac.jp/repo/huscap/all/95430/Daiki_Kumakura.pdf#page=19](https://eprints.lib.hokudai.ac.jp/repo/huscap/all/95430/Daiki_Kumakura.pdf#page=19) [Model; Fig. 2: [https://eprints.lib.hokudai.ac.jp/repo/huscap/all/95430/Daiki_Kumakura.pdf#page=33](https://eprints.lib.hokudai.ac.jp/repo/huscap/all/95430/Daiki_Kumakura.pdf#page=33); Fig. 3: [https://eprints.lib.hokudai.ac.jp/repo/huscap/all/95430/Daiki_Kumakura.pdf#page=34](https://eprints.lib.hokudai.ac.jp/repo/huscap/all/95430/Daiki_Kumakura.pdf#page=34).]

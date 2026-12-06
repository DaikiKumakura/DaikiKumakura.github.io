基質を使って増殖し、代謝物が蓄積すると増殖が抑えられるモデルでは、菌体濃度を時間ごとに測っても、培地の濃度スケールまで決まるとは限らない。増殖と解毒への配分を扱った三状態モデル ([1](#ref-1)) に、必要なら定数の基質供給を加え、どの係数をまとめて変えると菌体の軌道が保存されるかを調べた。

[Kumakura-Liteの記事](kumakura-lite-model-reduction.html)は同じ三状態モデルを縮約した。ここで扱うのは、三状態のまま観測の曖昧さを特定する問題である。

## 異なる実濃度で同じ菌体の軌道が生じる

菌体量を $N$、基質と代謝物の濃度を $R,M$ とし、配分を $p=R/(R+M+h)$、収容力を $K(M)=K_0+(K_1-K_0)e^{-fM}$ とする。増殖は $N'=\mu a_1RNp(1-N/K(M))-dN$。基質は $R'=\lambda-a_1RNp-b_1RN(1-p)$、代謝物は $M'=a_2RNp+b_2RN(1-p)-cMN(1-p)$。$\lambda$ は単位時間あたりの基質供給、$d$ は菌体の減少率である。

正の倍率 $k$ で $R,M,h,\lambda$ と初期の $R,M$ を拡大し、$\mu,f$ を $1/k$ 倍する。配分 $p$ と積 $fM,\mu R$ は不変。したがって $N'$ は同じで、$R',M'$ の右辺はそれぞれ $k$ 倍になる。初期菌体量も同じにすれば、解の一意性が成り立つ領域では全時刻で同じ $N(t)$ を得る。菌体を密に測るだけでは、この同値族を見分けられない。

**表1.** 無次元の数値例。$k=3$、時刻20。4次Runge–Kutta法、刻み0.01。

| System | Biomass | Substrate | Metabolite |
| --- | ---: | ---: | ---: |
| Original | 2.897 | 0.691 | 0.268 |
| Rescaled | 2.897 | 2.074 | 0.805 |

表1の計算を開始から時刻20まで照合すると、菌体量の最大差は $2.3\times10^{-15}$ 未満だった。この一致は代数的な対称性の検算で、測定の精度を表さない。既知の非ゼロの初期基質濃度、または正の濃度を独立に校正した一時点の測定は、この倍率を固定できる。別の同値性が残る可能性はあり、一点測れば全係数を決められるとはいえない。

## データとコードの公開状況

[再計算用ZIP](shared/microbial-growth-concentration-scale/companion.zip)にPythonコードと出力を収録した。

## 参照

1. <a id="ref-1"></a> Kumakura, D., Yamaguchi, R., Hara, A., & Nakaoka, S. (2023). Disentangling the growth curve of microbial culture. *Journal of Theoretical Biology*, *573*, Article 111597. [https://doi.org/10.1016/j.jtbi.2023.111597](https://doi.org/10.1016/j.jtbi.2023.111597)

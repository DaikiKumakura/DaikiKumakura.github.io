## 定義

パラメータの**プロファイル尤度**は、ほかのすべてのパラメータについて尤度を最大にしたものを、そのパラメータの値に対してプロットしたものである。パラメータが推定値から離れると、当てはまりがどれだけ悪くなるかを示す。

## 信頼区間

信頼区間は、プロファイルから、対数尤度の低下の2倍が閾値を下回る範囲として読める（カイ二乗分布から、パラメータ1つの95%では3.84）。Wald型の区間と違い、非対称にもなる。

## 有界と平ら

- **有界：** プロファイルが両側で上がり、データがパラメータを決めている。
- **平ら、または片側だけ：** 片側または両側で、プロファイルが最大の近くにとどまり、データは値を区別できない。これは[実用的識別可能性](practical-identifiability-ja.html)の問題で、モデルの構造が原因なら[構造的識別可能性](structural-identifiability-ja.html)の問題である。

## このサイトでは

Rパッケージ[pkident](../software/pkident.html)は、nlmixr2の当てはめの尤度プロファイルを、有界か平らかに分類し、平らなプロファイルが、モデルの性質かデータの性質かを見分ける。[nimotuzumabの解析](../writing/nimotuzumab-poppk.html)は、データがどこまで複雑なモデルを支えられるかを問う。

## 参照

- [Raue et al. Structural and practical identifiability analysis of partially observed dynamical models by exploiting the profile likelihood. Bioinformatics. 2009.](https://doi.org/10.1093/bioinformatics/btp358)

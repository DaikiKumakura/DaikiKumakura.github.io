## 定義

**個体間変動（IIV、被験者間変動）**は、クリアランスなどのPKパラメータが、患者の間でどれだけ違うかである。母集団モデルでは変量効果で、通常は対数正規分布をとる。個人のパラメータは、典型値にexp(η)をかけた値で、ηは分散**ω²**の正規分布に従う。

## 変動係数への換算

対数正規分布では、**CV ≈ √(exp(ω²) − 1)**である。分散0.134は、変動係数約38%に相当する。

## 残差誤差とは別

IIVは、パラメータの患者間の違いを表す。**残差誤差**は、各観測値と、その患者のモデルの予測値との、残りの差である。両者は別々に推定する。

## このサイトでは

再実装したpembrolizumabのモデルは、クリアランスのIIVが38% CV、分布容積が21% CVで、[抗PD-1抗体の解析](../writing/fixed-vs-weight-dosing.html)での曝露のばらつきは、これらと体重から生じている。[mosunetuzumabの再実装](../writing/mosunetuzumab-public-pk.html)は、シミュレーションの前に、変量効果の共分散行列が正定値であることを確かめている。[母集団PKモデル](population-pk-nlme-ja.html)も参照。

## 参照

- [FDA. Population Pharmacokinetics. 2022.](https://www.fda.gov/media/128793/download)
- [Mould & Upton. Basic Concepts in Population Modeling, Simulation, and Model-Based Drug Development—Part 2. CPT Pharmacometrics Syst Pharmacol. 2013.](https://doi.org/10.1038/psp.2013.14)

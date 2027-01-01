Fioreらは、[Fig. 3](https://www.nature.com/articles/s41392-026-02827-w#Fig3)で改変群と対照群のナチュラルキラー（NK）細胞が初期値の約20倍と16倍に増えたと報告し、別の実験で標的細胞の減少を測定した ([1](#ref-1))。増殖倍率の比は1.25だが、この比を別の殺傷実験へ持ち込んでも、標的が受けたNK細胞への曝露は分からない。

## 同じ標的減少を生む二つの計算

説明用に、標的細胞の自然増殖を対照で補正し、補正後の生存割合を \(\exp(-kA)\) とする。\(A\)は観察窓内に生存するNK細胞数の時間積分、\(k\)はその単位あたりの殺傷係数とする。対照を\(A = 1\)、\(k = 0.4\)とすると、生存割合は67.0%。Aだけを2倍にしても、\(k\)だけを2倍にしても、生存割合は44.9%になる。

この数値は患者や原著の測定値ではない。標的減少から分かるのは、この仮定の下で積kAがどれだけ変わったかまでである。終点の細胞数が等しくても、途中の生存数が違えば\(A\)は異なる。二つの寄与を分けるには、ドナーと標的、観察窓を揃えた生存NK細胞数の時系列と標的の測定が必要になる。

## データとコードの公開状況

[再計算用ZIP](shared/nk-cell-exposure-killing/companion.zip)で `python analysis.py` を実行すると本文の値を再現できる。

## 参照

1. <a id="ref-1"></a> Fiore, P. F., Forcelloni, S., Moretta, L., Assenza, M. R., Orecchia, P., Bilotta, M. T., Machwirth, M., Shpati, T., Sanvi, L. W., Haas, D., Vitozzi, S., Giansanti, M., Nazio, F., Tumino, N., Caruana, I., & Vacca, P. (2026). Multifunctional-engineered NK cells overcome tumor immunosuppression by combining PD-L1 and HLA-E targeting and endogenous IL15 production. *Signal Transduction and Targeted Therapy*, *11*(1), Article 269. [https://doi.org/10.1038/s41392-026-02827-w](https://doi.org/10.1038/s41392-026-02827-w)

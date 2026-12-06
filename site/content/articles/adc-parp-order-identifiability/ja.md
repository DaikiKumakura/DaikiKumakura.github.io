B7-H4抗体薬物複合体AZD8205とPARP1阻害薬AZD5305の併用は前臨床モデルで検討された ([1](#ref-1))。ここで問うのは、対照・各単剤・一つの併用条件を比較したとき、その情報だけから二つの投与順序の差が分かるかである。

## 併用の比較と順序の比較

仮想例として、共通時点の生存細胞割合を、対照1、単剤A 0.70、単剤B 0.80、同時併用0.40と置く。単剤が独立に生存割合を下げる参照なら積は0.56で、同時併用はこれより0.16低い。

同時併用の値を固定しても、順序A→BとB→Aの生存割合をそれぞれ0.30と0.60に置くことも、逆に置くこともできる。四つの観測値はどちらでも同じで、順序差はマイナス0.30とプラス0.30になる。値は仮想例であり、原著の実測値ではない。

## 読み取れる範囲

同時併用の比較に使った参照と観察時点を固定しても、順序の効果には順序そのものの比較が必要である。比較がある場合も、薬剤間隔や観察時点が異なれば順序だけの寄与とは区別する必要がある。

## データとコードの公開状況

[再計算用ZIP](shared/adc-parp-order-identifiability/companion.zip)で `python analysis.py` を実行すると本文の数値が得られる。

## 参照

1. <a id="ref-1"></a> Kinneer, K., Wortmann, P., Cooper, Z. A., Dickinson, N. J., Masterson, L., Cailleau, T., Hutchinson, I., Vijayakrishnan, B., McFarlane, M., Ball, K., Davies, M., Lewis, A., Huang, Y., Rosenbaum, A. I., Yuan, J., Chesebrough, J., Anderton, J., Monks, N., Novick, S., . . . Sapra, P. (2022). Design and preclinical evaluation of a novel B7-H4–directed antibody–drug conjugate, AZD8205, alone and in combination with the PARP1-selective inhibitor AZD5305. *Clinical Cancer Research*, *29*(6), 1086–1101. [https://doi.org/10.1158/1078-0432.CCR-22-2630](https://doi.org/10.1158/1078-0432.CCR-22-2630)

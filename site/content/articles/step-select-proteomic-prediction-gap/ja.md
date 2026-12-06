STEP 1・2のセマグルチド試験では、血清タンパク質を開始時と68週時に測定し、27タンパク質から算出する心血管リスクスコアの変化も報告した ([1](#ref-1))。一方、SELECTの学会報告では、別の70タンパク質スコアと主要心血管イベント（MACE）の関連を調べている ([2](#ref-2))。二つの報告をつなぐには、同じスコア、測定時点、観察対象を区別する必要がある。

## イベント数を固定しても予測性能は決まらない

SELECTの主要報告で、セマグルチド群は8,803人中569人にMACEが発生した ([3](#ref-3))。この人数を使った**仮想例**として、1,761人（約20%）である二値のマーカーが陽性だったとする。陽性者の実測値を報告する例ではない。全員にマーカーがあり、イベント有無が分かる単純な設定で、陽性かつイベントありの人数は0〜569人を取り得る。たとえば、すべてのイベントが陽性側なら陽性者のイベント割合は32.3%、陰性者は0%。すべて陰性側なら陽性者は0%、陰性者は8.1%である。いずれも陽性者数と全イベント数は同じである。

SELECTの実際の解析はイベントまでの時間と追跡を考慮する。ここでの割合は、時間と打ち切りを省いた表の計算であり、SELECTでの予測性能や治療効果を推定していない。治療後マーカーを検証するには、測定時点で生存しイベントのない参加者について、測定値とその後のイベントを対応させる必要がある。治療によるマーカー変化、個人の予後予測、治療効果を代替できるかはそれぞれ別の問いである。

## データとコードの公開状況

[再現用ZIP](shared/step-select-proteomic-prediction-gap/companion.zip)の `python analysis.py` で本文の仮想例を再現できる。

## 参照

1. <a id="ref-1"></a> Maretty, L., Gill, D., Simonsen, L., Soh, K., Zagkos, L., Galanakis, M., et al. (2025). Proteomic changes upon treatment with semaglutide in individuals with obesity. *Nature Medicine*, *31*(1), 267–277. [https://pmc.ncbi.nlm.nih.gov/articles/PMC11750704/](https://pmc.ncbi.nlm.nih.gov/articles/PMC11750704/) [Article and Figures 1–3.]
2. <a id="ref-2"></a> Dermit, M., et al. (2026). 1685-P: Exploring semaglutide's effect on the ASCVD-related proteomic signature and their prediction of MACE in SELECT [Conference abstract]. *Diabetes*, *75*(Suppl 1), 1685-P. [https://diabetesjournals.org/diabetes/article/75/Supplement_1/1685-P/167714/1685-P-Exploring-Semaglutide-s-Effect-on-the-ASCVD](https://diabetesjournals.org/diabetes/article/75/Supplement_1/1685-P/167714/1685-P-Exploring-Semaglutide-s-Effect-on-the-ASCVD)
3. <a id="ref-3"></a> Lincoff, A. M., Brown-Frandsen, K., Colhoun, H. M., Deanfield, J., Emerson, S. S., Esbjerg, S., Hardt-Lindberg, S., Hovingh, G. K., Kahn, S. E., Kushner, R. F., Lingvay, I., Oral, T. K., Michelsen, M. M., Plutzky, J., Tornøe, C. W., & Ryan, D. H. (2023). Semaglutide and cardiovascular outcomes in obesity without diabetes. *New England Journal of Medicine*, *389*(24), 2221–2232. [https://doi.org/10.1056/NEJMoa2307563](https://doi.org/10.1056/NEJMoa2307563)

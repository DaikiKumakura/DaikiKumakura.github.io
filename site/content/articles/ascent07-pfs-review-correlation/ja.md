ASCENT-07は、内分泌療法後に初回化学療法の候補となるホルモン受容体陽性・HER2陰性の進行乳がんで、サシツズマブ ゴビテカンと医師選択の化学療法を比較した無作為化第3相試験である。690人の試験で、無増悪生存期間（PFS）のハザード比（HR）は盲検下の独立中央判定で0.85（95%信頼区間0.69〜1.05）、治験医師判定で0.78（0.64〜0.93）だった。中央判定が主要評価項目で、P値は0.130。治験医師判定のP値は名目値0.008だった ([1](#ref-1))。二つのP値が違うことと、二つの効果推定値の差に根拠があることを分けて考える。

## 推定値の差を測るには共分散が要る

比較する量を、治験医師判定のHRを中央判定のHRで割った値とした。点推定は\(0.78/0.85 = 0.918\)。各信頼区間の対数尺度での幅から標準誤差を求め、二つの対数HRの推定誤差に仮定した相関を置いて、比の近似95%区間を計算した。相関は同一患者の判定一致率ではなく、二つの効果推定値の間の相関を指す。

**表1. 推定値の相関を変えたHR比の近似95%区間。**

| Assumed correlation | Investigator HR / central-review HR | Approximate 95% interval |
| ---: | ---: | ---: |
| 0.00 | 0.918 | 0.693 to 1.215 |
| 0.50 | 0.918 | 0.752 to 1.120 |
| 0.90 | 0.918 | 0.837 to 1.006 |
| 0.95 | 0.918 | 0.858 to 0.981 |

表1では、相関を0.90とすると区間に1が含まれ、0.95とすると含まれなかった。公表された区間から二つの推定値の共分散は分からない。表1は丸められた数値に基づくWald型の感度分析であり、実際の判定間差の検定ではない。

## 差が生じた理由を調べるには

仮に判定間の差が確認できても、集計HRだけでは原因を区別できない。進行判定の日付、画像が中央に届かなかった症例、打切り方の違いのいずれも影響し得る。原因を調べるなら同じ患者の判定日・打切り理由を突き合わせる必要がある。主要評価項目の結果は、中央判定の事前に定めた解析で読む。

## 再現用資料

[相関の感度分析のコードと結果](shared/ascent07-pfs-review-correlation/ascent07-pfs-review-correlation.zip)。

## 参照

1. <a id="ref-1"></a>Jhaveri, K. L., Park, Y., Barrios, C., Curigliano, G., Iwata, H., Cortés, J., et al. (2026). Sacituzumab govitecan vs chemotherapy as first therapy after endocrine therapy in HR+/HER2− (IHC 0, 1+, 2+/ISH−) metastatic breast cancer: Primary results from ASCENT-07 [Abstract GS1-09]. *Clinical Cancer Research*, *32*(4 Suppl), GS1-09. [https://aacrjournals.org/clincancerres/article-split/32/4_Supplement/GS1-09/772427/Abstract-GS1-09-Sacituzumab-govitecan-vs](https://aacrjournals.org/clincancerres/article-split/32/4_Supplement/GS1-09/772427/Abstract-GS1-09-Sacituzumab-govitecan-vs) [Abstract and results table.]

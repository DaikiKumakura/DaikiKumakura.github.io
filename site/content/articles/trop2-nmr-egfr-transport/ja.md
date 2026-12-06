細胞内のTROP2染色の局在を表す正規化膜比（NMR）が、ダトポタマブ デルクステカン（Dato-DXd）の効果を見分ける手掛かりになるか。ELCCの発表はEGFR変異陽性の非扁平上皮非小細胞肺がんを対象に、TROPION-Lung01とLung05のDato-DXd単剤群をプールした ([1](#ref-1))。併用を評価したORCHARDは以下の計算から外した。 陽性の定義は、腫瘍細胞の75%以上でNMRが0.56以下であること。

## 単剤群内で見えた差

表1の出典は学会発表の図2。無増悪生存期間について報告された陽性対陰性のハザード比は0.95（95%信頼区間0.53〜1.72）だった。奏効率の陽性群と陰性群の差を、独立2群のWilson区間に基づくNewcombe法で計算すると、−16.5パーセントポイント（近似95%区間−38.6〜8.0）だった。単剤群内の関連を記述する区間で、試験の構成差や評価不能例の影響は調整していない。

| Measure | NMR positive | NMR negative |
|---|---:|---:|
| Evaluable patients | 45 | 23 |
| Objective responses | 18 (40.0%) | 13 (56.5%) |
| Median progression-free survival | 5.8 months | 5.7 months |

**表1.** 発表資料の単剤・評価可能集団における成績。

## 検体と対照の二つの制約

検体評価が可能だったのは68/115人（59.1%）。評価できなかった47人のNMR分類を未知とすると、全115人での陽性割合は、全員陰性の場合の45/115（39.1%）から全員陽性の場合の92/115（80.0%）まで取り得る。この境界は陽性割合に関するもので、奏効との関連の範囲ではない。

NMR陽性と陰性を単剤群内で比較しても、対照治療に比べた上乗せ効果の差は推定できない。比較対象がある非扁平上皮・治療標的となるゲノム異常なしの集団での交互作用 ([2](#ref-2)) を、今回のEGFR変異集団へ直接移す根拠にはならない。今回のデータから言えるのは、評価可能な単剤群ではNMRによる明瞭な層別が確認できず、標本の精度も限られるということまでである。

## データとコードの公開状況

[再現用ZIP](shared/trop2-nmr-egfr-transport/companion.zip)の `python analysis.py` で奏効率差の区間と陽性割合の境界を再計算できる。

## 参照

1. <a id="ref-1"></a> Sands, J., Lisberg, A., Le, X., Shum, E., Hendriks, L., Yu, H., Riess, J., Goto, Y., Piotrowska, Z., Tang, K., Harper, J., Pölsterl, S., Failmezger, H., Vonficht, D., Chiaverelli, R., Lehman, J., Fraenkel, P., Zebger-Gong, H., Goldberg, S., & Ahn, M.-J. (2026). 42P TROP2 normalised membrane ratio (NMR) assessed by quantitative continuous scoring (QCS): Association with clinical outcomes with datopotamab deruxtecan (Dato-DXd) ± osimertinib (osi) in EGFR-mutated (EGFRm) NSCLC. *ESMO Open*, *11*, Article 106349. [https://doi.org/10.1016/j.esmoop.2026.106349](https://doi.org/10.1016/j.esmoop.2026.106349)
2. <a id="ref-2"></a> Garassino, M. C., Ahn, M.-J., Schick, M., Kapil, A., Paz-Ares, L., Lisberg, A., Johnson, M. L., Pérol, M., Shimizu, T., Heist, R., Spira, A., Okamoto, I., Girard, N., Cornelissen, R., Pons-Tostivint, E., Hong, M. H., Zwirtes, R., Chiaverelli, R., Rebelatto, M., . . . Sands, J. (2026). Normalized membrane ratio of TROP2 as a predictor of clinical outcomes with datopotamab deruxtecan in non-small-cell lung cancer. *Nature Medicine*. [https://doi.org/10.1038/s41591-026-04716-9](https://doi.org/10.1038/s41591-026-04716-9)

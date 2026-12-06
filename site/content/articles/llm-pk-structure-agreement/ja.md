PAGE 2026の報告では、大規模言語モデルを使った母集団薬物動態のモデル探索は、Claude Sonnet 4.5を用いた初期評価で合成データ10件中7件で生成構造を回復し、実データ4件中1件で文献モデルと構造が一致した ([1](#ref-1))。どちらも構造が一致した件数だが、照合先は異なる。

## 生成した構造と文献に載った構造

合成データでは、どの構造からデータを作ったかが分かっている。報告では、1コンパートメントは4/4、2コンパートメントは2/4、3コンパートメントは1/2で一致した。合計7/10という結果は同じデータセットを使った5回の実行で一貫していた。50件の独立な試験を集めた結果とは区別する必要がある。

実データでは、公開済みの文献モデルが比較先だった。文献と異なるモデルが選ばれたテオフィリンとワルファリンで、抄録はベイズ情報量規準（BIC）の改善幅をそれぞれ61、200と報告している ([1](#ref-1))。BICで選ばれる構造と、文献と同じ構造はここでは一致していない。BICの差だけでは、別の条件での予測や生物学的機序は検証できない。診断を強化してClaude Opus 4.5で再評価すると、合成データの不一致3件中2件が解消した。薬剤名をあらかじめ与える別条件ではイリノテカンの文献構造も回復した。

## 小さな件数で一致率がどれだけ動き得るか

表1では、各集合の中で独立かつ同じ成功確率を仮定し、二項分布からClopper–Pearsonの95%区間を求めた。難しさの異なる課題を集めた評価なので、区間はその前提で小標本の幅を表す計算例である。

**表1. 異なる一致基準に対する二項区間の計算例。**

| Evaluation | Matches | Observed fraction | Illustrative exact 95% interval |
| --- | ---: | ---: | ---: |
| Recovery of generating structure in synthetic datasets | 7/10 | 70.0% | 34.8% to 93.3% |
| Agreement with published model in clinical datasets | 1/4 | 25.0% | 0.6% to 80.6% |

偶然の一致率を測るには、比較対象とする探索方法や候補構造、計算予算をそろえる必要がある。この抄録の集計からはそれらを固定した偶然一致の基準を計算できない。構造回復、文献一致、外部データへの予測を別々に記録すれば、モデル探索がどこまで役立ったかを判断しやすい。

## 再現用資料

[二項区間の計算コードと出力](shared/llm-pk-structure-agreement/llm-pk-structure-agreement.zip)。

## 参照

1. <a id="ref-1"></a>Ferrara R, Soucail M, Gertner V, Gattacceca F, Benzekry S. Large-language-model-guided discovery of population pharmacokinetic structural models: Evaluation across synthetic and real data. PAGE 34. 2026. Abstract 11949. [Conference abstract](https://www.page-meeting.org/Abstracts/large-language-model-guided-discovery-of-population-pharmacokinetic-structural-models-evaluation-across-synthetic-and-real-data/).

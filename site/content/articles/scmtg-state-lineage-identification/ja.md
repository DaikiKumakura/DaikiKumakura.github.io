単一細胞の時系列では、各時点で別の細胞を測ることがある。scMTGのプレプリントは、細胞を時点間で対応付けていないデータから状態表現と遷移を学習し、欠けた時点の補間と時点間の遷移推定を別の課題として評価している ([1](#ref-1))。この区別が必要な理由を、二状態の仮想例で確かめる。

## どの時点にも同じ比率が現れる二つのモデル

状態AとBの割合がともに0.5から始まるとする。単位時間当たりの連続時間遷移率を、AからB、BからAともに $q$ とする。各状態への流入と流出が釣り合うため、任意の時点の割合は0.5ずつである。一方、Aから出発して間隔1の観察でBにいる確率は $(1-e^{-2q})/2$ となる。これは途中で少なくとも一度状態が変わる確率とは区別される。

$q=0$ と $q=\log(5)/2$ を比較した。どちらのモデルも任意の時点で同じ分布を返すが、最初にAだった細胞が次にBである確率は、後者では0.40になる。

**表1.** 二状態の仮想モデル。時点間の観察間隔を1とした。

| Model | One-step probability of ending in the other state | State B at next time | State B next given start A |
| --- | ---: | ---: | ---: |
| No switching | 0.00 | 0.50 | 0.00 |
| Symmetric switching | 0.40 | 0.50 | 0.40 |

この例では、状態分布の誤差をどの時点でもゼロにできる。Aから出発した細胞の行き先を評価すると、二つのモデルは40パーセントポイント異なる。細胞の対応を含む観測や、許される遷移率を制約する情報があれば、候補を絞れる場合がある。本例は定常分布を用いた識別性の説明であり、scMTGの学習、デモの再実行、実測の系譜との比較は扱っていない。

## データとコードの公開状況

[再現用ZIP](shared/scmtg-state-lineage-identification/companion.zip)の `python analysis.py` で表1を再計算できる。

## 参照

1. <a id="ref-1"></a> Cui, X., Wang, H., Gao, Z., Jiang, R., Wong, W. H., & Liu, Q. (2026, June 6). *scMTG reconstructs single-cell temporal dynamics with Markov transition generators* [Preprint]. openRxiv. [https://doi.org/10.64898/2026.06.04.730241v2](https://doi.org/10.64898/2026.06.04.730241v2) · [Code](https://github.com/liuq-lab/scMTG).

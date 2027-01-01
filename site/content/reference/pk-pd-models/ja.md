PK/PDモデルは、濃度の時間推移と薬理反応をつなぐ（[FDA. Exposure–Response Relationships: Study Design, Data Analysis, and Regulatory Applications. 2003.](https://www.fda.gov/regulatory-information/search-fda-guidance-documents/exposure-response-relationships-study-design-data-analysis-and-regulatory-applications)）。

直接効果のEmaxモデルでは、同じ濃度には同じ効果が対応する。濃度が1時間後、バイオマーカーが6時間後にピークに達する場合、時系列測定は、作用部位への移行の遅れとバイオマーカーの代謝回転の遅さを区別する手がかりになる。両方で遅れが生じ得るため、時間差だけでは機序は特定できない。

## PK/PDモデルの種類

| モデル | 表すもの | 主な用途 |
| --- | --- | --- |
| [Emax・Hillモデル](emax-hill-model-ja.html) | 効果が同じ時点の濃度に従い、上限をもつ | 遅れのない受容体介在性の効果 |
| [効果コンパートメント](effect-compartment-ja.html) | 作用部位への薬物移行の遅れ | 血漿中濃度より遅れる効果 |
| [間接反応モデル](indirect-response-model-ja.html) | 薬が反応の産生や消失を変える | 代謝回転のあるバイオマーカー |
| [標的介在性薬物動態（TMDD）](target-mediated-drug-disposition-ja.html) | 標的への結合が薬自身の動態を変える | クリアランスが飽和する抗体 |
| [腫瘍増殖抑制（TGI）](tumor-growth-inhibition-ja.html) | 腫瘍の増殖と治療による抑制 | 用量と腫瘍径の推移の関係 |
| [定量的システム薬理学](qsp-ja.html) | 相互作用する生物学的過程 | 機序や併用に関する問い |

## 選び方

効果を濃度に対して時間順に描く。濃度の上昇時と下降時で効果が同じなら、直接効果モデルで足りることがある。軌跡が輪になる（ヒステリシス）なら遅れがあり、機序と複数用量のデータから、効果コンパートメントか間接反応かを決める。問いに答えられる最も単純なモデルを使い、パラメータを解釈する前に[識別可能性](practical-identifiability-ja.html)を確かめる。

## 関連項目

- [EmaxとHillモデル](emax-hill-model-ja.html)
- [間接反応モデル](indirect-response-model-ja.html)
- [効果コンパートメントモデル](effect-compartment-ja.html)

## 参照

- [FDA. Exposure–Response Relationships: Study Design, Data Analysis, and Regulatory Applications. 2003.](https://www.fda.gov/regulatory-information/search-fda-guidance-documents/exposure-response-relationships-study-design-data-analysis-and-regulatory-applications)

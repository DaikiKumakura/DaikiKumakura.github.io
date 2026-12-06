Anthropicの技術報告では、未公表の合成課題4件に対してClaudeの3モデルが各1回ずつ経路を提案した。12回とも経路が返ったが、そのうち1案は描画を読み違え、目的物とは別のジアステレオマーを標的としていた。提案経路はすべて実験未実施だった ([1](#ref-1))。この報告で数えられる成果を、出力・標的照合・実験の段階ごとに整理した。

## 経路が返ることと実験で確かめること

**表1.** 報告から確認できる件数。分母はモデルと標的の組合せ12件。

| Evidence in the report | Runs | Share of the 12 runs |
| --- | ---: | ---: |
| Returned a route | 12 | 100.0% |
| Had a reported target-identity error | 1 | 8.3% |
| Were attempted experimentally | 0 | 0.0% |

立体化学の誤りが明記されたのは1件（1/12、8.3%）だった。これは報告に記載された誤りの割合で、残り11件について全段階が検証済みであることを意味しない。該当例では図の二つの結合の向きを読み違えた。反応の先例を評価する前に、提案の最終生成物と依頼された構造を立体化学も含め照合できる ([1](#ref-1))。

研究者は化学的な妥当性を評価し、研究室で実際に検討した反応と重なる部分も報告した。その判断は、提案経路を通して目的物を単離・同定した実績とは区別される。実験実施は0/12なので、実験実施例あたりの合成成功率は算出できない。仮に全経路を試すとした場合、正しい目的物まで到達する件数について、この資料から置ける上限は元の経路を修正しない条件で11件、下限は0件である。これは実験成績の予測区間ではない。同じ4標的を各モデルが扱っており、件数を独立した12標的としても扱えない。

## データとコードの公開状況

[再現用ZIP](shared/claude-synthesis-validation-stages/companion.zip)の `analysis.py` をPython 3で実行すると、表の割合と件数範囲を再計算できる。

## 参照

1. <a id="ref-1"></a> Anthropic. (n.d.). *Blind tests of Claude on unpublished total syntheses* [Technical report]. [https://assets.claude.com/d9fab5459563a779c65b97040ad4d2e41f0b9464.pdf#page=4](https://assets.claude.com/d9fab5459563a779c65b97040ad4d2e41f0b9464.pdf#page=4) [Overview and Newhouse test.]

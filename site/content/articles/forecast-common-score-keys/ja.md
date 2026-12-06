予報モデルが評価を受けた地点と日が違えば、平均スコアには問題の難しさの違いも入る。NEON生態予報チャレンジは確率予報を連続順位確率スコア（CRPS）で評価する。値は小さいほどよい ([1](#ref-1))。公開採点アーカイブの3モデルを取り上げ、各モデルの利用可能な全スコアと、同じ予報条件下での差を比較した ([2](#ref-2))。

## 地点と予報起点と対象日時で突き合わせる

水質データの溶存酸素を対象とした。対象日が2023年7月1日〜8月28日のファイルを取得し、UTCの日付で予報起点と対象日の差が7日の行のうち、観測値が有限で、CRPSが有限かつ非負の行を抽出した。地点、起点、対象日時の組でモデルを突き合わせ、共通キーでは観測値の一致も確認した。

いずれかで採点値が得られた593キーのうち、3モデルに共通したのは29地点の537キーだった。条件を満たした対象日は7月1日〜25日で、それ以降の7日先レコードには観測値とCRPSがなかった。共通スコアの予報起点は6月24日〜7月18日に含まれた。表1の対象割合は593キーを基準とする。

**表1. 利用可能な全スコアと共通キーでのCRPS。**

| Model | Available keys | Share of union | Mean CRPS on available keys | Mean CRPS on common keys |
| --- | ---: | ---: | ---: | ---: |
| xgboost_temp_oxygen_parallel | 560 | 94.4% | 0.420 | 0.419 |
| persistenceRW | 593 | 100.0% | 0.517 | 0.520 |
| air2waterSat_2 | 544 | 91.7% | 0.951 | 0.936 |

表1では、537件にそろえても順位は同じだった。共通キーでpersistenceRWからxgboost_temp_oxygen_parallelを引いた平均CRPS差は0.100。地点ごとに平均してから29地点を等重みにした場合も、3モデルの順は変わらなかった。

利用可能なスコアの割合は、対象期間に予定されていた全予報の提出率ではない。全モデルで未採点のキーは分母に入らず、共通集合は3モデルが評価された問題に限られる。そのためこの比較から、全運用期間でも同じ順位だったかは判断できない。

## 再現用資料

[取得・集計コードと結果](shared/forecast-common-score-keys/forecast-common-score-keys.zip)。固定版からParquetを取得し、DuckDBで集計した。

## 参照

1. <a id="ref-1"></a>Ecological Forecasting Initiative Research Coordination Network. (2024, April 10). *NEON Ecological Forecasting Challenge documentation*. [https://projects.ecoforecast.org/neon4cast-docs/Evaluation.html#scoring-metric-continuous-ranked-probability-score](https://projects.ecoforecast.org/neon4cast-docs/Evaluation.html#scoring-metric-continuous-ranked-probability-score) [Section 6.1, scoring metric.]
2. <a id="ref-2"></a>Ecological Forecasting Initiative. (n.d.). *neon4cast-scores* [Data set]. Hugging Face. [https://huggingface.co/datasets/eco4cast/neon4cast-scores/tree/7dbc0b56b5e9b16f998c23ff5d8ece266d23e449/parquet/aquatics](https://huggingface.co/datasets/eco4cast/neon4cast-scores/tree/7dbc0b56b5e9b16f998c23ff5d8ece266d23e449/parquet/aquatics) [Aquatics archive at revision 7dbc0b56b5e9b16f998c23ff5d8ece266d23e449.]

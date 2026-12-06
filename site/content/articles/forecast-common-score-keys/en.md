When forecasts are scored on different sites and dates, differences in difficulty can contribute to differences in mean scores. The NEON Ecological Forecasting Challenge scores probabilistic forecasts with the continuous ranked probability score (CRPS), where lower is better ([1](#ref-1)). I selected three models from the public scoring archive and compared their scores on available records with scores on the same forecast cases ([2](#ref-2)).

## Matching site, forecast origin, and target timestamp

I selected dissolved-oxygen records from the aquatic dataset. I downloaded files for target dates between July 1 and August 28, 2023, and kept records where the forecast origin date was seven calendar days before the target date in UTC, the observation was finite, and CRPS was finite and nonnegative. I matched records by site, origin, and target timestamp, then checked that the observations agreed on common keys.

Of 593 keys with a score for at least one model, 537 across 29 sites had scores for all three. Scored target dates ran from July 1 to July 25. Records at the seven-day horizon after July 25 had missing observations and scores. The matched forecast origins ranged from June 24 to July 18. Table 1 uses the 593 score keys as the denominator for coverage.

**Table 1. CRPS on available records and on matched forecast cases.**

| Model | Available keys | Share of union | Mean CRPS on available keys | Mean CRPS on common keys |
| --- | ---: | ---: | ---: | ---: |
| xgboost_temp_oxygen_parallel | 560 | 94.4% | 0.420 | 0.419 |
| persistenceRW | 593 | 100.0% | 0.517 | 0.520 |
| air2waterSat_2 | 544 | 91.7% | 0.951 | 0.936 |

In Table 1, restricting the comparison to 537 cases leaves the ranking unchanged. On those cases, the mean CRPS for persistenceRW minus the mean CRPS for xgboost_temp_oxygen_parallel was 0.100. Averaging within each site and weighting all 29 sites equally also preserved the ranking.

Coverage among scored keys differs from the submission rate among all expected forecasts. The denominator excludes keys with no score for any model, and the matched keys cover cases on which all three received scores. The exercise does not establish the ranking over the full operational period.

## Reproduction materials

[Data retrieval and analysis scripts with results](shared/forecast-common-score-keys/forecast-common-score-keys.zip). The scripts retrieve Parquet partitions from the pinned archive and summarize them with DuckDB.

## References

1. <a id="ref-1"></a>Ecological Forecasting Initiative Research Coordination Network. (2024, April 10). *NEON Ecological Forecasting Challenge documentation*. [https://projects.ecoforecast.org/neon4cast-docs/Evaluation.html#scoring-metric-continuous-ranked-probability-score](https://projects.ecoforecast.org/neon4cast-docs/Evaluation.html#scoring-metric-continuous-ranked-probability-score) [Section 6.1, scoring metric.]
2. <a id="ref-2"></a>Ecological Forecasting Initiative. (n.d.). *neon4cast-scores* [Data set]. Hugging Face. [https://huggingface.co/datasets/eco4cast/neon4cast-scores/tree/7dbc0b56b5e9b16f998c23ff5d8ece266d23e449/parquet/aquatics](https://huggingface.co/datasets/eco4cast/neon4cast-scores/tree/7dbc0b56b5e9b16f998c23ff5d8ece266d23e449/parquet/aquatics) [Aquatics archive at revision 7dbc0b56b5e9b16f998c23ff5d8ece266d23e449.]

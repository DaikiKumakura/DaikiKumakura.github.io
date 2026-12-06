Synthetic data lets us specify a ground truth and check whether evaluation code returns the intended value. In predictive comparisons, stating the question, data-generating mechanism, methods, and metric makes it possible to trace the conditions under which a result holds ([1](#ref-1)). What happens to the ranking of two fixed prediction rules when just one part of the mechanism changes?

## Changing the behavior of one measurement

The binary label takes 0 and 1 with equal probability. Two features are available. A measurement agrees with the label 75% of the time, and a proxy depends on the setting in which the data were collected. The proxy agrees with the label 90% of the time in the development setting and 10% in a different setting. The two agreement events are independent conditional on the label. Each prediction rule simply returns one of the features. The rules are fixed, with no training or tuning by setting.

For each setting I enumerated all 80 equally weighted cases from the two label values, four outcomes that determine measurement agreement, and ten outcomes that determine proxy agreement. The measurement agrees in three of its four outcomes. The proxy agrees in nine of its ten outcomes in development and in one of ten in the shifted setting. Accuracy is the number correct divided by 80. There is no Monte Carlo error.

| Feature used to predict | Development setting | Shifted setting |
| --- | ---: | ---: |
| Measurement | 60/80 (75%) | 60/80 (75%) |
| Proxy | 72/80 (90%) | 8/80 (10%) |

The proxy rule leads by 15 percentage points in development and trails by 65 after the shift. When accuracy is estimated from a finite independent sample drawn from the development mechanism, increasing the sample size improves precision for that setting. To determine the ranking in the shifted setting, we need separate evidence about how the proxy relates to the label there. Relationships that persist across settings are also a subject of research on predictive models under dataset shift ([2](#ref-2)).

## What the example supports about real data

The example verifies that the calculation reproduces known proportions and shows that changing how the proxy agrees with the label can reverse the ranking. All values are assumptions. The example provides no estimate of the size of a shift in practice. A real-data claim would require specifying the target population, measurement conditions, and label definition, then obtaining independent observations under those conditions.

## Data and code availability

Run `python analysis.py` from the [reproducibility ZIP](shared/synthetic-data-external-validity/companion.zip) to enumerate both settings and calculate the accuracies. The script defines its own inputs and uses only the Python standard library. It was checked with Python 3.12.4.

## References

1. <a id="ref-1"></a> Morris, T. P., White, I. R., & Crowther, M. J. (2019). Using simulation studies to evaluate statistical methods. *Statistics in Medicine*, *38*(11), 2074–2102. [https://doi.org/10.1002/sim.8086](https://doi.org/10.1002/sim.8086)
2. <a id="ref-2"></a> Subbaswamy, A., Schulam, P., & Saria, S. (2019). Preventing failures due to dataset shift: Learning predictive models that transport. *Proceedings of Machine Learning Research*, *89*, 3118–3127. [https://proceedings.mlr.press/v89/subbaswamy19a.html](https://proceedings.mlr.press/v89/subbaswamy19a.html)

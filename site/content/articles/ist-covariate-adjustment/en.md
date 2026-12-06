Covariate adjustment in a randomized trial can change both an estimate and its precision. In the International Stroke Trial (IST), the conditional odds ratio for aspirin assignment was 0.938 and the marginal odds ratio standardized from the same fitted model was 0.948. Comparing adjusted and unadjusted results starts by aligning their estimands.

## Three estimates in the same population

IST used factorial randomization for aspirin and heparin ([1](#ref-1)). From the 19,435 records in the corrected public release, I selected 19,244 with ascertainable outcomes and the covariates used here. Unknown outcomes accounted for 191 exclusions and covariate missingness none. The analyzed groups included 9,616 assigned aspirin and 9,628 assigned no aspirin. The outcome was death or dependency recorded at the six-month follow-up. I did not construct an exact 180-day endpoint. The treatment variable was randomized aspirin assignment ([2](#ref-2)).

I fitted unadjusted logistic regression and a model adjusting for age, consciousness at randomization, and heparin assignment. The pilot heparin code H was grouped with the medium-dose code M according to the data dictionary. The exponentiated aspirin coefficient is the conditional odds ratio. For the marginal analysis, I predicted each participant's outcome twice, under each aspirin assignment with their covariates held fixed, and averaged predictions for each assignment. The two average risks yield the marginal odds ratio and risk difference. Model-based delta-method intervals hold the observed covariate distribution fixed.

## What changes when adjustment is applied

Table 1. Death or dependency recorded at the six-month follow-up. Risk differences subtract the no-aspirin assignment risk from the aspirin assignment risk.

| Estimator | Odds ratio | 95% interval | Risk difference (percentage points) | 95% interval (points) |
| --- | ---: | ---: | ---: | ---: |
| Unadjusted marginal | 0.948 | 0.894–1.005 | −1.25 | −2.62 to 0.11 |
| Adjusted standardized marginal | 0.948 | 0.899–1.0003 | −1.24 | −2.49 to 0.006 |
| Adjusted conditional | 0.938 | — | — | — |

In Table 1, the marginal point estimates barely changed. The risk-difference interval narrowed from about 2.73 to 2.50 percentage points. The difference between conditional and marginal odds ratios is related to noncollapsibility. Comparing odds within prognostic strata is generally different from forming odds from average risks for the same population. The difference alone provides no evidence of confounding in randomized assignment.

The original trial used a different prognostic adjustment. Complete-case selection can compromise comparability at randomization. Model specification can also affect the results. The precision comparison applies to this trial and these fitted models. The analysis does not establish transportability to patients treated today.

## Data and code availability

Obtain `IST_corrected.csv` from the [public version 2 data release](https://doi.org/10.7488/ds/104) and run `Rscript analysis.R IST_corrected.csv`. The [companion archive](shared/ist-covariate-adjustment/ist-covariate-adjustment.zip) includes code and aggregate results.

## References

<span id="ref-1"></span>1. (1997). The International Stroke Trial (IST): A randomised trial of aspirin, subcutaneous heparin, both, or neither among 19 435 patients with acute ischaemic stroke. *The Lancet*, *349*(9065), 1569–1581. [https://doi.org/10.1016/S0140-6736(97)04011-7](https://doi.org/10.1016/S0140-6736%2897%2904011-7) 04011-7)

<span id="ref-2"></span>2. Sandercock, P., Niewada, M., & Czlonkowska, A. (2011). *International stroke trial database (version 2)* [Data set]. University of Edinburgh. Department of Clinical Neurosciences. [https://doi.org/10.7488/ds/104](https://doi.org/10.7488/ds/104)

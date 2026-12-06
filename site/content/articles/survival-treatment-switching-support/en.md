In AURA3, 99 of 136 participants who received control treatment switched to osimertinib. The trial allowed switching after progression ([1](#ref-1)). When switching is frequent, the available information about survival without switching depends on which prognosis groups still contain nonswitchers.

## Holding the switch proportion fixed

I generated control cohorts of 140 with equal probabilities of entering two risk strata and mortality hazards of 0.025 and 0.075 per month. The expected switching proportion among six-month survivors was 73%, with independent switching assignments within each risk group. This synthetic landmark uses the observed proportion among treated controls as motivation. It does not reproduce the published switch times or denominator. Switching multiplied the subsequent hazard by 0.60 or 1.00.

At 36 months, I compared observed restricted mean survival time (RMST) under switching with an inverse probability weighted estimate of RMST without switching. The latter combines observed survival time through month six with later survival time among nonswitchers, weighted by the inverse of their known stratum-specific probability of remaining unswitched. I calculated normal-approximation 95% intervals from participant contributions and effective sample sizes from nonswitcher weights.

## Precision depends on who remains unswitched

Table 1. Each scenario used 2,400 replicates. RMST and standard deviation are in months. Coverage targets the no-switch truth of 18.09 months.

| Remain unswitched at month 6, low/high risk | Post-switch hazard multiplier | Observed RMST | Weighted RMST | Empirical SD of weighted RMST | 95% coverage | Mean effective n |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| 27% / 27% | 0.60 | 20.10 | 18.00 | 2.67 | 93.7% | 28.2 |
| 45.5% / 2% | 0.60 | 20.24 | 18.20 | 5.33 | 75.0% | 13.6 |
| 45.5% / 2% | 1.00 | 18.09 | 18.17 | 5.52 | 74.9% | 14.1 |

In Table 1, when few high-risk participants remained unswitched, the sampling standard deviation almost doubled and interval coverage fell to 75.0% with the same switch effect. Coverage was 74.9% even with no switch effect. The probability of zero high-risk nonswitchers is 40.8% under this setting. Proximity to the truth on average and interval accuracy in individual trials are different properties.

Even with known probabilities, normal intervals performed poorly when the information rested on a few nonswitchers. A real trial additionally requires measuring prognostic factors and estimating the switching process. These calculations do not reestimate the switching-adjusted effect in AURA3.

## Data and code availability

Inputs are synthetic. Run `python analysis.py` with the standard library. The [companion archive](shared/survival-treatment-switching-support/survival-treatment-switching-support.zip) includes the code, seeds 710–712, and results.

## References

<span id="ref-1"></span>1. Papadimitrakopoulou, V., Mok, T., Han, J.-Y., Ahn, M.-J., Delmonte, A., Ramalingam, S., Kim, S., Shepherd, F., Laskin, J., He, Y., Akamatsu, H., Theelen, W., Su, W.-C., John, T., Sebastian, M., Mann, H., Miranda, M., Laus, G., Rukazenkov, Y., & Wu, Y.-L. (2020). Osimertinib versus platinum–pemetrexed for patients with EGFR T790M advanced NSCLC and progression on a prior EGFR-tyrosine kinase inhibitor: AURA3 overall survival analysis. *Annals of Oncology*, *31*(11), 1536–1544. [https://doi.org/10.1016/j.annonc.2020.08.2100](https://doi.org/10.1016/j.annonc.2020.08.2100)

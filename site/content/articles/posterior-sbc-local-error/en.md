## An approximation that fails locally

A Bayesian approximation may fail only near particular data. Simulating across the whole prior can make those failures infrequent. I compared prior and observation-conditional simulation-based calibration (SBC) with equal simulation counts in a synthetic single-arm binomial model, following Säilynoja et al. ([1](#ref-1), [original Figure 1](https://link.springer.com/article/10.1007/s11222-026-10825-9#Fig1)).

## An exact reference

I used a \(\mathrm{Beta}(1,\ 1)\) prior for the response probability. Conditioning on 9 responses among 20 participants gave the exact \(\mathrm{Beta}(10,\ 12)\) distribution for the second experiment. In each experiment I generated the true probability and a new cohort of 20, repeating the procedure 2,400 times. With \(x\) responses in a new cohort, I updated \(\mathrm{Beta}(a,\ b)\) to \(\mathrm{Beta}(a + x,\ b + 20 - x)\). The conditional run therefore uses the initial 9/20 and the new observations. I ranked the generating value against 99 draws each from the exact and approximate updated distributions. The approximate calculation multiplied both beta shape parameters by three only when the posterior mean was between 0.40 and 0.55. This leaves the mean unchanged and reduces variance. The exact distribution supplied the generating values in both experiments.

## More ranks at the extremes

Table 1. Combined frequency in the outer two of ten rank bins, and absolute error in the posterior predictive probability of at least ten responses in a separate cohort of twenty.

| Starting distribution | Affected simulations | Exact outer ranks | Approximate outer ranks | Mean absolute predictive probability error |
| --- | ---: | ---: | ---: | ---: |
| \(\mathrm{Beta}(1,\ 1)\) | 443/2,400 | 20.1% | 24.9% | 0.0041 |
| \(\mathrm{Beta}(10,\ 12)\), after 9/20 responses | 1,760/2,400 | 20.4% | 39.0% | 0.0090 |

In Table 1, the exact calculation was close to the theoretical 20% in the outer bins. Conditioning on the observed cohort concentrated simulations where the approximate calculation was deliberately distorted. The generating values more often appeared at the extremes of the approximate ranks. Mean absolute predictive probability error across all 2,400 runs, including zero errors, increased from 0.0041 to 0.0090. Rank calibration and the size of the predictive error answer different questions.

The approximation error was deliberately introduced in a synthetic model. The calculation evaluates computational accuracy under the stipulated model. External validity for clinical responses would require separate evidence. Prior and conditional SBC address whether an approximation works broadly and whether it works near the observed data, respectively.

## Data and code availability

The data are synthetic. The [companion archive](shared/posterior-sbc-local-error/posterior-sbc-local-error.zip) includes code, seeds, and results.

## References

<span id="ref-1"></span>1. Säilynoja, T., Schmitt, M., Bürkner, P.-C., & Vehtari, A. (2026). Posterior SBC: Simulation-based calibration checking conditional on data. *Statistics and Computing*, *36*(2), Article 78. [https://doi.org/10.1007/s11222-026-10825-9](https://doi.org/10.1007/s11222-026-10825-9)

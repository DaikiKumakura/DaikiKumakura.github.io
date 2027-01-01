Repeating a survey in the same year reduces measurement error for that year. Surveying more years adds opportunities to observe how abundance changes from one year to the next. I ran a simulation to examine how the allocation of 48 surveys affects inference in a Gompertz state-space model with separate process and observation noise ([1](#ref-1)).

## Allocating 48 observations

I modeled log abundance as a deviation from a reference level. Each year’s deviation was the previous year’s deviation multiplied by \(\varphi\) plus normal process noise with a standard deviation of one. The initial deviation was zero. With \(\varphi\) of 0.6 or 0.9, deviations revert toward zero. With \(\varphi\) of one, there is no mean reversion. Within a year, the observations share the same latent state and have independent normal measurement errors. The measurement error standard deviation was 0.5 or 2 per observation.

I compared 12 years with four measurements per year, 24 years with two, and 48 years with one. I generated 400 datasets per condition with random seed 81021. I averaged measurements within each year and divided the single-observation variance by the number of repeats. I treated the two noise variances as known, and evaluated the likelihood of \(\varphi\) with a Kalman filter. I kept grid values from −1.70 to 1.70 in steps of 0.01 whose likelihood ratio statistic against the best grid value was at most 3.84. I counted a finding below the positive unit root when the upper endpoint was below one. This differs from requiring the whole set to lie between −1 and 1. The cutoff of 3.84 is the standard reference from a chi-square distribution with one degree of freedom. Coverage at the unit root is an empirical result of this simulation.

## The upper endpoint fell below one more often with more years

**Table 1. Frequency of a conclusion below \(\varphi = 1\) at high measurement error (standard deviation 2).**

| Survey design | True \(\varphi = 0.60\) | True \(\varphi = 0.90\) | True \(\varphi = 1.00\) |
| --- | ---: | ---: | ---: |
| 12 years × 4 observations | 20.8% | 6.8% | 2.8% |
| 24 years × 2 observations | 53.5% | 13.3% | 4.5% |
| 48 years × 1 observation | 94.3% | 25.5% | 3.5% |

Table 1 shows a substantial increase in detection from 12 to 48 years when \(\varphi\) was 0.6. When \(\varphi\) was 0.9, detection reached 25.5% with 48 years. The \(\varphi = 1\) column gives the false detection rate under no mean reversion. Across all 18 conditions, the likelihood-ratio set contained the true \(\varphi\) in 92.5% to 97.3% of simulations. At most 1.5% of simulations in any condition touched a grid edge.

Within-year repeats can also help estimate measurement error from real data ([2](#ref-2)). This simulation supplied the variance in advance, so it excludes that advantage. It also assumes that measurements from the same year share the same latent state. Correlated observation errors or unknown measurement variance could change the relative performance of the designs.

## Reproduction materials

[Code and aggregate results for all 18 conditions](shared/density-dependence-survey-allocation/density-dependence-survey-allocation.zip).

## References

1. <a id="ref-1"></a>Dennis, B., Ponciano, J. M., Lele, S. R., Taper, M. L., & Staples, D. F. (2006). ESTIMATING DENSITY DEPENDENCE, PROCESS NOISE, AND OBSERVATION ERROR. *Ecological Monographs*, *76*(3), 323–341. [https://doi.org/10.1890/0012-9615%282006%2976%5B323%3AEDDPNA%5D2.0.CO%3B2](https://doi.org/10.1890/0012-9615%282006%2976%5B323%3AEDDPNA%5D2.0.CO%3B2)
2. <a id="ref-2"></a>Dennis, B., Ponciano, J. M., & Taper, M. L. (2010). Replicated sampling increases efficiency in monitoring biological populations. *Ecology*, *91*(2), 610–620. [https://doi.org/10.1890/08-1095.1](https://doi.org/10.1890/08-1095.1)

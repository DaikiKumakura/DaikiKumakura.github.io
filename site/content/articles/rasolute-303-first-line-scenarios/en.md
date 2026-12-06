RASolute 303 is a randomized, open-label phase 3 trial in first-line metastatic pancreatic ductal adenocarcinoma. It compares daraxonrasib alone, daraxonrasib with gemcitabine plus nab-paclitaxel, and gemcitabine plus nab-paclitaxel. The registry includes progression-free survival (PFS) and overall survival (OS) among its endpoints. Using a historical chemotherapy median as a starting point shows how much the absolute 6-month PFS can shift when the assumed control outcome changes ([1](#ref-1), [2](#ref-2)). As of December 1, 2026, the trial registry did not contain posted results.

## Identical relative effects can yield different 6-month PFS

In MPACT, median PFS with gemcitabine plus nab-paclitaxel was 5.5 months (95% confidence interval, 4.5–5.9 months) ([3](#ref-3)). The sensitivity analysis uses 5.5 months as a reference and tests 4.5 and 6.5 months to vary it by one month in either direction. With exponential PFS in each arm, a control median of $m$, and a hazard ratio of $h$ versus control, the 6-month progression-free proportion is $2^{-6h/m}$. All hazard ratios in the table are hypothetical.

Table 1 gives the results across the assumed control medians and hazard ratios.

**Table 1.** Six-month progression-free proportions under the hypothetical scenarios.

| Assumed control median PFS (months) | HR 0.7 | HR 1.0 (control) | HR 1.3 |
| ---: | ---: | ---: | ---: |
| 4.5 | 52.4% | 39.7% | 30.1% |
| 5.5 | 58.9% | 46.9% | 37.4% |
| 6.5 | 63.9% | 52.7% | 43.5% |

For example, with the hazard ratio fixed at 0.7, shifting the control median from 4.5 to 6.5 months moves treated-arm 6-month PFS from 52.4% to 63.9%. Under the same formula, comparing a population with a 6.5-month median against an external population with a 4.5-month median gives an apparent hazard ratio of $4.5/6.5=0.692$, even if the treatment has no effect in either population. In that example, the difference comes entirely from the baseline hazards.

## What the three-arm design can establish

The common randomized control supports separate comparisons of monotherapy versus chemotherapy and combination therapy versus chemotherapy. To assess the value of adding chemotherapy to daraxonrasib, examine the direct combination-versus-monotherapy estimate, its confidence interval, where the comparison fits in the prespecified testing plan, and adverse events. Significance against control alone cannot resolve the direct comparison. The sensitivity analysis assumes constant hazards and supplies no estimate of OS or safety.

## Data and code availability

The inputs are the trial registry, the published MPACT median, and the hypothetical values stated above. The calculation script is in the [companion ZIP](shared/rasolute-303-first-line-scenarios/companion.zip).

## References

1. <a id="ref-1"></a> ClinicalTrials.gov. (n.d.). *RASolute 303* (NCT07491445). [https://clinicaltrials.gov/study/NCT07491445](https://clinicaltrials.gov/study/NCT07491445)
2. <a id="ref-2"></a> Health Research Authority. (n.d.). *RASolute 303 research summary*. [https://www.hra.nhs.uk/planning-and-improving-research/application-summaries/research-summaries/rasolute-303/](https://www.hra.nhs.uk/planning-and-improving-research/application-summaries/research-summaries/rasolute-303/)
3. <a id="ref-3"></a> Von Hoff, D. D., Ervin, T., Arena, F. P., Chiorean, E. G., Infante, J., Moore, M., Seay, T., Tjulandin, S. A., Ma, W. W., Saleh, M. N., Harris, M., Reni, M., Dowden, S., Laheru, D., Bahary, N., Ramanathan, R. K., Tabernero, J., Hidalgo, M., Goldstein, D., . . . Renschler, M. F. (2013). Increased survival in pancreatic cancer with nab-paclitaxel plus gemcitabine. *New England Journal of Medicine*, *369*(18), 1691–1703. [https://doi.org/10.1056/nejmoa1304369](https://doi.org/10.1056/nejmoa1304369) *N Engl J Med*. 2013;369:1691–1703.

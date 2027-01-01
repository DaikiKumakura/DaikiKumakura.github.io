The phase 3 ASCENT-07 trial randomized 690 patients with advanced hormone-receptor-positive, HER2-negative breast cancer eligible for first chemotherapy after endocrine therapy to sacituzumab govitecan or physician's choice of chemotherapy. The hazard ratio (HR) for progression-free survival (PFS) was 0.85 (95% confidence interval 0.69–1.05) by blinded independent central review and 0.78 (0.64–0.93) by investigator assessment. Central review was the primary endpoint, with a P value of 0.130. The investigator-assessed result had a nominal P value of 0.008 ([1](#ref-1)). The separate P values answer a different question from whether the two estimated effects differ.

## Comparing estimates requires their covariance

I divided the investigator-assessed HR by the central-review HR. The point estimate is \(0.78/0.85 = 0.918\). I estimated each standard error from its interval width on the log scale and calculated an approximate 95% interval for the ratio at several assumed correlations between the \(\log \mathrm{HR}\) estimates. The correlation describes the two estimators, rather than agreement between assessments for any individual patient.

**Table 1. Approximate 95% intervals for the HR ratio under different correlations.**

| Assumed correlation | Investigator HR / central-review HR | Approximate 95% interval |
| ---: | ---: | ---: |
| 0.00 | 0.918 | 0.693 to 1.215 |
| 0.50 | 0.918 | 0.752 to 1.120 |
| 0.90 | 0.918 | 0.837 to 1.006 |
| 0.95 | 0.918 | 0.858 to 0.981 |

In Table 1, the interval includes one at an assumed correlation of 0.90 and excludes it at 0.95. The published marginal intervals give no estimate of covariance. This is a Wald-type sensitivity analysis based on rounded summaries. It does not test the observed difference between the two reviews.

## What would explain a difference?

Even if a difference between the reviews were established, the aggregate HRs would not identify its cause. Different progression dates, images unavailable to central review, or different censoring could each contribute. Identifying the cause would require comparing progression dates and reasons for censoring for the same patients. The prespecified central-review analysis governs interpretation of the primary endpoint.

## Reproduction materials

[Code and output for the correlation sensitivity analysis](shared/ascent07-pfs-review-correlation/ascent07-pfs-review-correlation.zip).

## References

1. <a id="ref-1"></a>Jhaveri, K. L., Park, Y., Barrios, C., Curigliano, G., Iwata, H., Cortés, J., et al. (2026). Sacituzumab govitecan vs chemotherapy as first therapy after endocrine therapy in HR+/HER2− (IHC 0, 1+, 2+/ISH−) metastatic breast cancer: Primary results from ASCENT-07 [Abstract GS1-09]. *Clinical Cancer Research*, *32*(4 Suppl), GS1-09. [https://aacrjournals.org/clincancerres/article-split/32/4_Supplement/GS1-09/772427/Abstract-GS1-09-Sacituzumab-govitecan-vs](https://aacrjournals.org/clincancerres/article-split/32/4_Supplement/GS1-09/772427/Abstract-GS1-09-Sacituzumab-govitecan-vs) [Abstract and results table.]

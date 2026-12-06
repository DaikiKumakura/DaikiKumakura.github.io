The normalized membrane ratio (NMR) analysis of datopotamab deruxtecan (Dato-DXd) offers two comparisons. One compares drugs within a marker subgroup. The other compares marker subgroups within a treatment arm. This article uses the 221 patients with nonsquamous disease and no actionable genomic alterations within the 352 biomarker-evaluable TROPION-Lung01 patients in the retrospective analysis ([1](#ref-1)).

## Treatment hazard ratios by marker subgroup

The table shows median progression-free survival (PFS) and hazard ratios (HRs) for Dato-DXd versus docetaxel within each marker subgroup. The NMR uses membrane and cytoplasmic staining. Its positive classification has a different definition from simply having high TROP2 expression ([1](#ref-1), [2](#ref-2)).

| NMR subgroup | Dato-DXd median PFS | Docetaxel median PFS | Treatment HR (95% CI) |
|---|---:|---:|---:|
| Positive | 7.2 months | 4.1 months | 0.52 (0.35–0.78) |
| Negative | 4.0 months | 4.4 months | 1.22 (0.74–2.00) |

The positive-to-negative ratio of treatment HRs is 0.52/1.22, or 0.43. Approximating standard errors from the width of the reported 95% intervals on the log scale and assuming independence between the disjoint subgroups gives an approximate 95% interval of 0.23 to 0.81. This is descriptive arithmetic from rounded summaries and does not refit a covariate-adjusted patient-level model.

The original report also gives HRs of 0.40 and 0.94. Those estimates compare marker-positive with marker-negative patients within each treatment arm. The paper reported a treatment-by-marker interaction p-value of 0.0098 ([1](#ref-1)). The differences in group medians alone do not estimate an interaction across follow-up.

## Scope of the finding

This analysis concerns a subset with evaluable tumor specimens and a threshold optimized within the same trial. The estimates are consistent with treatment effect modification. Independent prospective performance and harm in the marker-negative group remain uncertain. The negative-group treatment HR interval includes 1, and extrapolation to patients with unevaluable specimens requires separate evidence.

## Data and code availability

Run `python analysis.py` to calculate log-scale standard errors and the treatment HR ratio from the published intervals.

[ZIP](shared/trop2-nmr-treatment-contrast/companion.zip)

## References

1. <a id="ref-1"></a> Garassino, M. C., Ahn, M.-J., Schick, M., Kapil, A., Paz-Ares, L., Lisberg, A., Johnson, M. L., Pérol, M., Shimizu, T., Heist, R., Spira, A., Okamoto, I., Girard, N., Cornelissen, R., Pons-Tostivint, E., Hong, M. H., Zwirtes, R., Chiaverelli, R., Rebelatto, M., . . . Sands, J. (2026). Normalized membrane ratio of TROP2 as a predictor of clinical outcomes with datopotamab deruxtecan in non-small-cell lung cancer. *Nature Medicine*. [https://doi.org/10.1038/s41591-026-04716-9](https://doi.org/10.1038/s41591-026-04716-9) Nature Medicine (2026), Fig. 4.
2. <a id="ref-2"></a> AstraZeneca. (2024). *TROPION-Lung01 exploratory biomarker analysis*. [https://www.astrazeneca.se/media/pressmeddelanden/svenska_pressmeddelanden/2024/novel-computational-pathology-based-trop2-biomarker-for-datopota.html](https://www.astrazeneca.se/media/pressmeddelanden/svenska_pressmeddelanden/2024/novel-computational-pathology-based-trop2-biomarker-for-datopota.html) [WCLC analysis table.]

Can the TROP2 normalized membrane ratio (NMR), a measure of staining localization, distinguish benefit from datopotamab deruxtecan (Dato-DXd)? An ELCC analysis of EGFR-mutated nonsquamous non-small-cell lung cancer pooled Dato-DXd monotherapy recipients from TROPION-Lung01 and Lung05 ([1](#ref-1)). This calculation excludes the ORCHARD combination cohort. Positivity was defined as at least 75% of tumor cells having an NMR of 0.56 or less.

## Differences within monotherapy recipients

Table 1 uses data from Figure 2 of the conference presentation. The reported progression-free survival hazard ratio comparing NMR positive with negative was 0.95 (95% confidence interval 0.53–1.72). The difference in response rates was −16.5 percentage points (approximate 95% interval −38.6 to 8.0) by the Newcombe method based on independent-group Wilson intervals. This describes the association within monotherapy recipients without adjustment for trial composition or missing samples.

| Measure | NMR positive | NMR negative |
|---|---:|---:|
| Evaluable patients | 45 | 23 |
| Objective responses | 18 (40.0%) | 13 (56.5%) |
| Median progression-free survival | 5.8 months | 5.7 months |

**Table 1.** Reported results for the biomarker-evaluable monotherapy population.

## The limitations imposed by specimens and the comparator

Specimens were evaluable for 68 of 115 patients (59.1%). If the remaining 47 had unknown NMR classification, the positive fraction among all 115 could range from 45/115 (39.1%) if all were negative to 92/115 (80.0%) if all were positive. These bounds concern prevalence and do not bound the association with response.

A comparison within monotherapy recipients cannot establish differences in added benefit versus another treatment. The treatment interaction reported in the nonsquamous population without actionable genomic alterations ([2](#ref-2)) does not establish validity in this EGFR-mutated population. The evaluable monotherapy data show no clear separation by NMR, with limited precision.

## Data and code availability

Run `python analysis.py` from the [reproducibility ZIP](shared/trop2-nmr-egfr-transport/companion.zip) to calculate the response-rate interval and prevalence bounds.

## References

1. <a id="ref-1"></a> Sands, J., Lisberg, A., Le, X., Shum, E., Hendriks, L., Yu, H., Riess, J., Goto, Y., Piotrowska, Z., Tang, K., Harper, J., Pölsterl, S., Failmezger, H., Vonficht, D., Chiaverelli, R., Lehman, J., Fraenkel, P., Zebger-Gong, H., Goldberg, S., & Ahn, M.-J. (2026). 42P TROP2 normalised membrane ratio (NMR) assessed by quantitative continuous scoring (QCS): Association with clinical outcomes with datopotamab deruxtecan (Dato-DXd) ± osimertinib (osi) in EGFR-mutated (EGFRm) NSCLC. *ESMO Open*, *11*, Article 106349. [https://doi.org/10.1016/j.esmoop.2026.106349](https://doi.org/10.1016/j.esmoop.2026.106349)
2. <a id="ref-2"></a> Garassino, M. C., Ahn, M.-J., Schick, M., Kapil, A., Paz-Ares, L., Lisberg, A., Johnson, M. L., Pérol, M., Shimizu, T., Heist, R., Spira, A., Okamoto, I., Girard, N., Cornelissen, R., Pons-Tostivint, E., Hong, M. H., Zwirtes, R., Chiaverelli, R., Rebelatto, M., . . . Sands, J. (2026). Normalized membrane ratio of TROP2 as a predictor of clinical outcomes with datopotamab deruxtecan in non-small-cell lung cancer. *Nature Medicine*. [https://doi.org/10.1038/s41591-026-04716-9](https://doi.org/10.1038/s41591-026-04716-9)

## Introduction

TAILOR is a phase 2 trial of fixed-duration ibrutinib plus venetoclax in previously untreated chronic lymphocytic leukemia (CLL) or small lymphocytic lymphoma. At the 2026 American Society of Hematology (ASH) Annual Meeting, Ghia et al. reported its measurable residual disease (MRD) results ([1](#ref-1)). Patients were randomized 1:1 to reactive ibrutinib dose reduction, in which the dose is reduced after adverse events (cohort 1A, 86 patients), or proactive dose reduction to 280 mg during the combination phase (cohort 1B, 85 patients). The rate of undetectable MRD (uMRD; fewer than 1 CLL cell per 10,000 leukocytes by next-generation sequencing of peripheral blood) 3 months after the end of treatment was 65.0% in 1A and 43.5% in 1B. The abstract calls the difference "numerically higher" and interprets it as supporting label-aligned dose modification, while also noting, as caveats, that the trial was not powered for inter-cohort comparisons and that MRD results are limited to evaluable patients with peripheral blood assessment ([1](#ref-1)).

The denominators of 65.0% and 43.5% are the 60 and 62 MRD-evaluable patients. Of the 86 and 85 randomized patients, 26 in 1A (30.2%) and 23 in 1B (27.1%) are not in the denominators. This note quantifies the authors' own caveat about restriction to evaluable patients: how far the difference and its \(p\) value move depending on how these missing results are handled.

## Scope and sources

The source is the text of ASH 2026 abstract 5668 ([1](#ref-1)). The abstract reports percentages only; it gives no uMRD counts, \(p\) values or confidence intervals. MRD-evaluable patients are defined as those with at least one post-baseline MRD assessment, but the reasons other patients were not evaluated are not given. No data cutoff date is stated; median time on study was 20.4 months in 1A and 20.5 months in 1B.

uMRD counts were back-calculated from the percentages and denominators (1A 39/60, 1B 27/62). The back-calculation agrees with other numbers in the abstract. The abstract reports the proportion with unmutated immunoglobulin heavy-chain variable region (IGHV) by MRD result (1A: 33.3% of uMRD and 47.6% of MRD-positive patients; 1B: 40.7% and 40.0%). Multiplied by the back-calculated counts, these give 12.99/39, 10.00/21, 10.99/27 and 14.00/35, all close to whole numbers.

Four calculations were done in Python.

- Comparison among evaluable patients only, and with all missing results counted as MRD-positive (non-response). Confidence intervals for the difference in proportions used the Newcombe method; \(p\) values used the two-sided Fisher exact test.
- The range between the outcomes least and most favourable to 1A.
- A tipping-point analysis. For every combination of uMRD counts among the missing patients, 0 to 26 in 1A and 0 to 23 in 1B, a Fisher exact test was run with all randomized patients as the denominator.
- Multiple imputation. Missing results were imputed from the posterior of each cohort's observed uMRD rate (beta distribution, uniform prior); the difference in proportions was estimated in 2,000 imputed datasets and combined with Rubin's rules (random seed 20261206). A different uMRD odds among missing patients was expressed as a log-odds shift $\delta$; $\delta=0$ corresponds to missing at random (MAR) within cohort.

## Handling of missing results and the size of the difference

Table 1. Difference in uMRD rates (1A − 1B) by handling of missing MRD

| Missing MRD handled as | 1A (reactive) | 1B (proactive) | Difference, points (95% CI) | \(p\) |
| --- | --- | --- | --- | --- |
| Excluded (evaluable only) | 39/60 (65.0%) | 27/62 (43.5%) | 21.5 (3.8 to 37.3) | 0.019 |
| Multiple imputation, MAR ($\delta=0$) | 60 observed + 26 imputed / 86 | 62 observed + 23 imputed / 85 | 21.2 (4.0 to 38.5) | 0.016 |
| All dMRD (non-response) | 39/86 (45.3%) | 27/85 (31.8%) | 13.6 (−1.0 to 27.4) | 0.084 |
| Least favourable to 1A | 39/86 (45.3%) | 50/85 (58.8%) | −13.5 (−27.6 to 1.5) | 0.093 |
| Most favourable to 1A | 65/86 (75.6%) | 27/85 (31.8%) | 43.8 (29.3 to 55.7) | <0.001 |

Note: CI, 95% confidence interval. Rows other than multiple imputation use the Newcombe method and the two-sided Fisher exact test. The multiple-imputation row uses Rubin's rules with a t-distribution interval and p value, with all patients, including imputed ones, as the denominator. dMRD, detectable MRD.

Counting evaluable patients only, the difference was 21.5 points with \(p = 0.019\). Multiple imputation assuming MAR within cohort gives almost the same result (21.2 points, \(p = 0.016\)); the evaluable-only analysis implicitly assumes MAR. Counting all missing results as non-response lowers the uMRD rates to 45.3% and 31.8%, with a difference of 13.6 points (95% CI −1.0 to 27.4) and \(p = 0.084\). Setting the missing results to the two extremes widens the difference to a range of −13.5 to 43.8 points. With about 30% missing, the data alone do not even fix the sign of the difference.

## Where the conclusion changes

In the tipping-point analysis, $k_A$ is the number of uMRD among the 26 missing patients in 1A and $k_B$ the number among the 23 missing in 1B. Of 648 combinations, 324 gave \(p < 0.05\), and the boundary was simple: for every $k_B$, \(p < 0.05\) only when $k_A \ge k_B + 2$ (Figure 1, left). If the missing patients in 1A had at least two more uMRD than those in 1B, the difference is significant; with a gap of one or fewer, it is not. Counting missing results as non-response is $k_A = k_B = 0$, just outside this boundary.

If the uMRD rate among missing patients is set equal in both cohorts, \(p < 0.05\) requires that rate to be 0.6 or more, because 1A has three more missing patients (\(p = 0.046\) at 0.6 and 0.066 at 0.5). The observed rates are 43.5% to 65.0%, so the conclusion turns on whether the missing patients did about as well as the observed ones or worse.

In the multiple imputation, varying $\delta$ behaved differently under two assumptions (Figure 1, right). With the same $\delta$ in both cohorts, \(p\) was 0.016 at $\delta = 0$, 0.046 at $\delta = -2.75$ and 0.050 at $\delta = -3$, reaching 0.05 only with a large shift. If missing results are equally poor in both cohorts, the difference shrinks but does not easily disappear. If only the missing patients in 1A are made worse than the observed, \(p\) was 0.047 at $\delta = -0.5$ and 0.072 at $\delta = -0.75$, crossing 0.05 in between. Significance is lost if the uMRD odds of missing patients in 1A are about 0.47 to 0.61 times those of observed patients ($e^{-0.75}$ to $e^{-0.5}$).

![Left: Fisher exact test p values, with all randomized patients as denominator, shaded by the number of uMRD among missing patients in 1A (x axis) and 1B (y axis), with the p = 0.05 boundary running diagonally. Right: multiple-imputation p values on a log axis against the log-odds shift δ of missing patients; shifting 1A only crosses 0.05 between δ −0.5 and −0.75, while shifting both cohorts equally stays mostly below 0.05.](shared/tailor-ibrutinib-missing-mrd/figures/figure1.png)

Figure 1. Handling of missing results and p values. Left: tipping-point analysis. Base-10 logarithm of the two-sided Fisher exact \(p\) value for each combination of uMRD counts among missing patients (denominators: all 86 and 85 randomized patients; values below −4 shown as −4). The black line is \(p = 0.05\); the lower-right region has \(p < 0.05\). Circle, missing counted as non-response; square, imputation at each cohort's observed rate; downward and upward triangles, the outcomes least and most favourable to 1A. Right: \(p\) values from multiple imputation (2,000 datasets, Rubin's rules) with log-odds shift $\delta$. Solid line, shift applied to 1A missing only; dashed line, same shift in both cohorts. Grey line, \(p = 0.05\).

## Discussion

The conclusion depends on the missing-data assumption because the number missing in each cohort is larger than the difference in uMRD counts. There were 26 missing in 1A and 23 in 1B, while the difference in uMRD counts was 12 (39 vs 27). A shift of a few missing results is enough to flip the significance call.

Which assumption is plausible depends on why results are missing, and the abstract does not say. If, for example, patients who discontinued ibrutinib for adverse events were not assessed for MRD, the abstract's discontinuation rates (1A 7.1%, 1B 12.9%) imply about 6 and 11 patients. If the more frequent discontinuations in proactive 1B were close to non-response, missingness would be skewed against 1B and would strengthen the advantage of 1A. Conversely, if patients in 1A who stayed on the higher dose but responded poorly dropped out of assessment, the evaluable set would be selected in favour of 1A. Neither can be checked from the abstract. Fifteen treatment cycles (about 14 months with 28-day cycles) plus 3 months is about 17 months, shorter than the median time on study (about 20 months), so patients who had not yet reached the time point would be only a minority; such missingness would be administrative and close to unrelated to outcome.

Because the comparison is randomized, the evaluable-only comparison carries some meaning if the evaluable patients are similar in the two cohorts. But randomization protects the comparison of all randomized patients, not of an "evaluable" set defined by events after randomization. Among the reported baseline factors, unmutated IGHV was associated with MRD result (in 1A, 33.3% of uMRD vs 47.6% of MRD-positive patients), so a link between assessment and prognostic factors could produce bias. The authors themselves state that the trial was not powered for inter-cohort comparisons ([1](#ref-1)).

## Limitations

This note uses only the abstract's summary values, not patient-level data. uMRD counts were back-calculated from percentages. All \(p\) values are from this note's calculations; the abstract reports none. The multiple imputation is a simple model without covariates and carries Monte Carlo error (2,000 datasets). Computing $\delta = 0$ with different random streams gives \(p\) of 0.014 to 0.016, so the third decimal is not stable. The MAR values in the text and Table 1 are the $\delta = 0$ values from the same run in which $\delta$ was applied to both cohorts. The range of $\delta$ (−3 to 3) was chosen for illustration. MRD at 12 months after the end of treatment was not yet reported in the abstract and is outside this note.

## Conclusion

The uMRD rates of 65.0% vs 43.5% in TAILOR are among evaluable patients, 39/60 vs 27/62, a difference of 21.5 points with \(p = 0.019\) (this note's calculation). Assuming MAR within cohort gives the same conclusion, but counting missing results as non-response gives 45.3% vs 31.8%, a difference of 13.6 points (95% CI −1.0 to 27.4) and \(p = 0.084\). Significance is decided by whether the missing patients in 1A had at least two more uMRD than those in 1B. The abstract's numbers support a tendency toward higher uMRD with reactive dose reduction; the size of the difference remains undetermined until the reasons for missing results are reported.

## Data and code availability

Inputs are the abstract's numbers, written in the code. `missing_mrd.py` computes Table 1, the tipping-point analysis and the multiple imputation and writes `missing_mrd.json` and `tipping_grid.npy`; `figures.py` draws Figure 1. Python 3.12, numpy, scipy and matplotlib were used. Random seed 20261206. Code, results and instructions are in the [companion archive](shared/tailor-ibrutinib-missing-mrd/tailor-ibrutinib-missing-mrd-companion.zip).

## References

1. <a id="ref-1"></a>Ghia P, Novak J, Mihalyova J, Doubek M, Gandhi M, Giza A, et al. Measurable residual disease results and impact on efficacy with dose-modified fixed-duration ibrutinib-venetoclax in previously untreated chronic lymphocytic leukemia: extended follow-up from the prospective phase 2 TAILOR study [Abstract 5668]. 2026 ASH Annual Meeting; 2026 Dec 14 [cited 2026 Dec 6]. Available from: https://onlineprogram.hematology.org/paper-details.aspx?pid=693711

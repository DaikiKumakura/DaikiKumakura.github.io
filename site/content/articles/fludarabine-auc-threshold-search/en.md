## Introduction

Fludarabine is one of the most widely used agents in conditioning before allogeneic hematopoietic cell transplantation and is usually dosed by body surface area. Because exposure varies widely with body weight and kidney function, one proposal is to predict exposure with a population pharmacokinetic (PopPK) model and to dose toward a target range. In 192 patients including children and patients with benign disorders (myeloablative conditioning with busulfan), Langenhorst et al. found the best 2-year event-free survival at a cumulative area under the concentration–time curve over four doses (cAUC) of 20 mg·h/L and set a target window of 15–25 mg·h/L (\(20 \pm 5\)) ([1](#ref-1)).

At the 2026 American Society of Hematology (ASH) Annual Meeting, Adhikari et al. tested this range in 114 patients receiving reduced-intensity conditioning (RIC) ([2](#ref-2)). The abstract describes the Langenhorst optimal range as 15–20 mg·h/L and non-optimal as below 15 or above 25, which differs from the 15–25 of the original paper (and leaves 20–25 in neither group). According to the abstract, relapse, non-relapse mortality and overall survival did not differ significantly between these optimal and non-optimal ranges. In a preplanned exploratory analysis, the authors then searched for a threshold associated with 1-year overall survival and reported better survival with cAUC below 18 mg·h/L. The covariate-adjusted hazard ratio was 0.56 (95% confidence interval 0.34–0.91; \(p = 0.02\), written \(P\) in the abstract) ([2](#ref-2)).

When a threshold is chosen from the data, the \(p\) value at the chosen threshold tends to be small, because the split with the largest difference is picked from many candidates ([3](#ref-3), [4](#ref-4)). This note reproduces the naive test from the abstract's numbers, obtains the null distribution including the threshold search by simulation, and asks how much of \(P = 0.02\) survives.

## Scope and sources

The subject is the abstract text of ASH 2026 Paper 4205 ([2](#ref-2)). The abstract does not report group sizes, the range of candidate thresholds, the test used in the search, or whether multiplicity was corrected. No patient-level data are available. The calculations here therefore rest on the abstract's summary values and on simulations with stated assumptions.

Numbers taken from the abstract: 114 patients; median cAUC 17.6 mg·h/L (interquartile range 15.2–20.6); threshold 18 mg·h/L; 1-year overall survival 75.0% (95% confidence interval 62.0–84.1%) below 18 and 60.4% (46.0–72.1%) at or above 18; adjusted hazard ratio 0.56 (0.34–0.91, \(P = 0.02\)); median follow-up of survivors 5.15 years.

## Reproducing the naive test

First, the group sizes were estimated. Treating the 95% confidence intervals of 1-year survival as log-log intervals, as is common for Kaplan–Meier estimates, and back-calculating the binomial-equivalent effective sample size from their width gave 60.0 below 18 and 53.0 at or above 18. Then \(45/60 = 75.0\%\) and \(32/53 = 60.4\%\), matching the abstract. The total is 113, so one patient was presumably censored before 1 year or excluded. Sixty patients below 18 is also consistent with a median of 17.6. These counts are estimates; the abstract does not report them.

Comparing 1-year survival in this \(2 \times 2\) table gave a chi-square \(p\) value of 0.096 and a Fisher exact \(p\) value of 0.11. A z test using the standard error of the difference derived from the abstract's confidence intervals gave a difference of 14.6 points and \(p = 0.095\). A comparison of 1-year proportions alone does not reach the 5% level. The abstract's \(P = 0.02\) comes from a Cox regression hazard ratio that uses the whole follow-up and adjusts for five covariates (back-calculated from the confidence interval, \(p = 0.021\)).

## Null distribution including the threshold search

Next, simulation was used to see what a threshold search produces when cAUC and survival are unrelated.

The setup was as follows. The cAUC of 114 patients was drawn from a log-normal distribution matching the abstract's median and interquartile range (log mean 2.868, \(\log \mathrm{SD}\) 0.225). Survival times were exponential and independent of cAUC, with 1-year survival of 67.6%, close to the pooled value of the two groups above (\(77/113 = 68.1\%\)). Censoring was uniform on 1–10 years or on 3–19 years (two rough reflections of enrolment from 2007 to 2022). In each data set, patients were split into two groups at each candidate threshold, a log-rank \(p\) value was computed, and the smallest \(p\) value was recorded. Three candidate ranges were used: all observed cAUC values between the 10th and 90th percentiles, all values between the 20th and 80th percentiles, and the integers 13–24 mg·h/L. Each condition used 4,000 data sets (random seed 20261206; Monte Carlo standard error of a proportion at most 0.008).

As a check, with the threshold fixed at 18, the proportion of \(p\) values at or below 0.05 was 0.052 (censoring 1–10 years) and 0.050 (3–19 years), as expected.

Table 1. Proportion of null data sets in which the smallest \(p\) value over the threshold search falls at or below a level

| Candidate cut points | Censoring | Min \(p \le 0.05\) | Min \(p \le 0.02\) |
| --- | --- | --- | --- |
| 10th–90th percentile | 1–10 y | 0.43 | 0.23 |
| 10th–90th percentile | 3–19 y | 0.43 | 0.23 |
| 20th–80th percentile | 1–10 y | 0.33 | 0.17 |
| 20th–80th percentile | 3–19 y | 0.31 | 0.15 |
| Integers 13–24 mg·h/L | 1–10 y | 0.31 | 0.16 |
| Integers 13–24 mg·h/L | 3–19 y | 0.32 | 0.16 |

Note: log-rank test without covariate adjustment; 4,000 data sets per row.

Even with no true effect, the search found a "threshold with \(p \le 0.05\)" in 31–43% of data sets (Table 1, Figure 1). A smallest \(p\) value equal to or below the abstract's \(P = 0.02\) occurred in 15–23% of data sets. Assuming these candidate ranges and approximating with an unadjusted log-rank test, this is a rough guide to the corrected \(p\) value for \(P = 0.02\). The approximation for the maximally selected statistic given by Altman et al. ([3](#ref-3)) gave 0.27 for candidates in the 10th–90th percentiles and 0.19 for the 20th–80th percentiles, of the same order as the simulation.

Searching thresholds on the 1-year survival proportion inflates the result further. A smallest \(p\) value at or below the naive 0.096 occurred in 46–64% of data sets without any effect.

![Cumulative distribution of the smallest p value under no effect. With a threshold search (solid line) the distribution lies far to the left of a single fixed threshold (dashed line), reaching 0.23 at p = 0.02 and 0.43 at p = 0.05.](shared/fludarabine-auc-threshold-search/figures/figure1.png)

Figure 1. Cumulative distribution of the smallest log-rank \(p\) value over thresholds in 4,000 data sets of 114 patients with no relation between cAUC and survival (solid line; candidates in the 10th–90th percentiles, censoring 1–10 years), and the distribution of the \(p\) value for one fixed threshold (dashed line; the theoretical uniform distribution, not simulated). Points mark the values at \(p = 0.02\) and \(p = 0.05\). Log-scaled horizontal axis.

## Discussion

Once the threshold search is considered, a rough guide to the corrected \(p\) value for \(P = 0.02\) is 0.15–0.23 by simulation (0.19–0.27 by the approximation), far from the 5% level. As evidence of benefit below cAUC 18 it is weak. In addition, the search was run after the prespecified primary analysis (validation of the Langenhorst range) showed no difference ([2](#ref-2)), and there are several endpoints: overall survival, non-relapse mortality, relapse and graft-versus-host disease (GVHD)-free relapse-free survival. Counting these increases the chances of a nominally significant result by chance even further.

The threshold of 18 lies inside the Langenhorst target window of 15–25 mg·h/L and is close to the cohort median of 17.6. Splitting near the median gives nearly equal groups and the highest power. That the threshold is not extreme does not distinguish it from one chosen by chance in a search.

The result is not necessarily explained by chance alone. Non-relapse mortality was reported to differ in the same direction (subdistribution hazard ratio 0.42, 95% confidence interval 0.21–0.83) ([2](#ref-2)), which is consistent in direction with the higher non-relapse mortality in the overexposure group (above 25 mg·h/L) of Langenhorst et al. ([1](#ref-1)). That overexposure range is well above 18, however, and the population (including children and benign disorders) and conditioning differ, so it does not support a difference near 18. What can be said is that the \(p\) value of a threshold chosen by searching 114 patients does not carry the weight of a \(p\) value for a threshold fixed in advance. As the abstract itself notes that external validation is under way, 18 mg·h/L is a hypothesis that should be tested with the threshold fixed in advance in another cohort ([2](#ref-2)). Relating cAUC to survival as a continuous variable (for example with splines) instead of searching thresholds avoids the multiplicity of the search ([3](#ref-3)).

## Limitations

The group sizes here are back-calculated from the abstract's confidence intervals. The simulation uses simple assumptions (exponential survival, uniform censoring, unadjusted log-rank test) and does not reproduce the five covariates of the abstract's Cox regression. Covariate adjustment is not expected to change the distribution of the maximally selected statistic much, but this was not checked. Because the actual candidate range and test for the threshold search are not given in the abstract, three ranges were used to show the spread of results.

## Conclusion

For the fludarabine cAUC threshold of 18 mg·h/L chosen in an exploratory analysis in ASH 2026 Paper 4205, a naive comparison of 1-year overall survival was 45/60 versus 32/53, \(p = 0.096\). Under the null distribution including the threshold search, approximated with an unadjusted log-rank test, a result at least as extreme as the reported \(P = 0.02\) for the adjusted hazard ratio arose in 15–23% of data sets without any effect (a rough guide to the corrected \(p\) value). Until it is tested with the threshold fixed in advance in an external cohort, the evidence is not yet sufficient to use this threshold as a PopPK-based dosing target.

## Data and code availability

Inputs are numbers from the abstract, written in the code. `threshold_sim.py` computes the naive tests and the null simulations and writes `threshold_sim.json`; `figures.py` draws Figure 1. Python 3.12, numpy, scipy and matplotlib were used. Random seed 20261206. Code, results and run instructions are in the [companion archive](shared/fludarabine-auc-threshold-search/fludarabine-auc-threshold-search-companion.zip).

## References

1. <a id="ref-1"></a>Langenhorst JB, van Kesteren C, van Maarseveen EM, Dorlo TPC, Nierkens S, Lindemans CA, et al. Fludarabine exposure in the conditioning prior to allogeneic hematopoietic cell transplantation predicts outcomes. Blood Adv. 2019;3(14):2179-2187. https://doi.org/10.1182/bloodadvances.2018029421
2. <a id="ref-2"></a>Adhikari B, Schmidt KT, Roberts H, Zanker M, Trang W, Figg W, et al. Lower population pharmacokinetic-predicted fludarabine exposure is associated with reduced non-relapse mortality and improved overall survival after fludarabine/cyclophosphamide reduced-intensity conditioning hematopoietic cell transplantation for hematologic malignancies [Abstract 4205]. 2026 ASH Annual Meeting; 2026 Dec 13 [cited 2026 Dec 6]. Available from: https://onlineprogram.hematology.org/paper-details.aspx?pid=682571
3. <a id="ref-3"></a>Altman DG, Lausen B, Sauerbrei W, Schumacher M. Dangers of using "optimal" cutpoints in the evaluation of prognostic factors. J Natl Cancer Inst. 1994;86(11):829-835. https://doi.org/10.1093/jnci/86.11.829
4. <a id="ref-4"></a>Lausen B, Schumacher M. Maximally selected rank statistics. Biometrics. 1992;48(1):73-85. https://doi.org/10.2307/2532740

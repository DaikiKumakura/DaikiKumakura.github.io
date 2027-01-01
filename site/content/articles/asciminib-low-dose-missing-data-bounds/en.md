## Introduction

Asciminib is an allosteric inhibitor that binds the myristoyl pocket of BCR::ABL1 and is used for chronic myeloid leukemia (CML). At the 2026 American Society of Hematology (ASH) Annual Meeting, Yousefi et al. reported a multinational retrospective study of asciminib given at lower-than-standard doses (below 80 mg per day in disease without the T315I mutation) ([1](#ref-1)). The primary outcome was the proportion of patients who maintained or achieved BCR::ABL1 at or below 1% on the International Scale (IS) 12 months after starting the lower dose.

The numbers look favorable. Among 71 patients who started at a reduced dose, 96.2% (50/52) were at or below 1%IS at 12 months; among 65 patients reduced from the standard dose, 90.2% (37/41) were ([1](#ref-1)). The denominators, however, are evaluable patients only, not all patients who started the lower dose. This article uses only the abstract's numbers to calculate how far these proportions move depending on how non-evaluable patients are counted.

## Scope and sources

The source is the text of ASH 2026 abstract 3757, read in the ASH online program on December 8, 2026 ([1](#ref-1)). The abstract includes 143 patients and reports results separately for 71 patients without T315I who started at a reduced dose, 65 patients reduced after standard dosing, and 7 patients with T315I. This article covers the first two cohorts.

The 12-month breakdown can be read from the abstract text as follows ([1](#ref-1)).

Table 1. Breakdown at 12 months (numbers from abstract 3757)

| Cohort | Started | ≤1%IS | >1%IS | Discontinued | Died | No molecular result |
| --- | --- | --- | --- | --- | --- | --- |
| Started at reduced dose | 71 | 50 | 2 | 6 | 1 | 12 |
| Reduced after standard dose | 65 | 37 | 4 | 5 | 0 | 19 |

Note: IS, International Scale. >1%IS is the number evaluable minus the number at or below 1%IS. In both cohorts the categories sum to the number who started.

Non-evaluable patients were 19/71 (27%) in the upfront reduced-dose cohort and 24/65 (37%) in the reduction cohort. The abstract does not give the reasons for discontinuation or missing results, or the last molecular response of patients who discontinued.

The calculations were as follows (code in the companion archive).

- The evaluable-only proportion, the worst case using all starters as denominator (all non-evaluable patients counted as non-responders) and the best case (all counted as responders), each with a Clopper–Pearson exact 95% confidence interval.
- The share $q$ of non-evaluable patients counted as responders, varied from 0 to 1. With $n$ starters, $x$ responders and $m$ non-evaluable patients, the proportion is $(x+qm)/n$, a straight line in $q$ with slope $m/n$.
- A scenario in which discontinuation and death count as failure and only patients with no molecular result are imputed at the evaluable response rate. The evaluable rate was given its Jeffreys-prior posterior, and the number of responders among missing patients was drawn from a binomial distribution 200,000 times (random seed 20261206).
- A stricter worst case that also removes patients whose dose was increased to 80 mg.

## How the counting of non-evaluable patients changes the result

In the upfront reduced-dose cohort, the evaluable-only proportion was 96.2% (95% confidence interval 86.8–99.5%). Counting all 19 non-evaluable patients as non-responders gives 50/71, 70.4% (58.4–80.7%); counting them all as responders gives 69/71, 97.2% (90.2–99.7%). In the reduction cohort, the evaluable-only proportion was 90.2% (76.9–97.3%), the worst case 37/65, 56.9% (44.0–69.2%), and the best case 61/65, 93.8% (85.0–98.3%).

In both cohorts the evaluable-only proportion sits close to the best case (right edge of Figure 1). Each 10% of non-evaluable patients moved from responder to non-responder shifts the overall proportion by 2.68 percentage points in the upfront cohort and 3.69 points in the reduction cohort. The gap between the worst case and the evaluable-only proportion is 25.8 points in the upfront cohort and 33.3 points in the reduction cohort, larger in both cases than the width of the evaluable-only confidence interval (12.7 and 20.4 points). (The bands in Figure 1 are confidence intervals for each case in which a whole number of non-evaluable patients is counted as responders.) Most of the uncertainty that matters for this study's conclusion therefore comes from the handling of non-evaluable patients, not from sample size.

![The horizontal axis is the share of non-evaluable patients counted as responders; the vertical axis is the proportion at or below 1%IS at 12 months with all starters as denominator. The solid line is the upfront reduced-dose cohort and the dashed line the reduction cohort, with exact 95% confidence bands. Right of the vertical line: the evaluable-only proportions.](shared/asciminib-low-dose-missing-data-bounds/figures/figure1.png)

Figure 1. Counting of non-evaluable patients and the proportion with BCR::ABL1 at or below 1%IS at 12 months. Solid line (blue): upfront reduced-dose cohort (\(n = 71\)). Dashed line (orange): reduction cohort (\(n = 65\)). Bands: Clopper–Pearson 95% confidence intervals for each integer number of responders (not intervals treating $q$ as a probability). Open symbols: discontinuation and death counted as failure, patients with no result imputed at the evaluable rate, placed at the $q$ equivalent to this assumption. Filled symbols with error bars right of the vertical line: evaluable-only proportion and 95% confidence interval. Input: abstract 3757 ([1](#ref-1)).

## Intermediate assumptions

The worst case assumes that every non-evaluable patient failed, which is extreme. In CML, patients with sustained deep molecular response sometimes stop treatment to attempt treatment-free remission, so discontinuation does not necessarily mean treatment failure. Conversely, it is hard to count patients who stopped for lack of efficacy or toxicity as responders. The abstract does not give the reasons for discontinuation, so which of these predominates is unknown.

As an intermediate case, discontinuation and death were counted as failure and patients with no result were imputed at the evaluable rate. The proportion was then 86.7% (simulation 95% interval 83.1–87.3%) in the upfront cohort and 83.3% (76.9–86.2%) in the reduction cohort. The point values are calculated by imputing missing patients exactly at the evaluable rate, while the intervals are simulation quantiles. Because responder counts are integers, the simulation medians (87.3% and 83.1%) differ from the point values, and in the upfront cohort the upper limit sits at the logical maximum of 62/71. If discontinuation counts as failure, the proportion cannot exceed 62/71 (87.3%) in the upfront cohort or 56/65 (86.2%) in the reduction cohort, even if every patient with no result responded. Reaching 90% of starters would need 14 additional responders in the upfront cohort and 22 in the reduction cohort, more than the patients with no result (12 and 19). Reaching 80% would need 7 of the 12 patients with no result in the upfront cohort, and 15 of the 19 in the reduction cohort, to have responded.

A further issue is that the proportion is not the proportion of patients who stayed on the lower dose. Among patients evaluable at 12 months, 6/52 in the upfront cohort and 2/41 in the reduction cohort had been increased to 80 mg before the assessment ([1](#ref-1)). The abstract does not say whether these patients are among the responders. If all were, the patients known to be at or below 1%IS while still on the lower dose fall to 44/71 (62.0%, 49.7–73.2%) in the upfront cohort and 35/65 (53.8%, 41.0–66.3%) in the reduction cohort.

At 6 months fewer patients were non-evaluable (10/71 in the upfront cohort, 18/65 in the reduction cohort), and the range is narrower. The abstract does not give the 6-month breakdown of discontinuation and missing results, so only the worst and best cases are shown: from a worst case of 56/71 (78.9%) to a best case of 66/71 (93.0%) in the upfront cohort, and from 41/65 (63.1%) to 59/65 (90.8%) in the reduction cohort.

## Discussion

The abstract concludes that most patients maintained or achieved at most 1%IS at 12 months ([1](#ref-1)). Even in the worst case, 70.4% in the upfront cohort and 56.9% in the reduction cohort exceed one half, and the stricter worst case that removes dose-increased patients (62.0% and 53.8%) does not fall below one half either. This judgment rests on point estimates, however. The lower 95% confidence limits are below 50%: 44.0% for the worst case in the reduction cohort, and 49.7% (upfront) and 41.0% (reduction) for the stricter worst case. The point estimates stay above one half even in the worst case, but in the reduction cohort and elsewhere even a majority is not statistically certain. Levels of 96.2% or 90.2%, by contrast, depend on assuming that non-evaluable patients responded like evaluable ones. If discontinuation counts as failure, 90% cannot be reached whatever happened to the patients with no result.

The study is a retrospective record of lower-dose asciminib in patients selected in routine practice. Among the 71 patients who started at a reduced dose, the abstract gives the reasons as intolerance to prior tyrosine kinase inhibitors (TKIs) in 71.8%, comorbidities or advanced age in 8.5%, other reasons in 4.2% and unknown in 15.5% ([1](#ref-1)). When the lower dose began, 60.6% (43/71) of the upfront cohort and 83.1% (54/65) of the reduction cohort were already at or below 1%IS ([1](#ref-1)). Because the primary outcome is "maintained or achieved", most responses at 12 months are likely to be maintenance of a response already present. Physicians may have used the lower dose in patients who already had a response. Even if every non-evaluable patient had responded, without a comparison group the data could not show that the lower dose works as well as the standard dose. The scope of this article is limited to how far the reported proportions move with the choice of denominator.

The range due to non-evaluable patients could be narrowed by the breakdown of discontinuation, death and missing results together with the reasons for discontinuation. If the full paper or presentation gives the reasons for discontinuation, the last response before stopping and the follow-up status of patients with no result, the range in this article (in the upfront cohort, 70.4–97.2% counting dose-increased patients, or 62.0–97.2% taking the stricter worst case as the lower end) would shrink considerably.

## Limitations

This article uses only the abstract's summary numbers, not patient-level data. The 12-month assessment allowed "a one month margin" ([1](#ref-1)), and non-evaluable patients may include some who had tests just outside that window. Whether dose-increased patients are among the responders is unknown; the stricter worst case assumes the upper limit. Imputing patients with no result at the evaluable rate rests on the untestable assumption that missingness is unrelated to response. The 7 patients with T315I and the breakdown of the 10 patients with other BCR::ABL1 mutations are not analyzed.

## Conclusion

In abstract 3757, the proportions at or below 1%IS at 12 months are 96.2% (50/52) and 90.2% (37/41) among evaluable patients, but 70.4% (50/71, 95% confidence interval 58.4–80.7%) and 56.9% (37/65, 44.0–69.2%) when all starters form the denominator and non-evaluable patients count as non-responders. The range due to the handling of non-evaluable patients (25.8 and 33.3 points) is wider than the evaluable-only confidence intervals. "Most patients maintained response" holds on point estimates even in the worst case, although in the reduction cohort the lower confidence limit falls below 50%; levels above 90% depend on missingness being unrelated to response and are not supported if discontinuation counts as failure.

## Data and code availability

Inputs are the abstract's numbers, written in the code. `bounds.py` computes the intervals and sensitivity analyses and writes `bounds.json`; `figures.py` produces Figure 1. Python 3.12.4, numpy 2.2.6, scipy 1.14.0 and matplotlib 3.9.1 were used. The random seed is 20261206. The code, results and run instructions are in the [companion archive](shared/asciminib-low-dose-missing-data-bounds/asciminib-low-dose-missing-data-bounds-companion.zip).

## References

1. <a id="ref-1"></a>Yousefi, A., Apperley, J. F., Milojkovic, D., Innes, A., Donker, M., Blijlevens, N., Hochhaus, A., Saussele, S., Kohlbrenner, K., Rousselot, P., Kim, D. D. H., Perusini, M., Cornelissen, J. J., & Westerweel, P. E. (2026, December 13). *Outcomes in clinical practice of using lower-than-standard dose asciminib for chronic myeloid leukemia* [Abstract 3757]. 2026 ASH Annual Meeting & Exposition, New Orleans, LA, United States. https://onlineprogram.hematology.org/paper-details.aspx?pid=685751

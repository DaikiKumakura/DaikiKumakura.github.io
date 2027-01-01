## Introduction

Flumatinib is a BCR::ABL1 tyrosine kinase inhibitor used as first-line treatment for newly diagnosed chronic-phase chronic myeloid leukemia (CML). At the 2026 American Society of Hematology (ASH) Annual Meeting, Li et al. reported long-term results of a phase 4 double-blind randomized trial comparing 600 mg with 400 mg ([1](#ref-1)). The 12-month major molecular response (MMR) rate was 70.9% with 600 mg and 67.0% with 400 mg, a difference of less than 4 points. The abstract concludes that 600 mg gave numerically higher, earlier and deeper responses.

A difference within 4 points is easily read as "about the same either way". But a small observed difference is not the same as a difference shown to be small. Using the abstract's numbers, this note calculates how large a disadvantage of 400 mg the comparison of 103 and 106 patients could rule out, and how many patients a choice between 600 mg and 400 mg would have needed. It also examines the safety differences and what a real-world report from the same meeting ([2](#ref-2)) adds.

## Scope and sources

The source is the text of ASH 2026 abstract 5508 ([1](#ref-1)). At 35 centers in China, 271 patients were screened and 209 were randomized 1:1 to 600 mg (103) or 400 mg (106). The primary endpoint was early molecular response (EMR) at 3 months; median follow-up was 33.8 months, and planned enrollment was 200 patients. The abstract does not state a test hypothesis, a non-inferiority or equivalence margin, p-values, or the definition of the efficacy analysis population.

The calculations are as follows.

- Responder counts: back-calculated from the abstract's percentages and randomized numbers (for example, 12-month MMR 73/103 and 71/106). Every back-calculated proportion matched the abstract.
- Confidence intervals for differences: Newcombe (combined Wilson score) 95% and 90% intervals and Fisher's exact test. Differences are 600 mg minus 400 mg.
- Size of difference ruled out: non-inferiority of 400 mg was assessed as a one-sided 2.5% test using the upper bound of the 95% CI; any disadvantage of 400 mg larger than that bound is ruled out. Equivalence was assessed as two one-sided 5% tests (TOST) using the larger absolute bound of the 90% CI.
- Required sample size: normal approximation per arm, using the pooled 12-month MMR rate of 68.9%. Power at the trial's size was checked with 20,000 simulations (random seed 20261206).
- Safety: every 600 mg percentage in the abstract equals k/102, whereas 26.5%, 8.8%, 17.6% and 5.9% cannot be obtained as k/103 (for example, \(26.5\% = 27/102\)). The safety population was therefore inferred as 102 (600 mg) and 106 (400 mg). These denominators are an inference, not stated in the abstract.

## What 103 and 106 patients could rule out

The 12-month MMR difference was 3.9 points (95% CI −8.6 to 16.2; Fisher's exact \(p = 0.55\)), and the 24-month MMR difference (75/103 vs 73/106) was also 3.9 points (−8.3 to 16.0) (Table 1, Figure 1). From the standpoint of choosing 400 mg, the result rules out only the possibility that the 400 mg MMR rate is more than 16.2 points below 600 mg. A disadvantage of 10 or 15 points for 400 mg is still consistent with the data.

Table 1. Efficacy differences (\(600\ \mathrm{mg} - 400\ \mathrm{mg}\)) and the size of difference ruled out

| Endpoint | 600 mg | 400 mg | Difference, pp (95% CI) | NI margin ruled out, pp | Equivalence margin ruled out, pp |
| --- | --- | --- | --- | --- | --- |
| 3-month EMR | 84/103 | 83/106 | 3.3 (−7.7 to 14.0) | 14.0 | 12.3 |
| 12-month MMR | 73/103 | 71/106 | 3.9 (−8.6 to 16.2) | 16.2 | 14.3 |
| 24-month MMR | 75/103 | 73/106 | 3.9 (−8.3 to 16.0) | 16.0 | 14.1 |
| 12-month MR4.0 | 52/103 | 48/106 | 5.2 (−8.2 to 18.4) | 18.4 | 16.3 |
| 24-month MR4.0 | 50/103 | 48/106 | 3.3 (−10.1 to 16.5) | 16.5 | 14.4 |

Note: pp, percentage points. Counts back-calculated from the abstract's percentages. NI (non-inferiority): smallest margin for a disadvantage of 400 mg ruled out at one-sided 2.5% (upper bound of the 95% CI). Equivalence: smallest symmetric margin ruled out by TOST at 5% per side (larger absolute bound of the 90% CI). MR4.0, BCR::ABL1 ≤0.01% on the International Scale.

Equivalence gives the same picture. The 90% CI for 12-month MMR was −6.6 to 14.3 points, so the equivalence that can be shown is "within ±14.3 points". For the primary endpoint, 3-month EMR, the disadvantage of 400 mg ruled out is 14.0 points. An equivalence margin above 10 points for molecular response would likely be hard to accept clinically, but because the abstract gives no margin, this note only sets 10 and 15 points side by side as reference values.

![Differences, 600 mg minus 400 mg, for five efficacy and six safety measures including 12-month MMR, shown as points with 95% CIs as thin lines and 90% CIs for efficacy as thick lines; vertical lines at ±10 and ±15 points.](shared/flumatinib-600-vs-400-mmr/figures/figure1.png)

Figure 1. Differences between 600 mg and 400 mg (percentage points). Points, differences; thin lines, 95% CIs (Newcombe); thick lines, 90% CIs for efficacy. Dashed lines, ±10 points; dotted lines, ±15 points. Efficacy denominators are the randomized numbers (103 and 106); safety denominators are inferred (102 and 106). TEAE, treatment-emergent adverse event; \(G \ge 3\), grade 3 or higher.

## Sample size needed to decide

If both arms had a 12-month MMR rate of 68.9%, showing non-inferiority of 400 mg with a 10-point margin at one-sided 2.5% and 80% power would need 337 patients per arm (451 at 90% power). A 15-point margin would need 150. With 103 and 106 patients, the simulated power of the same test was 36.0% for a 10-point margin and 65.8% for a 15-point margin. With a true difference of 0, the margin this size has 80% power to establish is 17.9 points.

If the observed 3.9-point difference were the true difference, the numbers grow. Non-inferiority with a 10-point margin would need 904 per arm, and 274 even with a 15-point margin. Conversely, detecting a 3.9-point superiority of 600 mg at two-sided 5% and 80% power would need 2,215 per arm. Equivalence within ±10 points (TOST, true difference 0, 80% power) would need 368 per arm.

In short, a comparison of about 100 patients per arm can establish neither that 400 mg is equivalent nor that 600 mg is better. Deciding between 600 mg and 400 mg on MMR rate would have required 3 to 9 times this trial's size, even for non-inferiority with a 10-point margin. The abstract does not give the basis for the planned enrollment of 200 patients.

The abstract states that the gap between arms widened in patients aged 60 or younger and in those with intermediate or high ELTS risk (24-month MMR 65.7% vs 54.1% in intermediate/high risk) ([1](#ref-1)). Subgroup sizes are not given, so intervals cannot be calculated here, but with fewer patients than the whole trial they are wider than those in Table 1. The abstract also does not say whether the subgroups were prespecified.

## Safety differences

The abstract's safety reporting consists of TEAEs leading to dose interruption and reduction, grade ≥3 TEAEs occurring in at least 5%, grade ≥3 renal impairment, and a statement that no unexpected adverse events occurred ([1](#ref-1)). Any-grade adverse events, discontinuations, deaths and progression are not reported.

With the inferred denominators, dose interruption was 27/102 vs 35/106 (difference −6.5 points, 95% CI −18.6 to 5.9) and dose reduction 9/102 vs 12/106 (−2.5, −11.0 to 6.0), both lower with 600 mg. Grade ≥3 thrombocytopenia was 18/102 vs 19/106 (−0.3, −10.7 to 10.2) and neutropenia 8/102 vs 15/106 (−6.3, −15.1 to 2.4; \(p = 0.19\)). More frequent with 600 mg were grade ≥3 liver enzyme elevation, 6/102 vs 1/106 (4.9 points, −0.3 to 11.3; \(p = 0.061\)), and grade ≥3 renal impairment, 1/102 vs 0/106 (Figure 1).

Fewer interruptions, reductions and neutropenia events in the higher-dose arm run opposite to what a dose-toxicity relationship would predict, and every interval includes 0. Reading them as chance variation is the natural interpretation. For liver enzyme elevation, the lower bound is close to 0; a dose-dependent hepatotoxicity cannot be excluded, but 7 events cannot confirm it. The abstract's conclusion that overall adverse event incidence was similar cannot be checked from its numbers, because any-grade counts are not shown.

## What the real-world report adds

Abstract 5514 from the same meeting is a prospective multicenter real-world study in China of first-line flumatinib (NCT04591197) ([2](#ref-2)). Of 451 patients with dose data, 415 received 600 mg and 36 received 400 mg, the latter chosen because of intolerance or comorbidities. The reported 12-month MMR rates were 73.3% with 600 mg and 70.0% with 400 mg, and switching to second-line therapy was more frequent in the 400 mg group (reported as 19.4% vs 11.1%).

This comparison does not reduce the uncertainty of the randomized trial. The 400 mg group is 36 patients selected by their condition, and 12-month denominators are not given, so no interval can be calculated and the data cannot be combined with the trial. What abstract 5514 adds is renal information. Mean serum creatinine rose by 12.8% at 12 months with 600 mg; among 122 patients with 24 months of follow-up, 72.1% had annualized changes within ±5 μmol/L, and creatinine doubling occurred in 1.6%. The between-dose difference in the rise (+12.4% vs +6.8% at 12 months, \(p = 0.52\)) was not significant ([2](#ref-2)). This is consistent with the single grade ≥3 renal impairment event, in the 600 mg arm only, in the randomized trial, but neither dataset can determine the size of any dose dependence.

## Limitations

This note uses only the abstracts' summary values, not patient-level data. Responder counts were back-calculated with the randomized numbers as denominators; if the abstract's analysis population excluded patients with missing assessments, counts and intervals would shift slightly. The safety denominator of 102 is inferred from the percentages. Sample sizes are normal approximations using the pooled 12-month MMR rate and would differ for designs with time-to-event or cumulative response endpoints. Because the abstract states neither hypothesis nor margin, the non-inferiority and equivalence assessments here are a post hoc reading, not the trial's prespecified plan.

## Conclusion

In the comparison of 103 and 106 patients, the 95% CI for the 3.9-point difference in 12-month MMR rate was −8.6 to 16.2 points. What was ruled out is only a disadvantage of 400 mg of more than 16.2 points, and the equivalence that can be shown is ±14.3 points. Showing non-inferiority of 400 mg with a 10-point margin would need 337 patients per arm if the true difference were 0, and 904 if the observed difference were true. For safety, liver enzyme elevation tended to be more frequent with 600 mg (6/102 vs 1/106), whereas interruptions, reductions and neutropenia were, if anything, less frequent with 600 mg; all intervals include 0. The choice between 600 mg and 400 mg was not settled by this trial's MMR difference; what the abstract's numbers support is only the absence of a large difference of more than about 16 points.

## Data and code availability

Inputs are the abstracts' numbers, written in the code. `stats.py` computes the difference intervals, margins ruled out, sample sizes and simulated power and writes `stats.json`; `figures.py` draws Figure 1. Python 3.12, numpy, scipy and matplotlib were used. Random seed 20261206. Code, results and run instructions are in the [companion archive](shared/flumatinib-600-vs-400-mmr/flumatinib-600-vs-400-mmr-companion.zip).

## References

1. <a id="ref-1"></a>Li, W., Yang, W., Yang, H., Li, J., Tong, H., Zhu, H., Li, M., Zhang, Y., Zhu, Z., Xu, N., Liu, B., Xi, Y., He, Q., Jiang, Z., Jiang, Q., He, P., Lin, L., Liu, Z., Gao, S., . . . Ma, J. (2026, December 14). *Long-term efficacy and safety of flumatinib 600 mg and 400 mg for newly diagnosed chronic phase chronic myeloid leukemia: A phase 4 double-blind randomized dose-optimization trial* [Abstract 5508]. 2026 ASH Annual Meeting & Exposition, New Orleans, LA, United States. https://onlineprogram.hematology.org/paper-details.aspx?pid=685714
2. <a id="ref-2"></a>Wang, Q., Li, W., Du, X., Wang, X., Zheng, L., Wen, B., Zhou, X., Yin, C., Zhang, Y., Miao, Z., Fu, Z., Liu, Q., Liu, X., & Xu, N. (2026, December 14). *Efficacy and renal function outcomes of first-line flumatinib in chronic myeloid leukemia: A prospective multicenter real-world analysis of dose–response and creatinine dynamics* [Abstract 5514]. 2026 ASH Annual Meeting & Exposition, New Orleans, LA, United States. https://onlineprogram.hematology.org/paper-details.aspx?pid=685727

## Introduction

IBI3003 is a trispecific antibody that binds GPRC5D, BCMA and CD3, and is being tested in a phase 1 study (NCT06083207) in relapsed or refractory multiple myeloma. At the 2026 American Society of Hematology (ASH) Annual Meeting, Li et al. reported updated results ([1](#ref-1)). In the expansion part, patients were randomized 1:1:1 to 120, 360 or 540 μg/kg (subcutaneous, weekly, after two priming doses), and the objective response rate (ORR) was 61.9% (21 patients), 76.5% (17) and 63.2% (19). The abstract named 360 μg/kg as the recommended phase 2 dose (RP2D) ([1](#ref-1)).

ORR was highest at the middle dose and fell at the top dose. This non-monotone shape is easy to read as support for 360 μg/kg. Using only the abstract's numbers, this note asks whether the shape can be distinguished from chance, how often a pattern this non-monotone appears when the true dose response is flat or increasing, and how often each dose would look best.

## Scope and sources

The material is the text of ASH 2026 abstract 269 ([1](#ref-1)). The data cutoff was June 30, 2026, median follow-up was 6.7 months (0.8–15.2), and 102 patients were treated overall. The abstract does not give the total number randomized in the expansion, whether the per-dose numbers are efficacy-evaluable patients, or why the RP2D was chosen.

Responder counts were back-calculated from the percentages and denominators (120 μg/kg 13/21, 360 μg/kg 13/17, 540 μg/kg 12/19); each reproduces the abstract's percentage to one decimal. The abstract also gives an ORR of 84.6% (22/26) for 360 μg/kg pooled across escalation and expansion, which implies 9/9 in the escalation part at that dose.

All calculations are in `stats.py`:

- Clopper–Pearson exact 95% confidence intervals for each dose.
- Exact tests conditional on the total number of responders (38/57): a Cochran–Armitage-type trend test with two score sets (dose values and ranks; two-sided, by the absolute deviation from the expected value), an exact three-group heterogeneity test (probability of a chi-square statistic at least as large as observed), and pairwise Fisher exact tests.
- A non-monotonicity measure defined as the margin by which the middle dose exceeds the higher of the two outer doses (observed as the difference between 360 and 540 μg/kg, \(13/17 - 12/19 = 13.3\) percentage points; 540 μg/kg is the higher outer dose because its ORR exceeds that of 120 μg/kg), and the probability of a margin at least this large when the true ORR is monotone (flat or increasing). All \(22 \times 18 \times 20\) outcome combinations were summed exactly under binomial sampling. Monotone true ORRs were searched from 0.30 to 0.96 in steps of 0.02, and, as a sensitivity analysis, plateau shapes (120 μg/kg lower, 360 and 540 μg/kg equal) were searched from 0 to 0.99 in steps of 0.01.
- The probability that each dose has the highest observed ORR (ties split equally), and the posterior probability that each dose has the highest true ORR under a Jeffreys prior, \(\mathrm{Beta}(0.5,\ 0.5)\), a weakly informative prior whose density is U-shaped, higher near 0 and 1 (400,000 Monte Carlo draws, seed 20261206).

## Can the differences between doses be distinguished from chance?

The 95% confidence intervals were 38.4–81.9% for 120 μg/kg, 50.1–93.2% for 360 μg/kg and 38.4–83.7% for 540 μg/kg, and overlapped widely (Figure 1A). The exact trend test gave a two-sided \(p\) of 0.90 with dose-value scores and 1.00 with rank scores. The exact heterogeneity test gave \(p = 0.60\), and Fisher exact tests of 360 μg/kg against 120 and 540 μg/kg gave \(p = 0.49\) and \(p = 0.48\). The 57 responses fit well with a common ORR of about two thirds (38/57, 66.7%) regardless of dose.

If the true ORR were 66.7% at all three doses, the probability that the middle dose exceeds both outer doses by at least 13.3 points is 9.7%. With an increasing truth (60.0%, 66.7%, 73.3%) it is 8.0%. Among monotone truths, the probability is largest for a plateau shape, with 120 μg/kg lower and 360 and 540 μg/kg equal: 21.1% in the searched range (30%, 72%, 72%). Widening the plateau search to 0–0.99 gives a maximum of 21.9% (0%, 35%, 35%). If the effect simply saturates from 360 μg/kg, a middle-dose peak of this size appears about once in five trials. Without restricting to the middle dose, the probability that some lower dose exceeds some higher dose by at least 13.3 points is 43.6% under a flat truth.

## Which dose looks best?

With equal true ORRs, the probability of having the highest observed ORR is 31.9% for 120 μg/kg, 34.8% for 360 μg/kg and 33.3% for 540 μg/kg, close to one third each (Figure 1B). The slight edge for 360 μg/kg comes from its smaller sample, which makes its observed rate more variable. Even if the true ORRs equal the observed ones (61.9%, 76.5%, 63.2%), repeating a trial of the same size makes 360 μg/kg look best only 72.8% of the time; the remaining 27.2% of the time another dose is chosen (120 μg/kg 12.0%, 540 μg/kg 15.2%). With an increasing truth (60.0%, 66.7%, 73.3%), the top dose looks best only 59.6% of the time and 360 μg/kg is chosen 29.6% of the time.

Picking the maximum also inflates the chosen dose's ORR. With a common true ORR of 66.7%, the expected maximum of the three observed rates is 75.8%, 9.1 points above the truth. The observed 76.5% at 360 μg/kg sits at almost exactly this expected value.

Under the Jeffreys prior, the posterior probability of having the highest true ORR was 12.5% for 120 μg/kg, 72.0% for 360 μg/kg and 15.5% for 540 μg/kg. The posterior probability that 360 μg/kg has a higher true ORR than 540 μg/kg was 80.7%, and the posterior probability of a monotone non-decreasing true dose response was 11.2%. These values rest on independent, weakly informative priors for the three groups; adding pharmacological prior knowledge that the dose response is monotone would lower the plausibility of non-monotonicity.

![A shows ORR with exact 95% CIs for the three doses; the grey square is 22/26 at 360 μg/kg including escalation, and the dotted line is the pooled 38/57. B is a bar chart of the probability that each dose shows the highest observed ORR under three assumptions about the true ORR.](shared/ibi3003-nonmonotone-dose-response/figures/figure1.png)

Figure 1. A: ORR by dose in the expansion part (filled circles) with Clopper–Pearson exact 95% confidence intervals (vertical lines). The grey open square is 22/26 at 360 μg/kg including 9/9 from escalation; the dotted line is the pooled rate across the three groups (38/57). B: Probability that each dose has the highest observed ORR (ties split equally) when the true ORR is a common 66.7%, equal to the observed rates, or increasing (60.0%, 66.7%, 73.3%). The dotted line marks one third.

## How to treat the pooled 22/26

The 84.6% (22/26) highlighted for 360 μg/kg adds 9/9 from escalation to the randomized 13/17. The nine escalation patients were not randomized and may differ from expansion patients in enrolment time and background. The 95% confidence interval for 9/9 is 66.4–100%, and a Fisher exact test against 13/17 gives \(p = 0.26\), so nine responses in nine patients is compatible with chance. The other two doses receive no such addition, so placing 22/26 beside 13/21 and 12/19 favours 360 μg/kg. The comparison usable for dose selection is 13/17 within the same randomization.

## Dose trend in safety

The abstract reports safety only for all 102 patients combined: treatment-emergent adverse events in 99%, grade 3 or higher in 88.2%, cytokine release syndrome in 52.0% (all grade 1–2), infections in 42.2% (grade 3 or higher 26.5%), GPRC5D-related oral events in 44.1%, skin and nail events in 59.8%, and discontinuation for treatment-related adverse events in 5 patients (4.9%) ([1](#ref-1)). There are no per-dose values, and the total includes escalation doses from 0.1 to 800 μg/kg, so a safety dose trend cannot be calculated from this abstract. Nor can the abstract tell whether the lower ORR at 540 μg/kg reflects dose reductions or discontinuations for toxicity, or chance.

## Discussion

The three expansion ORRs could not be distinguished from a flat dose response by either the trend test or the heterogeneity test. A middle-dose peak of 13.3 points arises with probability about 10% when true ORRs are equal and about 21–22% under a plateau from 360 μg/kg. Even if the true ORRs equal the observed ones, a repeat trial of the same size would make another dose look best more than one time in four. At this ORR level (about two thirds) and with differences of this size (13–15 points), a randomized dose comparison with 17–21 patients per group can hardly select a dose on ORR alone.

This does not mean 360 μg/kg is the wrong choice. If the ORR differences cannot be told from chance, neither lower dose can be said to be less effective, and the RP2D decision rests on information other than response, such as safety, pharmacokinetics, receptor occupancy, and the depth and durability of response. The abstract gives some of this (deep responses at 360 μg/kg, 100% minimal residual disease negativity in 11 evaluable patients at 360 μg/kg or higher, and a median 98.38% fall in soluble BCMA after three cycles) only for 360 μg/kg or higher, which gives nothing to compare across doses. Per-dose safety, especially infections and grade 3 or higher events, could justify a lower dose if ORR is flat.

## Limitations

This note uses only summary values from the abstract. Responder counts were back-calculated from percentages, and whether the denominators are efficacy-evaluable or all randomized patients is unknown. The timing and confirmation of response assessments and differences in follow-up between dose groups were not considered. The non-monotonicity probabilities depend on the chosen measure (the margin of the middle dose over the higher outer dose) and on the search range for monotone truths (0.30–0.96; 0–0.99 for plateau shapes). The posterior probabilities use independent Jeffreys priors for the three groups.

## Conclusion

In the randomized expansion of IBI3003, ORRs of 13/21, 13/17 and 12/19 could not be distinguished from a flat dose response by an exact trend test (\(p = 0.90\)) or a heterogeneity test (\(p = 0.60\)). Even with a monotone true dose response, a middle-dose peak this large arises with probability up to about 22% within the searched range, and with equal true ORRs each dose looks best close to one third of the time. The 84.6% at 360 μg/kg includes 9/9 from the non-randomized escalation part. The abstract's ORRs do not show that 360 μg/kg is more effective than the other two doses; the basis for the recommended dose rests on information other than ORR.

## Data and code availability

Inputs are the abstract's numbers, written in the code. `stats.py` computes the intervals, tests and probabilities and writes `stats.json`; `figures.py` draws Figure 1. Python 3.12, numpy, scipy and matplotlib were used. The random seed is 20261206 (only the Monte Carlo posterior uses random numbers). Code, results and run instructions are in the [companion archive](shared/ibi3003-nonmonotone-dose-response/ibi3003-nonmonotone-dose-response-companion.zip).

## References

1. <a id="ref-1"></a>Li, J., Li, Z., Li, C., Fang, B., He, Y., He, P., Qian, W., Li, F., Zeng, Z., Luo, J., Zhong, L., Zhang, H., Wang, Y., Ma, J., Fu, R., Qu, X., Fu, C., Zhai, Z., Jr., Cai, Z., . . . Liu, P. (2026, December 12). *IBI3003, a novel GPRC5D×BCMA×CD3 trispecific antibody, in relapsed or refractory multiple myeloma (R/R MM): Updated results of a phase 1 study* [Abstract 269]. 2026 ASH Annual Meeting & Exposition, New Orleans, LA, United States. https://onlineprogram.hematology.org/paper-details.aspx?pid=688044

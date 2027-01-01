## Introduction

Some trial designs test two doses in parallel with a few patients each and stop a dose that produces few responses. The following two trials registered on ClinicalTrials.gov in 2026 state rules of this type in their registry records.

The CTX-471 trial (NCT07684170) enrolls patients with neural cell adhesion molecule (NCAM)-positive metastatic neuroendocrine neoplasms and gives 0.3 mg/kg or 0.6 mg/kg intravenously every 2 weeks. The registry's Brief Summary says that in Stage 1, 18 patients are accrued for each dose level, and "if there are less than 2 objective responses in these 18 patients at either dose level, the dose level will be stopped." Otherwise, 22 more patients are accrued in Stage 2, 11 per dose level ([1](#ref-1)). Planned enrollment is 58 and allocation is listed as randomized. Besides objective response rate by RECIST 1.1, the primary outcomes include determining the recommended phase 2 dose, described as aggregating "efficacy, exposure, safety events, and markers of response" ([1](#ref-1)).

The SMP-656 trial (NCT07726342) is a randomized trial in HER2-positive breast cancer that progressed after a HER2-targeted topoisomerase inhibitor antibody-drug conjugate (ADC), comparing 2.0 mg/kg and 2.2 mg/kg every 3 weeks. According to the Detailed Description, planned enrollment is 45 to 60 (the enrollment field gives 60), and Stage 1 enrolls 15 patients per arm, followed by an interim analysis. "If statistically significant differences in safety/efficacy between cohorts are identified that materially impact risk-benefit assessment," the inferior cohort is closed and the superior cohort gets 15 more patients; otherwise each arm gets 15 more ([2](#ref-2)). A Safety Review Committee (SRC) judges, from the interim results, how each dose group proceeds and which dose to take forward. The registry does not state the test or the significance level. The CTX-471 record names no body that makes the dose decision.

The question here is how well these rules separate the lower dose from the higher dose. Fewer than 2 responses in 18 is not a rule for comparing doses. It is a criterion for declaring each dose ineffective on its own. Using exact binomial calculations, I examined how much this criterion also works to keep the better of two doses.

## Scope and sources

I retrieved both registry records through the ClinicalTrials.gov API on 6 December 2026 and checked the original wording ([1](#ref-1), [2](#ref-2)). Parts not stated in the registry were assumed as follows.

- Responses are independent, and each dose has a fixed true response rate $p$ with a binomial count.
- Final dose choice (assumed): in the CTX-471 design, if both doses go to Stage 2, the dose with more responses out of 29 is chosen, and a tie goes to the lower dose. If only one dose continues, it is chosen (the registry does not state the added numbers when only one dose continues, which does not affect the selection probabilities); if both stop, none is chosen. The registry says safety and exposure are also aggregated, so this is a simplification that approximates the most a response-only choice can do. Splitting ties 50/50 is also reported.
- SMP-656 interim analysis (assumed): it uses response rate only, and if a two-sided Fisher exact test on 15 versus 15 gives \(p < 0.05\), the arm with fewer responses is closed. If no arm is closed, the arm with more responses out of 30 versus 30 is chosen, and a tie goes to the lower dose. Closure for safety differences is not modeled. In the registry the SRC weighs safety and efficacy together, so this is the behavior of a response-only simplification.

All results are exact binomial probabilities; no random numbers were used. True response rate pairs were chosen between 0.05 and 0.40 for CTX-471 and between 0.30 and 0.60 for SMP-656. They are illustrations, not estimates for either drug.

## How the fewer-than-2-in-18 criterion behaves

The probability that a single dose stops at Stage 1 is the probability of 0 or 1 response in 18, $P(X \le 1)$ with $X \sim \mathrm{Bin}(18, p)$. It was 0.77 for a true response rate of 5%, 0.45 for 10%, 0.22 for 15%, 0.099 for 20%, 0.039 for 25%, and 0.014 for 30% (Figure 1, left).

The criterion stops most doses with a response rate around 5% and almost never stops a dose at 20% or above. The boundary sits near 10%; a dose with a true rate of 10% stops with probability close to one half.

Table 1. Operating characteristics of the CTX-471 design by pair of true response rates

| Low dose ORR | High dose ORR | Both continue | Only high continues | Only low continues | Both stop | Higher dose selected |
| --- | --- | --- | --- | --- | --- | --- |
| 0.10 | 0.10 | 0.302 | 0.248 | 0.248 | 0.203 | 0.366 |
| 0.20 | 0.20 | 0.812 | 0.089 | 0.089 | 0.010 | 0.437 |
| 0.05 | 0.15 | 0.176 | 0.600 | 0.051 | 0.173 | 0.739 |
| 0.10 | 0.20 | 0.495 | 0.406 | 0.054 | 0.045 | 0.787 |
| 0.15 | 0.25 | 0.745 | 0.215 | 0.031 | 0.009 | 0.783 |
| 0.20 | 0.30 | 0.888 | 0.098 | 0.013 | 0.001 | 0.768 |
| 0.10 | 0.30 | 0.542 | 0.444 | 0.008 | 0.006 | 0.958 |
| 0.20 | 0.40 | 0.900 | 0.099 | 0.001 | 0.000 | 0.940 |

Note: ORR, objective response rate. "Higher dose selected" is the probability that the higher dose is chosen under the assumption above (more responses out of 29, tie to the lower dose).

With 10% for the lower dose and 20% for the higher dose, the probability that only the lower dose stops and the higher dose continues was 0.406, and the probability that both go to Stage 2 was 0.495 (Table 1). The higher dose was finally chosen with probability 0.787 (0.814 if ties are split 50/50). Of that, 0.406 comes from the Stage 1 stopping criterion, and the rest from comparing 29 patients with 29 after both doses continue.

For the same 10-point difference, the stopping criterion hardly acts when both rates are higher. At 15% versus 25%, both continue with probability 0.745, and at 20% versus 30% with probability 0.888; the higher dose was chosen with probability 0.783 and 0.768. In these cases, separation of the doses rests almost entirely on the 29-versus-29 comparison after Stage 2. With a 20-point difference (10% versus 30%, 20% versus 40%), the probability of choosing the higher dose was 0.958 and 0.940.

Equal response rates show how the design treats the absence of a difference. If both are 20%, each dose alone stops with probability 0.089, so with combined probability 0.178 one dose is removed at Stage 1 although the doses do not differ. If both are 10%, the combined probability that only one stops reaches 0.496.

## Differences the SMP-656 interim analysis can detect

A two-sided Fisher exact test on 15 versus 15 needs a large difference to reach \(p < 0.05\). If the lower dose has no responses, the higher dose needs 5 or more (33%); with 3 (20%), it needs 10 or more (67%); with 5 (33%), it needs 12 or more (80%). Across 0 to 10 responses in the lower dose, the required difference is 5 to 7 responses, that is 33 to 47 points (`smp_min_difference_for_fisher_sig` in `oc.json`).

Table 2. Operating characteristics of the SMP-656 design (assumed Fisher interim analysis)

| Low dose ORR | High dose ORR | Interim closes an arm | Interim closes the lower dose | Higher dose selected (15+15) | Higher dose selected at 15 per arm only |
| --- | --- | --- | --- | --- | --- |
| 0.30 | 0.30 | 0.017 | 0.008 | 0.444 | 0.421 |
| 0.40 | 0.40 | 0.016 | 0.008 | 0.448 | 0.426 |
| 0.30 | 0.40 | 0.034 | 0.033 | 0.753 | 0.651 |
| 0.35 | 0.45 | 0.033 | 0.032 | 0.747 | 0.648 |
| 0.30 | 0.50 | 0.097 | 0.096 | 0.930 | 0.830 |
| 0.30 | 0.60 | 0.227 | 0.227 | 0.988 | 0.936 |

Note: "Higher dose selected (15+15)" chooses by responses out of 30 versus 30 when no arm is closed at the interim. The last column, for comparison, chooses by responses out of 15 versus 15 only (tie to the lower dose).

With true response rates of 30% and 40%, the probability that the interim analysis closes an arm was 0.034 (Table 2). It was 0.097 for a 20-point difference (30% versus 50%) and 0.227 for a 30-point difference (30% versus 60%). Under this assumption the interim analysis usually does nothing, and the trial moves on to 30 patients per arm. Choosing the arm with more responses then selects the higher dose with probability 0.753 at 30% versus 40%. With no difference, the higher dose is still chosen with probability 0.444; the lower dose is chosen in the remaining cases, including ties.

The dose difference between 2.0 mg/kg and 2.2 mg/kg is 10%. The registry gives no basis for the response-rate difference this step produces, so as an assumption I also show behavior for differences below 10 points (Figure 1, right). If the difference is only a few points, the choice in this design is close to chance as long as it rests on responses alone. The registry's statement that safety and exposure enter the decision is reasonable in this light ([2](#ref-2)).

![Left, a curve of the probability that a dose is stopped under the fewer-than-2-responses-in-18 rule against the true response rate. Right, curves of the probability that the higher dose is selected against the true difference in response rate, for the CTX-471 design (lower dose 10%) and the SMP-656 design (lower dose 30%).](shared/two-stage-dose-stopping-rule/figures/figure1.png)

Figure 1. Left: probability that a single dose stops at Stage 1 under the NCT07684170 rule (fewer than 2 responses in 18). Points mark true response rates of 10%, 20%, and 30%. Right: probability that the higher dose is selected. Solid line, CTX-471 design with a lower-dose response rate of 10%; dotted line, the part of it in which only the lower dose stops at Stage 1 and the higher dose continues. Dashed line, SMP-656 design with a lower-dose response rate of 30% and an assumed Fisher exact test at the interim. Final choice in all cases follows the assumption of more responses wins, tie to the lower dose. Exact binomial calculations.

## Discussion

The fewer-than-2-in-18 criterion works as a per-dose futility rule. It stops a dose with a true response rate of 5% with probability 0.77 and a dose at 20% with probability only 0.099. Its power as a rule for comparing two doses, however, is limited to cases in which the lower dose has a response rate around 10%. When the lower dose is at 15% or more, the criterion barely acts, and separating the doses depends on comparing 29 patients per dose after Stage 2. The probability of picking the right dose for a 10-point difference was then 0.77 to 0.78 (0.783 at 15% versus 25%, 0.768 at 20% versus 30%).

These numbers help in reading the rule. If 0.3 mg/kg stops at Stage 1 in the CTX-471 design, that is evidence that 0.3 mg/kg has a low response rate, but it is not direct evidence that 0.6 mg/kg is better. Even when both doses are at 10%, only one stops with probability about one half. Conversely, if both doses continue, the probability that the higher dose has more responses in the 29-versus-29 comparison for 10-point differences was 0.770 at 10% versus 20%, 0.761 at 15% versus 25% and 0.755 at 20% versus 30%. The remaining 0.230 to 0.245 consists of ties (0.110, 0.097, 0.089) and cases where the lower dose has more responses (0.120, 0.142, 0.156) (`ctx_conditional_both_continue` in `oc.json`).

In the SMP-656 design, if a statistically significant difference is the condition for interim closure, 15 versus 15 meets it only with an observed difference of 33 to 47 points in response rate. The interim analysis is in effect a safety valve that removes a clearly inferior dose, not the point at which a dose is selected. Dose selection depends on the final 30-versus-30 comparison and on information other than response (safety, exposure, markers of response).

Neither trial is designed to choose a dose on response rate alone. Both registries say the recommended dose is decided by aggregating exposure, safety, and efficacy ([1](#ref-1), [2](#ref-2)). The calculations here show how much information the response comparison adds to that overall judgment. For a difference of about 10 points, comparing about 30 patients per dose picks the right dose roughly three times in four, which is why combining exposure-response and dose dependence of toxicity matters.

## Limitations

Registry records are summaries; I did not check the statistical analysis plan of either protocol. The final dose-selection method for CTX-471 and the test and significance level of the SMP-656 interim analysis are not in the registry and are assumptions here. Responses were treated as independent binomial outcomes, ignoring the time needed to confirm a response, non-evaluable patients, accrual delays, and stopping for safety. Including closure for safety in SMP-656 could make interim closure more likely than in Table 2. The response rate pairs are illustrations and say nothing about the efficacy of either drug.

## Conclusion

Stopping a dose with fewer than 2 responses in 18 stops a dose with a response rate around 5% with probability 0.77, but almost never stops a dose at 20% or above. It helps separate two doses only when the lower dose is near 10%; at 10% versus 20%, 0.406 of the 0.787 probability of choosing the higher dose comes from this rule. When the lower dose is at 20% (20% versus 20% to 40%), both continue with probability 0.81 to 0.90, and 0.745 at 15% versus 25%, and separation is left to the 29-per-dose comparison. The SMP-656 interim analysis on 15 versus 15, assuming a Fisher exact test, closes an arm with probability 0.034 for 30% versus 40% and contributes little to dose selection.

## Data and code availability

Inputs are the numbers in the two registry records, written in the code; the retrieved API JSON files are included. `oc.py` computes the operating characteristics by exact binomial calculation and writes `oc.json`, and `figures.py` draws Figure 1. Python 3.12, numpy, scipy, and matplotlib were used. No random numbers are used. The code, results, and instructions are in the [companion archive](shared/two-stage-dose-stopping-rule/two-stage-dose-stopping-rule-companion.zip).

## References

1. <a id="ref-1"></a>Compass Therapeutics. (2026, November 9). *A phase 2, open-label study of CTX-471 in patients with NCAM positive tumors* (ClinicalTrials.gov Identifier NCT07684170). ClinicalTrials.gov. https://clinicaltrials.gov/study/NCT07684170 (registry record, Brief Summary; last update posted November 9, 2026; retrieved December 6, 2026)
2. <a id="ref-2"></a>Chengdu SciMount Pharmatech Co., Ltd. (2026, October 15). *A randomized, open-label, dose-optimization phase II clinical trial to evaluate the efficacy and safety of single-agent SMP-656 in patients with HER2-positive locally advanced or metastatic breast cancer who progressed after prior treatment with HER2-targeted topoisomerase inhibitor ADCs* (ClinicalTrials.gov Identifier NCT07726342). ClinicalTrials.gov. https://clinicaltrials.gov/study/NCT07726342 (registry record, Detailed Description; last update posted October 15, 2026; retrieved December 6, 2026)

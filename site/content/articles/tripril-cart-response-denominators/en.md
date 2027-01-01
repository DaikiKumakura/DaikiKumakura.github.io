## Introduction

One mechanism of myeloma relapse after chimeric antigen receptor (CAR) T-cell therapy directed at B-cell maturation antigen (BCMA) is functional loss of BCMA. TriPRIL is a CAR built on an engineered trimeric form of APRIL (a proliferation-inducing ligand), the shared natural ligand of BCMA and TACI (transmembrane activator and CAML interactor), so that a single CAR targets both antigens. Puliafito et al. reported a single-centre, open-label, single-arm phase 1 trial (dose escalation and dose expansion) in relapsed or refractory multiple myeloma in The Lancet ([1](#ref-1)).

News coverage highlights "12 of 15 patients responded" and "no signs of active myeloma in 53%" ([2](#ref-2)). The primary endpoint of this trial, however, was the incidence of study-related adverse events and dose-limiting toxicities, and efficacy was a secondary, preliminary assessment ([1](#ref-1)). Using only the public abstract and the institution's announcement, I separated the denominators and assessment timing of the efficacy figures from the safety figures, and used exact confidence intervals and alternative denominators to check what can be said.

## Scope and sources

I checked two sources. One is the abstract of the original article on PubMed ([1](#ref-1)); I have not read the full text. The other is the press release issued on 17 November 2026 by Mass General Brigham, where the trial was run ([2](#ref-2)).

According to the abstract, 16 patients were enrolled and underwent leukapheresis between 17 September 2021 and 27 January 2026, and 15 received a TriPRIL infusion. Six received \(1.0 \times 10^{8}\) and nine received \(3.0 \times 10^{8}\) CAR T cells, and the recommended phase 2 dose was set at \(3.0 \times 10^{8}\) cells. The data cutoff was 24 March 2026, when all infused patients had completed at least one assessment of disease response ([1](#ref-1)).

The abstract reports neither a response rate nor a complete response rate. The efficacy figures appear only in the press release: "Twelve of the fifteen patients (80%) responded, meaning cancer signs fell by at least half," and "In eight (53%), blood, urine and bone marrow tests found no signs of active myeloma" ([2](#ref-2)). The release does not call the latter a complete response, and it is not stated whether this is a complete response by International Myeloma Working Group (IMWG) criteria, whether responses were confirmed, or whether minimal residual disease was assessed. I call these eight patients "no active disease" and do not equate them with complete response.

I made three calculations.

- Clopper–Pearson exact 95% confidence intervals for each proportion, reproducing the safety intervals given in the abstract.
- Efficacy with two denominators: infused patients (15) and enrolled patients (16, counting the one patient who was not infused as a nonresponder).
- Because efficacy by dose has not been published, the range of possible responder counts in the recommended-dose group (9 patients), derived from the overall counts and the 6 patients in the low-dose group.

## Safety figures

The safety figures in the abstract use the 15 infused patients as the denominator. Cytokine release syndrome (CRS) occurred in 13 (87%), all grade 1 or 2. Grade 2 immune effector cell-associated neurotoxicity syndrome (ICANS) and grade 2 haemophagocytic lymphohistiocytosis-like syndrome occurred in one patient each (7%), infections in 6 (40%; grade 3 in one), and grade 3 or worse non-haematological adverse events in 5 (33%); there were no treatment-related deaths, and no dose-limiting toxicities occurred at either dose ([1](#ref-1)). Clopper–Pearson intervals are 59.5–98.3% for CRS, 0.2–31.9% for ICANS and 16.3–67.7% for infection, matching the abstract's intervals (60–98, 0–32 and 16–68%). The abstract's intervals appear to use the same method.

Grade 3 or worse CRS was 0/15. Even with zero events, the upper limit of the 95% confidence interval is 21.8%. If the true frequency were 10%, the probability of seeing no events in 15 patients would be 20.6%, and even at 20% it would be 3.5%. The absence of grade 3 or worse CRS and ICANS would be unlikely if the true frequency were around 20% (probability 3.5%), but the 95% confidence interval does not exclude 20%. It fits poorly with frequencies of about 25% or more, while a frequency of a few percent cannot be excluded. The conclusion of a "favourable safety profile" is a judgement within this range.

## Denominators and timing of the efficacy figures

The response rate of 12/15 (80%) has a 95% confidence interval of 51.9–95.7%. With the 16 enrolled patients as the denominator, it becomes 12/16 (75.0%, 47.6–92.7%). No active disease is 8/15 (53.3%, 26.6–78.7%), or 8/16 (50.0%, 24.7–75.3%) with enrolled patients as the denominator (Figure 1). Counting the one non-infused patient moves the point estimate by 3–5 points, which is small compared with the width of the confidence intervals (about 45–50 points). The sample size of 15 itself is what makes the efficacy estimates coarse.

![Horizontal interval plot. The upper rows show efficacy proportions from the press release and the lower rows show safety proportions from the abstract, each with a point estimate and exact 95% confidence interval. Efficacy in the recommended-dose group is shown as a range with a grey band and dotted line.](shared/tripril-cart-response-denominators/figures/figure1.png)

Figure 1. Proportions in the TriPRIL phase 1 trial with Clopper–Pearson exact 95% confidence intervals. Filled circles, response (reduction of at least 50%); filled squares, no active disease; open triangles, safety items. For the recommended-dose group (\(3.0 \times 10^{8}\) cells, 9 patients), dose-level values have not been published, so the grey band spans the point estimates of the lower and upper bounds implied by the overall counts and the size of the low-dose group, and the dotted line extends to the outer confidence limits of those bounds. Efficacy is from the press release ([2](#ref-2)) and safety from the abstract ([1](#ref-1)).

Timing also matters. The last patient was enrolled on 27 January 2026, only 56 days before the data cutoff of 24 March. Infusion follows enrolment, so this patient's follow-up after infusion was shorter than 56 days. The cutoff condition was completion of "at least one assessment of disease response" ([1](#ref-1)), which does not include time for confirmation of response or for deepening to a better response. Neither the median follow-up nor the time points at which response was assessed are available in the public sources. It is therefore reasonable, but not verifiable, to read 8/15 as a count of best response at the cutoff. Responses to CAR T-cell therapy can deepen or be lost over time, so the proportion at the cutoff could move up or down with longer follow-up.

## Efficacy at the recommended dose

Nine patients received the recommended dose (\(3.0 \times 10^{8}\) cells). Response by dose has not been published, but since 12 patients responded overall and the low-dose group had only 6 patients, the recommended-dose group had at least 6 and at most 9 responders. The two ends of the range are 6/9 (66.7%, 29.9–92.5%) and 9/9 (100%, 66.4–100%). With 8 patients without active disease overall, the recommended-dose group could have anywhere from 2/9 (22.2%, 2.8–60.0%) to 8/9 (88.9%, 51.8–99.7%) (Figure 1).

What matters for phase 2 development is performance at the recommended dose, yet from the public counts alone the proportion with no active disease is consistent with both 22% and 89%. The abstract states that the two patients with grade 2 ICANS and grade 2 haemophagocytic lymphohistiocytosis-like syndrome both received the recommended dose ([1](#ref-1)). There is a little dose-level information on safety, but none on efficacy.

## Discussion

The abstract concludes that the safety profile was favourable and that TriPRIL warrants further investigation ([1](#ref-1)); it does not claim an efficacy magnitude. The "80%" and "53%" prominent in coverage come from a 15-patient single-arm trial, at unknown assessment times, pooled across doses. Changing the denominator to enrolled patients moves the point estimates by only a few points; the main issues are sample size and timing.

That nine (60%) of the infused patients had previously received BCMA-directed CAR T-cell therapy bears on the rationale for also targeting TACI ([1](#ref-1)). Response in these nine, however, is not reported in the public sources. Whether patients whose relapse was driven by BCMA loss responded through TACI cannot be judged without matching antigen expression to response patient by patient.

Whether a dual-target design prevents antigen escape better than a single-target one is evaluated through durability of response and antigen status at relapse. The current sources, with short follow-up to the cutoff, do not yet answer that question.

## Limitations

I have not read the full text of the original article, and the efficacy figures come from the institution's press release rather than the article. The full text may contain response criteria, assessment time points and results by dose or prior therapy, which could update these calculations. The range for the recommended-dose group is a logical bound implied by the overall counts, not an estimate of the actual value. The exact confidence intervals assume a binary outcome at a single assessment and ignore differences in follow-up.

## Conclusion

What the public TriPRIL phase 1 sources support is that no grade 3 or worse CRS or ICANS occurred in 15 patients, and that even so the upper limit for the true frequency remains 21.8%. Response in 12/15 and no active disease in 8/15 have wide exact 95% confidence intervals of 51.9–95.7% and 26.6–78.7%, the assessment timing and response definition have not been published, and in the recommended-dose group no active disease is undetermined between 2/9 and 8/9. The "53%" in coverage cannot be treated as a complete response rate and compared with complete response rates of other CAR T-cell therapies.

## Data and code availability

Inputs are the counts in the abstract and press release, written in the code. `stats.py` calculates the exact confidence intervals, the probabilities of zero events and the range for the recommended-dose group and writes `stats.json`; `figures.py` draws Figure 1. I used Python 3.12.4, numpy 2.2.6, scipy 1.14.0 and matplotlib 3.9.1. No random numbers are used. The code, results and instructions are in the [companion archive](shared/tripril-cart-response-denominators/tripril-cart-response-denominators-companion.zip).

## References

1. <a id="ref-1"></a>Puliafito, B. R., Graham, C. E., Raje, N. S., Yee, A. J., Cirstea, D. D., Branagan, A. R., Horick, N. K., Parker, A. L., King, M., Ogier, M. G., Leick, M. B., Nikiforow, S., Gallagher, K. M. E., Frigault, M. J., Maus, M. V., & TriPRIL Working Group. (2026). Natural ligand-based CAR T-cell therapy targeting BCMA and TACI for relapsed or refractory multiple myeloma (TriPRIL): A non-randomised, phase 1, first-in-human trial. *The Lancet*. Advance online publication. https://doi.org/10.1016/S0140-6736(26)01806-4 (PubMed abstract read; full text not read.)
2. <a id="ref-2"></a>Mass General Brigham. (2026, November 17). *Dual-targeted CAR T-cell therapy shows promise in patients with treatment-resistant multiple myeloma* [Press release]. EurekAlert!. https://www.eurekalert.org/news-releases/1152286

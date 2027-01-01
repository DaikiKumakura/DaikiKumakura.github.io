## Introduction

Cemdisiran (brand name LIVSAYIS) is a conjugate of an siRNA, which causes degradation of complement C5 mRNA in the liver, and N-acetylgalactosamine (GalNAc). On November 18, 2026, the US Food and Drug Administration (FDA) approved it for adults with generalized myasthenia gravis (gMG) who are anti-acetylcholine receptor (AChR) antibody positive ([1](#ref-1), [2](#ref-2)). The recommended dosage is 567 mg (three vials) by subcutaneous injection once every 3 months ([1](#ref-1)).

The approval rests on the phase 3 NIMBLE trial (NCT05070858). Its results are often presented as "effective with four doses a year". However, the question answered by improvement in the primary endpoint score (does the drug work better than placebo?) is different from the question that the dose and dosing interval need answered (are that amount and that interval appropriate?). Using numbers from the label and a meeting abstract, I checked which of these questions each NIMBLE measure answers, and how far the basis for the approved dose and interval can be read from primary sources.

## Scope and sources

I read three sources: the US prescribing information revised in November 2026 (Section 2.2 dosage, Section 11 description, Section 12.2 pharmacodynamics, Section 14 and Table 2 clinical studies) ([1](#ref-1)), the approval letter ([2](#ref-2)), and the NIMBLE abstract from the 2026 American Academy of Neurology (AAN) Annual Meeting ([3](#ref-3)). I did not review the full NIMBLE paper or the FDA review documents.

According to the label, NIMBLE was a 24-week multicentre, randomized, double-blind, placebo-controlled trial; 284 patients were randomized, and the primary efficacy analysis included 64 patients who received cemdisiran 567 mg every 3 months and 59 who received placebo ([1](#ref-1)). According to the abstract, the trial had four arms, comparing cemdisiran monotherapy, monotherapy with the anti-C5 antibody pozelimab (200 mg every 4 weeks), the combination of both (each 200 mg every 4 weeks) and placebo ([3](#ref-3)).

The primary endpoint was the change from baseline in the Myasthenia Gravis Activities of Daily Living (MG-ADL) total score at week 24, and the key secondary endpoint was the change in the Quantitative Myasthenia Gravis (QMG) total score. The label describes MG-ADL as a scale rating 8 signs or symptoms that affect daily functioning from 0 to 3 (total 0–24), and QMG as a 13-item clinician-rated performance measure (total 0–39) ([1](#ref-1)). MG-ADL is generally used as a scale based on patient report, but the label does not state this.

My calculations were as follows (`stats.py`).

- I converted the abstract's dose (600 mg) and the label's dose (567 mg) using the molecular weights in the label.
- I back-calculated standard errors from the 95% confidence intervals in Table 2 and expressed the effects as proportions of the mean baseline score.
- I converted responder percentages to counts and calculated Wilson confidence intervals and Newcombe 95% confidence intervals for differences.
- I compared the abstract's monotherapy and combination arms and calculated the sample size per arm needed to distinguish two regimens.

## The approved 567 mg and the abstract's 600 mg

The abstract describes the monotherapy arm as "600 mg every 12 weeks" ([3](#ref-3)). The label's dosage is 567 mg every 3 months. According to Section 11 of the label, each vial contains 189 mg cemdisiran (equivalent to 200 mg cemdisiran sodium), and the molecular weight is 17,772 Da for the sodium form and 16,783 Da for the free acid ([1](#ref-1)). Since \(600\ \mathrm{mg} \times 16{,}783/17{,}772 = 566.6\ \mathrm{mg}\), the two doses are the same amount expressed as sodium salt and as free acid. The interval is likewise written as "every 12 weeks" in the trial and "every 3 months" in the label.

## Effect size by measure

According to Table 2 of the label, the difference from placebo at week 24 was −2.3 points for MG-ADL (95% CI −3.6 to −1.0, \(p = 0.0005\)) and −2.8 points for QMG (−4.5 to −1.1, \(p = 0.0015\)) ([1](#ref-1)). The standard errors back-calculated from the confidence intervals are 0.66 and 0.87, consistent with the abstract's QMG value (0.9) ([3](#ref-3)). As proportions of the mean baseline score, the MG-ADL difference is 25.3% (of 9.1 points) and the QMG difference 18.1% (of 15.5 points).

The proportions with an MG-ADL improvement of at least 3 points were 76.6% with cemdisiran and 44.1% with placebo, and with a QMG improvement of at least 5 points 48.4% and 19.0% ([1](#ref-1)). As counts, MG-ADL is 49/64 vs 26/59, a difference of 32.5 percentage points (95% CI 15.3–47.2). The cemdisiran QMG count is 31/64, but 19.0% cannot be obtained with a placebo denominator of 59 (11/59 is 18.6%, 12/59 is 20.3%). Among denominators from 50 to 59, only 11/58 gives 19.0%, so one placebo patient may have been excluded from the QMG responder analysis. Taking 11/58, the difference is 29.5 percentage points (12.7–43.9).

All of these measures answer one question: does giving 567 mg every 3 months improve patients more than placebo? Whether in daily-life symptoms (MG-ADL) or clinician-rated muscle strength (QMG), the improvements point the same way and the confidence intervals exclude 0 (Figure 1A).

![Left: differences from placebo and the monotherapy–combination difference as points with horizontal lines. Right: responder proportions by arm as points with vertical lines.](shared/cemdisiran-nimble-dosing/figures/figure1.png)

Figure 1. NIMBLE results at week 24. A: between-group differences in score change with 95% confidence intervals. The top two are from Table 2 of the label (cemdisiran 64, placebo 59). The open diamond at the bottom is the monotherapy minus combination difference (negative means greater improvement with monotherapy), my approximation of the monotherapy–combination difference from the abstract's least-squares means (−4.5 and −4.0, with the dispersion value 0.4 treated as a standard error). B: proportions with an MG-ADL improvement of at least 3 points and a QMG improvement of at least 5 points, with Wilson 95% confidence intervals. Counts were reconstructed from percentages; the placebo QMG denominator of 58 is my inference.

## Questions that the dose and interval need answered

By contrast, NIMBLE's monotherapy arm does not directly answer whether "567 mg every 3 months" is appropriate, because there is only one cemdisiran monotherapy regimen and no comparison with another amount or interval.

The dose rationale that can be read from the label is pharmacodynamic. At the recommended dosage, plasma C5 fell by more than 90% by week 4 in 97% of the 59 patients reported in the label (\(57/59 = 96.6\%\), exact 95% CI 88.3–99.6%), mean complement activity (CH50) fell by 76%, and both reductions were maintained through 24 weeks ([1](#ref-1)). That C5 suppression lasts through the dosing interval supports the reasonableness of a 3-month interval. But this information does not answer how much complement inhibition is enough.

The closest thing to an answer is the abstract's combination arm. The abstract states that the drugs were tested alone and together "to determine the level of terminal complement inhibition required for maximal efficacy" ([3](#ref-3)). Terminal complement inhibition was 76.6% with monotherapy and 99.6% with the combination (as stated in the abstract; I confirmed in the original abstract that the monotherapy value is the same number as the 76.6% MG-ADL responder proportion). The least-squares mean change in MG-ADL at week 24 was −4.5 with monotherapy and −4.0 with the combination, with placebo-adjusted differences of −2.3 and −1.7 ([3](#ref-3)). In the abstract's modified intention-to-treat population (239 patients), MG-ADL improvement of at least 3 points occurred in 76.6% with monotherapy (64 patients) and 65.7% with the combination (67 patients), and QMG improvement of at least 5 points in 48.4% and 35.8% ([3](#ref-3)); the monotherapy values match the label. I reconstructed these as 49/64 vs 44/67 and 31/64 vs 24/67. Approximating the monotherapy–combination difference from the abstract's values gives −0.5 points (95% CI −1.6 to 0.6); the differences in responder proportions were 10.9 percentage points (−4.7 to 25.7) for MG-ADL and 12.6 percentage points (−4.2 to 28.5) for QMG (Figure 1). Near-complete complement inhibition did not increase the improvement in MG-ADL.

This comparison does not, however, show that 76.6% inhibition is enough. The confidence interval of the difference is −1.6 to 0.6 points, and a difference of about 1 point in either direction cannot be excluded. Estimating the standard deviation of the MG-ADL change in the monotherapy arm as 3.2 points from the standard error of 0.4 and 64 patients, and assuming two independent arms with the same standard deviation, detecting a 0.5-point difference with two-sided 5% and 80% power needs 643 patients per arm, and even a 1-point difference needs 161. In addition, cemdisiran in the combination arm was 200 mg every 4 weeks; the amount per 12 weeks equals monotherapy's 600 mg (sodium salt), but the interval differs. The comparison with the combination arm changes the degree of complement inhibition, the dosing interval and the addition of pozelimab at the same time.

## Discussion

NIMBLE's primary and secondary endpoints and responder proportions all answer whether this regimen works better than placebo, and the answer was clear. The MG-ADL difference from placebo of −2.3 points is about 25% of the mean baseline score, and an MG-ADL improvement of at least 3 points occurred in 49/64 vs 26/59.

The approved 567 mg and 3-month interval are the same as the trial's 600 mg (sodium salt) every 12 weeks. The primary-source information supporting that choice is limited to the pharmacodynamics, a C5 reduction of more than 90% sustained over 24 weeks, and the abstract's comparison showing that the combination arm, with stronger complement inhibition than monotherapy, did not improve MG-ADL more. The latter cannot distinguish differences of about 1 point at the trial's size, and it is not a comparison with another amount or interval. Phase 1 and 2 dose finding and exposure–response analyses were outside the scope of my review, and how the dose and interval were chosen cannot be read from the label and abstract.

## Limitations

I used only summary values from the label and a meeting abstract, and did not review the full paper, the review documents or individual patient data. Responder counts were reconstructed from rounded percentages, and the placebo QMG denominator of 58 is an inference. The abstract labels the dispersion value 0.4 as a standard deviation (SD), but Table 2 of the label reports the same monotherapy value, −4.5 (0.4), as a least-squares mean (standard error) ([1](#ref-1)), and I treated it as a standard error. The monotherapy–combination difference is an approximation treating the two arms as independent, not an estimate from the trial's analysis model. The difference between the abstract's least-squares means (−0.5) does not match the difference between the placebo-adjusted differences (0.6 between −2.3 and −1.7), probably because of rounding, which I did not verify. The abstract's efficacy population (239 patients) differs from the label's primary analysis population (123), and the combination arm's numbers rest on the abstract alone, although the monotherapy responder proportions and arm size are the same in both sources.

## Conclusion

NIMBLE's MG-ADL, QMG and responder proportions consistently answered whether cemdisiran 567 mg every 3 months improves patients more than placebo (MG-ADL difference −2.3 points, 95% CI −3.6 to −1.0). The approved dose is the same amount as the trial's 600 mg (sodium salt). Whether that amount and interval are optimal, however, NIMBLE, with a single monotherapy regimen, does not directly answer. The basis readable from primary sources is sustained C5 suppression and a comparison of limited precision in which stronger complement inhibition did not increase the improvement in MG-ADL.

## Data and code availability

Inputs are numbers from the label and the abstract, written in the code. `stats.py` calculates the dose conversion, standard errors, responder intervals, the monotherapy–combination comparison and required sample sizes, writing `stats.json`; `figures.py` produces Figure 1. I used Python 3.12.4, numpy 2.2.6, scipy 1.14.0 and matplotlib 3.9.1. No random numbers are used. The code, results and run instructions are in the [companion archive](shared/cemdisiran-nimble-dosing/cemdisiran-nimble-dosing-companion.zip).

## References

1. <a id="ref-1"></a>Regeneron Pharmaceuticals, Inc. (2026, November). *LIVSAYIS (cemdisiran) injection, for subcutaneous use* [Package insert]. U.S. Food and Drug Administration. https://www.accessdata.fda.gov/drugsatfda_docs/label/2026/221251Orig1s000lbl.pdf
2. <a id="ref-2"></a>U.S. Food and Drug Administration. (2026, November 18). *NDA 221251 approval letter: LIVSAYIS (cemdisiran) injection*. https://www.accessdata.fda.gov/drugsatfda_docs/appletter/2026/221251Orig1s000ltr.pdf
3. <a id="ref-3"></a>Vu, T., Habib, A., Jacob, S., Mantegazza, R., Murai, H., Vissing, J., Shaibani, A., Levine, T., Hussain, Y., Meisel, A., Pavani, R., Chaudhari, U., Jalali, N., DeVeaux, M., Meagher, K. A., Sherman, S., Pawaskar, D., Souttou, A., Perlee, L., & Howard, J. (2026). Rapid and sustained efficacy of subcutaneously administered cemdisiran without complete complement blockade in patients with generalized myasthenia gravis (gMG): Primary efficacy and safety results from the phase three NIMBLE trial (PL5.002) [Abstract]. *Neurology*, *106*(11_Supplement_1), Article 1581. https://doi.org/10.1212/WNL.0000000000215277

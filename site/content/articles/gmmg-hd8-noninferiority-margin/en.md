## Introduction

The conclusion of a noninferiority trial depends on the noninferiority margin set in advance. The same observed data may fail to show noninferiority with a 5-point margin and show it with a 10-point margin. Even so, conference abstracts sometimes omit the margin and give only the p-value.

Abstract 4010 at the 2026 American Society of Hematology (ASH) Annual Meeting reports the phase 3 GMMG-HD8/DSMM XIX trial in transplant-eligible newly diagnosed multiple myeloma. It compared isatuximab given subcutaneously (SC) via an on-body injector with isatuximab given intravenously (IV), both added to lenalidomide, bortezomib and dexamethasone (RVd) ([1](#ref-1)). The primary endpoint was the rate of very good partial response (VGPR) or better after induction, tested for noninferiority in the per-protocol population, and the abstract reports that "noninferiority was met (\(P = .012\))". The abstract does not state the margin, and neither does the primary outcome entry of the trial registration (NCT05804032) ([2](#ref-2)).

I examined whether the margin used can be back-calculated from the percentages, confidence intervals and p-value printed in the abstract alone. The back-calculation needs the number of patients and responders in each arm, but the abstract gives only the per-protocol total of 452. I therefore first searched exhaustively for the arm sizes that reproduce the printed confidence intervals and then back-calculated the margin for each test.

## Scope and sources

The abstract reports the following ([1](#ref-1)): 514 patients randomized (SC 256, IV 258), 452 in the per-protocol population; VGPR-or-better rates of 78.7% (95% confidence interval 72.7–83.9) with SC and 80.1% (74.4–85.0) with IV; a response rate ratio of 0.98; and \(p = .012\) for noninferiority. Stratification factors were Revised International Staging System (R-ISS) stage and body weight. The abstract does not state the margin, the test, whether the p-value is one- or two-sided, or the per-protocol size of each arm.

The calculation had two steps.

- Search for arm sizes: for each arm size $n$ from 100 to 352 and every responder count $x$, I kept the combinations in which $x/n$ rounded to one decimal place and the Clopper–Pearson exact 95% confidence interval rounded to one decimal place matched the abstract.
- Back-calculation of the margin: for each combination found, I solved for the margin $M$ at which the one-sided p-value for the null hypothesis $\Delta \le -M$, where $\Delta$ is the SC − IV difference in rates, equals 0.012. I used three tests: the Wald test with unpooled variance, the Farrington–Manning score test with restricted maximum likelihood estimates, and inversion of the Newcombe interval (based on Wilson intervals). On the ratio scale (null hypothesis $p_{\mathrm{SC}}/p_{\mathrm{IV}} \le R_0$), I solved for $R_0$ with the Wald test on the log ratio and the Farrington–Manning test.

## Arm sizes that reproduce the printed intervals

The Clopper–Pearson interval matched to one decimal place only for 174/221 in the SC arm and only for 189/236 in the IV arm. These two add up to 457 patients, which does not match the per-protocol population of 452. With the constraint of 452 in total, no combination matched both intervals exactly. With the percentages as the only condition, 11 combinations summed to 452.

Allowing the interval limits to differ by up to 0.1 point gave two combinations totalling 452 (Table 1). One is SC 174/221 and IV 185/231, in which the IV lower limit is 74.3, 0.1 below the abstract's 74.4 (calculated value 74.347). The other is SC 170/216 and IV 189/236, in which the SC interval is 72.6–84.0. With the same counts, the Wald interval (SC 73.3–84.1) and the Wilson interval (72.9–83.6) do not match the abstract, so the abstract's intervals were most likely computed with the Clopper–Pearson method.

The abstract does not explain the difference between 452 and 457. The number evaluable for VGPR may differ from the per-protocol population, or the rounding or method of the intervals may differ slightly from mine. The abstract's denominators for stem cell collection (SC 225, IV 227) also add up to 452, but no responder count gives 80.1% out of 227 (\(181/227 = 79.7\%\), \(182/227 = 80.2\%\)), so these denominators, defined as patients who started mobilization, are not those of the primary endpoint.

## Back-calculated margin by test

Table 1. Noninferiority margin giving a one-sided \(p\) of 0.012

| SC | IV | Total | Wald, difference (pts) | Farrington–Manning, difference (pts) | Newcombe, difference (pts) | Wald log ratio, $R_0$ | Farrington–Manning ratio, $R_0$ |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 174/221 | 189/236 | 457 | 9.90 | 9.99 | 9.93 | 0.883 | 0.880 |
| 174/221 | 185/231 | 452 | 9.94 | 10.02 | 9.97 | 0.882 | 0.880 |
| 170/216 | 189/236 | 452 | 9.98 | 10.09 | 10.03 | 0.882 | 0.879 |

Note: pts, percentage points. Row 1 is the combination whose Clopper–Pearson intervals match exactly; rows 2 and 3 total 452 with interval limits within 0.1 point. $R_0$ is the noninferiority margin on the ratio scale and has no unit.

On the difference scale, the back-calculated margin was 9.90–10.09 points for every combination of the three arm-size candidates and the three tests (Table 1, Figure 1). The observed difference was −1.35 to −1.38 points, and the tests differed by no more than 0.2 point. Because the abstract's p-value is rounded to three decimal places, recalculating with a true \(p\) anywhere from 0.0115 to 0.0125 widens the range to 9.84–10.15 points. Conversely, with a 10-point margin the one-sided \(p\) was 0.0112–0.0127, and the Farrington–Manning test rounds to 0.012 for two of the three combinations (0.0119 and 0.0122) and to 0.013 (0.0127) for the third (SC 170/216 and IV 189/236). With 8 points \(p\) is 0.040–0.042, and with 12 points it is 0.0025–0.0030; neither matches .012.

![One-sided p-values on a log axis for the three tests as the noninferiority margin varies from 2 to 16 points. The three curves almost overlap and cross the horizontal line at p = 0.012 near a margin of 10 points.](shared/gmmg-hd8-noninferiority-margin/figures/figure1.png)

Figure 1. Relationship between the noninferiority margin (SC − IV difference, percentage points) and the one-sided p-value for SC 174/221 and IV 189/236. Solid line, Wald test; dashed line, Farrington–Manning test; dotted line, inversion of the Newcombe interval. The horizontal line marks \(p = 0.012\) and the vertical dash-dot line a margin of 10 points.

If the p-value had been reported as two-sided (equivalent to a one-sided 0.006), the margin on the difference scale would be 10.86–11.09 points. The one-sided interpretation is the one closer to a round number.

On the ratio scale, the back-calculated $R_0$ was 0.879–0.883. Because the abstract reports a response rate ratio of 0.98, the trial may have tested on the ratio scale. However, a value around 0.88 is an awkward conventional ratio margin: with $R_0 = 0.90$ the one-sided \(p\) is 0.032–0.037 and with $R_0 = 0.875$ it is 0.0073–0.0097, neither matching .012. A 10-point difference from the IV rate of 80.1% corresponds to a ratio of about 0.875, so numerically the ratio scale is not far from a 10-point difference either.

## Discussion

The abstract's numbers are consistent with a one-sided test of the difference in rates with a 10-point margin. This conclusion hardly depended on the choice of arm sizes (three candidates) or on the test (Wald, Farrington–Manning, Newcombe), because the standard error of the difference in rates changes little when arm sizes shift by about five patients or when the test changes.

The back-calculation does not, however, establish the margin. I computed only tests that ignore the stratification factors (R-ISS and body weight). A stratified Mantel–Haenszel-type test, or a test with the margin on the ratio scale, would give a slightly different margin from the same p-value. As the ratio-scale results in Table 1 show, changing the scale changes the meaning of "10 points" itself. Whether the test was one- or two-sided is also not stated in the abstract; if two-sided, the margin would be about 11 points.

A 10-point margin leaves room relative to the observed difference (about −1.4 points). That room, however, assumes a VGPR-or-better rate of about 80% in the IV arm. A 10-point decrease corresponds to the roughly 20% of IV patients without such a response increasing about 1.5-fold with SC. Whether that is clinically acceptable must be judged together with the justification set in advance, and cannot be assessed from the abstract.

## Limitations

I used only summary values in the abstract. The per-protocol size and responder count of each arm are estimates from the printed percentages and confidence intervals, not published values. The exactly matching combination does not sum to 452, and the combinations summing to 452 differ by 0.1 point in one interval limit. The search was limited to 100–352 patients per arm. The tests were limited to unstratified approximate methods, and I did not check the method used in the trial's statistical analysis plan. Stratification may slightly reduce the variance of the difference, which would be expected to move the back-calculated margin slightly lower for the same p-value, but I did not compute it.

## Conclusion

Abstract 4010 of GMMG-HD8 does not state the margin, but its printed percentages, Clopper–Pearson confidence intervals and \(p = .012\) are consistent with a one-sided test with a margin of about 10 points (back-calculated 9.90–10.09 points) on the SC − IV difference. This does not establish the margin. With an IV rate of about 80% in these data, a 10-point difference and a ratio of about 0.88 are nearly the same value, so the p-value cannot tell which scale was tested. The counts that reproduce the printed intervals exactly are SC 174/221 and IV 189/236, which total 457 and do not match the per-protocol population of 452. On the ratio scale the margin would be about 0.88, and with a two-sided p-value about 11 points; establishing the margin requires the trial's statistical analysis plan.

## Data and code availability

Inputs are the abstract's numbers, written in the code. `margin.py` searches the arm sizes and back-calculates the margins and writes `margin.json`, and `figures.py` draws Figure 1. I used Python 3.12, numpy, scipy and matplotlib. No random numbers are used. The code, results and run instructions are in the [companion archive](shared/gmmg-hd8-noninferiority-margin/gmmg-hd8-noninferiority-margin-companion.zip).

## References

1. <a id="ref-1"></a>Mai, E. K., Kortüm, K. M., Yomade, O., et al. (2026, December 13). *Isatuximab subcutaneous via on-body injector vs isatuximab intravenous plus lenalidomide, bortezomib, and dexamethasone in transplant-eligible patients with newly diagnosed multiple myeloma (GMMG-HD8/DSMM XIX): A noninferiority phase 3 trial* [Abstract 4010]. 2026 ASH Annual Meeting. [https://onlineprogram.hematology.org/paper-details.aspx?pid=688068](https://onlineprogram.hematology.org/paper-details.aspx?pid=688068) [Cited 2026 Dec 6.]
2. <a id="ref-2"></a>University of Heidelberg Medical Center. (n.d.). *Lenalidomide, bortezomib and dexamethasone induction therapy with either intravenous or subcutaneous isatuximab in patients with newly diagnosed multiple myeloma* (ClinicalTrials.gov identifier NCT05804032). ClinicalTrials.gov. [https://clinicaltrials.gov/study/NCT05804032](https://clinicaltrials.gov/study/NCT05804032) [Cited 2026 Dec 6.]

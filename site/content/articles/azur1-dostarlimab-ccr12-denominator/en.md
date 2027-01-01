## Introduction

On 19 October 2026, the US Food and Drug Administration (FDA) granted accelerated approval to the anti-PD-1 antibody dostarlimab for stage II/III locally advanced rectal cancer that is mismatch repair deficient (dMMR) or microsatellite instability-high (MSI-H) ([1](#ref-1)). The primary endpoint of the supporting single-arm trial, AZUR-1, was sustained clinical complete response at 12 months (cCR12). The FDA approval notice reports a cCR12 of 47% in 116 patients evaluable by independent central review (ICR) and 68% in 144 patients evaluable by investigator assessment ([1](#ref-1)).

A total of 154 patients were treated. The 47% and 68% use different denominators as well as different readers. Using the table in the prescribing information, I calculated what each rate is divided by, how far the rates move depending on how the patients outside the denominator are counted, and how much of the 21-point gap the denominators can explain.

## Scope and sources

The primary sources are the FDA approval notice ([1](#ref-1)) and Section 14.2 and Table 13 of the prescribing information revised in October 2026 and posted on DailyMed ([2](#ref-2)). I checked both in the original on 8 December 2026. I did not use individual patient data or the FDA review documents. I did not consult a journal article on the trial and did not check whether one has been published.

According to the prescribing information, cCR12 per ICR is the primary endpoint, and sustained cCR is counted from "the first disease assessment after the last dose" at which cCR was observed. Evaluable patients are defined in footnote b as "Patients with an opportunity for at least 12 months of follow-up from the date of first overall tumor response demonstrating cCR", and non-evaluable patients include "patients who achieved cCR and have less than 12 months duration of follow-up" (footnote c). The definition in footnote b is written from the point of a patient who achieved cCR; by what rule patients who did not achieve cCR enter the evaluable group is not stated in the prescribing information. Thirty-eight patients achieved cCR per ICR and are still being followed for cCR12 (footnote c of Table 13) ([2](#ref-2)). Confidence intervals were calculated with the Clopper–Pearson method (footnote d). The data come from a pre-specified interim analysis with a cut-off of 20 April 2026; the median follow-up is 26 months in the prescribing information and 26.3 months in the approval notice ([1](#ref-1), [2](#ref-2)). The two are consistent up to rounding, so I do not count this as one of the discrepancies below. Section 14.2 states that 4 of the 154 patients (2.5%) withdrew or were lost to follow-up ([2](#ref-2)).

I made three calculations, all in `denominators.py`.

- From the counts in Table 13, I recalculated the rates and Clopper–Pearson exact 95% confidence intervals and compared them with the values in the prescribing information and the approval notice.
- Using all 154 patients as the denominator, I calculated bounds assuming that all non-evaluable patients fail or that all succeed.
- I divided the percentages in the text of the approval notice by candidate denominators.

## Denominators of the two rates

Table 1 shows the counts in the prescribing information and my recalculation.

Table 1. Counts and Clopper–Pearson 95% confidence intervals for cCR12 and objective response in AZUR-1

| Endpoint | Reader | n / N (label) | Recalculated % (95% CI) | Label CI | FDA notice CI |
| --- | --- | --- | --- | --- | --- |
| cCR12 | ICR | 54/116 | 46.6 (37.2–56.0) | 37–56 | 27–56 |
| cCR12 | Investigator | 98/144 | 68.1 (59.8–75.6) | 60–76 | 60–76 |
| Objective response | ICR | 121/154 | 78.6 (71.2–84.8) | 71–85 | 71–85 |
| Objective response | Investigator | 126/154 | 81.8 (74.8–87.6) | 75–88 | 75–88 |

Note: ICR, independent central review. Label, Table 13 of the prescribing information ([2](#ref-2)); FDA notice, the approval notice ([1](#ref-1)).

The denominator of cCR12 is not the 154 treated patients but the evaluable patients, a different number for each reader. Per ICR, \(154 - 116 = 38\) patients are non-evaluable, matching the "38 patients still being followed for cCR12" in footnote c. They are probably the same group, but that is an inference from the matching numbers, and where the 4 patients above are counted is not stated. If so, the ICR rate of 47% removes, from both numerator and denominator, the 38 patients who achieved cCR but have not yet reached 12 months. Per investigator, \(154 - 144 = 10\) patients are non-evaluable; Table 13 does not give their breakdown. The denominator of objective response is all 154 patients.

When rounded to integers, all four recalculated confidence intervals match the prescribing information. The approval notice also matches the prescribing information for the three intervals other than ICR cCR12. The only discrepancy is the lower limit for ICR cCR12: 27% in the approval notice versus 37% in the prescribing information and my recalculation. A count of 54/116 cannot give a lower limit of 27%. With 116 patients, a Clopper–Pearson lower limit near 27% requires 41/116 (35.3%, lower limit 26.7%), which is incompatible with a point estimate of 47%. Dividing by 154 and counting the 38 as failures, 54/154 gives a lower limit of 27.6%, but the upper limit is then 43.2%, not 56%. The simplest explanation is that the 27% in the approval notice is a typographical error for the 37% in the prescribing information. I have not confirmed this with the FDA.

## Percentages in the text of the approval notice

The approval notice states that, among ICR-evaluable patients, "38 (33%)" had cCR with less than 12 months of follow-up and "44 (38%)" had near CR (nCR) ([1](#ref-1)). 38/116 is 32.8% and 44/116 is 37.9%, so both use 116 as the denominator. By the definition in the prescribing information, however, the 38 patients are non-evaluable and not part of the evaluable group, and Table 13 gives the 44 nCR patients as 29% of 154 (\(44/154 = 28.6\%\)) ([2](#ref-2)). This sentence of the approval notice divides patients who are not among the 116 by 116. Divided by 154, the 38 patients are 24.7%.

## Bounds from assigning the non-evaluable patients

What will happen to the non-evaluable patients is unknown, so I calculated both extremes with all 154 patients as the denominator (Figure 1). Per ICR, if all 38 fail, the rate is 54/154 (35.1%, 95% confidence interval 27.6–43.2%); if all succeed, 92/154 (59.7%, 51.5–67.6%). Per investigator, if all 10 fail, 98/154 (63.6%, 55.5–71.2%); if all succeed, 108/154 (70.1%, 62.2–77.2%).

The 47% computed in evaluable patients lies within the ICR range of 35.1% to 59.7%. How many of the 38 will maintain cCR to 12 months had not been observed at the interim analysis, so the final value can move above or below 47%. If most of the 38 maintain cCR, ICR cCR12 could exceed 47% even with 154 as the denominator; if many do not, it would fall below. The approval notice states that no patient with cCR12, cCR or nCR had disease progression ([1](#ref-1)), and Section 14.2 states that 110 of 154 patients (71%) had not progressed or relapsed without further treatment ([2](#ref-2)); these suggest that an upward move is relatively more likely, but that is a conjecture.

![Comparison of cCR12 per ICR and per investigator, using evaluable patients as the denominator and using 154 patients with all non-evaluable patients counted as failures or as successes. Points are rates and horizontal lines are Clopper–Pearson 95% confidence intervals. A dashed line above the ICR evaluable row shows the interval of 27% to 56% stated in the approval notice.](shared/azur1-dostarlimab-ccr12-denominator/figures/figure1.png)

Figure 1. cCR12 rates (symbols) and Clopper–Pearson 95% confidence intervals (horizontal lines) in AZUR-1. Filled circles, ICR; open squares, investigator. For each reader, from top: the value with evaluable patients as the denominator (Table 13 of the prescribing information), the lower bound with 154 patients as the denominator and all non-evaluable patients counted as failures, and the upper bound with all counted as successes. The dashed line is the ICR confidence interval stated in the approval notice (27–56%).

## Where the gap between 47% and 68% comes from

Even with both rates on the same denominator of 154, the ICR upper bound of 59.7% does not reach the investigator lower bound of 63.6%. However the non-evaluable patients are assigned, investigator assessment stays higher and the gap does not disappear. Its size, however, moves from 3.9 to 35.1 points with the handling of the non-evaluable patients, so up to about 18 of the 21 points could be explained by the denominators and the handling of non-evaluable patients.

The source of the gap is the content of the assessments. In Table 13, at the first or second assessment after treatment, cCR was 43 patients (27.9% of 154) per ICR and 102 (66.2%) per investigator, and nCR was 44 (28.6%) per ICR and 9 (5.8%) per investigator ([2](#ref-2)). The objective response rates, 78.6% and 81.8%, are close. The two readers largely agree that tumours shrank and differ in whether they call that a complete response or a near-complete response. The smaller number of ICR-evaluable patients probably comes from the same difference: the later ICR calls a patient's cCR, the less likely 12 months of follow-up are complete by the cut-off, and the patient becomes non-evaluable.

The 54 ICR cCR12 patients outnumber the 43 called cCR at the first or second assessment. Because sustained cCR is counted from the first assessment after the last dose at which cCR was observed, this presumably includes patients who moved from nCR to cCR after the second assessment. The prescribing information does not give their number.

## Discussion

The 47% that is the main basis for approval is an interim value whose denominator is the 116 evaluable patients, not the 154 treated. All 38 patients awaiting assessment achieved cCR per ICR, but their maintenance to 12 months has not yet been observed. The 47% restricted to evaluable patients can therefore be biased in either direction relative to the final rate. The absence of progression in the notice makes a downward bias relatively more likely, but this cannot be settled.

Reading 68% versus 47% as "a difference between readers" is correct, but the two rates also have different denominators. On a common denominator of 154, the gap ranges from 3.9 points (\(98/154 - 92/154\)) to 35.1 points (\(108/154 - 54/154\), \(70.13\% - 35.06\%\)), and investigator assessment is higher in every combination. That the gap does not disappear is probably due to a difference in judging whether endoscopic and MRI findings amount to a complete response. How much of its size comes from that difference cannot be decided until the outcome of the non-evaluable patients is known. Which reader is right cannot be decided from the prescribing information alone.

There were two discrepancies between the approval notice and the prescribing information: the lower limit of the ICR cCR12 confidence interval (27% vs 37%) and the denominator of the percentages for the 38 and 44 patients (116 vs 154). Table 13 of the prescribing information, which gives counts and the interval method, agreed with my recalculation; the approval notice did not. When citing these numbers, it is safer to check them against the counts in the prescribing information.

## Limitations

I used only summary values in the approval notice and the prescribing information. These sources do not give the breakdown of the 10 investigator non-evaluable patients, whether the 4 patients who withdrew or were lost to follow-up (Section 14.2) are among the evaluable patients, or the distribution of the timing of cCR. The bounds are extreme cases with all non-evaluable patients counted as successes or failures, not predictions of the actual value. The judgement that the 27% in the approval notice is a typographical error is an inference from the consistency of counts and intervals and has not been confirmed by the FDA.

## Conclusion

The 47% cCR12 in AZUR-1 is 54/116, with the 116 ICR-evaluable patients as the denominator, and probably excludes the 38 patients who achieved cCR and are awaiting assessment. The definition of the 116 is written from the point of patients who achieved cCR, and the handling of patients without cCR is not stated in the prescribing information. The 68% is 98/144, with the 144 investigator-evaluable patients as the denominator. With 154 as the denominator, the ICR rate ranges from 35.1% to 59.7% and the investigator rate from 63.6% to 70.1%, so the gap between the readers does not disappear on a common denominator. That it remains is probably due to whether the same patients are classified as cCR or nCR, but its size moves from 3.9 to 35.1 points with the handling of the non-evaluable patients, so the contribution of the denominators is not small. The Clopper–Pearson recalculation matched all intervals in the prescribing information, and the ICR lower limit of 27% in the approval notice is incompatible with 54/116.

## Data and code availability

All inputs are numbers from the approval notice and the prescribing information and are written in the code. `denominators.py` computes the rates, Clopper–Pearson intervals, bounds and recomputed percentages and writes `denominators.json`; `figures.py` produces Figure 1. I used Python 3.12.4 with numpy 2.2.6, scipy 1.14.0 and matplotlib 3.9.1. No random numbers are used. The code, results and run instructions are in the [companion archive](shared/azur1-dostarlimab-ccr12-denominator/azur1-dostarlimab-ccr12-denominator-companion.zip).

## References

1. <a id="ref-1"></a>U.S. Food and Drug Administration. (2026, October 19). *FDA grants accelerated approval to dostarlimab for locally advanced rectal cancer*. https://www.fda.gov/drugs/cancer-approvals/fda-grants-accelerated-approval-dostarlimab-locally-advanced-rectal-cancer (accessed December 8, 2026)
2. <a id="ref-2"></a>GlaxoSmithKline LLC. (2026, October). *JEMPERLI (dostarlimab-gxly) injection, for intravenous use* [Package insert]. DailyMed. https://dailymed.nlm.nih.gov/dailymed/drugInfo.cfm?setid=095eab9f-545a-4f12-bfb7-19477fb901a5 (SPL version 15, effective October 19, 2026; Section 14.2 and Table 13; accessed December 8, 2026)

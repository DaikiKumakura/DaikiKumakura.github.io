## Introduction

Neladalkib (brand name NELKARMI) is an ALK inhibitor that received accelerated approval from the US Food and Drug Administration (FDA) in November 2026 ([1](#ref-1), [2](#ref-2)). The indication is adults with locally advanced or metastatic ALK-positive non-small cell lung cancer (NSCLC) who, in the unresectable locally advanced or metastatic setting, have received either (a) one prior ALK tyrosine kinase inhibitor (TKI) consisting of alectinib or (b) two or more prior ALK TKIs and platinum-based chemotherapy. The recommended dosage is 150 mg orally once daily ([1](#ref-1)).

The label states that the indication is approved under accelerated approval "based on tumor response rate and duration of response" and that continued approval may depend on verification of clinical benefit in a confirmatory trial ([1](#ref-1)). The evidence comes from the single-arm, open-label ALKOVE-1 study, which has no comparator. Using the numbers in the label and approval letter, I checked what a single-arm response rate, its denominator and its confidence interval support in the approval decision, and what they do not.

## Scope and sources

I read two documents. The first is the US prescribing information revised in November 2026, in particular Section 1 (indications) and Section 14 (clinical studies, Table 5) ([1](#ref-1)). The second is the approval letter dated November 17, 2026 (NDA 220936, addressed to Nuvalent, Inc.), for the accelerated approval requirements and the required postmarketing trial ([2](#ref-2)). I did not review the FDA review documents.

According to the label, efficacy was evaluated in two populations of ALKOVE-1 (NCT05384626): 67 patients who had received one prior ALK TKI consisting of alectinib, and 155 patients who had received two or more prior ALK TKIs and platinum-based chemotherapy (hereafter the later-line population). The major efficacy outcome measures were confirmed overall response rate (ORR) and duration of response (DOR) per RECIST v1.1 by blinded independent central review (BICR). In the second population, 95% had received lorlatinib and 84% both lorlatinib and alectinib ([1](#ref-1)).

My calculations were as follows (`stats.py`).

- I searched all counts from 0 to N for the number of responders consistent with both the label's percentage and its 95% confidence interval (rounded to integers), with Clopper–Pearson exact intervals.
- From those counts I calculated Clopper–Pearson 95% confidence intervals and one-sided exact binomial p values against hypothetical thresholds (true ORR 20% and 30%). The thresholds are illustrative and are not criteria used by the FDA.
- I converted the proportions of responses lasting at least 6 and 12 months (denominator: responders) to counts, and also expressed them with all treated patients as the denominator.
- I calculated the response rate in the remainder after removing the ALK G1202R subgroup.

## Response rates and denominators

In all six populations, a single responder count matched both the label's percentage and its confidence interval (Table 1, Figure 1). With one prior TKI (alectinib), 33/67 responded (49.3%, 95% CI 36.8–61.8%); with two or more prior TKIs and platinum, 49/155 (31.6%, 24.4–39.6%). In the second population, the complete response rate of 3.9% and partial response rate of 28% allow either 49 or 50 responders, but matching the upper confidence limit of 40% leaves 49.

Table 1. Response rates in ALKOVE-1 (counts reconstructed from the label values)

| Population | Responders/N | ORR (95% CI) | One-sided exact p vs true ORR 20% | vs 30% |
| --- | --- | --- | --- | --- |
| 1 prior ALK TKI (alectinib) | 33/67 | 49.3% (36.8–61.8) | \(8.2 \times 10^{-8}\) | 0.00073 |
| 2+ prior ALK TKIs and platinum | 49/155 | 31.6% (24.4–39.6) | 0.00043 | 0.36 |
| Intracranial, 1 prior (alectinib) | 11/20 | 55.0% (31.5–76.9) | 0.00056 | 0.017 |
| Intracranial, 2+ prior and platinum | 14/53 | 26.4% (15.3–40.3) | 0.16 | 0.76 |
| ALK G1202R, 1 prior (alectinib) | 10/13 | 76.9% (46.2–95.0) | \(1.6 \times 10^{-5}\) | 0.00065 |
| ALK G1202R, 2+ prior and platinum | 25/35 | 71.4% (53.7–85.4) | \(7.3 \times 10^{-11}\) | \(5.2 \times 10^{-7}\) |

Note: ORR, overall response rate (the label's term). CI, Clopper–Pearson exact 95% confidence interval. Intracranial response was assessed by BICR per modified RECIST v1.1; the denominator is patients with measurable CNS metastases at baseline who had not received brain radiation within 2 months before study entry ([1](#ref-1)). The 20% and 30% values are illustrative thresholds.

![Response rates and exact 95% confidence intervals for six populations, shown as horizontal bars, with dotted lines at 20% and 30% and responder counts at the right.](shared/neladalkib-accelerated-approval-orr/figures/figure1.png)

Figure 1. Response rates (points) and Clopper–Pearson exact 95% confidence intervals (horizontal lines) in ALKOVE-1. Filled circles, one prior TKI (alectinib); open circles, two or more prior ALK TKIs and platinum-based chemotherapy. Responders/denominator at the right, reconstructed from the label's percentages and confidence intervals. Dotted lines are illustrative thresholds (20% and 30%).

What a single-arm response rate supports is the claim that the drug shrinks tumours. A confirmed RECIST response is an event that the natural course of advanced cancer rarely produces, so in my interpretation most responses can be attributed to the drug even without a comparator. The prior treatments in the later-line population are not uniform, however, and this interpretation is my own. Against the 20% threshold in Table 1, the one-sided p value was below 0.001 in every population except the intracranial later-line population.

The magnitude of the response rate, however, cannot be compared with other treatments using single-arm numbers alone. The lower confidence limit of 31.6% in the later-line population is 24.4%, and even if the true response rate were 30%, the probability of observing 49/155 or more is 0.36. Comparing it with the response rate of existing treatments (such as chemotherapy) in this population would require a control with the same definition and population. The label gives no comparator response rate, and I do not bring in a reference value.

## Denominators of response duration

The median duration of response was not evaluable (NE; 95% CI NE to NE) with one prior TKI (alectinib) and 17.3 months (8.9 to NE) in the later-line population ([1](#ref-1)). The proportions of responses lasting at least 6 months were 76% and 69%, and at least 12 months 52% and 51%; the label's footnote says these are "based on observed duration of response".

The denominator of these proportions is responders. As counts, at least 6 months is 25/33 and 34/49, and at least 12 months 17/33 and 25/49. With all treated patients as the denominator, responses lasting at least 6 months occurred in 37.3% (25/67) and 21.9% (34/155), and at least 12 months in 25.4% (17/67) and 16.1% (25/155). In addition, an "observed" proportion can count patients with short follow-up as lasting under 12 months, so it may change with longer follow-up. The censoring marks on the upper ends of the response duration ranges (27.9+, 30.1+) also show that follow-up is ongoing.

## Weight of a subgroup in the overall response rate

The label reports response rates in patients with the ALK G1202R mutation. In the later-line population, 25 of 35 responded (71.4%), and 16 of these responders had additional ALK mutations besides G1202R ([1](#ref-1)). Of the 49 responders in the later-line population, 25 (51.0%) came from the G1202R subgroup. Subtracting gives a response rate of 24/120 (20.0%, 95% CI 13.3–28.3%) in the remaining 120 patients (G1202R not detected or not tested). With one prior TKI (alectinib), the remaining 54 patients had a response rate of 23/54 (42.6%, 29.2–56.8%).

This subtraction assumes that the 35 and 13 G1202R patients are included in the overall 155 and 67. The label does not state the mutation testing method or whether all patients were tested. Even so, the single figure of 31.6% in the later-line population is the average over a mixture of patients whose response rates can differ greatly. The approved indication does not depend on mutation status, so the expected response rate for a patient without the mutation may be lower than the overall value.

## What the confirmatory trial verifies

The approval letter requires, as a condition of accelerated approval, completion of the multicentre randomized trial NVL-655-04, intended to verify and describe the clinical benefit of neladalkib "for the first-line treatment" of ALK-positive locally advanced or metastatic NSCLC, with trial completion in December 2029 and final report submission in April 2030 ([2](#ref-2)). The letter does not state the comparator or primary endpoint.

The approved indication is pretreated patients, whereas the confirmatory trial is in first-line treatment. If the confirmatory trial succeeds, it will show benefit in first-line treatment, but whether the response rate and response duration in the pretreated population translate into clinical benefit will be supported only indirectly from a different population. Nothing more can be read from the letter.

## Discussion

The responder counts could be reconstructed uniquely from the label's percentages and confidence intervals, and the single-arm response rates showed that the drug has antitumour activity. Even after multiple TKIs including lorlatinib, 49/155 responded, above the illustrative 20% threshold.

The question that matters in an approval decision, how much better the drug is than existing options, cannot be answered with single-arm numbers. The confidence interval for the later-line response rate is 24.4–39.6%, consistent with a true value around 30%. The response duration proportions have responders as their denominator; long responses among all treated patients, as observed values, were only 21.9% at 6 months or more and 16.1% at 12 months or more (these may change with longer follow-up). Furthermore, about half of the responses in the later-line population came from the G1202R subgroup. The structure of the approval letter shows that accelerated approval leaves these uncertainties to the confirmatory trial, but that trial is in first-line treatment rather than in the pretreated population.

## Limitations

I used only the published values in the label and the approval letter. Responder counts were reconstructed from rounded percentages and confidence intervals; the label does not give them directly. I did not check the FDA review documents, the statistical analysis plan or any prespecified threshold. The 20% and 30% thresholds are illustrative and do not represent the response rate of existing treatments in ALK TKI-pretreated NSCLC. The response rate after removing the G1202R subgroup depends on the assumption that the subgroup is included in the overall population.

## Conclusion

The single-arm response rates supporting the accelerated approval of neladalkib were 33/67 (49.3%, 95% CI 36.8–61.8%) after one prior TKI (alectinib) and 49/155 (31.6%, 24.4–39.6%) after two or more TKIs and platinum-based chemotherapy. They show antitumour activity but do not show a comparison with existing treatments or an effect on survival. In the later-line population, 51.0% of responses came from the G1202R subgroup, and, assuming the subgroup is included in the overall population, the response rate in the remaining patients (mutation not detected or not tested) was 24/120 (20.0%). Verification of clinical benefit is left to a randomized trial in first-line treatment.

## Data and code availability

Inputs are the label's numbers, written in the code. `stats.py` reconstructs responder counts and calculates confidence intervals, binomial tests, response duration denominators and the subgroup subtraction, writing `stats.json`; `figures.py` produces Figure 1. I used Python 3.12.4, numpy 2.2.6, scipy 1.14.0 and matplotlib 3.9.1. No random numbers are used. The code, results and run instructions are in the [companion archive](shared/neladalkib-accelerated-approval-orr/neladalkib-accelerated-approval-orr-companion.zip).

## References

1. <a id="ref-1"></a>Nuvalent, Inc. (2026, November). *NELKARMI (neladalkib) tablets, for oral use* [Package insert]. U.S. Food and Drug Administration. https://www.accessdata.fda.gov/drugsatfda_docs/label/2026/220936s000lbl.pdf
2. <a id="ref-2"></a>U.S. Food and Drug Administration. (2026, November 17). *NDA 220936 accelerated approval letter: NELKARMI (neladalkib) tablets*. https://www.accessdata.fda.gov/drugsatfda_docs/appletter/2026/220936Orig1s000ltr.pdf

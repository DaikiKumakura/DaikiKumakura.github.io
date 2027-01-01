## Introduction

Talquetamab binds GPRC5D and CD3, and teclistamab binds B-cell maturation antigen (BCMA) and CD3. Both bispecific antibodies are used in relapsed or refractory multiple myeloma, and both reach the treatment dose through step-up dosing, starting low and increasing every few days. One purpose of step-up dosing is to concentrate cytokine release syndrome (CRS) and immune effector cell-associated neurotoxicity syndrome (ICANS) in the early doses, where they can be managed.

Talquetamab has two approved schedules, weekly (0.4 mg/kg) and every 2 weeks (biweekly, 0.8 mg/kg), and the biweekly schedule has one more step-up dose ([1](#ref-1)). Using the per-dose ICANS rates printed in the US prescribing information, I asked two questions. First, can the per-dose rates be read separately as a conditional rate (the proportion of patients without earlier ICANS who develop it after that dose) and as a cumulative rate up to that dose? Second, does the biweekly schedule move ICANS to later doses, reduce it, or add to it?

## Scope and sources

The sources are the US prescribing information for talquetamab (TALVEY, revised October 2025) and teclistamab (TECVAYLI, revised March 2026), read on DailyMed on December 6, 2026 ([1](#ref-1), [2](#ref-2)). I used the numbers in Warnings and Precautions Section 5.2 (neurologic toxicity including ICANS) and the dosing days in Section 2.

The talquetamab label states that ICANS occurred in 9% of the 265 patients at the recommended dosages in whom ICANS was collected, and recurred in 3%. By dose, it states that "Most patients experienced ICANS following" step-up dose 1 in 3%, step-up dose 2 in 3%, biweekly step-up dose 3 in 1.8%, and the initial treatment dose in 2.6% on the weekly schedule (\(N = 156\)) and 3.7% on the biweekly schedule (\(N = 109\)) ([1](#ref-1), Section 5.2). As "most patients" indicates, the list is not exhaustive. Treating the 265 patients as 156 weekly plus 109 biweekly is my interpretation (\(156 + 109 = 265\), but the label does not state this breakdown), and the denominators in Table 1 and Figure 1 follow it. No denominator is given for the 3% at step-up doses 1 and 2; I read them as values for all 265 patients. The weekly schedule gives 0.01 mg/kg on day 1, 0.06 mg/kg on day 4 and 0.4 mg/kg on day 7; the biweekly schedule gives 0.01 mg/kg on day 1, 0.06 mg/kg on day 4, 0.4 mg/kg on day 7 and 0.8 mg/kg on day 10 ([1](#ref-1), Section 2). The label allows a window around these intervals, so they are scheduled days.

The teclistamab label states that in the monotherapy trial MajesTEC-1 (165 patients, Section 6.1) ICANS occurred in 6% and recurred in 1.8%; by dose, in the same "Most patients experienced ICANS following" form, it followed step-up dose 1 (day 1, 0.06 mg/kg) in 1.2%, step-up dose 2 (day 4, 0.3 mg/kg) in 0.6% and the initial treatment dose (day 7, 1.5 mg/kg) in 1.8%, and fewer than 3% had a first occurrence after subsequent doses ([2](#ref-2), Section 5.2). I used only the MajesTEC-1 monotherapy values and excluded the combination with daratumumab (MajesTEC-3). Biweekly teclistamab is a switch after a complete response or better has been maintained for at least 6 months and does not touch step-up dosing ([2](#ref-2), Section 2). The weekly versus biweekly comparison therefore uses talquetamab only.

The calculations were as follows. From each rounded percentage and denominator I found the integer counts that reproduce the printed value (3% of 265 is 7–9 patients for talquetamab; 9% is 23–25). For each count I computed the Clopper–Pearson exact 95% confidence interval, and for group differences the Newcombe 95% confidence interval and the two-sided Fisher exact test. Then, assuming each per-dose rate counts first occurrences (no recurrences) and no patient drops out, I computed the conditional rate $h_k$ and cumulative rate $F_k$:

$$
h_k=\frac{p_k}{1-\sum_{j<k}p_j},\qquad F_k=\sum_{j\le k}p_j \tag{1}
$$

where $p_k$ is the label rate after dose $k$ (a proportion of all patients).

## Per-dose rates

Table 1 gives the counts derived from the label rates, the conditional rates and the cumulative rates.

Table 1. ICANS by dose (US prescribing information and this note's calculations)

| Drug, schedule | Dose (day) | Label rate | Patients (95% CI, %) | Conditional rate | Cumulative rate |
| --- | --- | --- | --- | --- | --- |
| Talquetamab, both | Step-up 1, 0.01 mg/kg (D1) | 3% | 7–9/265 (1.3–5.9 at 8) | 3.0% | 3.0% |
| Talquetamab, both | Step-up 2, 0.06 mg/kg (D4) | 3% | 7–9/265 (1.3–5.9 at 8) | 3.1% | 6.0% |
| Talquetamab, weekly | First treatment, 0.4 mg/kg (D7) | 2.6% | 4/156 (0.7–6.4) | 2.7% | 8.6% |
| Talquetamab, biweekly | Step-up 3, 0.4 mg/kg (D7) | 1.8% | 2/109 (0.2–6.5) | 2.0% | 7.8% |
| Talquetamab, biweekly | First treatment, 0.8 mg/kg (D10) | 3.7% | 4/109 (1.0–9.1) | 4.0% | 11.5% |
| Teclistamab, weekly | Step-up 1, 0.06 mg/kg (D1) | 1.2% | 2/165 (0.1–4.3) | 1.2% | 1.2% |
| Teclistamab, weekly | Step-up 2, 0.3 mg/kg (D4) | 0.6% | 1/165 (0.0–3.3) | 0.6% | 1.8% |
| Teclistamab, weekly | First treatment, 1.5 mg/kg (D7) | 1.8% | 3/165 (0.4–5.2) | 1.9% | 3.6% |

Note: conditional and cumulative rates assume each per-dose value counts first ICANS events with no dropout (Equation (1)). Talquetamab step-up doses 1 and 2 were computed as 3% (equivalent to 8/265). CI is the Clopper–Pearson 95% confidence interval. D is the dosing day in cycle 1.

Because each per-dose rate is only a few percent, the conditional rate hardly differs from the rate over all patients (by at most 0.3 percentage points). At this size, the distinction between conditional and all-patient denominators barely moves the numbers. The printed rates range from 0.6% to 3.7%, the 95% confidence intervals of all doses overlap, and the data cannot show differences between doses (Figure 1A).

![Left, per-dose ICANS rates with 95% confidence intervals; right, the running sum of per-dose rates against overall ICANS incidence. Talquetamab weekly (circles), biweekly (squares) and teclistamab (triangles) are plotted against the dosing day in cycle 1.](shared/icans-per-dose-talquetamab-teclistamab/figures/figure1.png)

Figure 1. ICANS by dose in cycle 1. A: per-dose rates from the US prescribing information with Clopper–Pearson 95% confidence intervals (talquetamab step-up doses 1 and 2 drawn as 8/265). B: per-dose rates summed in dosing order. Lines are schedule-specific proportions. The shaded band is overall talquetamab ICANS (23–25/265) and the horizontal line overall teclistamab ICANS (10/165). The weekly line stays below the band; the text's check that the sum reaches or exceeds the total pools patients from both schedules (24–28 versus 23–25) and is a different comparison from the lines.

## Summing the per-dose values exceeds the total

The label does not say whether each per-dose value counts only first ICANS events or includes recurrences. I set out both readings.

If each per-dose value counted only first events, the per-dose counts could not add up to more than the number of patients with ICANS. For talquetamab, the per-dose counts sum to 24–28 patients, equal to or above the 23–25 patients with ICANS overall. This reading holds only if step-up doses 1 and 2 are both close to 7 patients, and then at most 1 patient could have a first ICANS after day 10 of cycle 1. If instead the per-dose values include recurrences (the label states that ICANS recurred in 3%, 7–9 patients ([1](#ref-1))), the same patient may be counted after both step-up dose 1 and step-up dose 2. The per-dose values are then neither conditional rates nor first-occurrence proportions but the proportion of patients who had ICANS after that dose, and summing them overestimates the cumulative rate. A sum close to the total is compatible with both readings, and the sources cannot distinguish them. What is certain is that the cumulative rates in Table 1, especially 11.5% for the biweekly schedule, can exceed the overall 9% and should be read as upper bounds.

The teclistamab statement has the same "Most patients experienced ICANS following" form and allows the same two readings. The per-dose counts sum to 6 patients, below the overall 10. If they count first occurrences only, 6 patients had a first ICANS after the first three doses and 4 (2.4%) first had it after subsequent doses. If they include recurrences (the label reports recurrence in 1.8%, 3 patients), fewer than 6 patients may be explained by the first three doses. What the label directly supports is that first occurrences after subsequent doses were below 3% (at most 4 of 165) ([2](#ref-2)). For talquetamab, too, saying that nearly all first ICANS events followed the first three or four doses holds only under the first-occurrence reading.

## What the biweekly schedule changes

The two schedules give the same doses up to day 7. The 0.4 mg/kg dose on day 7 is called the initial treatment dose on the weekly schedule and step-up dose 3 on the biweekly schedule, but it is the same dose. ICANS followed it in 4/156 (2.6%) on the weekly schedule and 2/109 (1.8%) on the biweekly schedule, a difference of 0.7 percentage points (95% confidence interval −4.1 to 4.8 points), Fisher exact \(p = 1.00\). There is no reason for the rate after the same dose to depend on the schedule's name, and the data show no difference.

The biweekly schedule then adds an initial treatment dose of 0.8 mg/kg on day 10, after which 4/109 (3.7%) developed ICANS. ICANS after step-up dose 2 occurred, as an upper bound that assumes the day 7 and day 10 patients are different people, in 6/109 (5.5%) on the biweekly schedule and 4/156 (2.6%) on the weekly schedule, a difference of 2.9 points (95% confidence interval −1.9 to 9.1 points), \(p = 0.33\). If the same patients were counted at both doses, the biweekly count is 4–6; at the lower bound of 4/109 (3.7%) the difference is 1.1 points (95% confidence interval −3.3 to 6.7 points), \(p = 0.72\). Because these values may include recurrences, the comparison is of the proportion of patients who had ICANS after each dose. Within cycle 1, the biweekly schedule neither reduced ICANS nor moved the same events later. Events up to day 7 were unchanged, and the day 10 dose added one more opportunity for ICANS. The point estimate leans toward more ICANS, but the confidence interval includes 0 in both cases, so an increase is not shown either.

The label gives no schedule-specific numbers for cycle 2 onward. With half as many doses, the biweekly schedule might reduce ICANS at later doses, but under the first-occurrence reading almost no first ICANS events with talquetamab occurred at later doses, leaving little room for such a difference to appear.

## Discussion

Separating conditional and cumulative rates by dose works only if each per-dose value is a count of first occurrences. The talquetamab label numbers reach or exceed the overall ICANS count when summed, but they remain barely compatible with the first-occurrence reading, so whether they include recurrences cannot be determined. The teclistamab statement has the same form and is equally undetermined. The range created by this difference in reading is larger than the difference between conditional and all-patient denominators (at most 0.3 points). Cumulative rates require the distribution of the dose at first occurrence, or the number of patients receiving each dose and the number with a first occurrence, neither of which is in the label.

For the schedule comparison, the same 0.4 mg/kg dose on day 7 is shared by both schedules, which simplifies the comparison. The only difference in the biweekly schedule is the higher 0.8 mg/kg dose added on day 10, with a rate of 3.7%, similar to the other doses. This amounts to treating the last step to the higher treatment dose as one more step-up.

The label does not indicate that the two schedules were randomly assigned, and their patient populations need not be the same. The absence of a difference at day 7 is consistent with small population differences but does not show them.

## Limitations

This note uses only summary values in the labels, not patient-level data. Counts were back-calculated from rounded percentages, and the denominator for step-up doses 1 and 2 (265 patients) is my interpretation because none is stated. Whether the per-dose rates include recurrences is not stated in the label, and I set out both readings. The 6/109 in the schedule comparison is an upper bound that treats the day 7 and day 10 patients as different people. Dropouts and dose delays were not considered. Per-dose CRS values were not analysed because their denominators are defined differently from those for ICANS. Teclistamab has no biweekly step-up schedule and is not part of the schedule comparison.

## Conclusion

The per-dose ICANS rates in the US prescribing information are 0.6–3.7% at every dose, and converting them to conditional rates changes them by at most 0.3 percentage points. For talquetamab, the per-dose counts (24–28 patients) reach or exceed the overall ICANS count (23–25 patients); because the sources cannot tell for either drug whether per-dose values include recurrences, a cumulative rate obtained by summing them is only an upper bound. For teclistamab, what is certain is the label's statement that first occurrences after subsequent doses were below 3%. The biweekly talquetamab schedule leaves ICANS up to day 7 unchanged (1.8% versus 2.6% after the same 0.4 mg/kg dose), and 3.7% had ICANS after the 0.8 mg/kg dose on day 10. In cycle 1, measured as the proportion of patients with ICANS after each dose, the data fit a reading in which ICANS was neither moved later nor reduced, and one more dose's opportunity for ICANS was added.

## Data and code availability

Inputs are the label numbers, written in the code. `per_dose.py` back-calculates counts, computes confidence intervals, tests, the sum check and the tables of Equation (1), and writes `per_dose.json`; `figures.py` draws Figure 1. Python 3.12, scipy and matplotlib were used. No random numbers were used. Code, results and instructions are in the [companion archive](shared/icans-per-dose-talquetamab-teclistamab/icans-per-dose-talquetamab-teclistamab-companion.zip).

## References

1. <a id="ref-1"></a>Janssen Biotech, Inc. (2025, October). *TALVEY (talquetamab-tgvs) injection, for subcutaneous use* [Package insert]. DailyMed. https://dailymed.nlm.nih.gov/dailymed/drugInfo.cfm?setid=9001355e-003d-4d4e-b4ce-337e0fd14952 (Sections 2 and 5.2; accessed December 6, 2026)
2. <a id="ref-2"></a>Janssen Biotech, Inc. (2026, March). *TECVAYLI (teclistamab-cqyv) injection, for subcutaneous use* [Package insert]. DailyMed. https://dailymed.nlm.nih.gov/dailymed/drugInfo.cfm?setid=54e0f974-ccee-44ea-9254-40e9883cee1e (Sections 2 and 5.2; accessed December 6, 2026)

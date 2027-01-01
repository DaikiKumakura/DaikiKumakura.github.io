## Introduction

LX2020 is a gene therapy candidate from Lexeo Therapeutics for arrhythmogenic cardiomyopathy caused by variants in the PKP2 gene (PKP2-ACM). In a press release on 16 November 2026, the company reported interim results from the phase 1/2 HEROIC-PKP2 trial, stating that non-sustained ventricular tachycardia (NSVT) fell by a mean of 80% from baseline at the latest assessment in 7 high-dose patients ([1](#ref-1)). This figure is the sponsor's (the developer's) own announcement, not a peer-reviewed article or conference abstract.

In a letter to patient advocacy groups dated 14 January 2026, the same company reported an average NSVT improvement of 22% in 5 high-dose patients ([2](#ref-2)). The move from 22% to 80% in 10 months may reflect a stronger effect with longer follow-up, or a difference in denominator or method of summary. The announcements do not allow these to be separated.

I audited how the release counted NSVT (the counting window), how missing data were handled, and what the comparison was (the baseline), and used a simulation to show how much these choices alone change the appearance of a "mean reduction".

## Scope and sources

I checked two sources. One is the press release of 16 November 2026 ([1](#ref-1)). The company site refused access, so I read the text in the GlobeNewswire copy syndicated on Finviz (URL given in the references). The other is the letter to patient advocacy groups dated 14 January 2026, a PDF on the company site ([2](#ref-2)).

According to the November release, 10 patients were dosed: 3 at the low dose (\(2 \times 10^{13}\) vg/kg) and 7 at the high dose (\(6 \times 10^{13}\) vg/kg). At the data cutoff of 15 October 2026, 9 of 10 patients had reached at least 12 months of follow-up and the remaining patient 9 months. Results were summarised "at latest assessment": in the 7 high-dose patients, NSVT fell by a mean of 80% and 6 of 7 improved. Premature ventricular contraction (PVC) burden fell by a mean of 44% and 5 of 7 improved ([1](#ref-1)). The January letter also stated that 10 patients had been dosed (3 low dose, 7 high dose) and that enrolment had been completed the previous autumn. Of these, 8 patients had completed at least 6 months of follow-up, NSVT events were "reduced or stable in the majority of participants (\(n = 8\))", and the high-dose group (\(n = 5\)) showed a 22% improvement on average ([2](#ref-2)).

The audit found that neither source states the items in Table 1.

Table 1. What the two sponsor sources state about how NSVT was summarised ([1](#ref-1), [2](#ref-2)).

| Item | Nov 2026 release | Jan 2026 letter |
| --- | --- | --- |
| Monitoring method (Holter, patch, implanted device) | Not stated | Not stated |
| Length of counting window per visit | Not stated | Not stated |
| Baseline definition (single recording or average) | Not stated | Not stated |
| Mean of per-patient % changes, or change in mean count | "mean reduction" only | "improvement on average" only |
| Definition of "improvement" | Not stated | Not stated |
| Handling of zero baseline counts or missing recordings | Not stated | Not stated |
| Timepoint of "latest assessment" per patient | 9 to over 12 months | at least 6 months for 8 of 10 |

The comparison with baseline is a before–after comparison without a control group. The latest assessment differs between patients, and the individual values for the 7 patients have not been published.

## Methods

With no patient-level data, I built an illustrative example not fitted to LX2020. I generated 20,000 trials of 7 patients (random seed 20261206). Each patient's true NSVT frequency (episodes/day) followed a lognormal distribution with median 0.3 and log standard deviation 1.2, and day-to-day variation followed a gamma distribution with shape 0.5 (giving negative binomial counts). At each visit, an ECG was recorded for $d$ days (1, 2, 7, 14 or 30) and NSVT episodes were counted, using a window of the same length at baseline and at the latest assessment. There were two treatment effects: none, and a 50% reduction in the true frequency.

As an enrolment condition, I required at least one NSVT episode in the baseline recording. This is a natural condition for a trial in patients with NSVT, but with short windows it favours patients recorded on a day that happened to be high.

I compared two summaries. One is the mean of per-patient reductions $(B_i-F_i)/B_i$, where $B_i$ and $F_i$ are the NSVT counts at baseline and at the latest assessment; the other is the reduction in the total count of the 7 patients, $1-\sum F_i/\sum B_i$. A per-patient reduction cannot exceed 100%, but there is no limit on the side of increase. For missing data, I also calculated the case in which the patient with the largest increase was not assessed. The parameters were chosen for illustration and are not estimates of NSVT frequency in PKP2-ACM.

## Counting window length and mean reduction

Even with no treatment effect, short counting windows produced large apparent reductions (Figure 1). The median of the mean per-patient reduction was 57.1% (5th–95th percentile −74.2 to 98.4%) with a 1-day window and 28.6% (−117.4 to 84.4%) with a 2-day window. It was −11.3% with 7 days, −16.3% (−119.7 to 37.7%) with 14 days and −13.6% with 30 days, biased instead towards increase.

The reduction with short windows is regression to the mean driven by the enrolment condition. Requiring at least one episode at baseline selects, with 1–2-day windows, recordings that happened to be high, and the next recording returns to the usual frequency. With long windows, chance highs and lows average out, and instead the asymmetry of a reduction capped at 100% against an unlimited increase pulls the mean towards increase. The reduction in total count does not have the latter asymmetric bias, but with short windows the bias from the enrolment condition remains; with no treatment effect its median was 10.0% with 7 days, 2.7% with 14 days and 0.3% with 30 days.

With no treatment effect, the probability that the mean reduction reached 80% or more was 24.3% with a 1-day window, 7.3% with 2 days, 0.2% with 7 days and 0.02% with 14 days (4 of 20,000 trials, subject to Monte Carlo error). The probability that 6 or more of 7 patients "improved" ($F_i<B_i$) was 49.3% with 1 day, 26.5% with 2 days, 7.8% with 7 days and 5.4% with 14 days. With a 50% reduction in true frequency, the median of the mean per-patient reduction was 79.6% with 1 day, 64.3% with 2 days and 42.4% with 14 days, and the reduction in total count approached the true value of 50% as the window lengthened (51.6% with 14 days, 50.0% with 30 days).

![Two panels showing the apparent NSVT reduction against counting window length (horizontal axis, log scale), as median and 5th–95th percentile, for no treatment effect (open circles) and a true 50% reduction (filled squares). Left, mean of per-patient reductions; right, reduction in total count. The left panel also shows the case where the patient with the largest increase is missing (grey triangles). The dashed line is the sponsor's 80% and the dash-dot line 22%.](shared/lx2020-nsvt-counting-window/figures/figure1.png)

Figure 1. Apparent NSVT reduction across 20,000 simulated 7-patient trials. Enrolment required at least one NSVT episode at baseline. Symbols are medians and vertical lines 5th–95th percentiles. Open circles, no treatment effect; filled squares, 50% reduction in true frequency; grey triangles (left only, 2- and 14-day windows; symbols are shifted slightly sideways at each window to avoid overlap), no treatment effect with the patient with the largest increase missing. The dashed and dash-dot lines are the sponsor-reported 80% (November 2026, \(n = 7\)) and 22% (January 2026, \(n = 5\)) ([1](#ref-1), [2](#ref-2)), which are not values under the same conditions as the simulation.

## Missing data and zero baselines

If the patient with the largest increase was not assessed, the median of the mean per-patient reduction with no treatment effect became 63.2% (5th–95th percentile −16.7 to 97.9%) with a 2-day window and 13.1% (−54.1 to 55.2%) with 14 days (Figure 1). With short windows, one missing patient out of 7 produced a difference of more than 30 points.

Without the enrolment condition, the reduction cannot be defined for patients with zero episodes at baseline. With a 2-day window, on average 4.2 of 7 patients had zero at baseline, and averaging over the few remaining patients gave a median reduction of 45.8% even with no treatment effect. Under the same conditions, the median reduction in total count was 0.0%. The release does not say whether "\(n = 7\)" means that all 7 patients entered the mean or only those for whom a reduction could be calculated ([1](#ref-1)).

## Discussion

The release's 80% is a number for which the counting window length, baseline definition, method of summary and handling of missing data are unknown. In the simulation, a before–after comparison with an enrolment condition and 1–2-day recordings routinely produced mean reductions of tens of percent with no treatment effect. With windows of 14 days or more, the probability of a mean reduction of 80% or more with no treatment effect was below 0.1%, and the median reduction in total count was close to zero. Which of these the trial resembles changes the meaning of 80% considerably.

If NSVT was recorded continuously over long periods by an implanted device such as a defibrillator, the counting-window problem would be smaller. Even then, whether the baseline and assessment periods were of equal length, and whether antiarrhythmic drugs or activity levels changed, matter for interpreting a before–after comparison. The November release states that one patient had a grade 3 serious adverse event of ventricular tachycardia three months after dosing, treated with antiarrhythmic medication ([1](#ref-1)). The January letter also reports a serious adverse event of sustained ventricular tachycardia the previous autumn, considered possibly treatment related and treated with antiarrhythmic medication ([2](#ref-2)). Adding an antiarrhythmic drug can lower subsequent NSVT counts as an effect of that drug. This confounding can affect both the 22% in January and the 80% in November.

All 7 high-dose patients had already been dosed by January, but the 22% came from the 5 with at least 6 months of follow-up. The change from 22% to 80% occurred while the 2 high-dose patients with less than 6 months of follow-up in January entered the summary and follow-up lengthened from at least 6 months to 9 to over 12 months ([1](#ref-1), [2](#ref-2)). Without the values of these 2 patients or each patient's values over time, it is impossible to tell whether the effect strengthened over time or these 2 patients had large reductions. In a mean over 7 patients, one patient moves the mean considerably: in the mean of per-patient reductions, compared with no change, one patient with a 100% reduction raises the mean by 14 points, and one patient whose count triples lowers it by 29 points.

## Limitations

The frequency distribution, day-to-day variation and effect size in the simulation were chosen for illustration and were not fitted to PKP2-ACM or LX2020 data. I used windows of the same length at baseline and at assessment and assumed that true frequency does not change over time. In reality, disease progression and drug changes move the frequency. What the simulation shows is that unpublished choices of summary can move the result substantially, not that the release's 80% arose from these biases. I read the text of the November release in a syndicated copy.

## Conclusion

The "mean 80% reduction in NSVT" in the LX2020 interim results is a sponsor announcement that does not state the counting window, baseline, method of summary or handling of missing data. In simulated 7-patient trials with no treatment effect, the mean reduction reached 80% or more with probability 24.3% with a 1-day window and 7.3% with a 2-day window, and with a 2-day window one missing patient with the largest increase moved the median by more than 30 points. With windows of 14 days or more, that probability falls below 0.1%. Evaluating 80% as evidence of efficacy requires the recording method, window length and patient-level values.

## Data and code availability

Inputs are the simulation settings written in the code; the sponsor's numbers appear only as comments. `sim.py` runs the simulation and writes `sim.json`, and `figures.py` draws Figure 1. I used Python 3.12.4, numpy 2.2.6 and matplotlib 3.9.1. The random seed is 20261206. The code, results and instructions are in the [companion archive](shared/lx2020-nsvt-counting-window/lx2020-nsvt-counting-window-companion.zip).

## References

1. <a id="ref-1"></a>Lexeo Therapeutics. (2026, November 16). *Lexeo Therapeutics announces positive interim Phase I/II data and regulatory update for LX2020 in PKP2 arrhythmogenic cardiomyopathy and reports third quarter 2026 financial results* [Press release]. https://ir.lexeotx.com/news-releases/news-release-details/lexeo-therapeutics-announces-positive-interim-phase-iii-data-and (The company site refused access; read via the GlobeNewswire copy syndicated on Finviz: https://finviz.com/news/422991/lexeo-therapeutics-announces-positive-interim-phase-iii-data-and-regulatory-update-for-lx2020-in-pkp2-arrhythmogenic-cardiomyopathy-and-reports-third-quarter-2026-financial-results)
2. <a id="ref-2"></a>Lexeo Therapeutics. (2026, January 14). *Message to the arrhythmogenic cardiomyopathy community* [Letter]. Lexeo Therapeutics. https://www.lexeotx.com/wp-content/uploads/2026/08/LXEO-LX2020-Interim-Data-Update_Plain-Language-Advocacy_vF.pdf

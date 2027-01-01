## Introduction

Mocertatug rezetecan (Mo-Rez, development code GSK5733584) is a B7-H4-directed antibody–drug conjugate (ADC) carrying a topoisomerase I inhibitor. In phase 1b of the phase 1 BEHOLD-1 study, patients with platinum-resistant ovarian cancer (PROC) were randomised to 2.8, 4.8 or 5.8 mg/kg every 3 weeks. In the updated analysis presented at the 2026 European Society for Medical Oncology (ESMO) Congress (data cut-off 30 June 2026), the confirmed objective response rate (ORR) was 36%, 57% and 62%, and 5.8 mg/kg was named the recommended dose for expansion (1). According to a news report of the same presentation, grade ≥3 treatment-related adverse events (TRAEs) occurred in 22%, 49% and 71% (2).

Response rises with dose, but the gain shrinks above 4.8 mg/kg. Toxicity rises by a similar amount at each dose step (27 and 22 percentage points), which per mg/kg means it accelerates. The best dose therefore depends on how one response is traded against one serious toxicity. This note calculates how far that trade-off weight must move before the chosen dose changes, and how much the answer wobbles with about 45 patients per arm.

This site has an earlier article on another B7-H4 ADC, asking whether a preclinical design can identify the schedule order of AZD8205 and a PARP1 inhibitor. That is a preclinical question about a different drug; this note concerns dose selection from the numbers of a randomised clinical dose comparison.

## Methods

### Data

The main input is ESMO 2026 abstract LBA41 (1). For response, the confirmed responders among randomised patients were 16, 26 and 28 (2.8 mg/kg, 45 patients; 4.8 mg/kg, 46; 5.8 mg/kg, 45). For grade ≥3 TRAEs, the abstract gives only 64/135 across all doses and 32/45 at 5.8 mg/kg. The remaining 32/90 were split between 2.8 and 4.8 mg/kg as 10/45 and 22/45, following a news report stating 45 safety patients per dose and rates of 22% and 49% (2). This split sums to the abstract's 64 patients, but the split itself was not verified in the abstract.

### Utility and switching weights

The utility of dose $d$ was defined from the response rate $p_d$ and the proportion with grade ≥3 TRAEs $q_d$:

$$
U_d(w) = p_d - w\,q_d \tag{1}
$$

$w$ is a dimensionless weight: how many responses one grade ≥3 TRAE is worth as a loss. With $w=0$ the choice uses response alone; with $w=1$ one serious toxicity and one response weigh the same. Two doses $i<j$ have equal utility at $w_{ij}=(p_j-p_i)/(q_j-q_i)$; below it the higher dose is chosen, above it the lower dose. Because this boundary is a ratio of differences, it takes extreme values in draws where the toxicity difference in the denominator is close to 0.

### Sampling variation

Proportions are shown with Clopper–Pearson exact 95% confidence intervals. To add sampling variation, 200,000 draws were taken for each dose and endpoint from the posterior \(\mathrm{Beta}(1 + x,\ 1 + n - x)\) under a uniform prior (random seed 20261206). For $w$ from 0 to 1.5 in steps of 0.01, the share of draws in which each dose maximised Equation (1) was counted and is called the probability that the dose is selected. The correlation of response and toxicity within patients is not published, so the two endpoints and three arms were treated as independent. The posterior of each switching weight was computed only in draws where the higher dose of the pair had more toxicity (98.3% of draws for 4.8 versus 5.8 mg/kg, 99.6% for 2.8 versus 4.8 mg/kg) and is summarised by quantiles of the ratio. The ratio distribution is heavy-tailed, so its 95% interval is a rough guide to the spread.

## Results

### Response and toxicity by dose

Table 1. Confirmed ORR and grade ≥3 TRAEs by dose (data cut-off 30 June 2026)

| Dose (mg/kg Q3W) | Confirmed ORR, n/N (%) [exact 95% CI] | Grade ≥3 TRAE, n/N (%) [exact 95% CI] |
| --- | --- | --- |
| 2.8 | 16/45 (35.6) [21.9, 51.2] | 10/45 (22.2) [11.2, 37.1] |
| 4.8 | 26/46 (56.5) [41.1, 71.1] | 22/45 (48.9) [33.7, 64.2] |
| 5.8 | 28/45 (62.2) [46.5, 76.2] | 32/45 (71.1) [55.7, 83.6] |

Note: ORR, confirmed objective response rate by investigator per RECIST 1.1; TRAE, treatment-related adverse event; Q3W, every 3 weeks. TRAE counts at 2.8 and 4.8 mg/kg were derived from the abstract total and the reported percentages. The safety population of 45 per dose also rests on the news report for doses other than 5.8 mg/kg.

The exact intervals for ORR matched those in the abstract to one decimal place (1). Going from 4.8 to 5.8 mg/kg added 5.7 percentage points of response and 22.2 points of grade ≥3 TRAEs. Going from 2.8 to 4.8 mg/kg added 21.0 points of response against 26.7 points of TRAEs (Table 1, Figure 1, left).

### Weights at which the dose switches

On point estimates, 5.8 mg/kg is best only when $w<0.26$. For $0.26<w<0.79$ 4.8 mg/kg is best, and for $w>0.79$ 2.8 mg/kg (comparing only 2.8 and 5.8 mg/kg, the boundary is 0.55). Choosing 5.8 mg/kg is equivalent to valuing one serious toxicity at less than 0.26 of a response. Put the other way, each extra response gained by going from 4.8 to 5.8 mg/kg comes with about 3.9 extra grade ≥3 TRAEs (22.2/5.7).

### Selection probability under sampling variation

Table 2. Probability that each dose is selected, by weight \(w\)

| \(w\) | 2.8 mg/kg | 4.8 mg/kg | 5.8 mg/kg |
| --- | --- | --- | --- |
| 0 | 0.001 | 0.29 | 0.71 |
| 0.1 | 0.006 | 0.37 | 0.63 |
| 0.25 | 0.03 | 0.48 | 0.49 |
| 0.5 | 0.17 | 0.57 | 0.26 |
| 0.75 | 0.42 | 0.49 | 0.09 |
| 1.0 | 0.64 | 0.34 | 0.02 |

Note: 200,000 draws from the Beta posterior of each dose and endpoint; the share of draws in which the dose maximised Equation (1).

Even at $w=0$, ignoring toxicity entirely, 5.8 mg/kg was selected with probability 0.71 only. This is almost the same as the posterior probability that 5.8 mg/kg has a higher response rate than 4.8 mg/kg (0.71), because 2.8 mg/kg is almost never selected at $w=0$. The ranking of the two doses is not settled even on response alone. 5.8 mg/kg was the most likely choice for $w$ up to about 0.25 (at $w=0.25$ the probabilities were nearly equal, 0.49 versus 0.48), and 4.8 mg/kg for 0.26–0.79. Yet the probability for 4.8 mg/kg peaked at 0.57 ($w=0.49$), and at no weight did the probability concentrate on one dose (Table 2, Figure 1, right).

The weight at which 4.8 and 5.8 mg/kg swap is itself uncertain. In draws where toxicity increased, its posterior median was 0.25, with a 95% interval of −0.94 to 2.42 (negative values mean that in that draw 5.8 mg/kg had a lower response rate than 4.8 mg/kg). The 2.8 versus 4.8 mg/kg boundary had a median of 0.79 and a 95% interval of 0.01 to 3.18.

![Left: proportion with grade 3 or higher treatment-related adverse events (x axis) and confirmed response rate (y axis) for the three doses with exact 95% confidence intervals. Right: probability that each dose is selected as the weight w moves from 0 to 1.5, with doses distinguished by line style.](shared/mocertatug-rezetecan-dose-weights/figures/figure1.png)

Figure 1. Left: proportion with grade ≥3 treatment-related adverse events (TRAEs) and confirmed objective response rate (ORR) by dose (point estimates with Clopper–Pearson exact 95% confidence intervals; filled circle 2.8 mg/kg, open square 4.8 mg/kg, filled triangle 5.8 mg/kg). TRAE counts at 2.8 and 4.8 mg/kg were allocated from the abstract total and news-reported percentages, and their horizontal error bars are dashed. Right: probability that each dose maximises the utility of Equation (1) (\(\mathrm{ORR} - w \times \text{grade ≥3 TRAE}\)) as a function of \(w\) (dotted 2.8 mg/kg, dashed 4.8 mg/kg, solid 5.8 mg/kg). Grey vertical lines mark the weights at which the point estimates switch (0.26 and 0.79). Inputs are from the 30 June 2026 data cut-off ([1](#ref-1), [2](#ref-2)).

### Comparison with the earlier cut-off

At the 12 November 2025 cut-off, confirmed responders among 103 patients with at least 18 weeks of follow-up were 11/35, 18/34 and 21/34 (3). Combined with the reported grade ≥3 TRAE rates of 19%, 42% and 64% (4) (point estimates only, as denominators were not reported), the switching weights were 0.40 for 4.8 versus 5.8 mg/kg and 0.94 for 2.8 versus 4.8 mg/kg. As follow-up lengthened and toxicity proportions rose, the range of weights that favours 5.8 mg/kg narrowed from below 0.40 to below 0.26.

## Discussion

Judged on response rate and grade ≥3 TRAEs alone, 5.8 mg/kg is best only if the response difference is real and serious toxicity is valued at less than about a quarter of a response. The response difference was 5.7 points, and the posterior probability that 5.8 mg/kg is higher was only 0.71, so even the existence of the difference is not settled. The primary endpoint was confirmed ORR (1), and the choice is consistent with weighting response heavily.

Equation (1), however, contains only response and toxicity. The abstract reports a median duration of response of 12.2 months and a median progression-free survival (PFS) of 11.1 months at 5.8 mg/kg, longer than 6.9 and 8.3 months at 4.8 mg/kg (1). Even with a small difference in response rate, adding durability to the utility could widen the range of weights that favours 5.8 mg/kg. On the other side, the news report gives dose reductions due to TRAEs in 47% at 5.8 mg/kg and 16% at 4.8 mg/kg, while discontinuations due to TRAEs were 2% (1 patient) and 7% (3 patients) (2). About half of the 5.8 mg/kg patients were later treated at a lower dose, so the "5.8 mg/kg arm" reflects a strategy that includes reductions. At the earlier cut-off the most common grade ≥3 adverse event in PROC was neutropenia (27%) (3), and counting all grade ≥3 events alike does not distinguish their severity. Both are limits of expressing the trade-off with a single weight, and the numbers here are a conditional answer: what follows if only response rate and grade ≥3 TRAEs are considered.

Statements on the phase 3 dose differ by date. Abstract 110RO states that 5.8 mg/kg will be evaluated in phase 3 trials in both PROC and endometrial cancer (3). The November 2026 news report also says 5.8 mg/kg was selected for five global phase 3 programmes spanning PROC and endometrial cancer (2). The June 2026 news report, by contrast, says 5.8 mg/kg was chosen for PROC and 4.8 mg/kg for endometrial cancer (4). The endometrial phase 1b compared only 2.8 and 4.8 mg/kg (3), so there are no randomised 5.8 mg/kg data in that cohort. The calculations here cover PROC only.

## Limitations

This note uses only summary numbers from conference abstracts and news reports, not patient-level data. The grade ≥3 TRAE counts at 2.8 and 4.8 mg/kg depend on the reported percentages. Splitting the remaining 32 patients as 9 and 23 instead gives switching weights of 0.29 and 0.67, and 11 and 21 gives 0.23 and 0.94 (4.8 versus 5.8 mg/kg, then 2.8 versus 4.8 mg/kg). The response population (randomised) and the toxicity population (treated) differ by one patient at 4.8 mg/kg. Response and toxicity were treated as independent, but how they overlap in the same patients is not published, and a correlation would change the selection probabilities. The uniform prior and linear utility are one choice. No monotonicity constraint was placed on the dose response, so in some draws 5.8 mg/kg has a lower response rate than 4.8 mg/kg and the switching weight is negative.

## Conclusion

In the PROC cohort of BEHOLD-1, on point estimates, the best dose switches from 5.8 to 4.8 mg/kg once one grade ≥3 TRAE is weighted as more than 0.26 of a response, and to 2.8 mg/kg above 0.79. With the sampling variation of about 45 patients per arm, 5.8 mg/kg is selected with probability 0.71 even on response alone, and the 95% interval of the 4.8 versus 5.8 mg/kg switching weight is wide, −0.94 to 2.42. Response rate and the rate of serious toxicity alone do not separate 4.8 from 5.8 mg/kg, and the choice of 5.8 mg/kg leans heavily on other information such as durability of response.

## Data and code availability

Inputs are the numbers from the abstracts and news reports, written in the code with their sources. `utility.py` computes the exact intervals, switching weights and selection probabilities and writes `utility.json`; `figures.py` draws Figure 1. Python 3.12, numpy, scipy and matplotlib were used. The random seed is 20261206. Code, outputs and run instructions are in the [companion archive](shared/mocertatug-rezetecan-dose-weights/mocertatug-rezetecan-dose-weights-companion.zip).

## References

1. <a id="ref-1"></a>Salutari, V., Lheureux, S., Lim, M. C., Ray-Coquard, I. L., Van Dongen, M. G., McKean, W. B., Lee, J.-Y., Moreno Garcia, V., Miller, R. E., Van Gorp, T., Frenel, J.-S., Ang, J. E., Liu Burström, L. L., Jalkanen, K., Shah, S. D., Bakirtzi, E., Zildjian, S., Kaisermann, M. C., & Oaknin, A. (2026). LBA41 Mocertatug rezetecan (Mo-Rez) in patients with platinum-resistant ovarian cancer (PROC): Updated results with longer follow-up from the global BEHOLD-1 study [Abstract]. *Annals of Oncology*, *37*, S2498–S2499. [https://doi.org/10.1016/j.annonc.2026.10.034](https://doi.org/10.1016/j.annonc.2026.10.034)
2. <a id="ref-2"></a>OncLive Staff. (2026, November 10). *Longer follow-up of BEHOLD-1 shows durable responses with Mo-Rez in platinum-resistant ovarian cancer*. OncLive. [https://www.onclive.com/view/longer-follow-up-of-behold-1-shows-durable-responses-with-mo-rez-in-platinum-resistant-ovarian](https://www.onclive.com/view/longer-follow-up-of-behold-1-shows-durable-responses-with-mo-rez-in-platinum-resistant-ovarian)
3. <a id="ref-3"></a>Ray-Coquard, I. L., McKean, W. B., Dongen, M. V., Lee, J.-Y., Moreno Garcia, V., Salutari, V., Bedard, P. L., Boni, V., Miller, R., Lee, J.-W., Lim, M. C., Frenel, J.-S., Shah, S. D., Gonzalez Carreras, F. J., Riccio, A., Zildjian, S., Kaisermann, M. C., Veneris, J., Lheureux, S., & Oaknin, A. (2026). 110RO Mocertatug rezetecan (Mo-Rez), a B7-H4-targeted antibody–drug conjugate (ADC), in platinum-resistant ovarian cancer (PROC) and endometrial cancer (EC): Additional data from BEHOLD-1 study [Abstract]. *ESMO Open*, *11*, Article 108157. [https://doi.org/10.1016/j.esmoop.2026.108157](https://doi.org/10.1016/j.esmoop.2026.108157)
4. <a id="ref-4"></a>Flaherty, C. (2026, June 17). *Mocertatug rezetecan drives rapid, deep responses in platinum-resistant ovarian and recurrent/advanced endometrial cancer*. OncLive. [https://www.onclive.com/view/mocertatug-rezetecan-drives-rapid-deep-responses-in-platinum-resistant-ovarian-and-recurrent-advanced-endometrial-cancer](https://www.onclive.com/view/mocertatug-rezetecan-drives-rapid-deep-responses-in-platinum-resistant-ovarian-and-recurrent-advanced-endometrial-cancer)

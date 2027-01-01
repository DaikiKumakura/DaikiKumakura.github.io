## Introduction

Bispecific antibodies of the T-cell engager type are started with step-up dosing, in which the dose is raised in steps to limit cytokine release syndrome (CRS). At the 2026 American Society of Hematology (ASH) Annual Meeting, Nguyen et al. retrospectively examined CRS in patients taking home antihypertensives (1). According to the abstract, 45 patients received 126 step-up doses; the 26 patients prescribed an antihypertensive had CRS after 30 of 78 doses (38.5%). Patients without antihypertensives had CRS after 10 of 48 doses (20.8%), and the difference was reported as \(\chi^{2} = 4.26\), \(p = 0.039\). This was a secondary outcome. The primary outcome compared, within the antihypertensive group, doses preceded by holding the antihypertensive with doses without holding: 6/14 (42.9%) versus 22/59 (37.3%), \(\chi^{2} = 0.15\), \(p = 0.700\). Five doses for which holding could not be determined were excluded, so \(14 + 59 = 73\) falls short of 78 (1).

In both comparisons the denominator is doses, not patients. One patient receives two, three or more step-up doses, and the propensity for CRS differs between patients. Doses from the same patient are not independent, and a test that treats them as independent understates the p-value. This note expresses the within-patient correlation as an intraclass correlation coefficient (ICC) and calculates, from the abstract's counts, how far \(p = 0.039\) moves.

## Methods

The only inputs are the abstract's counts (1). The antihypertensive group had 26 patients, 78 doses and 30 CRS events; the group without antihypertensives had \(126 - 78 = 48\) doses and 10 CRS events, and \(45 - 26 = 19\) patients. The secondary analysis in the abstract also mentions "48 patients and 128 step-up dose administrations", which conflicts with 45 patients and 126 doses. Because 10/48 matches \(126 - 78\), and the abstract's overall CRS of "40 events (31.7%)" matches \(40/126 = 31.7\%\) (40/128 would be 31.3%), this note uses 45 patients and 126 doses.

First, the abstract's value was reproduced with Pearson's \(\chi^{2}\) test without continuity correction. The effect of within-patient correlation was then examined in two ways.

- Analytic: with $m$ the mean number of doses per patient in a group and $\rho$ the ICC, each group's variance was inflated by the design effect $\mathrm{DE}=1+(m-1)\rho$. $m$ is \(78/26 = 3.00\) with antihypertensives and \(48/19 = 2.53\) without. The test statistic uses the pooled CRS proportion $\bar p$ and equals Pearson's \(\chi^{2}\) when $\rho=0$:

$$
z=\frac{\hat p_1-\hat p_0}{\sqrt{\bar p(1-\bar p)\left(\mathrm{DE}_1/n_1+\mathrm{DE}_0/n_0\right)}} \tag{1}
$$

- Simulation: under the null hypothesis of no group difference, each patient's CRS probability was drawn from a beta distribution with mean 40/126, and CRS events were drawn binomially over that patient's doses (beta-binomial model with ICC $\rho$). Each data set was analysed with the dose-level \(\chi^{2}\) test, and the share of data sets reaching the observed 4.26 or more was taken as the correlation-aware p-value. The abstract does not report doses per patient, so two layouts were assumed: nearly equal (all patients with antihypertensives had 3 doses; without, 10 patients had 3 and 9 had 2) and skewed, for example 1 to 10 doses per patient (1 to 8 without antihypertensives). The skewed layout is one arbitrary example, not an upper bound on the p-value. Each condition used 100,000 simulations with random seed 20261206.

## Results

Pearson's \(\chi^{2}\) test without continuity correction gave \(\chi^{2} = 4.26\), \(p = 0.0390\), matching the abstract. On the same table, Yates' correction gives \(p = 0.062\) and Fisher's exact test gives \(p = 0.049\). Even with doses treated as independent, \(p = 0.039\) crosses the 0.05 boundary depending on the choice of test alone.

Table 1. p-values accounting for within-patient correlation (CRS 30/78 vs 10/48)

| ICC | Design effect (aHTN / no aHTN) | Effective \(n\) (aHTN / no aHTN) | \(p\), analytic | \(p\), simulation (2–3 doses) | \(p\), simulation (1–10 doses) |
| --- | --- | --- | --- | --- | --- |
| 0 | 1.00 / 1.00 | 78.0 / 48.0 | 0.039 | 0.039 | 0.040 |
| 0.1 | 1.20 / 1.15 | 65.0 / 41.6 | 0.056 | 0.058 | 0.083 |
| 0.2 | 1.40 / 1.31 | 55.7 / 36.8 | 0.075 | 0.078 | 0.126 |
| 0.3 | 1.60 / 1.46 | 48.8 / 32.9 | 0.093 | 0.100 | 0.169 |
| 0.4 | 1.80 / 1.61 | 43.3 / 29.8 | 0.112 | 0.116 | 0.205 |
| 0.5 | 2.00 / 1.76 | 39.0 / 27.2 | 0.129 | 0.134 | 0.240 |

Note: aHTN, home antihypertensive. Effective \(n\) is the number of doses divided by the design effect. Each simulation condition used 100,000 runs.

With an ICC of 0.1 the analytic p-value was 0.056, and with 0.5 it was 0.129 (Table 1, Figure 1). The analytic p-value exceeds 0.05 when the ICC exceeds about 0.064. The simulation with nearly equal doses per patient closely matched the analytic result (0.058 to 0.134). When doses were skewed from 1 to 10 per patient, the p-values were larger at the same ICC, 0.083 to 0.240. The design effect depends only on the mean number of doses, whereas the actual impact is driven by the few patients with many doses. Under the null, the share of dose-level tests falsely significant at the 5% level was 7.0% at ICC 0.1 and 15.3% at 0.5 for the equal layout, and 9.9% and 26.3% for the skewed layout.

![p-value against within-patient ICC (0 to 0.5). The solid line is the analytic design-effect calculation; circles and squares are simulations with equal and skewed doses per patient. The dotted line marks 0.05.](shared/antihypertensive-crs-analysis-unit/figures/figure1.png)

Figure 1. p-value of the CRS 30/78 vs 10/48 comparison as a function of within-patient ICC. Solid line: analytic design-effect calculation (Equation (1)). Circles: simulation assuming 2–3 doses per patient. Squares: simulation assuming 1–10 doses per patient. 100,000 runs per point. Dotted line: \(p = 0.05\).

## Discussion

The abstract's \(p = 0.039\) treats 78 and 48 doses as independent observations. If patients differ in their propensity for CRS with an ICC of about 0.1, the p-value exceeds 0.05; with no difference between patients (ICC 0), it stays at 0.039. At the patient level the comparison is 26 versus 19 patients, and uneven dose counts can reduce the information further. If within-patient correlation exists, the dose-level p-value makes the uncertainty of this comparison look smaller than it is.

The true ICC is unknown. The abstract reports neither doses per patient nor whether CRS recurred in the same patient. In addition, if the propensity for CRS changes across step-up stages, for example falling at later stages, patients with more doses contribute more later doses without CRS, and the group comparison also carries differences in dose counts and stages. The p-value range shown here is a sensitivity analysis over ICC 0 to 0.5; with patient-level data it could be estimated directly with generalized estimating equations clustered on patient or with mixed-effects logistic regression.

The holding comparison (6/14 vs 22/59), the primary outcome, splits doses within the same 26 patients, and the same patient may appear both in held and in not-held doses. Correlation then acts between groups as well as within them, and Equation (1) does not apply as is. The abstract notes that all 6 CRS events after the 14 held doses were grade 1, whereas the 59 not-held doses included 2 grade 2 events, and suggests holding may reduce grade 2 CRS (1). CRS of grade 2 or higher occurred only 3 times, all in the antihypertensive group (2 grade 2, 1 grade 3), and 0 times without antihypertensives. The one grade 3 event is in neither the 14 held nor the 59 not-held doses, so it must be among the 5 excluded doses. The abstract's "grade 2 or more 10% versus 0%" reads as 3 of the 30 CRS events, a different denominator from the per-dose 3/78 vs 0/48. Even with doses treated as independent, Fisher's exact test for 3/78 vs 0/48 gives \(p = 0.29\).

The abstract has two inconsistencies relevant to the inputs here. Patients and doses are given as 45 and 126 in the main text but as 48 and 128 in the secondary analysis. And the abstract gives the 2 grade 2 events among the 30 CRS events in the antihypertensive group as 15%, whereas 2 of 30 is 6.7%.

## Limitations

This note uses only the abstract's counts, not patient-level data. Doses per patient are assumed, and the skewed-layout result depends on the layout chosen. The design effect in Equation (1) ignores variation in doses per patient within a group and understates the impact more as that variation grows. The beta-binomial model assumes that each patient's CRS propensity is constant and does not include changes across step-up stages. The association between antihypertensive use and CRS is an observational comparison not adjusted for confounders such as age, disease or drug. The change in p-value is a separate issue from that confounding.

## Conclusion

The CRS comparison in abstract 6177, 30/78 vs 10/48 with \(p = 0.039\), counts doses as independent. For a within-patient ICC of 0.1 to 0.5, the design-effect p-value is 0.056 to 0.129, the simulation with nearly equal doses per patient gives 0.058 to 0.134, and skewed dose counts raise it to as much as 0.24. The true ICC is unknown; at ICC 0 \(p\) stays at 0.039, but analytically \(p\) exceeds 0.05 once the ICC exceeds about 0.064. With an ICC of about 0.1 or more, the secondary-outcome finding of more CRS in patients on antihypertensives can no longer be distinguished from chance. The dose-level \(p = 0.039\) alone is weak support for a difference. The primary-outcome holding comparison (73 doses, excluding 5 that could not be classified) was not significant even at the dose level.

## Data and code availability

Inputs are the abstract's counts, written in the code. `design_effect.py` reproduces the \(\chi^{2}\), computes the design-effect p-values and the simulations, and writes `design_effect.json`; `figures.py` draws Figure 1. Python 3.12, numpy, scipy and matplotlib were used, with random seed 20261206. Code, outputs and run instructions are in the [companion archive](shared/antihypertensive-crs-analysis-unit/antihypertensive-crs-analysis-unit-companion.zip).

## References

1. <a id="ref-1"></a>Nguyen, M., Espinosa, G., Rauscher, J., Clancy, K., & Binder, A. (2026, December 14). *Antihypertensives' effect on incidence and severity of cytokine release syndrome with bi-specific therapies* [Abstract 6177]. 2026 ASH Annual Meeting. [https://onlineprogram.hematology.org/paper-details.aspx?pid=689134](https://onlineprogram.hematology.org/paper-details.aspx?pid=689134) [Cited 2026 Dec 6.]

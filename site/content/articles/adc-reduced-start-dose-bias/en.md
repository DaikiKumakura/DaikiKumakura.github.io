## Introduction

Because of toxicities such as interstitial lung disease and neutropenia, the antibody–drug conjugates (ADCs) trastuzumab deruxtecan (T-DXd) and sacituzumab govitecan (SG) are sometimes started below the approved dose in clinical practice. Stabellini et al. retrospectively collected electronic health records from a single centre in Northeast Ohio, USA, on 48 patients with metastatic breast cancer treated with SG (24 reduced start, 24 standard dose) and 66 treated with T-DXd (29 reduced start, 37 standard dose), and reported no significant difference in progression-free survival (PFS) or overall survival ([1](#ref-1)). The authors concluded that their data suggest reduced doses achieve outcomes comparable to standard doses and support prospective study of lower doses.

Does the observation of "no difference" mean that lowering the dose does not reduce efficacy? Using synthetic cohorts, I show the size of two biases that operate in retrospective dose comparisons: immortal time bias arising from how groups are defined, and confounding by the patient characteristics that determine the starting dose.

## Scope and sources

I checked the full text of the original article on PubMed Central ([1](#ref-1)). The reduced starting dose was 8 mg/kg for SG (standard 10 mg/kg) and 4.4 mg/kg for T-DXd. The text does not state the standard T-DXd dose. PFS was measured from the start of treatment and compared with Kaplan–Meier estimates and the log-rank test. No hazard ratios or multivariable adjustment were reported.

Table 1. Groups and progression-free survival in the original article (from its Table 3 and text)

| Drug | Group | n | Median PFS, months (95% CI) | Later reduction |
| --- | --- | --- | --- | --- |
| SG | Reduced start | 24 | 3.5 (1.9–7.7) | 9/24 |
| SG | Standard start | 24 | 3.4 (2.6–9.5) | 13/24 |
| T-DXd | Reduced start | 29 | 11.2 (5.4–31.1) | 0/29 |
| T-DXd | Standard start | 37 | 10.4 (7.0–14.5) | 5/37 |

Note: Log-rank \(p\) values were 0.9 for SG (0.8 in the abstract) and 0.8 for T-DXd. For SG, the abstract gives a median of 3 months in both groups (95% CI 2–10 for standard dose and 2–8 for reduced start), rounded to whole months, whereas Table 3 gives 3.4 and 3.5 months with different intervals. For T-DXd the abstract and Table 3 agree. Later reductions are counted from cycle 1 day 8 for SG and from cycle 2 for T-DXd in the article.

Groups were defined by starting dose. According to the text, patients who were reduced later continued at the reduced dose, with no re-escalation ([1](#ref-1)). The main comparison in this article is therefore not one that moves patients reduced during treatment into the reduced group. However, part of the standard-start group (13/24 for SG, 5/37 for T-DXd) was reduced later, so the standard-dose group is a group defined by a policy of "starting at the standard dose".

How the starting dose was chosen is not described. For SG, the reduced-start group had more prior lines of therapy in the metastatic setting (median 3 versus 1, \(p = 0.002\)); for T-DXd, the reduced-start group was older (69 versus 67 years, \(p = 0.04\)) and had fewer brain metastases (13.8% versus 37.8%, \(p = 0.05\)) ([1](#ref-1)). Performance status (ECOG PS) was not reported. Depending on the drug, the imbalance in patient characteristics points towards a worse prognosis or a better one.

## Methods

The synthetic cohorts were built with the following assumptions. The values are chosen for illustration and are not fitted to the original patient data.

- Each patient's frailty $U$ follows a standard normal distribution. The hazard of progression is $\lambda e^{0.5U}$ at the standard dose and $\theta$ times that while on the lower dose. Two conditions were used: $\theta = 1$ (no dose effect) and $\theta = 1.3$ (the hazard of progression is 1.3 times higher on the lower dose).
- The probability of a reduced start is $\mathrm{logit}^{-1}(c + \gamma U)$. Three conditions were used: $\gamma = 1$ (frailer patients start reduced), $\gamma = 0$ (no selection) and $\gamma = -1$ (fitter patients start reduced); $c$ matched the proportion of reduced starts to the article (SG 24/48, T-DXd 29/66).
- Patients who start at the standard dose undergo toxicity-driven reduction with hazard $\mu e^{0.5U}$ and switch to the lower dose from that time. $\lambda$ was set so that the median PFS at the standard dose for a patient with frailty $U = 0$ equals the article's standard-dose groups (SG 3.4 months, T-DXd 10.4 months). Averaged over $U$, the standard-dose group median without selection or dose effect was 3.29 months in the SG-like setting and 10.12 months in the T-DXd-like setting, slightly shorter than the article's values. $\mu$ was set so that the proportion of standard-start patients reduced before progression equals the article's proportion of later reductions (SG 13/24, T-DXd 5/37).
- There was no censoring. Each condition used 200,000 patients (random seed 20261206).

Two group definitions were compared. Definition A (starting dose) splits patients by starting dose, as in the article. Definition B (ever reduced) also puts standard-start patients who were reduced later into the reduced group. PFS is counted from the start of treatment in both. Under definition B, a patient reduced during treatment enters the reduced group only because they did not progress until the reduction, so the time before the reduction is added to the reduced group as "immortal time" ([2](#ref-2)). The comparison metric is the hazard ratio (reduced versus standard group) from a Cox model containing only the binary group variable. With the article's sample sizes (SG 24 versus 24, T-DXd 29 versus 37), I also repeated the no-selection, definition A condition 5,000 times and computed the proportion in which the log-rank test (two-sided 5%) was significant.

## Results

### Starting-dose definition and confounding

Without selection, the definition A hazard ratio was 1.00 when there was no dose effect. With $\theta = 1.3$, it was 1.13 in the SG-like setting and 1.21 in the T-DXd-like setting, closer to 1 than 1.3 (Figure 1). Because the standard-dose group also contains patients reduced later, the difference is diluted, and dilution is larger in the SG-like setting with more later reductions (54%) than in the T-DXd-like setting (14%). Part of the dilution also comes from the fact that a hazard ratio not conditioned on frailty does not equal the conditional 1.3 when frailty affects progression (non-collapsibility).

How the starting dose was chosen moved the hazard ratio more than this. When frailer patients started reduced, the definition A hazard ratio was 1.43 in both the SG-like and T-DXd-like settings even with no dose effect. When fitter patients started reduced, the hazard ratio with $\theta = 1.3$ was 0.78 in the SG-like setting and 0.86 in the T-DXd-like setting, making the reduced dose look favourable.

### Defining the reduced group as patients ever reduced

With no dose effect and no selection, definition B lowered the hazard ratio to 0.42 in the SG-like setting and 0.79 in the T-DXd-like setting. The bias was larger in the SG-like setting, with more later reductions. In the T-DXd-like setting with $\theta = 1.3$ and no selection, the definition B hazard ratio was 0.97 and median PFS was 9.1 months in the reduced group and 8.7 months in the standard-dose group: the two groups looked equivalent although the lower dose was truly worse (definition A: 1.21, 7.8 versus 9.9 months).

![For two settings (SG-like and T-DXd-like) and three ways of choosing the starting dose, hazard ratios under definitions A and B for no dose effect and a 1.3-fold hazard on the lower dose, on a log axis.](shared/adc-reduced-start-dose-bias/figures/figure1.png)

Figure 1. Hazard ratios in synthetic cohorts (reduced versus standard group, log axis). Left: SG-like setting (median PFS 3.4 months, 54% of standard starters reduced later). Right: T-DXd-like setting (10.4 months, 14%). The horizontal axis shows how the starting dose was chosen. Filled markers: definition A (starting dose); open markers: definition B (ever reduced); circles: no dose effect; squares: 1.3-fold hazard of progression on the lower dose. Solid line: hazard ratio 1; dotted line: 1.3. Each point is the estimate from one synthetic cohort of 200,000 patients.

### Power with the article's sample sizes

Under ideal conditions with no selection and no immortal time, when the lower dose increased the hazard of progression 1.3-fold, the log-rank test was significant in 7.8% of runs in the SG-like setting and 12.6% in the T-DXd-like setting (5.4% and 5.6% with no dose effect).

## Discussion

The article split groups by starting dose, so by the calculation here its main analysis does not carry the immortal time bias of definition B. If the "reduced group" were defined to include later reductions, the reduced dose could look equivalent or better even if it lowers efficacy. When reading studies of the same question, the first thing to check is at what point in time the information defining the groups was available.

The starting-dose definition still leaves two problems. First, because many in the standard-dose group are reduced later, the comparison is not "which dose was given" but "which starting-dose policy was used", and the dose difference is diluted. For SG, more than half of the standard-dose group (13/24) was reduced later. Second, because physicians chose the starting dose after seeing the patient, confounding is unavoidable. The baseline differences in the article can be read as pointing towards more poor-prognosis patients in the SG reduced-start group, and towards fewer brain metastases and a better prognosis in the T-DXd reduced-start group. In the latter direction, a lower dose can look equivalent even when it is worse (right end of Figure 1). The article did not adjust and did not report performance status.

Furthermore, with 24–37 patients per group, the probability of detecting a hazard ratio of 1.3 was 13% or less even under ideal conditions without selection or immortal time. The article's \(p\) values of 0.8–0.9 provide almost no evidence of no difference. Claiming equivalence would require prespecifying an acceptable difference and showing that the confidence interval falls within it.

## Limitations

The synthetic cohorts are illustrative examples for showing the direction and size of the biases and do not reproduce the article's data. The effect of frailty (log hazard 0.5), the strength of selection ($\gamma = \pm 1$), the dose effect (1.3-fold), exponential progression times and absence of censoring are assumptions for illustration. In practice, doses are reduced for reasons other than toxicity, and toxicity itself may relate to prognosis and exposure. The article's proportions of later reductions (13/24, 5/37) were not reported as proportions before progression; reading them as such here is an assumption. Non-collapsibility, by which a hazard ratio not conditioned on frailty differs from the conditional value, is treated as a general property of the Cox model, and its contribution was not computed separately from dilution. The article's group definition was judged from the text; I did not check the detailed analysis code.

## Conclusion

The absence of a PFS difference between reduced-start and standard-dose groups in the retrospective study by Stabellini et al. does not show that efficacy is preserved at a lower dose. Because the article split groups by starting dose, its main analysis does not have the immortal time bias that comes from putting later reductions into the reduced group. Even so, in synthetic cohorts where the lower dose raised the hazard of progression 1.3-fold, dilution from later reductions in the standard-dose group shrank the hazard ratio to 1.13–1.21, and when fitter patients were more likely to start low it was 0.78–0.86, making the reduced dose look favourable. With 24–37 patients per group, the probability of detecting this difference was 13% or less even under ideal conditions without selection. Under the definition that includes later reductions in the reduced group, the reduced group looked favourable even with no dose effect (hazard ratio 0.42 in the SG-like setting).

## Data and code availability

Inputs are numbers from the original article and are written in the code. `sim.py` computes the synthetic cohorts and power and writes `sim.json`; `figures.py` produces Figure 1. I used Python 3.12 with numpy, scipy and matplotlib. The random seed is 20261206. The code, results and run instructions are in the [companion archive](shared/adc-reduced-start-dose-bias/adc-reduced-start-dose-bias-companion.zip).

## References

1. <a id="ref-1"></a>Stabellini, N., Kaur, J., Owusu, C., Moftakhar, B., Mizukami, T., de Oliveira, S. D., & Montero, A. J. (2026). Real-world outcomes of reduced-dose versus standard-dose antibody drug conjugates in metastatic breast cancer: A retrospective cohort study. *Breast Cancer Research and Treatment*, *215*(2), Article 59. https://doi.org/10.1007/s10549-025-07891-4
2. <a id="ref-2"></a>Suissa, S. (2008). Immortal time bias in pharmacoepidemiology. *American Journal of Epidemiology*, *167*(4), 492–499. https://doi.org/10.1093/aje/kwm324

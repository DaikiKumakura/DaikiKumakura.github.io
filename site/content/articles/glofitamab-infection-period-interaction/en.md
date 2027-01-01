## Introduction

Glofitamab is a bispecific antibody that binds CD20 and CD3 and is used in relapsed or refractory large B-cell lymphoma. CD19-directed chimeric antigen receptor (CAR) T-cell therapy is used in the same setting, and infection burden is part of the choice between them. At the 2026 American Society of Hematology (ASH) Annual Meeting, Li et al. compared a single-center retrospective cohort of 94 patients (44 glofitamab, of whom 28 received monotherapy and 16 glofitamab-based combinations; 50 CD19 CAR-T) and concluded that glofitamab carried more, mainly viral, infections from day 31 onward, supporting infection surveillance beyond the early period ([1](#ref-1)).

The abstract presents infections as period-specific incidence rate ratios (IRRs, glofitamab vs CAR-T). For days 0–30 the IRR was 1.30 (95% confidence interval 0.44–3.85, \(p = 0.635\)), not significant; for day 31 through month 24 it was 4.16 (1.24–13.92, \(p = 0.021\)), significant. The overall IRR was 2.44 (0.96–6.21, \(p = 0.060\)), also not significant ([1](#ref-1)). This pattern invites the reading that glofitamab increases infections only late. But one period being significant and the other not is not a test of whether the effect differs between periods ([2](#ref-2), [3](#ref-3)). Using only the abstract's numbers, I calculated how well this sample could detect a difference in effect between periods (the treatment-by-period interaction), and how often the periods would split into significant and non-significant even with no true difference.

## Methods

The source is the text of ASH 2026 abstract 2713 ([1](#ref-1)). According to the abstract, five baseline factors (age, sex, ECOG performance status, Ann Arbor stage III–IV, and number of prior lines) were balanced by overlap weighting. Infections were analyzed as recurrent-event rates per patient-month, and weighted Poisson models compared days 0–30 with day 31 through month 24 and tested the treatment-by-period interaction. There were 25 infection episodes with glofitamab and 11 with CAR-T; period-specific episode counts and follow-up are not given. The abstract itself reports an interaction ratio of 3.20 (95% CI 0.85–12.02, \(p = 0.085\)) and states that it was not significant ([1](#ref-1)).

The calculations were as follows (Python 3.12, numpy, scipy).

- Treating each 95% CI as symmetric on the log scale, I back-calculated the standard error of the log IRR as $\mathrm{SE}=(\log U-\log L)/(2\times1.96)$.
- Assuming the two period estimates are independent, I took the standard error of the interaction (difference of log IRRs) as $\sqrt{\mathrm{SE}_1^2+\mathrm{SE}_2^2}$ and ran a Wald test. I compared this with the standard error back-calculated from the abstract's reported interaction CI.
- For a true interaction ratio $R$ (late IRR ÷ early IRR), I computed the power of a two-sided 5% test with the normal approximation $\Phi(\log R/\mathrm{SE}-1.96)+\Phi(-\log R/\mathrm{SE}-1.96)$.
- With a common true IRR in both periods (no interaction), I estimated the probability that the period-specific tests split into significant and non-significant by drawing 400,000 pairs from a bivariate normal with the back-calculated standard errors (random seed 20261206).

## Reproducing the interaction test

The back-calculated standard errors of the log IRR were 0.553 for days 0–30 and 0.617 for day 31 through month 24. The \(p\) values implied by the CIs were 0.635 and 0.021, matching the abstract. Treating the two periods as independent, the interaction ratio is 3.20 (95% CI 0.63–16.24), standard error 0.829, \(z = 1.40\), \(p = 0.16\) (Figure 1A).

The abstract's reported interaction CI (0.85–12.02) gives a standard error of 0.676, \(z = 1.72\), \(p = 0.085\), matching the abstract's \(p\) value. This standard error is smaller than under independence. If the difference is attributed to covariance between the period estimates, it corresponds to a correlation of 0.34. In a Poisson model that estimates each period's rates as separate cells, the two period IRR estimates are independent if model-based variances are used. However, the same patients contribute to both periods and the events are recurrent, so with a patient-level robust variance the two estimates can be correlated. The abstract may have used such a method, but this is conjecture. Because the abstract does not allow this to be checked, the calculations below use both standard errors.

With either standard error, the 95% CI of the interaction ratio includes 1 and its upper limit reaches 12–16. The data are compatible both with no difference between periods and with a late effect more than ten times the early one.

## Power to detect the interaction

Even if the true interaction ratio equaled the observed 3.20, the power of a two-sided 5% test was 41% with the reported standard error and 29% with the independence standard error. For a ratio of 2.5 the power was 27% and 20%, and for 2.0, 18% and 13% (Figure 1B). Reaching 80% power requires a standard error of 0.415 for a ratio of 3.20 and 0.327 for a ratio of 2.5. If the variance of the Poisson estimate is roughly inversely proportional to the number of episodes, this needs about 2.6–4.0 times the present 36 episodes (ratio 3.20) and about 4.3–6.4 times (ratio 2.5).

![The left panel shows the abstract's overall and period-specific rate ratios and the interaction ratio on a log axis; the right panel shows the power of the interaction test against the true interaction ratio for two standard errors.](shared/glofitamab-infection-period-interaction/figures/figure1.png)

Figure 1. A: Rate ratios from abstract 2713 (glofitamab vs CAR-T, filled circles) and interaction ratios (open squares; the late IRR divided by the early IRR, a different quantity from the rate ratios); horizontal lines are 95% CIs, log axis. The bottom row is the interaction calculated here assuming independent period estimates. B: Power of a two-sided 5% test against the true interaction ratio (late IRR ÷ early IRR). Solid line: standard error 0.676 back-calculated from the abstract's interaction CI; dashed line: standard error 0.829 assuming independence.

## How often the periods split without an interaction

Consider the case where the true IRR in both periods equals the abstract's overall value of 2.44, with no difference between periods. With independent period estimates, the probability that exactly one period is significant was 45% (late only 19%, early only 25%). Both periods were significant with probability 11% and neither with 44%. With a correlation of 0.34, exactly one significant period occurred with probability 35% (late only 15%, early only 21%), both with 16% and neither with 49%. With a common IRR of 2.0, exactly one significant period occurred with probability 34% (28% with correlation 0.34), and with 3.0, 50% (39%).

The late-only pattern occurs this often, even though the late estimate has the larger standard error, because the true effect is moderate and even with a true IRR of 2.44 each period has only 30% (late) and 36% (early) power on its own. Because the early estimate has the smaller standard error, the early-only pattern (25%) is more common than the late-only pattern (19%). Conversely, even if the true IRRs equaled the abstract's point estimates, 1.30 early and 4.16 late, the probability of only the late period being significant would be just 59%. The observed pattern of a non-significant early period and a significant late period arises about one time in five with no interaction, so it is not a signature of an interaction.

## Discussion

The abstract itself reports that the interaction was not significant ([1](#ref-1)), and its conclusion that infections were higher from day 31 onward rests on the period-specific tests. In these calculations, the power for the interaction was only about 30–40% (29–41%) even at the observed size, and the observed pattern is not unusual without any difference between periods. These data therefore cannot distinguish the reading that glofitamab's excess infections are confined to the late period from the reading that they are similar across the whole follow-up. The overall IRR of 2.44 (95% CI 0.96–6.21) lies inside both period-specific CIs.

Clinically, the abstract's suggestion to continue surveillance beyond the early period can be supported both by the late IRR being significant on its own and by the overall IRR leaning above 1. It is not, however, evidence that there is no difference early. The early IRR's CI is 0.44–3.85, and given CAR-T's higher rate of early neutropenia (grade ≥3, 66.2% vs 14.1%), the direction of early infection risk is not settled at this sample size.

A further issue is the basis of comparison. CAR-T was given from November 2021 and glofitamab from February 2024, so the treatment periods are offset. Overlap weighting balanced only five baseline factors and not time-dependent factors such as viral circulation or prophylaxis policy ([1](#ref-1)). The late difference in viral infections may also reflect this difference in calendar time. In addition, 16 of the 44 glofitamab patients received glofitamab-based combinations ([1](#ref-1)), so the comparison is not glofitamab monotherapy versus CAR-T, and infection risk from combination partners may be part of the difference.

## Limitations

I used only the abstract's summary values, without patient-level data or period-specific episode counts. Standard errors were back-calculated assuming CIs symmetric on the log scale. Why the abstract's interaction standard error is smaller than under independence is unknown; the correlation of 0.34 is only the value that would explain the gap through covariance. Power and split probabilities rely on the normal approximation, which can be off for Poisson estimates with few episodes. The episode multipliers assume variance inversely proportional to episode count with unchanged weights and period allocation.

## Conclusion

From the period-specific rate ratios in abstract 2713, the interaction test assuming independence gives \(z = 1.40\), \(p = 0.16\), and the abstract reports \(p = 0.085\); neither is significant. Even if an interaction of the observed size (ratio 3.20) were real, the power was 29–41%. With no difference between periods, the late-only significant pattern still arises with probability 15–19%. In these data, the reading that glofitamab's excess infections are confined to day 31 onward cannot be distinguished from a lack of power to detect the interaction.

## Data and code availability

Inputs are the abstract's numbers, written in the code. `interaction.py` computes the back-calculated standard errors, the interaction test, power, and split probabilities and writes `interaction.json`; `figures.py` draws Figure 1. Python 3.12.4, numpy 2.2.6, scipy 1.14.0, and matplotlib 3.9.1 were used. Random seed 20261206. Code, results, and run instructions are in the [companion archive](shared/glofitamab-infection-period-interaction/glofitamab-infection-period-interaction-companion.zip).

## References

1. <a id="ref-1"></a>Li, S., Ruan, J., Zhao, D., Zhang, Y., & Zhang, W. (2026, December 12). *Glofitamab versus CD19-directed CAR T-cell therapy for relapsed or refractory large B-cell lymphoma: Effectiveness and recurrent infection burden in a real-world cohort* [Abstract 2713]. 2026 ASH Annual Meeting & Exposition, New Orleans, LA, United States. https://onlineprogram.hematology.org/paper-details.aspx?pid=683451
2. <a id="ref-2"></a>Altman, D. G., & Bland, J. M. (2003). Interaction revisited: The difference between two estimates. *BMJ*, *326*(7382), 219. https://doi.org/10.1136/bmj.326.7382.219
3. <a id="ref-3"></a>Gelman, A., & Stern, H. (2006). The difference between "significant" and "not significant" is not itself statistically significant. *The American Statistician*, *60*(4), 328–331. https://doi.org/10.1198/000313006X152649

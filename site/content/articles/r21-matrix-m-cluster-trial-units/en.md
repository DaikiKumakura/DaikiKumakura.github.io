## Introduction

R21/Matrix-M (R21) is a malaria vaccine recommended by the World Health Organization (WHO) for young children ([1](#ref-1)). Dabira et al. reported a cluster-randomised trial in 54 villages in The Gambia and Burkina Faso that tested "seasonal mass vaccination", in which all residents of a village receive three doses before the transmission season ([1](#ref-1)). According to the abstract, the primary outcome was the proportion of participants with *Plasmodium falciparum* infection detected by quantitative PCR (qPCR) at peak transmission (infection prevalence), and the adjusted odds ratio (aOR) was 0.30 (95% confidence interval 0.20–0.44) in The Gambia and 0.75 (0.58–0.98) in Burkina Faso ([1](#ref-1)). The abstract describes this as a 70% and 25% reduction in the odds of infection.

Two distinctions matter when reading this result. First, villages were randomised, but prevalence was measured in individuals. Residents of the same village share mosquito exposure and access to treatment, so counting people as independent observations makes confidence intervals too narrow. Second, what was measured was infection detectable by qPCR, not clinical malaria with fever leading to a clinic visit. Using only the numbers in the abstract, this note calculates how many independent people the confidence intervals correspond to, how the intervals change when villages are treated as the unit, and how the odds ratio differs from a reduction in prevalence or in disease.

## Scope and sources

I checked the abstract text indexed in PubMed ([1](#ref-1)). The abstract states that the article is open access under CC BY 4.0, but the full text is not deposited in PubMed or Europe PMC and I have not read it, so the number surveyed, the number per village, the intracluster correlation coefficient (ICC), the details of the analysis model, the control-arm prevalence and any clinical malaria results were not checked. The numbers taken from the abstract are the number of villages (30 in The Gambia and 24 in Burkina Faso, allocated 1:1), residents and three-dose recipients in intervention villages (2565 of 4311, 59.5%, in The Gambia; 4072 of 6235, 65.3%, in Burkina Faso), and the aORs with 95% confidence intervals.

All calculations here are derived from the abstract numbers and stated assumptions.

- Standard error from the confidence interval: the standard error of the log odds ratio was obtained as (ln upper − ln lower)/(\(2 \times 1.96\)).
- Equivalent independent sample size: the number of independent people per arm needed to obtain that standard error in a simple two-group comparison without village correlation or covariate adjustment, for an assumed control-arm prevalence \(p_{0}\) of 5–60%. The variance of the log odds ratio was approximated as \(1/(n\,p_{0}(1 - p_{0})) + 1/(n\,p_{1}(1 - p_{1}))\), with \(p_{1}\) obtained from the aOR and \(p_{0}\).
- Design effect: if \(m\) people are surveyed per village and the ICC is \(\rho\), the design effect is \(\mathrm{DE} = 1 + (m - 1)\rho\) and the effective sample size is \((\text{number of villages} \times m)/\mathrm{DE}\). Both \(m\) and \(\rho\) are assumptions.
- Village-level analysis: with villages as the unit of observation, the degrees of freedom are the number of villages minus 2. I calculated the interval obtained by replacing the normal quantile 1.96 with the t quantile while keeping the same standard error.
- From odds ratio to prevalence ratio: for an assumed \(p_{0}\), I obtained \(p_{1}\) and calculated the prevalence ratio and difference.

The calculations are deterministic and use no random numbers.

## How many people the confidence intervals are worth

The standard error of the log odds ratio was 0.201 in The Gambia and 0.134 in Burkina Faso. The intervals are nearly symmetric on the log scale (in The Gambia, 0.405 from the point estimate to the lower limit and 0.383 to the upper limit), so this back-calculation holds within the rounding of the abstract.

Obtaining this standard error from a simple comparison of independent people would need 535 people per arm (The Gambia) and 769 (Burkina Faso) if control-arm prevalence were 20%, and 281 and 484 if it were 40% (horizontal lines in Figure 1). The lower the prevalence, the more people are needed: 2136 and 2705 at 5%. Because the abstract does not give the number surveyed, these numbers cannot be compared with the actual sample. They can, however, be read as the amount of independent information the trial's intervals correspond to.

Village correlation puts a ceiling on this number. However many people are surveyed per village, the effective sample size cannot exceed (number of villages)/\(\rho\). With 15 villages per arm as in The Gambia and \(\rho = 0.05\), the effective sample size never exceeds 300. Conversely, the largest \(\rho\) compatible with the abstract's intervals is 0.028 in The Gambia and 0.016 in Burkina Faso if control prevalence is 20%, and 0.053 and 0.025 if it is 40%. These bounds are meaningful only if the abstract's standard errors come from an analysis that accounted for village correlation. If the analysis ignored correlation, the intervals are too narrow to begin with and the bounds do not hold. The bounds also ignore the reduction in standard error from covariate adjustment of the aOR, so with a correlation-aware analysis the \(\rho\) actually allowed may be somewhat larger.

![For The Gambia and Burkina Faso, the effective sample size per arm (vertical axis, log) against the number surveyed per village (horizontal axis), for ICC 0.01, 0.02, 0.05 and 0.10, with horizontal lines for the independent sample size equivalent to the abstract's confidence interval at control prevalence of 20% and 40%.](shared/r21-matrix-m-cluster-trial-units/figures/figure1.png)

Figure 1. Effective sample size per arm (\(\text{villages} \times \text{persons} / \text{design effect}\)) for an assumed number surveyed per village. Black lines show assumed ICC values (solid 0.01, dashed 0.02, dash-dot 0.05, dotted 0.10). Coloured horizontal lines show the number of independent people per arm needed to obtain, in a simple comparison, the standard error back-calculated from the abstract's 95% confidence interval (blue assumes control prevalence 20%, red 40%; the numbers are given in the legend). The vertical axis is logarithmic.

Table 1 shows how the design effect changes the effective sample size and the width of the confidence interval with 15 villages per arm, as in The Gambia. The interval width scales by \(\sqrt{\mathrm{DE}}\).

Table 1. Design effect (DE), effective sample size and ratio of confidence-interval width to that assuming independence, with 15 villages per arm

| ICC | Persons per village | DE | Effective \(n\) per arm | CI width ratio |
| --- | --- | --- | --- | --- |
| 0.01 | 50 | 1.49 | 503 | 1.22 |
| 0.01 | 100 | 1.99 | 754 | 1.41 |
| 0.05 | 50 | 3.45 | 217 | 1.86 |
| 0.05 | 100 | 5.95 | 252 | 2.44 |
| 0.10 | 100 | 10.9 | 138 | 3.30 |

Note: ICC, intracluster correlation coefficient. The ICC and persons per village are assumptions, not values from the abstract. CI width ratio is \(\sqrt{\mathrm{DE}}\).

If 100 people are surveyed per village and the ICC is 0.05, a survey of 1500 people carries the information of only 252 independent people, and an interval that counts people as independent comes out 2.4 times too narrow. The abstract states that the trial was cluster-randomised; I could not confirm whether the analysis accounted for village correlation. If it did not, the correct interval would be wider by a factor of \(\sqrt{\mathrm{DE}}\) on the log scale. In The Gambia the upper limit stays below 1 only if \(\sqrt{\mathrm{DE}}\) is below about 3.05 (DE below about 9.3). Doubling the interval gives an upper limit of ln \(0.30 + 2 \times 1.96 \times 0.201 \approx -0.42\) on the log scale, an aOR of 0.66, but DE exceeds the threshold with about 170 or more people per village at ICC 0.05, or about 85 or more at ICC 0.10. In Burkina Faso the threshold is \(\sqrt{\mathrm{DE}}\) of about 1.10 (DE about 1.20), exceeded even at ICC 0.01 once more than about 21 people per village are surveyed. Doubling the interval there gives an upper limit of 1.27.

## Analysing at the village level

Even with a person-level model, there are only 24–30 villages. In an analysis that treats village prevalences as observations, the degrees of freedom are 28 (The Gambia) and 22 (Burkina Faso), the 95% quantile moves from 1.96 to 2.048 and 2.074, and the interval widens by 4.5% and 5.8% on the log scale. With the same standard error the intervals become 0.20–0.45 in The Gambia and 0.57–0.99 in Burkina Faso. The change in quantile alone does not alter the conclusion in either country. The effect of having few villages shows up less in the quantile than in the instability of estimating between-village variation. How closely a village-level estimate agreed with the person-level model cannot be told from the abstract.

## Odds ratio and reduction in prevalence

The abstract's "70% and 25% reduction" refers to odds, not prevalence. When prevalence is high, the odds ratio lies further from 1 than the prevalence ratio. Assuming a control prevalence of 20%, the Gambian prevalence ratio is 0.35 (a 65% reduction, a difference of 13.0 percentage points); at 40% it is 0.42 (58%, 23.3 points). In Burkina Faso it is 0.79 at 20% (21%, 4.2 points) and 0.83 at 40% (17%, 6.7 points). Burkina Faso is described as a high-transmission setting, so if control prevalence was high, the reduction in prevalence is smaller than 25%.

The comparison is also a whole-village comparison. About 60% of residents in intervention villages received three doses; the rest were unvaccinated or incompletely vaccinated. If there were no indirect effect (the reduction in infection among the unvaccinated because fewer vaccinated people are infected) and prevalence among the unvaccinated equalled that in control villages, the reduction in prevalence among vaccinated individuals would be the village-wide reduction divided by coverage. In The Gambia this gives 109% at a control prevalence of 20% and 98% at 40%, close to or above 100%. Because a value above 100% is impossible, the Gambian result suggests an indirect effect, higher coverage among survey participants than among all residents, or both. In Burkina Faso the value is 26–32%, consistent with a small individual effect. The abstract's denominator is residents and coverage among prevalence-survey participants was not checked, so this is inference. The approximation also reads a conditional aOR as a marginal prevalence ratio and ignores differences in the age structure of survey participants, so whether the value is too high or too low cannot be determined.

## Infection versus disease

The primary outcome of this trial was infection prevalence by qPCR, and the abstract gives no results on the incidence of clinical malaria. qPCR also detects low-density infections without symptoms. Prevalence at one time point depends both on how often new infections occur and on how long infections last. R21 targets the stage before parasites enter red blood cells, and antibodies against circumsporozoite protein (CSP) on the sporozoite surface correlated with its efficacy ([2](#ref-2)). If it works, it therefore reduces new infections, but it does not necessarily shorten persistent infections acquired before vaccination. In a high-transmission setting with many persistent asymptomatic infections, prevalence at peak includes infections acquired before vaccination, and the reduction in prevalence can look smaller than the reduction in new infections. The Burkina Faso aOR of 0.75 and the abstract's statement that the largest effect was in children younger than 5 years are consistent with this explanation, but the abstract contains no data to test it.

Clinical malaria, on the other hand, is most common when high-density infection occurs in people with little immunity. Infections in older people who have acquired immunity are often asymptomatic, counted in prevalence but not as disease. The effect of the same intervention measured as infection prevalence and as disease incidence can therefore differ with transmission intensity and age structure. A reduction in clinical malaria cannot be estimated from a prevalence odds ratio of 0.30. The abstract concludes that in high-transmission areas the vaccine "could further reduce the malaria burden" ([1](#ref-1)). This infers a reduction in disease from the prevalence results; the abstract did not measure disease.

## Limitations

This note uses only the abstract and has not read the full text, which is described as open access, so it did not check village-level data, number surveyed, ICC or analysis model. The equivalent independent sample size is an approximation for a simple two-group comparison without covariate adjustment and does not include the effect of adjustment on the standard error of the aOR. The upper bounds on compatible ICC assume that the abstract's standard errors come from an analysis that accounted for village correlation. Control prevalence, persons per village and ICC are all assumptions, and the conclusions depend strongly on control prevalence. The individual-level effect rests on the assumption of no indirect effect and on applying the coverage among all residents to survey participants.

## Conclusion

The abstract's confidence intervals correspond, for a control prevalence of 20–40%, to 281–535 independent people per arm in The Gambia and 484–769 in Burkina Faso. With 12–15 villages per arm, village correlation caps this number; if the analysis accounted for that correlation, the compatible ICC is roughly at most 0.016–0.053. Even if it did not, the Gambian upper limit stays below 1 as long as the design effect is below about 9.3 (0.66 with the interval doubled). In Burkina Faso the upper limit exceeds 1 once the design effect exceeds about 1.2 (1.27 with the interval doubled), so that result is sensitive to how village correlation is handled. The 70% and 25% reductions in odds become smaller as reductions in prevalence, possibly 17–21% in high-transmission Burkina Faso. Because the primary outcome is infection, not disease, the size of any reduction in clinical malaria cannot be judged from this trial's abstract.

## Data and code availability

Inputs are numbers from the abstract, written in the code. `calc.py` computes the standard errors, equivalent independent sample sizes, upper bounds on compatible ICC, design effects, t-based intervals and prevalence ratios and writes `results.json`; `figures.py` produces Figure 1. Python 3.12, numpy, scipy and matplotlib were used. The calculations use no random numbers. Code, results and run instructions are in the [companion archive](shared/r21-matrix-m-cluster-trial-units/r21-matrix-m-cluster-trial-units-companion.zip).

## References

1. <a id="ref-1"></a>Dabira, E. D., Natama, H. M., Erhart, A., Bihoun, B., Keita, M. L., Derra, K., Bah, A., Ilboudo, N., Ndiath, M. O., Bonko, M. D. A., Saidy, L., Ilboudo, A. H., Kafando, M. H. O., Jaiteh, F., Bocoum, F. Y., Grietens, K. P., Gibba, B., Kompaore, S. C. B., Hill, A. V. S., . . . D'Alessandro, U. (2026). Seasonal mass vaccination with R21/Matrix-M against malaria in The Gambia and Burkina Faso: An open-label, cluster-randomised, controlled trial. *The Lancet*. Advance online publication. [https://doi.org/10.1016/S0140-6736(26)01562-X](https://doi.org/10.1016/S0140-6736(26)01562-X)
   Abstract read via PubMed (PMID 43057277) on 2026-12-08; full text not read.
2. <a id="ref-2"></a>Datoo, M. S., Dicko, A., Tinto, H., Ouédraogo, J.-B., Hamaluba, M., Olotu, A., Beaumont, E., Ramos Lopez, F., Natama, H. M., Weston, S., Chemba, M., Compaore, Y. D., Issiaka, D., Salou, D., Some, A. M., Omenda, S., Lawrie, A., Bejon, P., Rao, H., . . . Hill, A. V. S. (2024). Safety and efficacy of malaria vaccine candidate R21/Matrix-M in African children: A multicentre, double-blind, randomised, phase 3 trial. *The Lancet*, *403*(10426), 533–544. [https://doi.org/10.1016/S0140-6736(23)02511-4](https://doi.org/10.1016/S0140-6736(23)02511-4)

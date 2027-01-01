## Introduction

After BCMA-directed CAR-T therapy, cytokine release syndrome (CRS) and immune effector cell-associated neurotoxicity syndrome (ICANS) occur, and corticosteroids are the mainstay of their treatment. At the 2026 American Society of Hematology (ASH) Annual Meeting, Varga et al. reported on 417 patients with relapsed or refractory multiple myeloma treated with commercial BCMA CAR-T (230 ide-cel, 187 cilta-cel), relating cumulative corticosteroid exposure within 30 days of infusion to outcomes ([1](#ref-1)). In the 16 patients whose cumulative dose exceeded 200 mg of dexamethasone equivalent, non-relapse mortality (NRM, death from causes other than relapse) was 56% (9/16).

Does this 56% show harm from giving more steroids? Or does it reflect that patients with more severe toxicity received more steroids and died of that same toxicity? The abstract's authors do not interpret it as a direct harm of steroids: they state that poor outcomes were largely attributed to "adverse baseline disease features", that high-dose steroids are a "surrogate marker for high-risk disease biology", and that, on multivariable analysis, the high-dose group was not independently associated with mortality ([1](#ref-1)). The confounding the authors invoke is baseline disease features. Distinct from that, this analysis concerns confounding arising because post-infusion toxicity determines both steroid dose and death. I checked the consistency of the abstract's numbers, used a simple simulation to show what happens when a treatment lies downstream of toxicity, and examined how far the abstract's multivariable analysis answers the question.

## Scope and sources

The subject is the text of ASH 2026 abstract 2278, read in the original on the ASH online program ([1](#ref-1)). It is a two-centre retrospective study that divides patients into no steroid exposure (263) and steroid exposure (154), and splits the exposed group by cumulative dose into low (<60 mg, 106), intermediate (61–200 mg, 32; the treatment of 60–61 mg follows the abstract's categories) and high (>200 mg, 16). I did not see the full paper, patient-level data or details of the Cox models. In particular, the abstract does not say whether steroid dose was treated as a variable fixed at infusion or as a time-varying variable.

I made two calculations.

- Arithmetic checks: integer counts were reconstructed from the abstract's percentages and denominators and compared with the printed counts. A p-value was back-calculated from the 95% confidence interval of the hazard ratio by the Wald method on the log scale.
- Simulation: a hypothetical population in which toxicity severity determines both steroid dose and death, and steroids themselves have no effect, to see how the apparent effect of the high-dose group changes under different adjustments.

## Checking the abstract's numbers

The totals were consistent (417 for ide-cel plus cilta-cel, 417 for unexposed plus exposed, 154 across the three dose groups). Percentages for response, infection and toxicity in the high-dose group could each be mapped back to a unique integer count (for example, grade ≥3 ICANS 50% is 8/16 and IEC-HS 31.3% is 5/16 in the high-dose group). Non-relapse mortality of 12.4% (\(n = 19\)) in the whole exposed group is \(19/154 = 12.3\%\), a gap within rounding. The following four items, however, do not agree with each other. All values below are as printed.

Table 1. Inconsistencies in abstract 2278

| Item | Printed value | Check |
| --- | --- | --- |
| Non-relapse mortality, no steroids | 5.5% (\(n = 5\)), denominator 263 | 5/263 is 1.9%; 5.5% corresponds to about 14 patients |
| Deaths in the high-dose group | 11 of 16 died, 2 from myeloma progression | Listed non-progression causes total 10 (3 infection, 3 high-grade ICANS, 1 IEC-HS, 1 high-grade CRS, 1 NINT, 1 cardiac), 12 in all; this also disagrees with 9 non-relapse deaths |
| Infection-related death, high-dose group | 12.5% | 12.5% is 2/16; three infection deaths are listed, which is 18.8% |
| High-dose group in the multivariable OS model | HR 1.86, 95% CI 0.83–4.15, \(p = 0.098\) | \(p\) back-calculated from the CI is 0.131; \(p = 0.098\) would correspond to a CI of about 0.89–3.88 |

NINT in the table is kept as the abstract's abbreviation. The 5.5% in the no-steroid group matches no integer count out of 263 (14 gives 5.3%, 15 gives 5.7%). It could exceed the crude proportion of 1.9% if it is a cumulative incidence that accounts for censoring, but the abstract does not state the estimator. The 56% in the high-dose group matches 9/16 (56.25%), with an exact 95% confidence interval of 29.9–80.2%. The hazard ratio point estimate of 1.86 matches the geometric mean of the confidence limits (1.856), so the discrepancy lies in either the p-value or the interval. Either way, the result does not reach the 5% significance level. Separately, the printed \(p = 0.61\) for infection by day 100 in exposed versus unexposed patients (46.8% vs 43.3%, reconstructed as 72/154 vs 114/263) matches neither the chi-square test (0.499), the Yates-corrected test (0.566) nor Fisher's exact test (0.541). A different test, such as a comparison of cumulative incidence, may have been used.

## Toxicity determines both steroid dose and death

Steroids are given after toxicity appears. The more severe and prolonged the toxicity, the larger the cumulative dose, and the same toxicity raises the risk of death. In this structure, cumulative dose and death are associated even if steroids have no effect. The treatment lies downstream of a cause of the outcome rather than being a cause itself; this is confounding by indication. If toxicity is part of the process leading to death, it can also be read as reverse causation: patients heading towards death receive more steroids.

### Simulation set-up

As an illustrative example not fitted to patient data, I generated a population of 400,000 (random seed 20261206).

- Baseline risk $X \sim N(0,1)$ (standing in for extramedullary disease and ferritin; observed).
- Early toxicity severity $T = 0.7X + \varepsilon$, $\varepsilon \sim N(0,1)$ (an unobserved continuous quantity).
- The quantity driving steroid use, $D = T + 0.5u$, $u \sim N(0,1)$. Patients were split into four groups by quantiles of $D$ in the abstract's proportions (263:106:32:16).
- A coarse toxicity indicator: the top 20% of $T$ is observed as "ICANS grade ≥2".
- Probability of non-relapse death: $\mathrm{logit}\,p = -5.0 + 2.0T + 0.5X + \beta\,\mathrm{HD}$, with $\beta = 0$ (no steroid effect) or $\beta = \log 2$ (high dose doubles the odds of death).

The coefficients were chosen so that, with no effect, non-relapse mortality in the high-dose group was close to the abstract's 56%. The high-dose effect was expressed as the odds ratio from logistic regression comparing the high-dose group with all others (a different measure from the abstract's Cox hazard ratio). I also repeated a 417-patient study 2,000 times to obtain the adjusted estimates and the proportion with \(p < 0.05\). Replicates in which estimation failed with an error, for example because of complete separation, were excluded (1,975 remained with no effect and 1,973 with odds ratio 2).

### Results

With zero steroid effect, non-relapse mortality still rose with dose: 0.6% with no steroids, 7.2% at low dose, 25.4% at intermediate dose and 57.4% at high dose (Figure 1A). The high-dose odds ratio was 29.61 unadjusted, 13.69 adjusted for baseline risk, 4.37 after also adjusting for the coarse toxicity indicator, and 0.99 only when adjusted for the true toxicity severity $T$ (Figure 1B). Baseline factors alone cannot remove the confounding. Steroid use was driven by post-infusion toxicity, and an indicator that merely splits it in two leaves substantial residual confounding.

With a true odds ratio of 2, the estimate adjusted for $T$ was 1.97, recovering the true value. In 417-patient studies, however, the median $T$-adjusted estimate was 1.99 but only 13.2% reached \(p < 0.05\). With no effect, the $T$-adjusted analysis gave a median estimate of 1.03 and \(p < 0.05\) in 5.6%, close to the nominal 5%. Adjusted for the coarse toxicity indicator, 69.1% gave \(p < 0.05\) even with no effect, with a median odds ratio of 4.77 across the 2,000 studies of 417 patients (distinct from the large-sample 4.37).

![A shows non-relapse mortality by steroid dose group in the simulation with zero steroid effect, together with the abstract's high-dose 9/16 and its exact 95% confidence interval. B shows the large-sample odds ratio for the high-dose group under each adjustment set on a log axis, with filled circles for no true effect and open squares for a true odds ratio of 2.](shared/steroid-dose-car-t-reverse-causation/figures/figure1.png)

Figure 1. A hypothetical population (400,000) in which toxicity determines both steroid dose and death. HD, high dose; OR, odds ratio; CI, confidence interval; dex-equivalent, dexamethasone equivalent. A: non-relapse mortality with zero steroid effect (bars) and the 9/16 in the high-dose group of abstract 2278 (filled circle and vertical line). B: odds ratio for the high-dose group versus all others. From left: unadjusted, adjusted for baseline risk, additionally adjusted for the coarse toxicity indicator, and adjusted for true toxicity severity instead. Horizontal lines mark odds ratios of 1 (solid) and 2 (dotted).

## What the abstract's multivariable analysis answered

The abstract's multivariable overall survival (OS) analysis adjusted for extramedullary disease, baseline ferritin and ICANS grade ≥2, and reported a hazard ratio of 1.86 (95% CI 0.83–4.15) for the high-dose group ([1](#ref-1)). Including ICANS makes sense as a response to confounding by indication, because it adjusts for the toxicity that drove steroid use.

What this result supports, however, is limited in both directions. First, ICANS grade ≥2 is a binary and coarse stand-in for toxicity severity, and CRS and IEC-HS were not in the OS adjustment. In the simulation, the odds ratio exceeded 4 after coarse adjustment despite no steroid effect. The abstract's 1.86 may also contain residual confounding. Second, the high-dose group had 16 patients and the upper confidence limit was 4.15. In the simulation, even with toxicity measured perfectly, a true odds ratio of 2 was detected in only 13.2% of 417-patient studies. A non-significant result does not prove the absence of harm. The abstract's "not independently associated" leaves open both the possibility that steroids are harmful and the possibility that they are not.

The handling of time can introduce another bias. To be in the high-dose group, a patient must live long enough to accumulate more than 200 mg within 30 days. Patients who die early are classified at lower doses, which creates an immortal time bias that makes the higher-dose groups look better. Conversely, patients who survive with prolonged toxicity accumulate more steroid, which pushes the association between dose and death upwards. Which effect dominates can only be judged by an analysis that updates dose over time after infusion (a time-varying covariate, or an analysis from a fixed landmark time), and the abstract does not describe this. For the same reason, the protective progression-free survival (PFS) result for the low-dose group (HR 0.77) needs the exposure definition checked before it is read as a steroid effect.

## Limitations

This analysis used only summary values from the abstract, with no patient-level data and no Cox model. The inconsistencies in Table 1 may be typographical errors in the abstract, and which values are correct cannot be determined. The simulation is a hypothetical example to show structure; the coefficients were chosen for illustration and are not fitted to actual rates of toxicity or death after BCMA CAR-T. Death in the simulation is a binary outcome over a fixed period, without censoring, competing deaths from relapse or time-varying exposure. Any effect of steroids in relieving toxicity itself is not included.

## Conclusion

The 56% non-relapse mortality in the high-dose group of abstract 2278 (9/16, 95% CI 29.9–80.2%) cannot be distinguished from an effect of steroid dose. In a hypothetical population where toxicity severity determines both steroid dose and death, high-dose non-relapse mortality reached 57.4% with zero steroid effect, and an apparent odds ratio of 4.37 (large sample) remained after adjusting for baseline risk and a coarse toxicity indicator. The authors invoked confounding by baseline disease features, but in this hypothetical population adjustment for baseline factors alone did not remove the confounding by post-infusion toxicity. The abstract's multivariable hazard ratio of 1.86 (as printed, \(p = 0.098\); back-calculated from the CI, \(p = 0.131\)) shows neither the absence nor the presence of harm. As printed, the abstract contains values that do not reconcile: the count and percentage of non-relapse deaths in the no-steroid group, the breakdown and total of deaths in the high-dose group, the infection-death percentage, and the p-value and confidence interval of the hazard ratio.

## Data and code availability

Inputs are numbers from the abstract, written in the code. `check.py` performs the arithmetic checks and writes `check.json`, `sim.py` runs the simulation and writes `sim.json`, and `figures.py` draws Figure 1. Python 3.12, numpy, scipy, statsmodels and matplotlib were used. The random seed is 20261206. The code, results and instructions are in the [companion archive](shared/steroid-dose-car-t-reverse-causation/steroid-dose-car-t-reverse-causation-companion.zip).

## References

1. <a id="ref-1"></a>Varga C, Robinson M, Bhutani M, Ferreri CJ, Paul B, Kale B, et al. Dose-dependent impact of early corticosteroid administration on outcomes and toxicities following BCMA CAR-T therapy in multiple myeloma [Abstract 2278]. 2026 ASH Annual Meeting; 2026 Dec 12 [cited 2026 Dec 6]. Available from: https://onlineprogram.hematology.org/paper-details.aspx?pid=684234

## Introduction

For colorectal cancer, it has been reported that people at higher genetic risk benefit more from a healthier lifestyle. An analysis of the Prostate, Lung, Colorectal, and Ovarian (PLCO) Cancer Screening Trial published in *Cancer* in 2026 found a "significant additive interaction" between a polygenic risk score (PRS) and lifestyle–dietary scores, and concluded that people with elevated genetic risk may benefit most from lifestyle interventions ([1](#ref-1)). A post on X introducing the paper quoted the paper's conclusion that a significant additive interaction, but no multiplicative interaction, was observed ([2](#ref-2)). This multiplicative-interaction result is not stated in the abstract, and this article relies on the quotation in the post.

What does the combination of an additive interaction without a multiplicative interaction mean? Using the effect sizes in the abstract, I calculated how much additive interaction appears when the PRS and lifestyle act on the hazard independently and multiplicatively (that is, with no multiplicative interaction).

## Scope and sources

The subject is the paper by Huang et al. ([1](#ref-1)), of which I read only the abstract. The full text was not accessible, and I did not check how the PRS was constructed, how the scores were categorized, or the categories and measures (such as the RERI) used in the interaction analysis. According to the abstract, the cohort comprised 59,280 participants of European ancestry in the PLCO trial, of whom 1,052 developed colorectal cancer during a median follow-up of 18 years. The hazard ratio per standard deviation was 1.51 (95% confidence interval 1.42–1.61) for the PRS and 0.81 (0.76–0.86) for the environmental score (E-score; higher is healthier). The abstract states "per standard deviation" only for the PRS and does not give the unit of the E-score's 0.81; I assumed it is also per standard deviation. Additive interactions were reported between the PRS and the E-score (\(p = 0.025\)) and between the PRS and the 2018 World Cancer Research Fund/American Institute for Cancer Research (WCRF/AICR) score (\(p = 0.015\)) ([1](#ref-1)).

## Interaction on two scales

Consider two factors A and B, and let $\mathrm{HR}_{10}$ (A only), $\mathrm{HR}_{01}$ (B only) and $\mathrm{HR}_{11}$ (both) be relative risks (here, hazard ratios) against people with neither. Multiplicative interaction is interaction on the ratio scale and is assessed by whether the following departs from 1 ([3](#ref-3)).

$$
\frac{\mathrm{HR}_{11}}{\mathrm{HR}_{10}\,\mathrm{HR}_{01}} \tag{1}
$$

Additive interaction is interaction on the risk-difference scale and, with relative risks, is assessed by the relative excess risk due to interaction (RERI) ([3](#ref-3)).

$$
\mathrm{RERI} = \mathrm{HR}_{11} - \mathrm{HR}_{10} - \mathrm{HR}_{01} + 1 \tag{2}
$$

When Equation (1) equals 1, $\mathrm{HR}_{11} = \mathrm{HR}_{10}\mathrm{HR}_{01}$, so Equation (2) becomes $(\mathrm{HR}_{10} - 1)(\mathrm{HR}_{01} - 1)$. If both factors raise risk, this is always positive. Below, an unhealthy lifestyle (a low E-score) is treated as the exposure, so that it raises risk in the same direction as the PRS. Without multiplicative interaction, additive interaction is not zero but positive.

## Values expected under a multiplicative model

### Methods

The PRS and E-score were independent standard normal variables, and the 18-year cumulative risk was $1 - \exp\{-H_0 \exp(\beta_P P + \beta_E E)\}$. Here $\beta_P = \log 1.51$ and $\beta_E = \log 0.81$ are the hazard ratios in the abstract, and there is no interaction term. $H_0$ was set so that the overall risk matched the abstract's 1,052/59,280 (1.77%). This 1.77% is a crude cumulative proportion over a median follow-up of 18 years and was used as an approximation of the 18-year cumulative risk. For four groups formed from the bottom and top thirds of the PRS and the top third (healthy) and bottom third (unhealthy) of the E-score, I obtained the risk and the hazard ratio against the reference group (low PRS, healthy) by numerical integration.

Next, I generated 400 cohorts of 59,280 people from the same model (random seed 20261210). Binary exposures were the top third of the PRS and the bottom third of the E-score, and 18-year incidence was analysed by logistic regression with an interaction term. Because incidence is low (about 1.8%), odds ratios approximate hazard ratios. With this binary split, the reference group includes the middle third, so the reference differs from that of the four groups formed by the extreme thirds. The RERI expected from the same model with this split is 0.38. The RERI was calculated from odds ratios and tested by the delta method, and a positive RERI with two-sided \(p < 0.05\) counted as detection of additive interaction. Multiplicative interaction was tested by the Wald test of the interaction term. The significance level was two-sided 5%.

### Results

The 18-year risk in the four groups was 0.83% for low PRS and healthy, 1.32% for low PRS and unhealthy, 2.05% for high PRS and healthy, and 3.23% for high PRS and unhealthy (Figure 1A). The increase in risk from an unhealthy lifestyle was 0.49 percentage points in the low-PRS group and 1.18 percentage points in the high-PRS group, 2.4 times larger in the high-PRS group. Hazard ratios against the reference group were 1.59, 2.47 and 3.92; the value of Equation (1) was 1.00, and the RERI of Equation (2) was 0.86. Although there is no interaction term, interaction appears clearly on the risk-difference scale.

In the 400 simulated cohorts, the mean number of cases was 1,051, almost identical to the abstract's 1,052. The median RERI was 0.39 (2.5th–97.5th percentiles −0.09 to 0.90), almost identical to the expected value of 0.38 for this split. The RERI was positive and significant in 36.0% of cohorts, and multiplicative interaction was significant in 4.5% (Figure 1B). The latter matches the 5% significance level, as expected from a model without multiplicative interaction.

![A: expected 18-year colorectal cancer risk in four groups formed by the bottom and top thirds of the PRS and healthy or unhealthy lifestyle. B: proportion of 400 cohorts generated from a multiplicative model without interaction in which additive and multiplicative interactions were significant.](shared/prs-lifestyle-additive-interaction/figures/figure1.png)

Figure 1. Expected colorectal cancer risk and the proportion of cohorts detecting interaction when the PRS and lifestyle change the hazard independently and multiplicatively. A: 18-year risk calculated from the abstract's hazard ratios (1.51 per standard deviation of PRS; 0.81 for the E-score, assumed to be per standard deviation) and an overall incidence of 1.77%. CRC, colorectal cancer. B: in 400 cohorts of 59,280 people, with the top third of the PRS and the bottom third of the E-score as binary exposures, the proportion in which the RERI was positive with \(p < 0.05\) and in which multiplicative interaction had \(p < 0.05\). The dotted line marks 5%.

## Discussion

The combination reported for the paper, an additive interaction without a multiplicative interaction ([1](#ref-1), [2](#ref-2)), is consistent with the result expected when the PRS and lifestyle change the hazard independently and multiplicatively. In my calculation, the RERI was positive at 0.86 even in a model without interaction, and with the split used here the probability of a significant additive interaction in cohorts of the same size was 36%. A significant additive interaction alone is therefore not evidence of a biological synergy between genes and lifestyle. Conversely, the absence of a significant multiplicative interaction does not prove that there is none; it may reflect limited power.

The paper's conclusion that people at higher genetic risk benefit more from improving their lifestyle is, on the absolute-risk scale, in the right direction. But it may be explained as an arithmetic consequence of the higher baseline risk of people with a high PRS: the same relative reduction gives a larger absolute reduction. Whether the relative effect of changing lifestyle differs by PRS should be assessed by multiplicative interaction, and according to the paper's conclusion quoted in the post, no significant multiplicative interaction was reported ([2](#ref-2)).

In public health decisions, differences in absolute risk matter. If an intervention is to be targeted, the larger number of cases prevented per person among those with a high PRS is useful information. Its basis, however, is the main effects of the PRS and lifestyle and the baseline risk, not a test of interaction.

## Limitations

I read only the abstract, confirmed the multiplicative-interaction result only through the quotation in the post, and did not check the categories used in the interaction analysis, the RERI values or the adjusted covariates. If the paper's RERI differs greatly from the value expected here, this interpretation does not apply. The calculations assume that the PRS and E-score are independent normal variables, that hazard ratios are constant over follow-up, and that there are no competing risks or age differences. If the E-score hazard ratio of 0.81 is not per standard deviation, the numbers shown would change. The simulated cohorts used logistic rather than Cox regression, and the exposure categories were chosen for this article and may differ from those in the paper.

## Conclusion

The reported result for colorectal cancer, an additive interaction between the PRS and lifestyle without a multiplicative interaction, is consistent with what is expected when the two factors change risk independently and multiplicatively. With the abstract's effect sizes, the RERI was 0.86 in a model without interaction, and with the split used here an additive interaction was significant in 36% of cohorts of the same size. The larger absolute risk reduction from a healthier lifestyle among people at high genetic risk can be explained by differences in baseline risk without assuming synergy.

## Data and code availability

Inputs are values from the abstract and are written in the code. `expected.py` calculates the expected risks in the four groups and the interaction measures and writes `expected.json`; `power_sim.py` calculates the proportion of simulated cohorts detecting interaction and writes `power_sim.json`; `figures.py` produces Figure 1. I used Python 3.12 with numpy, scipy, statsmodels and matplotlib. The random seed is 20261210. The code, results and run instructions are in the [companion archive](shared/prs-lifestyle-additive-interaction/prs-lifestyle-additive-interaction-companion.zip).

## References

1. <a id="ref-1"></a>Huang, W.-Y., Malcomson, F. C., Landy, R., Hickey, T. P., Wright, P., Wang, D., Shi, J., Machiela, M. J., Freedman, N. D., Wang, L., Katki, H. A., Shams-White, M. M., Reedy, J., Loftfield, E., & Berndt, S. I. (2026). Relationship between polygenic risk score, lifestyle–dietary patterns, and colorectal cancer risk. *Cancer*, *132*(23), Article e70670. https://doi.org/10.1002/cncr.70670 (abstract only)
2. <a id="ref-2"></a>Topol, E. [@EricTopol]. (2026, December 8). *The value of a polygenic risk score for colon cancer* [Post]. X. https://x.com/EricTopol/status/2129966990618169801
3. <a id="ref-3"></a>Knol, M. J., & VanderWeele, T. J. (2012). Recommendations for presenting analyses of effect modification and interaction. *International Journal of Epidemiology*, *41*(2), 514–520. https://doi.org/10.1093/ije/dyr218

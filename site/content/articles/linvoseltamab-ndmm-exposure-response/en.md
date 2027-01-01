## Introduction

Linvoseltamab is a bispecific antibody that binds B-cell maturation antigen (BCMA) and CD3, part of the T-cell receptor complex, and is approved at a dose of 200 mg for relapsed or refractory multiple myeloma ([1](#ref-1)). The phase 1/2 LINKER-MM4 study is examining three doses, 50, 100 and 200 mg after step-up dosing, in untreated newly diagnosed myeloma. At the 2026 American Society of Hematology (ASH) Annual Meeting, Matzuka et al. reported the population pharmacokinetic/pharmacodynamic (PK/PD) and exposure–response analyses of the phase 1 part of this study and concluded that they support selecting 200 mg in newly diagnosed myeloma as well ([2](#ref-2)).

The abstract gives three pieces of evidence. First, the model-predicted median free concentration at the end of infusion of the first full dose was about 3.5 times higher with 200 mg than with 50 mg (0.0431 vs 0.01241 mg/L). Second, at both doses, responders had higher free concentrations than nonresponders. Third, the response rate was 85.7% with 200 mg and 70.0% with 50 mg ([2](#ref-2)).

Using only the numbers in the abstract, I checked what each piece of evidence supports. In particular, I examined whether the concentration difference between responders and nonresponders within the same dose is a reason to raise the dose.

## Scope and sources

The subject is the text of ASH 2026 abstract 3925 ([2](#ref-2)). According to the abstract, PK samples came from 45 patients (50 mg, 20; 100 mg, 4; 200 mg, 21), and the exposure–response analysis included the 41 patients at 50 and 200 mg. Free concentrations were predicted with a semi-mechanistic population PK/PD model including myeloma type and baseline soluble BCMA (sBCMA) and free light chain concentrations. The abstract does not state how doses were assigned, the covariates of the exposure–response model, or the time point of response assessment.

I made three calculations.

- Comparison of response rates: response counts were derived from the abstract's percentages and sample sizes (200 mg, 18/21; 50 mg, 14/20). I calculated Clopper–Pearson exact 95% confidence intervals, the Newcombe 95% confidence interval for the difference, Fisher's exact test, and the power if the observed rates were the true rates (20,000 simulations, one-sided 5%).
- Concentration ratios: ratios between the medians in the abstract.
- An illustrative simulation: what a within-dose concentration difference means when the amount of target "sink" that captures the drug differs between patients (methods in the corresponding section).

## Concentration differences within the same dose

The abstract gives median (5th–95th percentile) free concentrations of 0.0608 (0.0026–16.7) mg/L in responders and 0.00758 (0.00438–0.499) mg/L in nonresponders at 200 mg, and 0.122 (0.0149–2.46) mg/L in responders and 0.00713 (0.00166–0.0316) mg/L in nonresponders at 50 mg ([2](#ref-2)). The abstract describes these as values obtained "in population simulations", and it is unclear whether they summarize individual predictions for the 41 patients or simulated distributions. The ratio of medians between responders and nonresponders within the same dose was 8.0 at 200 mg and 17.1 at 50 mg, larger than the difference between doses (3.5 in a typical patient). The median in 50-mg responders was 2.0 times that in 200-mg responders. The ratio of the medians in nonresponders at 200 and 50 mg was 1.06 (left panel of Figure 1).

Most of the variation in concentration comes from differences between patients rather than from dose. The abstract's model includes baseline sBCMA and free light chain concentrations in the PK/PD model that predicts free concentrations ([2](#ref-2)); that is, it assumes that the amount of target affects the free concentration. If the amount of target reflects tumour burden, patients with a higher tumour burden have lower free concentrations, and patients with a higher tumour burden may also be less likely to respond. If both hold, responders show higher free concentrations within the same dose even if response does not depend on concentration.

### An illustrative simulation

To show how large this effect can be, I built an illustrative example that is not fitted to patient data. Total concentrations at the end of infusion were 12 at 50 mg and 42 at 200 mg (ratio 3.5). The amount of target sink $S$ was log-normal with median 580 and standard deviation of the log 1.6, and the free concentration followed from equilibrium binding with dissociation constant $K=0.6$ (arbitrary units).

$$
C_{\mathrm{free}}=\tfrac{1}{2}\left\{(C-S-K)+\sqrt{(C-S-K)^2+4KC}\right\} \tag{1}
$$

Response probability was set in two ways. In scenario A, response depends only on the amount of sink (a proxy for tumour burden), and free concentration has no effect on response ($\mathrm{logit}\,p = 1.19 - 1.5z$, where $z$ is the standardized $\log S$). In scenario B, response depends only on free concentration ($\mathrm{logit}\,p = 5.71 + 1.02\log C_{\mathrm{free}}$). Each scenario had 200,000 patients (random seed 20261206). Parameters were chosen so that the typical ratio of free concentrations between doses was close to the abstract's 3.5 (3.7 in the calculation) and, in scenario B, the response rates matched the abstract's 70.0% and 85.7%.

Table 1. Response rates and ratios of median free concentrations in the illustrative simulation

| Scenario | Dose | ORR | Median free concentration, responders / nonresponders |
| --- | --- | --- | --- |
| A: burden only | 50 mg | 70.2% | 5.7 |
| A: burden only | 200 mg | 70.1% | 6.2 |
| B: free drug only | 50 mg | 69.9% | 6.2 |
| B: free drug only | 200 mg | 85.7% | 8.0 |

Note: arbitrary units. ORR, objective response rate.

In scenario A, moving to 200 mg does not change the response rate, yet the within-dose concentration ratio between responders and nonresponders was 5.7–6.2, not much different from 6.2–8.0 in scenario B (Table 1, Figure 1). The size of the ratio in scenario A is set by the spread of the sink (log standard deviation 1.6) and the size of the tumour-burden effect (coefficient 1.5); with the values chosen here it does not reach the abstract's 17.1-fold at 50 mg. What it shows is that a several-fold difference can arise even if response does not depend on concentration. A within-dose concentration difference cannot distinguish a scenario in which higher concentrations lead to response from one in which patients with low tumour burden respond and simply have higher concentrations.

![Left: medians and 5th–95th percentiles of free concentrations in the abstract. Centre and right: illustrative scenarios A and B. Each shows responders (filled circles) and nonresponders (open squares) at 50 and 200 mg on a log axis.](shared/linvoseltamab-ndmm-exposure-response/figures/figure1.png)

Figure 1. Median (markers) and 5th–95th percentile (vertical lines) of free concentration at the end of infusion. Left: model-predicted values in abstract 3925 (mg/L). Centre: scenario A (response depends only on tumour burden). Right: scenario B (response depends only on free concentration). Centre and right are in arbitrary units. Filled circles, responders; open squares, nonresponders.

## Difference in response rates between doses

The direct evidence for the effect of raising the dose is the comparison between dose groups. The response rate was 18/21 with 200 mg (85.7%, 95% confidence interval 63.7–97.0%) and 14/20 with 50 mg (70.0%, 45.7–88.1%). The difference was 15.7 percentage points (95% confidence interval −9.8 to 39.5 points), and Fisher's exact test gave a two-sided \(p\) of 0.28. Even if the observed rates were the true rates, a one-sided 5% test would detect the difference with these sample sizes with probability 21%. By normal approximation, 80% power with a two-sided 5% test would require about 106 patients per group (about 83 with a one-sided 5% test).

The abstract's numbers contain one inconsistency. The 200-mg group in the exposure–response analysis had 16 responders and 5 nonresponders, which corresponds to a response rate of 76.2% (16/21) and does not match the abstract's 85.7% (18/21). The 50-mg group had 14 and 6, consistent with 70.0%. The data cut-off, definition or time point of response in the exposure–response analysis may differ from the response rate tabulation, but the abstract does not allow this to be checked. Recalculating with the exposure–response counts (16/21) gives a difference of 6.2 percentage points (95% confidence interval −20.1 to 31.7 points) and a two-sided Fisher \(p\) of 0.73, which does not change the conclusion.

The abstract predicts 1-year biochemical progression-free survival of 78.9% with 200 mg and 72.3% with 50 mg ([2](#ref-2)). If this prediction rests on a model estimated from within-dose relationships between exposure and response, it inherits the confounding described above. The abstract does not state whether the exposure–response model was adjusted for sBCMA or free light chains.

## Discussion

Of the abstract's three pieces of evidence, the within-dose concentration difference gives almost no information for dose selection. The concentration difference exceeded the dose difference, and 50-mg responders had higher concentrations than 200-mg responders. As the illustrative example shows, if tumour burden affects both free concentration and response, the same pattern arises even if response does not depend on concentration. This property can affect exposure–response analyses of any antibody whose target captures the drug.

The between-dose comparison is less prone to confounding, but with 41 patients the 15.7-point difference in response rate could not be distinguished from chance. The abstract also does not say whether dose groups were randomized or enrolled sequentially. If sequential, differences between patients by time of enrolment are mixed into the difference.

None of this means that 200 mg is the wrong choice. 200 mg is the dose approved in relapsed or refractory myeloma ([1](#ref-1)), and the abstract also cites a previous report of manageable safety ([2](#ref-2)). What can be said is that the exposure–response numbers in the abstract alone do not support that 200 mg raises the response rate over 50 mg. Distinguishing the two would require a larger between-dose comparison or exposure–response analyses stratified by tumour burden (sBCMA or free light chains).

## Limitations

I used only summary values in the abstract, without individual patient data or the model. The concentrations in the abstract are model predictions, not measurements. Response counts were back-calculated from percentages and sample sizes. The illustrative simulation shows that confounding can arise; it is not fitted to reproduce the PK of linvoseltamab or the biology of myeloma. The dissociation constant, sink distribution and response probability equations are values chosen for illustration.

## Conclusion

In abstract 3925, the within-dose difference in free concentration between responders and nonresponders (8–17-fold) was larger than the difference due to dose (3.5-fold) and cannot be distinguished from confounding by tumour burden. The same pattern arose in an illustrative example in which response does not depend on concentration. Response rates between doses were 18/21 versus 14/20, and the 95% confidence interval of the 15.7-point difference was −9.8 to 39.5 points. The abstract's numbers do not show that 200 mg raises the response rate over 50 mg in newly diagnosed myeloma. The choice of 200 mg depends on information other than exposure–response.

## Data and code availability

All inputs are numbers from the abstract and are written in the code. `stats.py` computes the intervals, test and power for response rates and writes `stats.json`; `sink_sim.py` computes the illustrative simulation and writes `sink_sim.json`; `figures.py` produces Figure 1. I used Python 3.12 with numpy, scipy and matplotlib. The random seed is 20261206. The code, results and run instructions are in the [companion archive](shared/linvoseltamab-ndmm-exposure-response/linvoseltamab-ndmm-exposure-response-companion.zip).

## References

1. <a id="ref-1"></a>Regeneron Pharmaceuticals, Inc. (2025, July). *LYNOZYFIC (linvoseltamab-gcpt) injection, for intravenous use* [Package insert]. DailyMed. [https://dailymed.nlm.nih.gov/dailymed/drugInfo.cfm?setid=e9fd0739-1b3f-4b8b-824a-1f0a902384d3](https://dailymed.nlm.nih.gov/dailymed/drugInfo.cfm?setid=e9fd0739-1b3f-4b8b-824a-1f0a902384d3) [Cited 2026 Dec 6.]
2. <a id="ref-2"></a>Matzuka, B., Hazra, A., Orlowski, R., Ferreri, C. J., Boyapati, A., Quatela, S., et al. (2026, December 13). *Model-informed dose selection for linvoseltamab in newly diagnosed multiple myeloma using population pharmacokinetics and exposure–response analyses* [Abstract 3925; Conference presentation]. 2026 ASH Annual Meeting. [https://onlineprogram.hematology.org/paper-details.aspx?pid=684531](https://onlineprogram.hematology.org/paper-details.aspx?pid=684531) [Cited 2026 Dec 6.]

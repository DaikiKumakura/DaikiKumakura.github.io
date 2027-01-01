## Introduction

Mosunetuzumab is a bispecific antibody that binds CD20 and CD3. In the United States its intravenous formulation is approved for relapsed or refractory follicular lymphoma after two or more lines of systemic therapy. The approved regimen uses 21-day cycles: 1, 2 and 60 mg on Days 1, 8 and 15 of Cycle 1, 60 mg on Day 1 of Cycle 2, and 30 mg from Cycle 3 onward, for 8 cycles, or up to 17 cycles after a partial response or stable disease ([1](#ref-1)).

At the 2026 American Society of Hematology (ASH) Annual Meeting, Di et al. reported an interim analysis of 10 patients with untreated, low-tumor-burden indolent B-cell lymphoma who received a total of only 5 mg ([2](#ref-2)). Dosing was intravenous: 1 mg on Day 1, 2 mg on Day 8, 1 mg on Day 15 and 1 mg on Day 21. The abstract reported an overall response rate of 50%, a complete response rate of 30%, blood B-cell aplasia in every patient and no serious adverse events, and concluded that the ultra-low dose "appears to achieve durable B-cell aplasia and responses".

The question here is how much lower the exposure behind these 10 results was than that of the approved regimen, and what the results can say about the relationship between dose and effect. An earlier article, "[Reimplementing a published mosunetuzumab population PK model](mosunetuzumab-public-pk-en.html)", used the same published model to examine how changes to the first dose or interval of the approved step-up regimen alter exposure, and the limits of extrapolating from receptor occupancy to cytokine release syndrome (CRS). This article applies that model to a different regimen that was actually given to patients, and sets the observed results of the 10 patients beside the exposure.

## Scope and sources

The source is the text of ASH 2026 Abstract 3544, which I read in the ASH online program ([2](#ref-2)). According to the abstract, patients had untreated follicular lymphoma (7 patients) or marginal zone lymphoma (3 patients) with low tumor burden by GELF criteria, and the primary endpoint was best overall response by PET and CT at week 13 per the Lugano criteria. In a two-stage design, the remaining 10 patients would be enrolled if at least 4 of the first 10 responded; this was the prespecified interim analysis. All patients were judged low tumor burden by GELF criteria at enrollment, but a retrospective radiology review during data analysis found that 1 patient had three lesions of at least 3 cm (high tumor burden). After a median follow-up of 11.4 months, 12-month progression-free survival (PFS) was 100%. Two patients (20%) received additional therapy after completing the trial (rituximab in 1, bendamustine and rituximab in 1) because of physician or patient preference; 1 of them met GELF criteria based on symptoms when treatment started outside the trial, and neither had radiographic progression ([2](#ref-2)). The abstract does not give individual responses, B-cell counts or PK measurements.

Two calculations were made.

- Clopper–Pearson exact 95% confidence intervals for the proportions in the abstract.
- An exposure comparison: the population PK model of Bender et al. (a two-compartment model whose clearance declines over time), implemented with the final estimates in the supplement of Li et al. ([3](#ref-3), [4](#ref-4)), was used to compute concentration–time profiles for the ultra-low-dose and approved regimens. Covariates were the reference values of the earlier article (male, 78 kg body weight, albumin 39 g/L, tumor SPD 2,970 mm²). Infusions lasted 4 hours for all ultra-low doses and for Cycle 1 of the approved regimen, and 2 hours afterward. Equations were solved with a fourth-order Runge–Kutta method in 15-minute steps, and between-patient variability was shown with 2,000 virtual patients (random seed 20261206). Receptor occupancy (RO) used the published model's CD20 dissociation constant of 10.2 µg/mL, as $RO = C/(C+K_D)$ without any competing anti-CD20 antibody.

Against the label's Cycle 1 AUC of 35.2 µg·day/mL, Cycle 1 \(C_{\max}\) of 11.1 µg/mL and Cycle 2 \(C_{\max}\) of 13.6 µg/mL (model-predicted geometric means), the implementation gave typical values of 34.80, 10.66 and 13.32 ([1](#ref-1)). The label states that exposure increases proportionally with dose from 0.2 to 60 mg ([1](#ref-1)), which is one reason for applying the same linear model to 1–2 mg doses.

## Intervals around the 10-patient results

Table 1. Proportions in Abstract 3544 and exact 95% confidence intervals

| Outcome | Count | Proportion | Exact 95% CI |
| --- | --- | --- | --- |
| Overall response, all patients | 5/10 | 50.0% | 18.7–81.3% |
| Complete response, all patients | 3/10 | 30.0% | 6.7–65.2% |
| Overall response, FDG-avid (PET) | 5/8 | 62.5% | 24.5–91.5% |
| Complete response, FDG-avid (PET) | 3/8 | 37.5% | 8.5–75.5% |
| Blood B-cell aplasia at C1D15 and week 13 | 10/10 | 100% | 69.2–100% |
| CRS, any grade | 3/10 | 30.0% | 6.7–65.2% |
| Serious adverse events | 0/10 | 0% | 0–30.8% |

Note: counts were derived from the abstract's percentages and denominators. CIs by the Clopper–Pearson method. FDG-avid refers to the 8 patients with FDG uptake at baseline.

The 95% confidence interval for the 50% response rate is 18.7–81.3%, compatible with almost any level (Table 1, Figure 1 right). The continuation rule of the two-stage design (at least 4 of 10) was met. However, the probability of meeting it is 35.0% if the true response rate is 30% and 12.1% even if it is 20% (binomial calculation), so passing the rule is not strong evidence of a high response rate.

The results of the approved regimen that would serve as a comparator come from relapsed or refractory patients, a different population from the untreated, low-tumor-burden patients here. The abstract also notes that SWOG 2308, which compares full-dose mosunetuzumab with rituximab in low-tumor-burden follicular lymphoma, is ongoing ([2](#ref-2)). Placing the response rates in Table 1 beside those of the approved regimen therefore does not estimate a dose effect.

## Exposure compared with the approved regimen

Table 2. Exposure in a typical patient (published PopPK model)

| Metric | Ultra-low (5 mg) | Approved, 8 cycles (303 mg) | Ratio |
| --- | --- | --- | --- |
| Total dose (mg) | 5 | 303 | 1.65% |
| \(C_{\max}\), whole course (µg/mL) | 0.387 | 13.32 | 2.9% |
| AUC 0–21 days (µg·day/mL) | 2.99 | 34.80 | 8.6% |
| AUC 0–42 days (µg·day/mL) | 5.17 | 125.08 | 4.1% |
| AUC 0–400 days (µg·day/mL) | 6.33 | 470.65 | 1.35% |
| Concentration before C1D15 dose (µg/mL) | 0.101 | 0.101 | 100% |
| Concentration at day 84 (µg/mL) | 0.0077 | 1.32 | 0.58% |
| CD20 RO at \(C_{\max}\) | 3.7% | 56.6% | |

Note: AUC over 0–400 days is effectively the total exposure for both regimens. Days are counted from the first dose (C1D1) as Day 0; Day 14 is just before the C1D15 dose and Day 84 is the first day of week 13. RO is $C/(C+K_D)$ with \(K_D = 10.2\) µg/mL and no competing anti-CD20 antibody. For the approved regimen, the Day 84 value is just before the Cycle 5 dose.

The total exposure of the ultra-low regimen (AUC over 0–400 days) was 1.35% of that of 8 cycles of the approved regimen (Table 2), and 0.68% of 17 cycles. Its highest concentration, 0.387 µg/mL at the end of the 2 mg infusion on Day 8, was 2.9% of the highest concentration of the approved regimen over the whole course. When the same 2,000 virtual patients received both regimens, the median ratio of total exposure was 1.40% (5th–95th percentile 0.83–1.79%), the ultra-low \(C_{\max}\) ranged from 0.226 to 0.633 µg/mL, and RO at that time from 2.2 to 5.8%.

The decline in clearance over time empirically describes the course seen in the original analysis population (relapsed or refractory B-cell non-Hodgkin lymphoma); whether the same change occurs in the patients of this trial is unknown. Fixing clearance at its initial value (1.08 L/day) gives a total ultra-low exposure of 4.63 µg·day/mL, and fixing it at the steady-state value (0.584 L/day) gives 8.56 µg·day/mL, which correspond to 0.98–1.82% of the approved regimen (470.65), with the approved regimen kept on the base model. Changing the reference covariate to female (90% of this trial's patients were women) and applying the published model's sex effects (12.8% lower steady-state clearance and 12.6% lower central volume) gives a total-exposure ratio of 1.28%, a \(C_{\max}\) ratio of 2.9% and a Day 84 concentration ratio of 0.60%, so the conclusions do not change. Reading Day 21 as a strictly weekly Day 22 barely changes total exposure (6.35 µg·day/mL).

![Left, typical serum concentration–time profiles of the approved and ultra-low-dose regimens from the published PopPK model (log scale, up to 120 days); right, seven proportions from Abstract 3544 with exact 95% confidence intervals.](shared/mosunetuzumab-ultralow-dose-exposure/figures/figure1.png)

Figure 1. Left: typical serum concentrations of the approved regimen (solid line, 8 cycles) and the ultra-low-dose regimen (dashed line), with reference covariates and the published PopPK model. Days are counted with C1D1 as Day 0. The vertical dotted line marks the C1D15 pre-dose time (Day 14), the grey band week 13 (Days 84–90) and the dash-dotted line the CD20 dissociation constant of 10.2 µg/mL. The two curves overlap until just before the C1D15 dose. Right: proportions in Abstract 3544 (black dots) with Clopper–Pearson exact 95% confidence intervals (horizontal lines), \(n = 10\) (\(n = 8\) for PET).

## Does B-cell aplasia distinguish doses?

The abstract reported that all 10 patients had blood B-cell aplasia at C1D15 and remained B-cell depleted at week 13 ([2](#ref-2)). For two reasons, this result reflects the difference in dose very little.

First, at C1D15 the ultra-low and approved regimens have not yet diverged. Both give 1 mg on Day 1 and 2 mg on Day 8; the difference begins on Day 15 with 1 mg versus 60 mg (Figure 1 left). If the C1D15 sample was taken before dosing, the model concentration is 0.101 µg/mL for both, and B-cell aplasia at this time shows what the first two step-up doses of the approved regimen already do. According to the label, peripheral B cells fell below the detection limit by Cycle 2 Day 1 in 95% of patients on the approved regimen ([1](#ref-1)). The abstract's 10/10 (95% confidence interval 69.2–100%) is consistent with that value.

Second, the model concentration at week 13 is 0.58% of that of the approved regimen (typical values 0.0077 versus 1.32 µg/mL; 5th–95th percentile of the ratio in virtual patients 0.13–1.05%). Persistent aplasia at such a low level can be read either as continued activity at small amounts or simply as the time B cells take to return once eliminated. The abstract does not allow the two to be distinguished. Either way, blood B-cell depletion is a marker that already occurs at 1–2 mg, and it cannot measure the difference between 5 mg and 303 mg.

A maximum RO of only 3.7% does not contradict the disappearance of B cells. The RO equation describes binding equilibrium with CD20 only, and the occupancy needed for T-cell-mediated killing cannot be read from it. The label states that transient cytokine elevations were observed at doses of 0.4 mg and above ([1](#ref-1)).

## Discussion

The 10 patients in Abstract 3544 are compatible with responses and B-cell aplasia occurring at about 1.35% (typical value) of the total exposure of the approved regimen. They form a single uncontrolled arm of 10, however, so the responses cannot be attributed to the ultra-low dose. What follows from exposure, however, is limited. B-cell aplasia was measured either when the two regimens had the same exposure or in a low concentration range where depletion occurs under both, so it does not indicate a dose difference. The response rate has an interval of 18.7–81.3%, and the comparable results of the approved regimen come from another population. These 10 patients therefore cannot estimate whether the ultra-low dose is equivalent or inferior to the approved dose in response.

What stands out in the exposure calculation is that about half (47%) of the ultra-low total exposure accrues in the first 3 weeks and about 80% (82%) by week 6, and by the week-13 primary assessment the concentration has almost vanished (Figure 1 left). The abstract reports 12-month PFS of 100% after a median follow-up of 11.4 months, suggesting the hypothesis that disease control persists without maintenance dosing. However, 2 of the 10 patients received additional therapy after the trial without progression, and their later course cannot be read as an effect of the ultra-low dose alone. Follow-up is also under 1 year, and time to progression is often long in low-tumor-burden indolent lymphoma, so assessing durability requires the longer follow-up and enrollment of the remaining 10 patients that the abstract plans.

Estimating the dose–effect relationship requires comparing groups given different doses within the same population, or measuring PK and the time course of B-cell recovery in this trial. The cytokine and minimal residual disease analyses announced in the abstract bear on this point.

## Limitations

The exposures are not measured in the patients of this trial; they are calculated by running a published model, built in relapsed or refractory patients, at reference covariates. In untreated, low-tumor-burden patients, the amount of antibody captured by normal B cells and tumor differs, and clearance at low doses could be higher. The label's dose proportionality from 0.2 to 60 mg also comes from relapsed or refractory populations. The clearance sensitivity analysis covers only part of this uncertainty. RO is an equilibrium approximation from blood concentration, not a measurement of tissue occupancy or T-cell activation. The source is a conference abstract, and individual data, details of the B-cell assay, whether the C1D15 sample was taken before dosing, and the responses of the 2 patients given additional therapy and the 1 patient later judged high tumor burden could not be checked. PFS is a cohort summary, and duration of response is not reported. The reference covariates use male sex, and the female calculation is shown as a sensitivity analysis.

## Conclusion

In the published PopPK model, the ultra-low regimen of Abstract 3544 (5 mg in total) corresponds to 1.35% of the total exposure of 8 cycles of the approved regimen (0.83–1.79% in virtual patients) and 2.9% of its highest concentration. At that exposure 5 of 10 patients responded (95% confidence interval 18.7–81.3%) and all had blood B-cell aplasia. However, B-cell aplasia at C1D15 was measured when dosing was still identical to the approved regimen, and the week-13 concentration was below 1% of the approved regimen's, so B-cell aplasia does not distinguish doses. These 10 patients are compatible with responses occurring at low exposure, but they provide no basis for estimating the dose–effect relationship or equivalence to the approved dose.

## Data and code availability

Inputs are numbers from the abstract, the label and the published model, written into the code. `exposure.py` computes the exact confidence intervals, the two-stage pass probabilities, concentration profiles, exposure ratios, the clearance sensitivity analysis and the 2,000 virtual patients, and writes `exposure.json`; `figures.py` draws Figure 1. Python 3.12, numpy, scipy and matplotlib were used. The random seed is 20261206. The code, results and instructions are in the [companion archive](shared/mosunetuzumab-ultralow-dose-exposure/mosunetuzumab-ultralow-dose-exposure-companion.zip).

## References

1. <a id="ref-1"></a>Genentech, Inc. (2026, June). *LUNSUMIO (mosunetuzumab-axgb) injection, for intravenous use* [Package insert]. U.S. Food and Drug Administration. https://www.accessdata.fda.gov/drugsatfda_docs/label/2026/761263s010lbl.pdf
2. <a id="ref-2"></a>Di, M., Ho, C., Martin, P. S., Till, B. G., Raghunathan, V., Matsumura, K., Gooley, T., Ng, K., Mejias, C., Rieger, A., Ghodsi, A., Chen, D., Gujral, T., Smith, S. D., & Gopal, A. (2026, December 13). *Ultra-low-dose mosunetuzumab for indolent B cell lymphoma: Exploring the boundaries of bispecific antibody therapy* [Abstract 3544]. 2026 ASH Annual Meeting & Exposition, New Orleans, LA, United States. https://onlineprogram.hematology.org/paper-details.aspx?pid=690958
3. <a id="ref-3"></a>Bender, B., Li, C.-C., Marchand, M., Turner, D. C., Li, F., Vadhavkar, S., Wang, B., Deng, R., Lu, J., Jin, J., Li, C., Yin, S., Wei, M., & Chanu, P. (2024). Population pharmacokinetics and CD20 binding dynamics for mosunetuzumab in relapsed/refractory B-cell non-Hodgkin lymphoma. *Clinical and Translational Science*, *17*(6), Article e13825. https://doi.org/10.1111/cts.13825
4. <a id="ref-4"></a>Li, C.-C., Bender, B., Wilkins, J., Li, F., Turner, D. C., Wang, B., Deng, R., Vadhavkar, S., Li, Z., Kwan, A., Huang, H., Peng, K., Penuel, E., Huw, L.-Y., Chanu, P., Li, C., Yin, S., & Wei, M. C. (2025). A novel step-up dosage regimen for enhancing the benefit-to-risk ratio of mosunetuzumab in relapsed or refractory follicular lymphoma. *Clinical Pharmacology & Therapeutics*, *117*(2), 465–474. https://doi.org/10.1002/cpt.3445

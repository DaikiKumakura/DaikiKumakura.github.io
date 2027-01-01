## Introduction

Tocilizumab is an antibody against the interleukin-6 (IL-6) receptor. For cytokine release syndrome (CRS) after CD19 chimeric antigen receptor (CAR) T-cell therapy it is given at 8 mg/kg (maximum 800 mg, 1–4 doses). This dose was extrapolated from rheumatoid arthritis trials and has never been prospectively optimized for CRS ([1](#ref-1)).

At the 2026 American Society of Hematology (ASH) Annual Meeting, Migchelbrink et al. reported 175 patients with large B-cell lymphoma from a Dutch national registry who received tocilizumab for CRS after axicabtagene ciloleucel (axi-cel) ([1](#ref-1)). During the COVID-19 tocilizumab shortage, four hospitals kept weight-based dosing (8 mg/kg) and three switched to a fixed dose (600 mg, with an optional second and final dose of 400 mg). The weight-based cohort had more grade ≥3 late neutropenia (neutrophil immune effector cell-associated hematotoxicity, N-ICAHT) and more grade ≥3 infections. The abstract's explanation is that with weight-based dosing tocilizumab stayed above the IL-6 receptor saturation threshold (5 μg/mL) for more than 50 days.

The question here is whether the dosing rule alone can produce such a difference in time above the threshold. Using the published population pharmacokinetic (PK) model on which the fixed dose was based ([2](#ref-2)), I computed concentration profiles and time above the threshold for both regimens across body weights and compared them with the abstract's observations.

## Scope and sources

### What abstract 2401 reports

The source is ASH 2026 Paper 2401; I read the abstract text only ([1](#ref-1)). Of 273 patients treated with axi-cel between May 2020 and December 2023, 259 (95%) developed CRS, and 175 who received protocol-defined tocilizumab (114 weight-based, 61 fixed) were analyzed. The median cumulative tocilizumab dose was 1222 mg (interquartile range 674–2058) with weight-based dosing and 1000 mg (600–1000) with fixed dosing.

Concentrations were measured in a predefined subset from two centers (fixed, 30 patients; weight-based, 26). All 30/30 fixed-dose patients stayed above 5 μg/mL for at least 25 days. All 26/26 weight-based patients were also above it during the first 25 days, and 23/26 (88%) stayed above it for more than 50 days. Soluble IL-6 receptor pharmacodynamics were comparable. The abstract does not state how many fixed-dose patients exceeded 50 days. The abstract's conclusion says "for up to 50 days" for the weight-based cohort, which does not match the results section's "more than 50 days"; this article follows the results section.

Clinically, grade ≥3 CRS (fixed 5% vs weight-based 8%, \(p = 0.52\)) and grade ≥3 immune effector cell-associated neurotoxicity syndrome (ICANS; 37% vs 31%, \(p = 0.35\)) did not differ. Grade ≥3 late N-ICAHT was 46% with weight-based vs 31% with fixed dosing (\(p < 0.05\)), granulocyte colony-stimulating factor (G-CSF) use 67% vs 20%, and the proportion of infections that were grade ≥3 56% vs 37%. In multivariable analysis the odds ratio was 1.98 (\(p = 0.07\)) for late N-ICAHT and 3.2 (\(p = 0.02\)) for grade ≥3 infections. At baseline, ≥3 extranodal sites were more common in the fixed-dose cohort (33% vs 13%) and primary refractory disease in the weight-based cohort (61% vs 38%).

### The PK model used

I used the one-compartment model with parallel linear and Michaelis–Menten elimination that Moes et al. estimated in 29 ICU patients with COVID-19 (mean weight 96.4 kg, range 58–130 kg) ([2](#ref-2)). The fixed dose in abstract 2401 was based on this model, and the abstract's own PK analysis chose the same structure ([1](#ref-1)). The 5 μg/mL threshold is also the value Moes et al. derived as the concentration below which nonlinear clearance exceeds linear clearance ([2](#ref-2)).

$$
\frac{dC}{dt}=-\frac{CL}{V}\,C-\frac{V_{\max}}{V}\cdot\frac{C}{K_m+C} \tag{1}
$$

$C$ is serum concentration (mg/L, equal to μg/mL) and $t$ is days from the first dose. The final-model estimates (Table 3 of the original) are \(CL = 0.725\) L/day, \(V = 4.34\) L, \(V_{\max} = 4.19\) mg/day, \(K_m = 0.22\) mg/L, with interindividual variability of 18.9% on $CL$ and 21% on $V$ ([2](#ref-2)). The final model has no covariates; the body-weight exponent on $CL$ was estimated at 0.002. In this model, body weight therefore affects concentration only through the dose.

The regimens were fixed 600 mg and \(600\ \mathrm{mg} + 400\ \mathrm{mg}\), and weight-based 8 mg/kg (maximum 800 mg) given once or twice. The second dose was assumed 1 day after the first. Body weight ranged from 50 to 120 kg in 10 kg steps. The abstract does not report the weight distribution, so results are shown per weight rather than over a distribution. In addition to a typical patient (no interindividual variability), 1000 patients with interindividual variability were generated at 60, 80, 100 and 120 kg (random seed 20261206). Time above the threshold was the last time the concentration was at or above 5 μg/mL.

## Results

### The published model as is

For a typical patient, time above 5 μg/mL was 15.6 days with fixed 600 mg and 18.9 days with \(600\ \mathrm{mg} + 400\ \mathrm{mg}\). With one weight-based dose it was 13.3 days at 50 kg (400 mg) and 17.2 days at 100 kg or more (800 mg); with two doses, 17.7 days at 50 kg and 21.8 days at 100 kg or more (Table 1). Fixed 1000 mg and two weight-based doses at 60 kg (960 mg), which have similar cumulative doses, gave almost the same result: 18.9 and 18.8 days.

Table 1. Time above 5 μg/mL for a typical patient (published model, days)

| Body weight | Fixed 600 mg | Fixed 600 + 400 mg | 8 mg/kg ×1 | 8 mg/kg ×2 |
| --- | --- | --- | --- | --- |
| 50 kg | 15.6 | 18.9 | 13.3 | 17.7 |
| 60 kg | 15.6 | 18.9 | 14.3 | 18.8 |
| 80 kg | 15.6 | 18.9 | 15.9 | 20.5 |
| 100 kg | 15.6 | 18.9 | 17.2 | 21.8 |
| 120 kg | 15.6 | 18.9 | 17.2 | 21.8 |

Note: 8 mg/kg is capped at 800 mg per dose. The second dose is assumed 1 day after the first.

Doubling the dose extends time above the threshold by only a few days. At high concentrations most elimination is linear, so the extension is proportional to the logarithm of the dose ratio. Near the threshold, nonlinear elimination exceeds linear elimination (4.01 vs 3.62 mg/day at 5 μg/mL). The concentration drops steeply there instead of tailing off (Figure 1A).

With interindividual variability, the published model still did not reproduce the abstract. With \(600\ \mathrm{mg} + 400\ \mathrm{mg}\), 9.2% of virtual patients stayed above the threshold for 25 days or more, far from the observed 30/30. With two weight-based doses, the figure was 26.8% even at 120 kg. No virtual patient exceeded 50 days at any weight or regimen.

### Clearance needed to match the observations

The abstract's concentrations were measured after CAR-T therapy, where elimination may differ from that in ICU patients with COVID-19. I therefore fixed $V$, $V_{\max}$ and $K_m$ and lowered only the linear clearance to match the observations.

For the weight-based cohort's median cumulative dose of 1222 mg (taken as two doses of 640 mg and 582 mg) to exceed 50 days, $CL$ had to fall to 0.223 L/day (31% of the published value; linear half-life 13.5 days). At this $CL$, fixed 1000 mg stayed above the threshold for 46.3 days and a single 600 mg dose for 36.9 days (Figure 1B). Conversely, at the $CL$ that gives fixed 1000 mg exactly 25 days (0.513 L/day), weight-based 1222 mg gave 26.7 days and even 2058 mg, the upper quartile, gave 31.4 days.

The abstract's observations themselves (at least 25 days with fixed dosing, more than 50 days in 88% with weight-based dosing) are consistent with a single clearance, because a low clearance lengthens time above the threshold in both cohorts. What cannot be explained is a reading in which the fixed-dose cohort stayed at around 25 days while only the weight-based cohort exceeded 50 days. No single clearance reproduced that reading. With cumulative doses differing by roughly 1.2- to 2-fold, the difference in time above the threshold stays at a few days.

![Typical-patient concentration profiles with the published model (left) and with lowered linear clearance (right). Fixed 600 mg + 400 mg (solid), two weight-based doses at 60 kg (dashed) and 100 kg (dotted) on a log axis, with horizontal lines at 5 and 1 μg/mL and vertical lines at days 25 and 50.](shared/tocilizumab-fixed-vs-weight-car-t/figures/figure1.png)

Figure 1. Typical-patient tocilizumab concentration profiles (log axis). A: the published model of Moes et al. ([2](#ref-2)). B: the same model with linear clearance alone lowered to 0.223 L/day (the value at which weight-based 1222 mg exceeds 50 days). Solid line, fixed \(600\ \mathrm{mg} + 400\ \mathrm{mg}\); dashed, 8 mg/kg twice at 60 kg (960 mg); dotted, at 100 kg (1600 mg). Grey horizontal lines mark 5 and 1 μg/mL; dash-dot lines mark days 25 and 50. The second dose is assumed 1 day after the first. Interindividual variability is not included.

## Discussion

The abstract's concentration comparison sets "at least 25 days" in the fixed-dose cohort against "more than 50 days in 88%" in the weight-based cohort ([1](#ref-1)). The two statements do not contradict each other, but if they are read as meaning that the fixed-dose cohort spent much less time above the threshold, dose alone can hardly account for it. For a typical patient whose elimination is slow enough for a weight-based cumulative 1222 mg to exceed 50 days, this model gives about 46 days for the fixed cumulative 1000 mg and about 37 days even for a single 600 mg dose. Because the proportion of fixed-dose patients exceeding 50 days is not reported, the abstract does not show how much time above the threshold actually differed between cohorts. Any difference may also include differences in center, sampling duration and patient characteristics; in the two-center subset with concentrations, center and dosing policy largely coincide.

That the published model fell well short of the post-CAR-T concentrations is informative in itself. Taking the abstract's measurements and this model structure as given, the linear clearance of tocilizumab after CAR-T therapy may be lower than in ICU patients with COVID-19, although differences in volume or nonlinear elimination could produce a difference in the same direction. If linear clearance is lower, the 600 mg chosen with the COVID-19 model saturates the receptor for longer than intended after CAR-T therapy. This calculation suggests that the speed of elimination in post-CRS patients matters more for time above the threshold than whether the dose is fixed or weight-based.

The link to blood count recovery needs even more caution. Late N-ICAHT differed, 46% vs 31%, but the multivariable odds ratio of 1.98 had \(p = 0.07\) and is not statistically clear ([1](#ref-1)). The odds ratio of 3.2 refers to grade ≥3 infections. Dosing policy was set by hospital, so period, supportive care, G-CSF practice and baseline imbalances can confound. The large difference in G-CSF use (67% vs 20%) may reflect differences in center practice as well as in the frequency of neutropenia. A mechanism in which longer IL-6 receptor blockade prolongs neutropenia is plausible, but the abstract's data relate dosing policy to outcomes; they do not show a per-patient relationship between concentration and outcome.

## Limitations

The PK parameters come from 29 ICU patients with COVID-19 and were not fitted to post-CAR-T patients. The parameters of the abstract's own PK model are not published. The timing of the second dose (1 day) and the split of the weight-based cumulative dose into two doses are assumptions. Moving the second dose from 8 hours to 3 days changed time above the threshold by −0.5 to +1.1 days for the regimens in Table 1 and Figure 1 (gap_sensitivity in `pk_sim.json`). The clearance back-calculation is for one typical patient and is not a direct comparison with the proportion of 88% in the weight-based cohort; the actual intervals and number of doses within "1–4 doses" are unknown. Varying only linear clearance is one explanation; differences in volume or nonlinear elimination would also change the time above the threshold. I read only the abstract text, not tables, figures or full methods.

## Conclusion

In the published population PK model, the difference between fixed and weight-based dosing in time above 5 μg/mL was almost nil at similar cumulative doses and a few days at most. The abstract's statement, "fixed dosing at least 25 days, weight-based dosing more than 50 days in 88%", can itself be explained by a single slow clearance, but if the fixed-dose cohort is read as staying at around 25 days, the difference cannot be reproduced by dose alone. The proportion of fixed-dose patients beyond 50 days is not reported. The long persistence of concentrations after CAR-T therapy points to slow elimination rather than to the dosing rule. The excess grade ≥3 late N-ICAHT (46% vs 31%; multivariable odds ratio 1.98, \(p = 0.07\)) and infections in the weight-based cohort are associations from a hospital-level observational study; the abstract cannot establish that differing concentrations delayed blood count recovery.

## Data and code availability

Inputs are numbers from the abstract and from Table 3 of Moes et al., written in the code. `pk_sim_core.py` defines the model and regimens; `pk_sim.py` computes the typical patient, the population with interindividual variability and the required clearance, writing `pk_sim.json`; `figures.py` draws Figure 1. Python 3.12, numpy, scipy and matplotlib were used. Random seed 20261206. Code, outputs and run instructions are in the [companion archive](shared/tocilizumab-fixed-vs-weight-car-t/tocilizumab-fixed-vs-weight-car-t-companion.zip).

## References

1. <a id="ref-1"></a>Migchelbrink, J., Boerman, J., Saris, A., Scheffers, J. A. A., Spanjaart, A. M., Pennings, E. R. A., Rispens, T., Vledder, A., Van Doesum, J. A., van der Poel, M., Serroukh, Y., Mutsaers, P. G. N. J., Pulles, A., Jak, M., Van Dorp, S., Van Meerten, T., Vermaat, J. S. P., Moes, D. J. A. R., Kersten, M. J., & Kuipers, M. (2026, December 12). *Fixed-dose tocilizumab for CAR T-cell-associated cytokine release syndrome provides comparable efficacy with reduced cytopenias and severe infections: Results from the Dutch "Follow that CAR!" registry* [Abstract 2401]. 2026 ASH Annual Meeting & Exposition, New Orleans, LA, United States. https://onlineprogram.hematology.org/paper-details.aspx?pid=692064
2. <a id="ref-2"></a>Moes, D. J. A. R., van Westerloo, D. J., Arend, S. M., Swen, J. J., de Vries, A., Guchelaar, H.-J., Joosten, S. A., de Boer, M. G. J., van Gelder, T., & van Paassen, J. (2022). Towards fixed dosing of tocilizumab in ICU-admitted COVID-19 patients: Results of an observational population pharmacokinetic and descriptive pharmacodynamic study. *Clinical Pharmacokinetics*, *61*(2), 231–247. https://doi.org/10.1007/s40262-021-01074-2

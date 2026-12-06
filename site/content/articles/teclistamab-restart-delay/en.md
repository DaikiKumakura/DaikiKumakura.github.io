## Introduction

Teclistamab is a bispecific antibody that binds B-cell maturation antigen (BCMA) and CD3, part of the T-cell receptor complex, and is used for relapsed or refractory multiple myeloma. To mitigate cytokine release syndrome (CRS), treatment starts with subcutaneous doses of 0.06 mg/kg (step-up dose 1), 0.3 mg/kg (step-up dose 2) and 1.5 mg/kg (treatment dose) ([1](#ref-1)). When a dose is delayed, Table 3 of the US prescribing information states where step-up dosing must restart ([1](#ref-1)). Table 1 shows its rows for treatment doses.

Table 1. Restarting after a dose delay (treatment-dose rows of Table 3 in the US prescribing information, revised March 2026)

| Last dose | Time since last dose | Action |
| --- | --- | --- |
| Weekly treatment dose | ≤28 days | Continue 1.5 mg/kg weekly |
| Weekly treatment dose | 29–56 days | Restart at step-up dose 2 |
| Weekly treatment dose | >56 days | Restart at step-up dose 1 |
| Every 2 or 4 weeks | ≤63 days | Continue the last schedule |
| Every 2 or 4 weeks | 64–112 days | Restart at step-up dose 2 |
| Every 2 or 4 weeks | >112 days | Restart at step-up dose 1 |

Note: rows for delays during step-up dosing are omitted. Every 4 weeks is the interval used in combination with daratumumab. I did not calculate the every-4-weeks regimen; its trough in Table 16 of the label is 5.82 µg/mL, lower than with every 2 weeks ([1](#ref-1)), so the same concentration criterion would give even shorter times.

The cutoffs are 28 and 56 days after weekly dosing, and 63 and 112 days after dosing every 2 weeks. Cardé et al. used a population pharmacokinetic (PK) model to predict serum concentrations after a delay and reported that the median concentration fell to the trough after step-up dose 2 after 62 days and to the trough after step-up dose 1 after 111 days ([2](#ref-2)). The 63 and 112 days in the every-2-weeks rows are the day after these 62 and 111 days.

Can the 28 and 56 days in the weekly rows be explained by the same concentration criterion? I built a PK model only from numbers published in the prescribing information and in a paper abstract, and calculated, for each last dosing interval, how many days after the last dose the concentration falls below the step-up troughs.

## Methods

### A PK model built from public values

The population PK analysis by Miao et al. used a two-compartment model with first-order absorption and parallel time-independent clearance (0.449 L/day) and time-dependent clearance (initially 0.547 L/day, falling to less than 10% after 8 weeks of treatment) ([3](#ref-3)). The abstract does not give volumes or intercompartmental clearance, so I filled them in as follows.

- Fixed values: time-independent clearance 0.449 L/day and initial time-dependent clearance 0.547 L/day ([3](#ref-3)). The time-dependent clearance decreases as $0.547\,e^{-k t}$ with time $t$ since the first dose, with $k=\ln 10/56$ per day (10% at day 56), using the abstract's "less than 10% after 8 weeks" as an upper value. Subcutaneous bioavailability is 0.72 ([1](#ref-1)).
- Estimated values: absorption rate constant $k_a$, central volume $V_1$, peripheral volume $V_2$ and intercompartmental clearance $Q$. I fitted them by least squares on the log scale to six numbers in the prescribing information: maximum concentration $C_{\max}$ and trough concentration $C_{\mathrm{trough}}$ (geometric means) after the first treatment dose and the 13th weekly dose in its Table 16, and the median times to a 50% and a 97% reduction from $C_{\max}$ after the 13th dose (15 and 69 days) ([1](#ref-1)).
- Body weight was set to 70 kg. If clearances and volumes all scale with body weight, concentration ratios and times within a patient do not depend on weight.

Step-up doses were given on days 1, 4 and 7 as in the label. The trough after step-up dose 1 is the concentration just before the day-4 dose, and the trough after step-up dose 2 is the concentration just before the day-7 dose. I calculated three last dosing intervals:

- 13 weekly doses (the label's definition of steady state).
- 26 weekly doses (about 6 months).
- 26 weekly doses followed by 12 doses every 2 weeks. The label allows patients who have maintained a complete response or better for at least 6 months to switch to every 2 weeks ([1](#ref-1)).

Each regimen was followed by a dose delay, and I recorded the days until the concentration fell below each step-up trough.

### Sensitivity analyses and between-patient variability

The abstract does not say whether the time-dependent clearance stays low during a dose delay or returns to its initial value. The base calculation keeps it low. I compared this with the extreme case in which it returns to its initial value immediately after the last dose, and with a case in which it decreases at half the rate. For between-patient variability, I generated 400 patients with log-normal clearance (coefficient of variation 64%) and volumes (29%) as stated in the label (random seed 20261206). The same random factor multiplied both the time-independent and time-dependent clearance, and another multiplied both $V_1$ and $V_2$; $Q$, $k_a$ and bioavailability were not varied. For each patient, the troughs and the concentrations after the delay were calculated with that patient's parameters.

I also tried a one-compartment model (volume 5.63 L). Its steady-state concentrations were close to Table 16, but its time to a 50% reduction was 9.7 days, shorter than the label's 15 days. Because the question is how fast concentrations fall during a delay, this difference bears directly on the conclusion, so I used the two-compartment model.

## Results

### Model fit

The estimates were $k_a$ 0.162 per day, $V_1$ 3.17 L, $V_2$ 3.40 L and $Q$ 0.600 L/day. Predictions for the six targets were: first treatment dose $C_{\max}$ 6.31 µg/mL (label 6.34) and $C_{\mathrm{trough}}$ 5.77 (5.77); 13th dose $C_{\max}$ 23.7 (23.8) and $C_{\mathrm{trough}}$ 20.9 (21.1); 50% reduction 15.3 days (15 days); 97% reduction 66.2 days (69 days).

I also compared the model with values not used in the fit. Guo et al. reported a median trough of 11.7 µg/mL after the fourth dose every 2 weeks and 20.4 µg/mL with weekly dosing ([4](#ref-4)). The model gave 9.5 µg/mL after the fourth dose every 2 weeks following 26 weekly doses, and 22.1 µg/mL after 26 weekly doses. The trough with dosing every 2 weeks is predicted somewhat low. The label gives a geometric mean clearance of 0.472 L/day at the 13th treatment dose and a mean maximal reduction from baseline of 40.8% ([1](#ref-1)). In my model, clearance at the 13th dose was 0.463 L/day, close to the label, and its reduction from the first dose was 54%, larger than the mean of 40.8%.

### After weekly dosing and after dosing every 2 weeks

The predicted trough was 1.17 µg/mL after step-up dose 2 and 0.19 µg/mL after step-up dose 1. Figure 1 shows the concentration after the last dose.

![Serum concentrations after the last weekly dose and the last dose every 2 weeks fall almost linearly on a log axis and cross the two horizontal trough lines. Markers show the label cutoffs.](shared/teclistamab-restart-delay/figures/figure1.png)

Figure 1. Predicted serum teclistamab concentrations after the last dose (typical patient, 70 kg). Solid line: 26 weekly doses of 1.5 mg/kg. Dashed line: the same followed by 12 doses every 2 weeks. Circles: concentrations at the weekly-row cutoffs (28 and 56 days). Squares: concentrations at the every-2-weeks cutoffs (63 and 112 days). Horizontal lines: troughs after step-up dose 2 (dotted) and step-up dose 1 (dash-dot).

Table 2 summarizes the days until the concentration falls below each trough.

Table 2. Days from the last dose until the concentration falls below the step-up troughs (typical patient)

| Last dosing interval | Concentration before last dose (µg/mL) | Days to step-up dose 2 trough | Days to step-up dose 1 trough |
| --- | --- | --- | --- |
| Weekly, 13 doses | 20.6 | 60 | 93 |
| Weekly, 26 doses | 22.1 | 61 | 94 |
| Every 2 weeks, after 26 weekly doses | 9.2 | 52 | 85 |
| Cardé et al. (2) | – | 62 | 111 |

Note: days were computed on a 0.05-day grid and rounded to integers. The values of Cardé et al. are based on median concentrations in the abstract; the abstract does not state after which dosing interval they were calculated.

After weekly dosing, the concentration took about 9 days longer to fall below the troughs than after dosing every 2 weeks, because the concentration before the last dose is higher with weekly dosing. Under a concentration criterion, the weekly cutoffs should therefore be longer than the every-2-weeks cutoffs. The label does the opposite: the weekly cutoffs (28 and 56 days) are shorter.

At the 28-day weekly cutoff, the predicted concentration was 7.3 µg/mL, 6.2 times the trough after step-up dose 2. At 56 days it was 1.55 µg/mL, 8.1 times the trough after step-up dose 1 and still above the trough after step-up dose 2. The weekly cutoffs require step-up dosing to restart earlier than the concentration criterion would. In the every-2-weeks rows, the concentration at 63 days was 0.54 times the trough after step-up dose 2, and at 112 days 0.22 times the trough after step-up dose 1.

### Changing the assumptions

Halving the decrease rate of the time-dependent clearance shortened the times by 5–7 days after 13 weekly doses (55 and 86 days), by about 1 day after 26 weekly doses (60 and 93 days), and hardly at all after dosing every 2 weeks. If the clearance returned to its initial value immediately after the last dose, the times shrank to 33 and 52 days after weekly dosing and 28 and 47 days after dosing every 2 weeks. Under this extreme assumption, the weekly cutoffs of 28 and 56 days roughly match the concentration criterion. Public sources do not show which assumption is correct.

### Variation between patients

With between-patient variability, the time to fall below the trough after step-up dose 2 had a median of 63 days (5th–95th percentile 31–173 days) after weekly dosing and 54 days (27–147 days) after dosing every 2 weeks (Figure 2). By 63 days, 49% of patients after weekly dosing and 58% after dosing every 2 weeks had fallen below it. By 28 days, 3% and 7% had. One patient did not fall below it within 400 days under either regimen; counting that patient as more than 400 days leaves the percentiles unchanged. The denominator of the fractions is 400.

![Cumulative distributions of the days until the concentration falls below the step-up dose 2 trough, as two step curves for weekly dosing and dosing every 2 weeks, with vertical lines at 28 and 63 days.](shared/teclistamab-restart-delay/figures/figure2.png)

Figure 2. Cumulative distribution of the days until the concentration falls below the trough after step-up dose 2 (400 simulated patients, log axis). Solid line: after weekly dosing. Dashed line: after dosing every 2 weeks. Clearance and volumes were log-normal with coefficients of variation of 64% and 29%. Each patient's troughs were calculated with that patient's parameters.

## Discussion

The 63 and 112 days in the every-2-weeks rows can be explained as the times for the median concentration to return to the step-up troughs. Against the 62 days of Cardé et al., my model gave 52–61 days. Against their 111 days, it gave a shorter 85–94 days, which suggests that my model's terminal phase may decline too fast. My model was assembled from summary values in the abstract and the label; it is not a reproduction of the final model of Miao et al.

The 28 and 56 days in the weekly rows could not be explained by the same concentration criterion. In a typical patient, the concentration after a 28-day delay was still 6 times the trough after step-up dose 2. By concentration alone, the weekly rows are conservative. Table 3 of the label has a footnote asking prescribers to consider the benefit–risk of restarting in patients who need a dose delay of more than 28 days because of an adverse reaction ([1](#ref-1)), so the 28-day boundary can be read as including considerations other than concentration. The two sets of rows may also have been set at different times on different grounds. The analysis of Cardé et al. deals with revised recommendations for restarting after delays ([2](#ref-2)). The conclusion of their abstract does not restrict the recommendation to restart without repeat step-up doses within 62 days to a particular dosing interval, and their cytokine simulations covered both weekly dosing and dosing every 2 weeks. The weekly rows in the label revised in March 2026, however, remain at 28 and 56 days ([1](#ref-1)).

Whether concentration alone should decide repeat step-up dosing is a separate question. CRS risk depends not only on serum concentration but also on tumour burden and the state of T cells. Patients may switch to every 2 weeks only after maintaining a complete response or better for at least 6 months, so their tumour burden is low ([1](#ref-1)). Patients on weekly dosing are earlier in treatment and may have a higher tumour burden. Patients whose dose was delayed because of an adverse reaction may also face different risks on restarting. If the shorter weekly cutoffs rest on patient state or the reason for the delay rather than concentration, the mismatch in Table 2 can be read as intended. Neither the label nor the abstract states this rationale.

A median-based criterion also needs care. If the cutoff is the day the median concentration returns to the trough after step-up dose 2, about half of the simulated patients have fallen below it before the cutoff. Cardé et al. reported CRS in 2 of 61 patients (3.3%, 95% confidence interval 0.4–11.3%, all grade 1–2) who restarted under the revised criteria ([2](#ref-2)). This retrospective tabulation of 61 patients is the only clinical data reported on the cutoffs.

## Limitations

My PK model fits four parameters to six summary values and uses no individual patient data. The form of the time-dependent clearance was set from the description in the abstract. How the clearance behaves during a delay changes the times considerably and cannot be determined from public sources. Covariates such as body weight, myeloma type and disease stage were not included. Using the step-up troughs as a marker of tolerance follows the criterion of Cardé et al.; it is not a model that predicts CRS risk. The results compare the concentrations at which treatment is restarted and are not a recommendation on how to restart treatment in practice.

## Conclusion

In a two-compartment model built from published numbers, the concentration took about 61 days after weekly dosing and about 52 days after dosing every 2 weeks to fall below the trough after step-up dose 2. The 63 and 112 days in the every-2-weeks rows nearly match the days from the model of Cardé et al.; my model roughly reproduced the 62-day side (52–61 days) but gave shorter times on the 111-day side (85–94 days). The 28 and 56 days in the weekly rows do not match the concentration criterion and, judged by concentration alone, are conservative. Grounds for the difference may lie outside concentration, such as caution about delays due to adverse reactions, tumour burden or T-cell state, which public sources do not allow me to check. If clearance recovers during a delay, the times roughly halve, so the conclusion depends on this assumption.

## Data and code availability

All inputs are numbers from the cited sources and are written in the code. `model2.py` performs the fit and the time calculations and writes `results2.json`. `figures.py` produces Figures 1 and 2 and `figure2_values.json`. `onecmt_check.py` is the one-compartment check, and `extra_checks.py` compares the model with Guo et al. and the label clearance (`extra_checks.json`). I used Python 3.12 with numpy, scipy and matplotlib. The random seed is 20261206. The code, results and run instructions are in the [companion archive](shared/teclistamab-restart-delay/teclistamab-restart-delay-companion.zip).

## References

1. <a id="ref-1"></a>Janssen Biotech, Inc. (2026, March). *TECVAYLI (teclistamab-cqyv) injection, for subcutaneous use* [Package insert]. DailyMed. [https://dailymed.nlm.nih.gov/dailymed/drugInfo.cfm?setid=54e0f974-ccee-44ea-9254-40e9883cee1e](https://dailymed.nlm.nih.gov/dailymed/drugInfo.cfm?setid=54e0f974-ccee-44ea-9254-40e9883cee1e) [Cited 2026 Dec 6.]
2. <a id="ref-2"></a>Cardé, N. A. Q., Niu, J., Guo, Y., Zhou, J., Qiu, X., Su, Y., Pérez-Ruixo, C., Vishwamitra, D., Hodin, C., Stephenson, T., Zuppa, A., Chastain, K., Kobos, R., Samtani, M. N., Wang, W., Haddish-Berhane, N., Van de Donk, N. W. C. J., Garfall, A. L., & Matous, J. V. (2026). Revised recommendations for restarting teclistamab following dose delays: Insights from the MajesTEC-1 study on clinical safety, and from simulated pharmacokinetics and cytokine dynamics. *Targeted Oncology*, *21*(3), 373–383. [https://doi.org/10.1007/s11523-026-01205-4](https://doi.org/10.1007/s11523-026-01205-4)
3. <a id="ref-3"></a>Miao, X., Wu, L. S., Lin, S. X. W., Xu, Y., Chen, Y., Iwaki, Y., Kobos, R., Stephenson, T., Kemmerer, K., Uhlar, C. M., Banerjee, A., Goldberg, J. D., Trancucci, D., Apte, A., Verona, R., Pei, L., Desai, R., Hickey, K., Su, Y., . . . Girgis, S. (2023). Population pharmacokinetics and exposure–response with teclistamab in patients with Relapsed/Refractory multiple myeloma: Results from MajesTEC-1. *Targeted Oncology*, *18*(5), 667–684. [https://doi.org/10.1007/s11523-023-00989-z](https://doi.org/10.1007/s11523-023-00989-z)
4. <a id="ref-4"></a>Guo, Y., Niu, J., Cardé, N. A. Q., Wu, L., Miao, X., Hanson, S., Su, Y., Ruixo, C. P., Vishwamitra, D., Chastain, K., Samtani, M. N., Wang, W., & Haddish-Berhane, N. (2025). Teclistamab dosing in responders: Modeling and simulation results from the MajesTEC-1 study in Relapsed/Refractory multiple myeloma. *Targeted Oncology*, *20*(4), 651–661. [https://doi.org/10.1007/s11523-025-01149-1](https://doi.org/10.1007/s11523-025-01149-1)

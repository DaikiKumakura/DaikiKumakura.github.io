## Introduction

Larotrectinib is an oral inhibitor of tropomyosin receptor kinases (TRK) used for solid tumours with an NTRK gene fusion in patients of any age. The dose is 100 mg twice daily for adults and children with a body surface area (BSA) of at least 1 m², and 100 mg/m² twice daily for children below 1 m² ([1](#ref-1), [2](#ref-2)). The European summary of product characteristics (SmPC) additionally sets a starting dose of 50 mg/m² twice daily from birth to less than 3 months ([2](#ref-2)). The US prescribing information has no such category ([1](#ref-1)).

Table 8 of the European SmPC compares steady-state exposure at the recommended dose with adults by age group for 438 patients at the 23 September 2024 data cut-off ([2](#ref-2)). The ratio of the steady-state area under the concentration–time curve (AUC) was 4.5 at 1 to <3 months, 3.2 at 3 to <6 months, 1.7 at 6 to <12 months, 1.1–1.2 from 1 to <12 years and 0.8 at 12 to <18 years. Only early infancy departs strongly.

Dosing per body surface area is designed to compensate for differences in clearance due to body size. In the paediatric phase 1 study, 100 mg/m² (maximum 100 mg per dose) was evaluated as a dose equating to at most 173% of the recommended adult dose ([3](#ref-3)). How much of the age pattern in Table 8 can the 100 mg/m² dose plus body-weight scaling of clearance explain? And what does the unexplained part mean? I calculated this from the prescribing information, the European public assessment report (EPAR) and growth chart data from the US Centers for Disease Control and Prevention (CDC). I also checked how the dose-reduction levels change at the BSA boundary of 1 m².

## Methods

### Decomposing the exposure ratio

Under linear pharmacokinetics (PK), the steady-state daily AUC is $\mathrm{AUC}=F\cdot D/CL$, where $F$ is bioavailability and $CL/F$ is apparent clearance, regardless of the number of compartments. The child-to-adult ratio is

$$
\frac{\mathrm{AUC}_{\mathrm{child}}}{\mathrm{AUC}_{\mathrm{adult}}}=\frac{D_{\mathrm{child}}/D_{\mathrm{adult}}}{(CL/F)_{\mathrm{child}}/(CL/F)_{\mathrm{adult}}} \tag{1}
$$

According to the 2019 EPAR, the population PK model scales $CL/F$ with body weight to the power 0.75 and adds an effect of age category (<3 months, 3 months to <6 years, ≥6 years) on $CL/F$ ([4](#ref-4)). The values of the age-category effects are not available in readable form in the EPAR text. Table 8 is based on 2024 data, and public sources do not say whether the model that produced it has the same structure as the 2019 model. I therefore calculated, with Equation (1), the "allometry only" ratio in which clearance depends only on body weight to the power 0.75, and defined its ratio to the Table 8 value as the "implied $CL/F$ factor". This factor is an empirical residual of what body-weight scaling does not explain: besides age-related differences in $CL/F$, it absorbs differences between actual doses and body sizes and the CDC medians, differences in $F$ between formulations, and differences in model structure.

$$
f_{\mathrm{age}}=\frac{\text{AUC ratio, allometry only}}{\text{AUC ratio, Table 8}} \tag{2}
$$

$f_{\mathrm{age}}>1$ means that children of that age have a larger $CL/F$ than body weight to the power 0.75 predicts.

### Age and body size

For each age group, body weight and height (below 24 months, recumbent length) at the middle month of the group were taken from the median values (mean of both sexes) in the CDC growth chart data files ([5](#ref-5)), and BSA was calculated with the Mosteller formula ([6](#ref-6)). The adult reference was 70 kg and 168.5 cm (BSA 1.81 m²) with 100 mg twice daily. I also calculated adult reference weights of 60 and 80 kg.

### Dose-reduction levels

The dose-reduction levels in Table 1 of each of the US prescribing information and the European SmPC (adults and \(\mathrm{BSA} \ge 1\) m²: 75 mg and 50 mg twice daily, then 100 mg once daily; below 1 m²: 75, 50 and 25 mg/m² twice daily) were converted to daily doses for BSA from 0.3 to 2.0 m² ([1](#ref-1), [2](#ref-2)). The European SmPC also has a column for patients below 3 months, with a single reduction level of 25 mg/m² twice daily ([2](#ref-2)).

## Results

### 100 mg/m² is about 1.8 times the adult dose per body surface area

The adult dose of 100 mg (BSA 1.81 m²) corresponds to 55 mg/m². The paediatric 100 mg/m² is 1.8 times that. With clearance scaled only by body weight to the power 0.75, the AUC ratio stayed almost constant at 2.0 from 1 month of age until the BSA reaches 1 m² at around 9 years (solid line in Figure 1). Once BSA exceeds 1 m², the dose is capped at 100 mg and the ratio falls to 1.1 at 18 years.

### The implied factor changes with age

Table 1 shows the ratios and implied factors by age group.

Table 1. AUC ratios by age group and the $CL/F$ factor not explained by body-weight scaling

| Age group | Median weight (kg) | BSA (m²) | Dose (mg twice daily) | AUC ratio, allometry only | AUC ratio, EU SmPC Table 8 | Implied \(\mathrm{CL}/F\) factor |
| --- | --- | --- | --- | --- | --- | --- |
| 1 to <3 months | 5.1 | 0.28 | 28 | 2.03 | 4.5 | 0.45 |
| 3 to <6 months | 6.7 | 0.34 | 34 | 1.99 | 3.2 | 0.62 |
| 6 to <12 months | 8.9 | 0.42 | 42 | 1.96 | 1.7 | 1.16 |
| 1 to <2 years | 11.3 | 0.51 | 51 | 1.98 | 1.1 | 1.80 |
| 2 to <6 years | 16.0 | 0.67 | 67 | 2.03 | 1.1 | 1.85 |
| 6 to <12 years | 28.8 | 1.03 | 100 | 1.95 | 1.2 | 1.62 |
| 12 to <18 years | 54.2 | 1.58 | 100 | 1.21 | 0.8 | 1.52 |

Note: weight and BSA are CDC growth chart medians at the middle month of each age group. The dose is 100 mg/m² (maximum 100 mg). The factor follows Equation (2). From 6 to <12 years BSA crosses 1 m², and the allometry-only ratio changes from 2.03 to 1.49 across the age group, so the factor could range from 1.24 to 1.70. With an adult reference weight of 60 kg the factors are about 11% smaller, and with 80 kg about 10% larger.

From 1 to <6 years the factor was about 1.8. Under the allometry-only assumption, children of this age would have a $CL/F$ about 1.8 times larger than body weight to the power 0.75 predicts, which almost cancels the 1.8-fold higher dose per body surface area and gives an AUC ratio of 1.1. From 6 years on the factor is still 1.5–1.6.

Below 3 months the factor is 0.45, less than half the $CL/F$ predicted by body weight to the power 0.75. Without clearance to cancel the extra dose, the ratio rises not to 2.0 but to 4.5. The factor of 0.62 at 3 to <6 months (4 patients) lies in between.

The way the factor changes with age, however, does not fit the structure of the 2019 EPAR model. In that model, 3 months to <6 years is one age category, and within it $CL/F$ should vary only with body weight to the power 0.75. Yet my factor moved threefold within this category, from 0.62 to 1.85. Table 8 is therefore probably not that model applied to median body sizes at the nominal dose, or comes from a model with a different structure.

![On a log age axis, a line for the allometry-only AUC ratio (nearly constant at 2, falling after about 9 years) and grey horizontal bars spanning each age group for the ratios in Table 8 of the European SmPC. A diamond marks the prediction for 50 mg/m² below 3 months.](shared/larotrectinib-pediatric-exposure/figures/figure1.png)

Figure 1. Steady-state AUC relative to adults (100 mg twice daily). Solid line: 100 mg/m² (maximum 100 mg) with $CL/F$ scaled only by body weight to the power 0.75. Grey bars: population PK estimates in Table 8 of the European SmPC, spanning the age range of each group. Diamond: 50 mg/m² below 3 months (half the Table 8 ratio). Dotted line: ratio 1.

### The European dose below 3 months

Under linear PK, halving the dose halves the ratio. Using 50 mg/m² at 1 to <3 months gives an AUC ratio of 2.25, half of 4.5 (diamond in Figure 1). The European SmPC describes simulations showing that this dose gives exposure below 3 months comparable to that of children aged 3 months to <2 years at 100 mg/m², without falling below it ([2](#ref-2)). The Table 8 ratios for 3 months to <2 years are 1.1–3.2, and 2.25 lies within this range. The European SmPC also states that there are no clinical data with 50 mg/m² below 3 months ([2](#ref-2)).

### A step in the dose-reduction levels at BSA 1 m²

Converted to daily doses, the first and second reduction levels are continuous across BSA 1 m² (75 mg/m² twice daily becomes 150 mg/day at 1 m², the same as the adult 75 mg twice daily). Only the third level is discontinuous (Figure 2). The third level for a child with BSA 0.99 m² is 25 mg/m² twice daily, 49.5 mg/day, while for a child with 1.00 m² or an adult it is 100 mg once daily, 100 mg/day: the daily dose doubles.

On the adult side, the second level (50 mg twice daily) and the third level (100 mg once daily) both give 100 mg/day, and by Equation (1) the AUC does not change. The adult third level reduces dosing frequency without reducing AUC. A simple calculation with the terminal half-life of 2.9 hours ([1](#ref-1)) shows that about 6% of the peak concentration remains before the next dose with a 12-hour interval, and only about 0.3% with a 24-hour interval. Once-daily dosing gives higher peaks and deeper troughs. The paediatric third level is 25 mg/m² twice daily, half the daily dose of the second level. Both the US prescribing information and the European SmPC state that a child on 25 mg/m² twice daily remains on that dose even if BSA exceeds 1 m² ([1](#ref-1), [2](#ref-2)). At 1.5 m² this is 75 mg/day, less than the adult third level for the same body size (100 mg/day).

![Daily dose against BSA for the recommended dose and the three reduction levels as four line types. At the 1 m² line only the third level jumps from 50 to 100 mg/day, and above 1 m² the second and third levels overlap at 100 mg/day.](shared/larotrectinib-pediatric-exposure/figures/figure2.png)

Figure 2. Body surface area and daily dose (Table 1 of the US prescribing information and European SmPC). Above 1 m², the third level (100 mg once daily) gives the same 100 mg/day as the second level (50 mg twice daily), so the lines overlap. Grey dotted line: 25 mg/m² twice daily continued above BSA 1 m².

## Discussion

The 100 mg/m² dose is about 1.8 times larger than a dose that compensates only for body size. That children aged 1–12 years nonetheless have AUC close to adults implies, under the allometry-only assumption, that their $CL/F$ is larger than body weight to the power 0.75 predicts. My factors, however, are residuals back-calculated from the Table 8 ratios and CDC median body sizes, not estimates of clearance. As noted above, the way they change with age does not fit the age categories of the 2019 model either, and unless it is known which model and doses produced Table 8, the factors cannot be read directly as age differences in $CL/F$.

Below 3 months this correction works in the opposite direction. The EPAR states that a maturation function based on postnatal age was also tested but not adopted in the final model ([4](#ref-4)). Larotrectinib is metabolised mainly by CYP3A4 ([1](#ref-1)). The rise of the factor over the first months of life, 0.45, 0.62 and 1.16, is consistent in direction with clearance maturing, but the groups contain only 12, 4 and 19 patients, and the structural problem above remains. My calculation cannot support maturation.

Seen through Equation (1), halving the starting dose below 3 months in the European SmPC compensates for immature $CL/F$ with dose. The half dose gives a ratio of 2.25, still more than twice the adult value but below the exposure of children aged 3 to <6 months at 100 mg/m² (3.2). According to the population PK estimate in Table 8 (12 patients), children aged 1 to <3 months receive about 4.5 times the adult AUC at the US dose. Which exposure is the right balance of efficacy and safety requires exposure–response data and cannot be judged within the scope of this note.

The step in the dose-reduction levels arises because the paediatric rule (per body surface area) and the adult rule (fixed dose) switch at BSA 1 m². The first and second levels are constructed so that the two rules coincide, but at the third level adults take a once-daily dose and children a halved twice-daily dose, and the daily doses differ twofold. Because the adult third level does not lower AUC, reducing to the third level means different things for adults and children.

## Limitations

I combined the Table 8 ratios in the European SmPC (representative values per age group) with CDC median body sizes. Actual patients' body sizes differ from the medians, and dose and body size vary within each age group. The adult reference weight was 70 kg, and I showed that 60–80 kg moves the factors by about 10%. The ratios of the maximum concentration ($C_{\max}$) in Table 8 depend on the structure of the PK model, so I did not analyse them. The half-life of 2.9 hours is from healthy adults ([1](#ref-1)), and the comparison of troughs with once- and twice-daily dosing is a one-compartment approximation. The Table 8 value below 3 months is based on 12 patients, and that for 3 to <6 months on 4. Table 8 does not include neonates younger than 1 month.

## Conclusion

The 100 mg/m² dose is about 1.8 times the adult dose per body surface area; with body weight to the power 0.75 scaling alone, paediatric AUC would be about twice the adult value. That AUC is nearly matched at 1–12 years in practice implies, under the allometry-only assumption, a $CL/F$ about 1.6–1.9 times larger than body-weight scaling predicts. At 1 to <3 months this factor is 0.45, and AUC is 4.5 times the adult value. The way the factor changes with age does not, however, fit the structure of the published population PK model, so it cannot be read as an age difference in clearance. The European 50 mg/m² brings the ratio down to 2.25 times, and the US prescribing information has no such category. Among the dose-reduction levels, only the third level doubles its daily dose at BSA 1 m², and the adult third level has the same daily dose as the second.

## Data and code availability

The doses and exposure ratios are numbers from the cited sources and are written in the code. The CDC growth chart data files (`wtageinf.csv`, `lenageinf.csv`, `wtage.csv`, `statage.csv`) were downloaded from the CDC on 6 December 2026 ([5](#ref-5)). `model.py` computes Table 1 and the values in the figures and writes `results.json`; `figures.py` produces Figures 1 and 2. I used Python 3.12 with numpy, pandas and matplotlib. No random numbers are used. The code, results and run instructions are in the [companion archive](shared/larotrectinib-pediatric-exposure/larotrectinib-pediatric-exposure-companion.zip). The growth chart data are not bundled; their source is given.

## References

1. <a id="ref-1"></a>Bayer HealthCare Pharmaceuticals Inc. (2025, April). *VITRAKVI (larotrectinib) capsules, for oral use; oral solution* [Package insert]. U.S. Food and Drug Administration. [https://www.accessdata.fda.gov/drugsatfda_docs/label/2025/210861s012lbl.pdf](https://www.accessdata.fda.gov/drugsatfda_docs/label/2025/210861s012lbl.pdf) [Cited 2026 Dec 6.]
2. <a id="ref-2"></a>European Medicines Agency. (2026, August 4). *Vitrakvi: EPAR – product information*. [https://www.ema.europa.eu/en/documents/product-information/vitrakvi-epar-product-information_en.pdf](https://www.ema.europa.eu/en/documents/product-information/vitrakvi-epar-product-information_en.pdf) [Updated 2026 Aug 4; cited 2026 Dec 6.]
3. <a id="ref-3"></a>Laetsch, T. W., DuBois, S. G., Mascarenhas, L., Turpin, B., Federman, N., Albert, C. M., Nagasubramanian, R., Davis, J. L., Rudzinski, E., Feraco, A. M., Tuch, B. B., Ebata, K. T., Reynolds, M., Smith, S., Cruickshank, S., Cox, M. C., Pappo, A. S., & Hawkins, D. S. (2018). Larotrectinib for paediatric solid tumours harbouring NTRK gene fusions: Phase 1 results from a multicentre, open-label, phase 1/2 study. *The Lancet Oncology*, *19*(5), 705–714. [https://doi.org/10.1016/S1470-2045(18)30119-0](https://doi.org/10.1016/S1470-2045%2818%2930119-0)
4. <a id="ref-4"></a>European Medicines Agency. (2019). *Vitrakvi: EPAR – public assessment report* (EMA/CHMP/469135/2019). [https://www.ema.europa.eu/en/documents/assessment-report/vitrakvi-epar-public-assessment-report_en.pdf](https://www.ema.europa.eu/en/documents/assessment-report/vitrakvi-epar-public-assessment-report_en.pdf) [Cited 2026 Dec 6.]
5. <a id="ref-5"></a>National Center for Health Statistics. (2000). *CDC growth charts: Data table files (wtageinf, lenageinf, wtage, statage)* [Data set]. Centers for Disease Control and Prevention. [https://www.cdc.gov/growthcharts/cdc-data-files.htm](https://www.cdc.gov/growthcharts/cdc-data-files.htm) [Cited 2026 Dec 6.]
6. <a id="ref-6"></a>(1987). Simplified calculation of body-surface area. *New England Journal of Medicine*, *317*(17), 1098–1098. [https://doi.org/10.1056/NEJM198710223171717](https://doi.org/10.1056/NEJM198710223171717)

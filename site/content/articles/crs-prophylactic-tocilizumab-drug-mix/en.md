## Introduction

Bispecific antibodies are effective in relapsed/refractory multiple myeloma but frequently cause cytokine release syndrome (CRS) during step-up dosing. At the 2026 American Society of Hematology (ASH) Annual Meeting, Rice et al. reported a retrospective cohort of 2,026 patients from 21 institutions: CRS occurred in 31.5% of patients who received a single prophylactic dose of tocilizumab before step-up dosing and in 53.7% of those who did not ([1](#ref-1)).

That comparison mixes drugs. Patients started elranatamab, linvoseltamab, talquetamab or teclistamab, and the share receiving prophylaxis ranged from 6.9% to 90.0% by drug ([1](#ref-1)). If CRS risk differs between drugs, the different drug mix of the two groups alone produces a difference in CRS proportions. This note reconstructs drug-specific \(2 \times 2\) tables from the integers in the abstract and calculates how much of the crude difference the drug mix explains.

## Scope and sources

The source is the text of ASH 2026 abstract 970 ([1](#ref-1)). According to the abstract, prophylaxis was given once before step-up dosing per institutional protocols, CRS was graded with American Society for Transplantation and Cellular Therapy (ASTCT) consensus criteria, and groups were compared with the chi-square and Wilcoxon rank sum tests. The abstract gives the CRS counts in the prophylaxis and no-prophylaxis groups (76 and 959), the number receiving prophylaxis by drug (elranatamab 43/246, linvoseltamab 18/20, talquetamab 114/804, teclistamab 66/956), drug-specific CRS percentages for three drugs, and that one of the 20 linvoseltamab patients had CRS (a patient who received prophylaxis). It does not report counts by institution, outpatient versus inpatient initiation, timing of CRS or any adjusted analysis.

## Methods

### Reconstructing the \(2 \times 2\) tables {#reconstructing-the-22-tables}

The no-prophylaxis count for each drug is the number initiating minus the number receiving prophylaxis. For each cell, every CRS count from zero to the group size was checked against the abstract's percentage (one decimal); each cell had exactly one matching count. Summed, the reconstructed counts are 76/241 with prophylaxis and 959/1,785 without, matching the abstract (Table 1).

Table 1. Reconstructed CRS counts by drug

| Drug | Prophylaxis: CRS / \(n\) | No prophylaxis: CRS / \(n\) | Share of prophylaxis group | Share of no-prophylaxis group |
| --- | --- | --- | --- | --- |
| Elranatamab | 11/43 (25.6%) | 99/203 (48.8%) | 17.8% | 11.4% |
| Linvoseltamab | 1/18 (5.6%) | 0/2 (0.0%) | 7.5% | 0.1% |
| Talquetamab | 44/114 (38.6%) | 413/690 (59.9%) | 47.3% | 38.7% |
| Teclistamab | 20/66 (30.3%) | 447/890 (50.2%) | 27.4% | 49.9% |
| Total | 76/241 (31.5%) | 959/1,785 (53.7%) | 100% | 100% |

Note: counts for elranatamab, talquetamab and teclistamab were back-calculated from the abstract's percentages and group sizes. For linvoseltamab, 1/18 and 0/2 follow from the abstract's statement that one of 20 patients had CRS and that patient received prophylaxis. Share is the proportion of each group starting the drug.

### Pooling and standardization

With drug as the stratum, Mantel–Haenszel risk ratio and risk difference were calculated. The 95% confidence interval for the risk ratio used the Greenland–Robins variance, and that for the risk difference used the weights $w_d=n_{1d}n_{0d}/N_d$ with the stratum binomial variances $p(1-p)/n$, as $\sum_d w_d^2\,\mathrm{Var}_d/(\sum_d w_d)^2$ (not the Sato or Greenland–Robins risk difference variance). Because the linvoseltamab stratum has only two patients without prophylaxis, estimates were computed for all four drugs and for the three drugs excluding linvoseltamab. Homogeneity of the risk ratio across the three drugs was examined with Cochran's \(Q\) on the log risk ratio.

Direct standardization used the drug mix of the prophylaxis group, $w_d$ (the share of prophylaxis group in Table 1). With $r_{1d}$ and $r_{0d}$ the CRS proportions with and without prophylaxis for drug $d$, and $v_d$ the drug mix of the no-prophylaxis group, the crude difference splits into two terms.

$$
\underbrace{\textstyle\sum_d w_d r_{1d}-\sum_d v_d r_{0d}}_{\text{crude}}
=\underbrace{\textstyle\sum_d w_d (r_{1d}-r_{0d})}_{\text{within drug}}
+\underbrace{\textstyle\sum_d (w_d-v_d)\, r_{0d}}_{\text{composition}} \tag{1}
$$

The first term compares prophylaxis with no prophylaxis in patients with the drug mix of the prophylaxis group; the second is the difference produced by the drug mix alone, without prophylaxis. Because the split depends on the reference mix, the decomposition using the no-prophylaxis mix $v_d$ was also calculated.

For unmeasured confounding, E-values were calculated ([2](#ref-2)). The E-value is the minimum strength of association, on the risk ratio scale, that an unmeasured confounder would need with both prophylaxis and CRS to explain the observed risk ratio fully. For $RR<1$, with $RR^{*}=1/RR$, $E=RR^{*}+\sqrt{RR^{*}(RR^{*}-1)}$.

Calculations used Python 3.12 (numpy, scipy) (`stats.py`).

## Results

### Difference in drug mix

The prophylaxis group contained more talquetamab (47.3%) and linvoseltamab (7.5%), and the no-prophylaxis group more teclistamab (49.9%) (Table 1). CRS proportions without prophylaxis were 59.9% for talquetamab, 50.2% for teclistamab and 48.8% for elranatamab, so the drugs with more CRS were not uniformly concentrated in the prophylaxis group. The prophylaxis group had more talquetamab, with high CRS, and also more linvoseltamab, with 0/2 CRS without prophylaxis. The two imbalances push in opposite directions.

### Crude and pooled differences

Crude CRS proportions were 31.5% with prophylaxis and 53.7% without: risk difference −22.2 percentage points (95% confidence interval −28.5 to −15.9), risk ratio 0.59 (0.48 to 0.71). Within-drug risk ratios were 0.52 for elranatamab, 0.64 for talquetamab and 0.60 for teclistamab, with variation compatible with chance (\(Q = 0.51\), 2 degrees of freedom, \(p = 0.78\)). The Mantel–Haenszel risk ratio was 0.61 (0.51 to 0.74) and risk difference −20.9 points (−27.5 to −14.4) for four drugs, and 0.61 (0.51 to 0.74) and −21.2 points (−27.8 to −14.6) for the three drugs excluding linvoseltamab. Stratifying by drug changed the difference little (Figure 1A).

### Split into composition and within-drug difference

Standardized to the prophylaxis group's drug mix, the no-prophylaxis CRS proportion was 50.8%. In the decomposition of Equation (1), the crude difference of −22.2 points comprised a within-drug difference of −19.2 points and a composition term of −3.0 points (13% of the crude difference). The standardized risk ratio was 0.62. With the no-prophylaxis mix as reference, the within-drug difference was −20.8 points and the composition term −1.4 points.

Almost all of the −3.0-point composition term comes from linvoseltamab: it applies the 0% CRS of two untreated patients to the 7.5% of the prophylaxis group who started linvoseltamab. In the three drugs excluding linvoseltamab, the prophylaxis group had 33.6% CRS against a crude 53.8% without prophylaxis, a crude difference of −20.2 points. The standardized no-prophylaxis proportion was 54.9%; the composition term was +1.1 points and the within-drug difference −21.2 points (Figure 1B). Among the three drugs, the drug mix works slightly against the prophylaxis group.

![Left: CRS proportion by drug with 95% confidence intervals (open squares without prophylaxis, filled circles with prophylaxis). Right: bars splitting the crude difference into composition and within-drug terms, for four drugs and for three drugs excluding linvoseltamab.](shared/crs-prophylactic-tocilizumab-drug-mix/figures/figure1.png)

Figure 1. A: CRS proportion by drug (markers) with Wilson 95% confidence intervals (vertical lines). Counts were reconstructed from the abstract's percentages and group sizes. Open squares, no prophylaxis; filled circles, prophylaxis. B: decomposition by Equation (1) with the prophylaxis group's drug mix as reference (percentage points). Gray, four drugs; hatched, three drugs excluding linvoseltamab.

### Strength of unmeasured confounding required

The E-value was 2.80 for the crude risk ratio of 0.59 (2.16 for the confidence limit 0.71) and 2.64 for the three-drug Mantel–Haenszel risk ratio of 0.61 (2.04 for the limit 0.74). To move the three-drug pooled risk ratio to 1, a confounder other than drug would need risk ratio associations of at least 2.6 with both prophylaxis and CRS.

## Discussion

The difference in drug mix explains little of the drop from 54% to 32%. Across four drugs, the composition term is 13% of the crude difference, and that part rests on two untreated linvoseltamab patients. Among three drugs, the composition term has the opposite sign and the within-drug difference (−21.2 points) is slightly larger than the crude difference reported in the Results (−20.2 points). The similar within-drug risk ratios (0.52 to 0.64) are also consistent with the crude difference not being an artifact of how drugs were mixed.

A difference that survives stratification by drug is still not evidence of a causal effect of prophylaxis. According to the abstract, prophylaxis followed institutional protocols ([1](#ref-1)). Institutions that adopt prophylaxis may also differ in outpatient initiation, how often CRS is assessed and how mild fever is recorded, so institution may affect both prophylaxis and recorded CRS. The prophylaxis group had more prior therapy directed at B-cell maturation antigen (BCMA) (53.7% vs 45.0%) and plasma cell leukemia (12.6% vs 7.8%), and the no-prophylaxis group had higher baseline C-reactive protein (CRP) (median 3 vs 1 mg/dL) ([1](#ref-1)). An E-value of 2.6 is not extreme, and it cannot be ruled out that a factor such as institution, which may shape both treatment policy and recording, is associated this strongly. How strongly institution is associated with recorded CRS, however, cannot be determined from the abstract. The abstract's conclusion that the data demonstrate benefit rests on a comparison unadjusted for drug or institution.

The abstract's p-values need careful reading. The "\(p < 0.0001\)" for CRS reads as a chi-square test on the \(2 \times 2\) table, unadjusted for drug or institution. A Pearson chi-square test on the reconstructed table gives a statistic of 41.8 and \(p = 9.9 \times 10^{-11}\) (`stats.json`). This p-value addresses only whether the difference could be due to chance and says nothing about confounding. Grade ≥3 CRS (3.3% vs 2.0%) was described as similar without a test or interval; 3.3% of the prophylaxis group is about eight patients, too few to conclude equivalence.

Another set of numbers in the abstract has shifting denominators. Infection is reported in 80 patients (33.3%) with prophylaxis and 847 (47.7%) without, but dividing by 241 and 1,785 gives 33.2% and 47.5%. Immune effector cell-associated neurotoxicity syndrome (ICANS) is likewise reported in 240 patients (13.5%) without prophylaxis, but 240/1,785 is 13.4% (the 30 patients, 12.4%, with prophylaxis match the denominator 241). Missing data probably changed the denominators, but the abstract does not say. The CRS counts match the percentages with denominators 241 and 1,785.

## Limitations

Only the abstract's summary numbers were used. Drug-specific counts were back-calculated from percentages; each cell had a single candidate and the totals matched the abstract, but they were not checked against patient data. The only stratum is drug; institution, outpatient versus inpatient initiation, prior therapy and tumor burden were not adjusted for. The Mantel–Haenszel intervals ignore clustering within institutions and may be too narrow. E-values were computed on the risk ratio scale; CRS occurs in more than 30% of patients, so the odds ratio departs substantially from the risk ratio and the odds ratio approximation for E-values cannot be used.

## Conclusion

In drug-specific tables reconstructed from the integers in abstract 970, the drug mix accounts for −3.0 of the −22.2-point difference in CRS between prophylactic tocilizumab and no prophylaxis, and most of that rests on two untreated linvoseltamab patients. Excluding linvoseltamab, the composition term is +1.1 points and the Mantel–Haenszel risk ratio is 0.61 (95% confidence interval 0.51 to 0.74). The drug mix does not explain the difference. Whether the remaining difference can be read as an effect of prophylaxis depends on ruling out confounding, for example by institution, associated with both prophylaxis and CRS by a risk ratio of at least 2.6, which the abstract alone cannot do.

## Data and code availability

Inputs are numbers from the abstract, written in the code. `stats.py` reconstructs the tables and computes Mantel–Haenszel estimates, standardization and decomposition, and E-values, writing `stats.json`; `figures.py` draws Figure 1. Python 3.12, numpy, scipy and matplotlib were used. No random numbers are used. Code, results and run instructions are in the [companion archive](shared/crs-prophylactic-tocilizumab-drug-mix/crs-prophylactic-tocilizumab-drug-mix-companion.zip).

## References

1. <a id="ref-1"></a>Rice, M., Kissam, J., Grajales-Cruz, A., Ye, J. C., Portuguese, A. J., Theprungsirikul, P., Rana, M. S., Corraes, A., Al Hadidi, S., Davis, J. A., Julian, K., Cottini, F., Obrien, T., Janakiram, M., Pan, D., Ferreri, C. J., Yohannan, B., Biran, N., Lin, C., . . . Puglianini, O. (2026, December 14). *Prophylactic tocilizumab prior to bispecific antibody step-up dosing for relapsed/refractory multiple myeloma* [Abstract 970]. 2026 ASH Annual Meeting & Exposition, New Orleans, LA, United States. https://onlineprogram.hematology.org/paper-details.aspx?pid=683908 (Abstract text retrieved December 6, 2026; 49 authors listed.)
2. <a id="ref-2"></a>VanderWeele, T. J., & Ding, P. (2017). Sensitivity analysis in observational research: Introducing the E-value. *Annals of Internal Medicine*, *167*(4), 268–274. https://doi.org/10.7326/M16-2607

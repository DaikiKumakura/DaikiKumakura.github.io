## Introduction

Venetoclax is a BCL-2 inhibitor. In older patients with acute myeloid leukemia (AML) who are unfit for intensive chemotherapy, it is given with azacitidine. In abstract 3354 at the 2026 American Society of Hematology (ASH) Annual Meeting, Zhou et al. compared 151 patients from a multicenter retrospective cohort in China by induction venetoclax dose: 200 mg or less (84 patients; 100 mg, 46; 200 mg, 38) versus the 400-mg reference group (67 patients) ([1](#ref-1)). In cycle 1, the composite complete remission (CRc) rate was 81.3% versus 64.2% (\(p = 0.0196\)) and the overall response rate (ORR) was 92.5% versus 77.6% (\(p = 0.0102\)), higher with the lower dose. The authors concluded that 200 mg or less, with 100 mg preferred, is suitable for induction, while also stating that this conclusion is exploratory, that causality cannot be established and that randomized trials are needed ([1](#ref-1)).

A higher remission rate with a lower dose runs against pharmacological intuition. Because dose was not randomized, differences between patients are the first suspect. Using only the numbers in the abstract, I checked three things: which denominators and tests produced the printed percentages and p values, how much of the difference confounding such as an age imbalance could create, and how reverse causation works when dose is decided during treatment.

## Scope and sources

The source is the text of abstract 3354 ([1](#ref-1)). It gives group sizes, remission and adverse event percentages, \(p\) values, median survival times and, in the subgroup with Eastern Cooperative Oncology Group (ECOG) performance status 0–2, the proportion aged 75 years or older: 87.0% versus 37.5% (\(p < 0.0001\)). The abstract states that the "low-dose had higher proportion ≥75 years", so 87.0% belongs to the low-dose group. It does not report age distribution, ECOG breakdown or genetic risk by group, or how dose was defined (starting dose or dose actually given). I checked only the abstract, not the poster or full methods.

There are three calculations. All inputs are numbers from the abstract, and the code is in the companion archive.

- Denominator check: for each printed percentage, I searched all integer pairs $k/n$ with $n$ no larger than the group size that round to the printed value. I then searched all pairs for both groups to see whether the uncorrected chi-square test, the chi-square test with Yates correction, or Fisher's exact test reproduces the printed \(p\) value.
- Size of confounding: I computed the risk ratio (RR) and E-value ([2](#ref-2)) and, using the bias formula for a binary confounder, how much the age imbalance could move the apparent RR.
- Simulation with no dose effect: assuming remission depends only on age, I generated 20,000 hypothetical cohorts of 80 and 67 patients (random seed 20261206).

## Denominators behind the printed numbers

The cycle-1 CRc rate of 81.3% and ORR of 92.5% are not integers over the 84 patients in the low-dose group (counts here were searched within denominators down to 30 below each group size). The largest denominator of 84 or less that works is 80: 65/80 (81.25%) and 74/80 (92.5%). The cycle-2 values of 85.0% and 93.8% are 68/80 and 75/80. In the 400-mg group, 64.2%, 77.6% and 71.6% are 43/67, 52/67 and 48/67 over all 67 patients. Four low-dose patients appear to have been excluded from response assessment, without explanation in the abstract.

Table 1. Printed and recomputed \(p\) values (two-sided)

| Comparison | Counts used | Printed \(p\) | Chi-square, no correction | Chi-square, Yates | Fisher exact |
| --- | --- | --- | --- | --- | --- |
| CRc cycle 1 | 65/80 vs 43/67 | 0.0196 | 0.0196 | 0.0318 | 0.0245 |
| ORR cycle 1 | 74/80 vs 52/67 | 0.0102 | 0.0102 | 0.0197 | 0.0165 |
| CRc cycle 2 | 68/80 vs 48/67 | 0.048 | 0.048 | 0.076 | 0.067 |
| ORR cycle 2 | 75/80 vs 56/67 | 0.0487 | 0.0487 | 0.0881 | 0.0633 |
| 100 mg CRc cycle 1 | 39/46 vs 43/67 | 0.0278 | 0.0159 | 0.0280 | 0.0187 |
| 100 mg ORR cycle 1 | 45/46 vs 52/67 | 0.0020 | 0.0025 | 0.0059 | 0.0020 |
| 100 vs 200 mg anemia | 13/46 vs 22/36 | 0.0028 | 0.0028 | 0.0058 | 0.0036 |

The \(p\) values of the four main comparisons matched to four digits with the uncorrected chi-square test and denominators of 80 and 67 (Table 1, Figure 1A). Searching all pairs with denominators down to 30 below each group size, this was the only combination that matched both the printed percentages and the \(p\) values. With a denominator of 84, the CRc \(p\) value becomes 0.0203 and does not match. The uncorrected chi-square test gives smaller \(p\) values than the Yates correction or Fisher's exact test. For the two cycle-2 comparisons, the Yates correction gives 0.076 and 0.088 and Fisher's exact test 0.067 and 0.063, all above 5%.

I also found three printing inconsistencies. The cycle-2 ORR of 83.5% in the 400-mg group cannot be made with any denominator of 67 or less. The count 56/67 that reproduces \(p = 0.0487\) is 83.58%, which rounds to 83.6%. The 100-mg ORR of 97.88% cannot be made with 46 or fewer patients either; 45/46 is 97.83%. Its \(p\) value of 0.0020 matched, unlike the others, Fisher's exact test. The 100-mg CRc \(p\) value of 0.0278 matched no test to four digits; the closest was the Yates value of 0.0280. Different tests may have been used for different comparisons. Adverse event percentages in the low-dose group are integers over 82 (for example \(37/82 = 45.1\%\)), but 75.3% in the 400-mg group cannot be made with 67 or fewer patients, and none of the three adverse event \(p\) values could be reproduced with any pair and test. The adverse event population may differ again from the response population. The \(p\) value for anemia, 100 mg versus 200 mg, in Table 1 also matched only when the 61.1% in the 200-mg group was taken as 22/36 rather than out of 38 patients; this denominator also differs from the group size.

## How much an age imbalance can create

For the cycle-1 CRc rate, the RR was 1.27 (95% confidence interval 1.03–1.56, Wald on the log scale) and the difference 17.1 points. The E-value was 1.85 for the point estimate and 1.20 for the confidence limit. An unmeasured confounder associated with both dose group and CRc by an RR of 1.85 or more could fully explain the point estimate; an RR of 1.20 suffices to move the lower limit to 1. For ORR, the E-values were 1.67 and 1.22. In cycle 2, even with the uncorrected test, the 95% confidence intervals of the RR cross 1 (CRc 0.99–1.42, ORR 0.99–1.26).

Age is the only imbalance quantified in the abstract. I assumed that the proportion aged 75 or older in the ECOG 0–2 subgroup (87.0% versus 37.5%) applies to the whole cohort and treated age 75 or older as a binary confounder $U$. Let $R$ be the RR of $U$ on CRc, and $p_1$ and $p_0$ the proportions with $U$ in the low-dose and 400-mg groups. If dose has no effect and only $U$ affects remission, the apparent RR is

$$
\mathrm{RR}_{\mathrm{apparent}}=\frac{1+(R-1)\,p_1}{1+(R-1)\,p_0} \tag{1}
$$

Equation (1) equals the bias ratio from standardizing age strata to the composition of the 400-mg group, assuming the dose effect within strata does not depend on age. To create the observed RR of 1.27 from age alone requires $R = 1.67$: patients aged 75 or older would need a 1.67-fold higher chance of remission than younger patients (Figure 1B). Here I assume that remission is not more likely at age 75 or older ($R \le 1$). I have not verified a source supporting this assumption, and the effect of age on remission in this population is not self-evident. If $R \le 1$, age alone cannot create the observed difference. For example, if older patients were 0.8 times as likely to remit, the age-standardized RR would increase to 1.42. Under this assumption, the age imbalance in the abstract works to hide, not create, a low-dose advantage.

The simulation agreed. With remission determined only by age and the mean CRc rate of the 400-mg group set to 64.2%, at $R = 0.8$ the mean low-dose CRc rate was 57.3% and the low-dose group won significantly in 0.25% of cohorts. At $R = 1$ the share was 2.8% (the one-sided part of the two-sided 5%), and at $R = 1.67$ the rates 81.3% and 64.2% were reproduced and the share was 66.7%.

![Left: printed p values (vertical bars) and p values recomputed with three tests for the main comparisons on a log axis. Right: a curve of the apparent RR that arises without any dose effect, as a function of the RR of age on remission, when the proportions aged 75 or older are 87.0% and 37.5%.](shared/venetoclax-low-dose-remission-bias/figures/figure1.png)

Figure 1. A: printed \(p\) values in abstract 3354 (thick gray vertical bars) and p values recomputed from the counts estimated here (circles, uncorrected chi-square; squares, Yates correction; triangles, Fisher's exact test). B: the apparent RR of CRc rate created by the age imbalance (87.0% versus 37.5% aged 75 or older; the ECOG 0–2 subgroup values applied to the whole cohort as an assumption) when dose has no effect (solid line). The dashed line is the observed cycle-1 RR of 1.27; the dotted line is the age RR of 1.67 needed to reproduce it.

## When dose is decided during treatment

If age cannot explain the difference, another route must make the lower dose look better. One candidate is reverse causation, where dose is set by the course of treatment. The abstract itself raises selection bias, with intolerant patients reduced to 100 mg, as a possible explanation for the shorter survival in the 100-mg group ([1](#ref-1)). This route can run in two directions.

If patients in poor condition were dose-reduced, the low-dose group would collect patients less likely to remit, biasing the difference against the lower dose. The abstract's conclusion also suggests that lower doses were used in patients with ECOG 3–4, older patients and intolerant patients ([1](#ref-1)). That is opposite to the observed direction.

If patients who remitted were dose-reduced, the difference is biased in favor of the lower dose. Here I assume that treatment is interrupted or reduced for cytopenias after the marrow has cleared of blasts, and that response assessment and the reduction decision happen around the same time. I have not verified a source for this practice. Under this assumption, patients who remitted are more likely to be classified as "low dose". Even with no dose effect at all, reproducing the cycle-1 CRc difference requires only that the 108 patients who remitted enter the low-dose group with probability 60.2% and the 39 who did not with probability 38.5%, a ratio of 1.56. For ORR it is 58.7% versus 28.6% (2.06-fold). The abstract says groups were defined by "induction dose" but does not say whether this was the starting dose or the dose actually given during the cycle. If it was the starting dose, this route does not operate.

The other route is the definition of remission. CRc combines complete remission (CR) with CR with incomplete hematologic recovery (CRi) and related categories, and the assessment depends on the degree of neutrophil and platelet recovery ([3](#ref-3)). With a less myelosuppressive lower dose, counts recover faster, so the same leukemic response may more easily be classified as CR or CRi. The abstract's finding of fewer grade 3 or higher cytopenias in the low-dose group is consistent with this route.

Beyond these, differences in center policy, changes in supportive care over the enrollment period (2021–2025) and the handling of cytochrome P450 3A (CYP3A) inhibitors could confound. The abstract says patients with venetoclax drug interactions were excluded but does not give the criteria.

## Discussion

The \(p\) values of the main comparisons in the abstract were reproduced using a low-dose denominator of 80 rather than 84 and the uncorrected chi-square test. The uncorrected test is widely used for \(2 \times 2\) tables and is not wrong in itself. However, for two of the four main comparisons, those in cycle 2, both the Yates correction and Fisher's exact test give \(p\) values above 5%, so the statement that significance was "maintained" depends on the choice of test. The cycle-1 differences had \(p < 0.05\) with every test.

On confounding, an E-value of 1.85 is not large. A single factor associated with both dose group and remission by an RR of about 2 would erase the point estimate. Yet the age imbalance quantified in the abstract runs the other way if the ECOG 0–2 values apply to the whole cohort and remission is not more likely at age 75 or older, and adjusting for age could widen the difference. Explaining the low-dose advantage by confounding requires a factor other than age, such as the distribution of genetic risk, or dose reduction among patients who remitted. The abstract does not allow these to be distinguished.

The abstract does not report whether groups were defined by starting or actually given dose, the order of response assessment and dose reduction, genetic risk (European LeukemiaNet classification ([3](#ref-3))) and age by group, or CR rates excluding CRi, so the two routes cannot be told apart.

## Limitations

I used only summary values from the abstract, without individual patient data. Counts were back-calculated from printed percentages, and the denominator of 80 is only an estimate, as the single combination within the search range matching both the percentages and the \(p\) values. The age imbalance comes from the ECOG 0–2 subgroup, whose size is not given in the abstract; applying it to the whole cohort is an assumption. That remission is not more likely at age 75 or older, and that treatment is interrupted or reduced for cytopenias after remission, are also assumptions not verified against sources. Equation (1) and the simulation limit confounding to one binary variable and assume a constant dose effect within strata. The calculation for dose reduction among patients who remitted shows how large such a route would need to be if it existed; it does not show that it occurred.

## Conclusion

The cycle-1 remission difference in abstract 3354 (CRc 81.3% versus 64.2%) was reproduced as printed with denominators of 80 and 67 and the uncorrected chi-square test. The cycle-2 differences cross the 5% boundary depending on the choice of test. The age imbalance reported in the abstract (87.0% versus 37.5% aged 75 or older) comes from the ECOG 0–2 subgroup; applying it to the whole cohort and assuming that remission is not more likely at age 75 or older, it works against the lower dose and does not explain the difference. Creating the difference from age alone would require a 1.67-fold higher remission rate at age 75 or older. What could explain it are reverse causation (an assumed route), in which patients who remitted were later dose-reduced, and remission definitions that require count recovery; with these, the same difference can arise without any dose effect. From the information in the abstract, it cannot be concluded that a lower dose raises the remission rate.

## Data and code availability

All inputs are numbers from the abstract and are written in the code. `denominators.py` searches denominators and recomputes \(p\) values, writing `denominators.json`; `confounding.py` computes RRs, E-values, bias and the simulation, writing `confounding.json`; `figures.py` produces Figure 1. I used Python 3.12 with numpy, scipy and matplotlib. The random seed is 20261206. The code, results and run instructions are in the [companion archive](shared/venetoclax-low-dose-remission-bias/venetoclax-low-dose-remission-bias-companion.zip).

## References

1. <a id="ref-1"></a>Zhou, Z., Wang, Y., Jiang, P., Chen, H., Yu, Y., Sun, J., Luo, Y., Jiang, Y., Jiang, W., Guo, J., Zhou, S., Yu, H., Luo, W., Yang, L., Zhou, G., Zhou, X., Chen, X., Jiang, C., Yao, G., . . . Xia, Y. (2026, December 13). *Associations of venetoclax dose with efficacy and safety in older, newly diagnosed patients with acute myeloid leukemia ineligible for intensive chemotherapy: A multicenter retrospective study* [Abstract 3354]. 2026 ASH Annual Meeting & Exposition, New Orleans, LA, United States. https://onlineprogram.hematology.org/paper-details.aspx?pid=694935 (Abstract text retrieved December 6, 2026; 29 authors listed; abstract text only.)
2. <a id="ref-2"></a>VanderWeele, T. J., & Ding, P. (2017). Sensitivity analysis in observational research: Introducing the E-value. *Annals of Internal Medicine*, *167*(4), 268–274. https://doi.org/10.7326/M16-2607
3. <a id="ref-3"></a>Döhner, H., Wei, A. H., Appelbaum, F. R., Craddock, C., DiNardo, C. D., Dombret, H., Ebert, B. L., Fenaux, P., Godley, L. A., Hasserjian, R. P., Larson, R. A., Levine, R. L., Miyazaki, Y., Niederwieser, D., Ossenkoppele, G., Röllig, C., Sierra, J., Stein, E. M., Tallman, M. S., . . . Löwenberg, B. (2022). Diagnosis and management of AML in adults: 2022 recommendations from an international expert panel on behalf of the ELN. *Blood*, *140*(12), 1345–1377. https://doi.org/10.1182/blood.2022016867

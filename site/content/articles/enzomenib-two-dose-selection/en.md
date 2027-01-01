## Introduction

Enzomenib is an oral inhibitor of the menin–KMT2A interaction. At the 2026 American Society of Hematology (ASH) Annual Meeting, Papayannidis et al. reported a dose optimization in 56 patients with relapsed or refractory acute myeloid leukemia (AML) carrying an NPM1 mutation (NPM1m), treated with 200 mg twice daily (BID; 26 patients) or 300 mg BID (30 patients) ([1](#ref-1)). The rate of complete remission or complete remission with partial hematologic recovery (CR/CRh) was 35% at 200 mg and 43% at 300 mg. QTc prolongation (prolongation of the heart-rate-corrected QT interval, any grade) occurred in 1 patient at 200 mg and 4 at 300 mg. Median time to CR/CRh was 3.2 months at 200 mg and 1.9 months at 300 mg. The authors concluded that 300 mg gave a higher and faster CR/CRh rate without added toxicity and selected it as the recommended phase 2 dose ([1](#ref-1)).

Efficacy points toward 300 mg and QTc prolongation toward 200 mg. Using only the abstract's numbers, this note asks whether either difference can be told apart from chance, and, if efficacy and QTc prolongation are combined into one criterion, at what weight the selected dose switches.

## Scope and sources

The source is the text of ASH 2026 abstract 5152 ([1](#ref-1)). The abstract says only that patients "received ENZO 200 mg or 300 mg BID"; it does not state whether doses were randomized or enrolled sequentially. The primary endpoints were safety and tolerability. Response rates are given as percentages only, without denominators (evaluable patients).

I took the response denominators to be the treated patients per group (26 and 30) and back-calculated counts from the percentages. Exactly one count matches each rounded percentage: CR/CRh 9/26 (34.6%) and 13/30 (43.3%); objective response rate (ORR) 14/26 and 17/30. QTc prolongation, serious adverse events (69.2% and 56.7%; 18/26 and 17/30), febrile neutropenia (30.8% and 20.0%; 8/26 and 6/30), differentiation syndrome (3 and 2 patients), and dose reduction (11.5% and 13.3%; 3/26 and 4/30) and discontinuation (15% and 13%; 4/26 and 4/30) due to adverse events were also compared, covering every group-level safety number in the abstract. The one grade 3 differentiation syndrome event occurred at 200 mg, and no differentiation syndrome led to permanent discontinuation. The abstract does not report QTc grades; it says all events recovered or resolved.

I computed Clopper–Pearson exact 95% confidence intervals for each proportion, Newcombe 95% confidence intervals for the difference (\(300\ \mathrm{mg} - 200\ \mathrm{mg}\)), two-sided Fisher exact tests, and, as a rough guide, the per-group sample size needed for 80% power (two-sided 5%) if the observed difference were the true difference (normal approximation). Random seed 20261206.

## Can the two-dose differences be told apart from chance?

CR/CRh was 9/26 (34.6%, 95% CI 17.2–55.7%) at 200 mg and 13/30 (43.3%, 25.5–62.6%) at 300 mg: a difference of 8.7 percentage points (95% CI −16.2 to 31.9 points), Fisher exact \(p = 0.59\). QTc prolongation was 1/26 (3.8%, 0.1–19.6%) and 4/30 (13.3%, 3.8–30.7%): a difference of 9.5 points (−7.6 to 26.1 points), \(p = 0.36\) (Figure 1A).

Both intervals include 0 and are about 40 points wide. Even if the observed differences were true, 80% power would need about 487 patients per group for CR/CRh and about 133 for QTc prolongation (a rough guide from the normal approximation, which is crude for small proportions such as QTc prolongation). With 56 patients, neither difference can be meaningfully separated from chance.

The other endpoints behave the same way. The ORR difference was 2.8 points (−21.8 to 27.2 points, \(p = 1.0\)), serious adverse events −12.6 points (−35.1 to 12.4 points, \(p = 0.41\)), febrile neutropenia −10.8 points (−32.7 to 11.7 points, \(p = 0.38\)), differentiation syndrome −4.9 points (−23.0 to 11.6 points, \(p = 0.65\)), dose reduction due to adverse events 1.8 points (−17.4 to 19.8 points, \(p = 1.0\)), and discontinuation −2.1 points (−21.9 to 16.7 points, \(p = 1.0\)). Serious adverse events, febrile neutropenia, and differentiation syndrome were less frequent at 300 mg, so the safety endpoints do not uniformly favor 200 mg (Figure 1A).

![Left: differences, 300 mg minus 200 mg, with Newcombe 95% confidence intervals for eight endpoints. Right: posterior probability that 300 mg has the higher composite score as a function of the weight lambda.](shared/enzomenib-two-dose-selection/figures/figure1.png)

Figure 1. A: difference between 300 mg and 200 mg (percentage points) with Newcombe 95% confidence intervals. Filled circles are efficacy endpoints, open squares safety endpoints. Labels give counts in the 300 mg and 200 mg groups (denominators assumed to be treated patients). B: probability that 300 mg has the higher composite score \(U = \text{CR/CRh rate} - \lambda \times \text{QTc prolongation rate}\), using posteriors from independent Jeffreys priors on each proportion. The dashed line marks \(\lambda = 0.92\), where the dose selected on the observed values switches; the dotted line marks probability 0.5.

## Where does a composite criterion switch dose?

To combine efficacy and QTc prolongation, I used the simplest linear criterion:

$$
U = p_{\mathrm{CR/CRh}} - \lambda\, p_{\mathrm{QTc}} \tag{1}
$$

$\lambda$ (dimensionless) is the number of CR/CRh responses counted as lost per QTc prolongation event. Under Equation (1), 300 mg is selected when the CR/CRh difference $\Delta_{\mathrm{CR}}$ exceeds $\lambda\,\Delta_{\mathrm{QTc}}$, so the switch point is $\lambda^{*}=\Delta_{\mathrm{CR}}/\Delta_{\mathrm{QTc}}$. On the observed values, $\lambda^{*} = 0.0872/0.0949 = 0.92$. Written with an efficacy weight $w$ and a QTc weight $1-w$, this is $w^{*} = 0.52$. Counting one QTc prolongation event as roughly equal to one CR/CRh response is enough to switch the dose selected on the observed values to 200 mg.

The switch point is itself uncertain. With Jeffreys priors (\(\mathrm{Beta}(0.5,\ 0.5)\)) on each group's proportions, assuming independence between groups and between endpoints, and 200,000 posterior draws, the probability that 300 mg has the higher \(U\) was 0.75 at $\lambda = 0$ (efficacy only), 0.49 at $\lambda = 1$, 0.31 at $\lambda = 2$ and 0.17 at $\lambda = 5$ (Figure 1B). Even ignoring QTc prolongation and selecting on efficacy alone, the probability that 300 mg is better is only three in four.

The data do not determine $\lambda$. A mild, reversible QTc prolongation deserves a small weight; one that leads to fatal arrhythmia deserves a large one. The abstract does not report grades, so it does not supply the information needed to set this weight either.

## Discussion

In the two-dose comparison of abstract 5152, neither the 8.7-point CR/CRh difference nor the 9.5-point QTc prolongation difference can be told apart from chance. The authors' statement that 300 mg had a higher CR/CRh rate is true of the observed values, but at this sample size even the direction of the difference is uncertain. "No added toxicity" should likewise be read, given that QTc prolongation went from 1 to 4 patients, as an increase that was not detected rather than one that was excluded. A non-significant result is not evidence of equivalence.

The missing description of dose assignment matters for the conclusion. Median age was 69 and 64 years and median prior therapies 2 and 1.5 in the 200 mg and 300 mg groups, so the 300 mg group was younger and less pretreated ([1](#ref-1)). If enrollment was sequential, enrollment period and patient characteristics are mixed into the dose difference. The difference in progression to allogeneic stem cell transplantation (7/30 vs 2/26) likewise cannot be attributed to dose rather than patient characteristics from the abstract.

The composite calculation shows that the dose choice depends strongly on the relative weight of efficacy and QTc prolongation. On the observed values, any weight above 0.92 selects 200 mg. However, serious adverse events, febrile neutropenia, and differentiation syndrome were less frequent at 300 mg, so adding more safety endpoints could move the switch point in favor of 300 mg; those differences are also indistinguishable from chance. The abstract itself cites other information that could support 300 mg beyond the CR/CRh difference: ORR 52% and CR/CRh 44% in the phase 1 dose escalation (200 to 400 mg BID), a short half-life of 2 to 5 hours designed to widen the therapeutic window, median time to CR/CRh (1.9 vs 3.2 months), progression to allogeneic stem cell transplantation (7/30 vs 2/26), and duration of transfusion independence (190 vs 137 days, with transfusion independence rates of 65% vs 74%) ([1](#ref-1)). The dose-group comparisons, however, all rest on the same 56 patients and share the same sample-size uncertainty and assignment problem. The CR/CRh difference in these 56 patients alone cannot support choosing 300 mg; the choice is an overall judgment combining these endpoints with the phase 1 results.

## Limitations

I used only summary values from the abstract. The response denominators were assumed to be the treated patients; different evaluable numbers would change the counts and intervals. QTc grades, the nature of serious adverse events, and how response and toxicity overlap in the same patients are not reported, so the composite was limited to a linear combination of group-level proportions, assuming independence between groups and between endpoints. Updates after the data cutoff (May 15, 2026) are not reflected.

## Conclusion

In a comparison of 26 and 30 patients, neither CR/CRh 35% vs 43% (9/26 vs 13/30; difference 8.7 points, 95% CI −16.2 to 31.9) nor QTc prolongation in 1 vs 4 patients (difference 9.5 points, −7.6 to 26.1) can be told apart from chance; if these differences were true, 80% power would need about 487 patients per group for CR/CRh and about 133 for QTc prolongation. Under a criterion of CR/CRh rate minus \(\lambda\) times the QTc prolongation rate, the dose selected on the observed values switches to 200 mg when \(\lambda\) exceeds 0.92, and, assuming independence between groups and endpoints, even at \(\lambda = 0\) the posterior probability that 300 mg is better is 0.75. The abstract does not mention randomization and gives no basis for treating the difference between the two groups as an effect of dose.

## Data and code availability

Inputs are numbers from the abstract, written in the code. `stats.py` computes the intervals, tests, required sample sizes and composite criterion and writes `stats.json`; `figures.py` draws Figure 1. Python 3.12, numpy, scipy and matplotlib were used. Random seed 20261206. Code, results and run instructions are in the [companion archive](shared/enzomenib-two-dose-selection/enzomenib-two-dose-selection-companion.zip).

## References

1. <a id="ref-1"></a>Papayannidis, C., Zeidner, J. F., Erba, H., Fukushima, K., Shima, T., Cluzeau, T., et al. (2026, December 14). *Enzomenib dose optimization and determination of the recommended phase 2 dose in patients (pts) with relapsed or refractory NPM1m acute leukemia* [Abstract 5152]. 2026 ASH Annual Meeting. [https://onlineprogram.hematology.org/paper-details.aspx?pid=682745](https://onlineprogram.hematology.org/paper-details.aspx?pid=682745) [Cited 2026 Dec 6.]

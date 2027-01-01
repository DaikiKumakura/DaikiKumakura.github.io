## Introduction

In clinical trial pre-screening, extracting a patient's history from free-text notes is often the rate-limiting step. At the 2026 American Society of Hematology (ASH) Annual Meeting, Norberg et al. reported a large language model (LLM; Claude) pipeline that extracted trial-relevant phenotypes from 5,225 clinical notes of 734 patients with relapsed/refractory multiple myeloma treated with BCMA-directed CAR T-cell therapy, and compared the results with a human-curated database ([1](#ref-1)).

One of the phenotypes was prior plasma cell leukemia (PCL). Among 325 evaluable patients, agreement between the LLM and the database was 97.2%, prevalence was 3.7%, and Cohen's kappa was 0.63. After a physician adjudicated the discordant cases, agreement rose to 99.4% ([1](#ref-1)). Agreement above 97% with a kappa of only 0.63 is often explained by the "kappa paradox": kappa falls when prevalence is low ([2](#ref-2), [3](#ref-3)).

This note checks whether that explanation applies, using only the abstract's numbers. I reconstructed the \(2 \times 2\) tables consistent with the abstract and calculated kappa and raw agreement across prevalences, together with the prevalence- and bias-adjusted kappa (PABAK). I then examined what a design that adjudicates only discordant cases cannot measure. As a comparison, I used abstract 2572 from the same meeting, which extracted Deauville scores ([4](#ref-4)).

## Scope and sources

The subject is the text of ASH 2026 abstract 4333 ([1](#ref-1)). The comparator is a "human-curated database," and the abstract does not treat it as a confirmed ground truth. The abstract does not state whose positive proportion the 3.7% prevalence refers to. I took it as the positive proportion of one rater (assumed to be the database). Given 12 positives for that rater, assigning them to either rater only transposes the table, and kappa is the same. If the prevalence was computed from the average of both raters or from the adjudicated reference, the positive count itself would change (see Limitations).

The calculations are as follows (`kappa_tables.py` in the [companion archive](shared/llm-database-agreement-kappa-prevalence/llm-database-agreement-kappa-prevalence-companion.zip)).

- Table reconstruction: among 325 patients, I searched for the integer positive counts that round to 3.7% and agreement counts that round to 97.2%, and calculated kappa for every consistent \(2 \times 2\) table. Kappa is defined from the observed agreement $p_o$ and the chance agreement $p_e$, computed from the two raters' positive proportions $p_1, p_2$:

$$
\kappa=\frac{p_o-p_e}{1-p_e},\qquad p_e=p_1p_2+(1-p_1)(1-p_2) \tag{1}
$$

- Auxiliary indices: the maximum kappa given the marginals, PABAK ($2p_o-1$), and the prevalence and bias indices ([3](#ref-3)). The 95% confidence interval of kappa for the reconstructed table was obtained from 20,000 multinomial bootstrap resamples (seed 20261206).
- Dependence on prevalence: kappa was calculated for prevalences from 1% to 50%, once with agreement held fixed and once with sensitivity and specificity held fixed.

## Only one table fits the abstract

Among 325 patients, the only positive count that rounds to 3.7% is 12, and the only agreement count that rounds to 97.2% is 316. There are therefore 9 discordant cases. Letting $b$ be the number of "database positive, LLM negative" cases among them, $b$ can take 10 values from 0 to 9, and kappa ranges from 0.391 to 0.714 (Figure 1A). Only the table with $b=4$ gives a kappa that rounds to 0.63.

Table 1. The \(2 \times 2\) table consistent with the PCL results of abstract 4333

| | LLM positive | LLM negative | Total |
| --- | --- | --- | --- |
| Database positive | 8 | 4 | 12 |
| Database negative | 5 | 308 | 313 |
| Total | 13 | 312 | 325 |

Note: if the prevalence is the LLM's positive proportion, the table is transposed (4 and 5 swap). Kappa is the same.

This table gives kappa 0.626 (bootstrap 95% confidence interval 0.354 to 0.830) and PABAK 0.945. Taking the database as the reference, the LLM's sensitivity is 8/12 (66.7%), positive predictive value 8/13 (61.5%), and specificity 308/313 (98.4%). The abstract states that sensitivity and specificity were calculated, but the PCL values are not in the text ([1](#ref-1)).

The marginals (12 and 13) are nearly equal, and the maximum kappa attainable with them is 0.958. What lowers kappa is therefore not a difference in the raters' positive proportions. It is that 9 cases were positive by only one rater, against 8 cases positive by both.

## Prevalence explains the high agreement

How prevalence matters depends on what is held fixed (Figure 1B).

With agreement fixed at 316/325, kappa is 0.611 at 3.7% prevalence, 0.846 at 10%, and 0.945 at 50% (assuming equal positive proportions for both raters). This is the kappa paradox: at the same agreement, kappa is smaller when prevalence is lower. However, a rater with unchanged performance would show different agreement at a different prevalence, so this is not a comparison at fixed performance.

With the sensitivity of 8/12 and specificity of 308/313 from Table 1 held fixed, agreement falls from 97.2% at 3.7% prevalence to 92.1% at 20% and 82.5% at 50%. Kappa is 0.626, 0.724, and 0.651, without large changes. At 50%, kappa and PABAK coincide (0.651).

Table 2. Indices with sensitivity and specificity fixed at Table 1

| Prevalence | Raw agreement | Kappa | PABAK |
| --- | --- | --- | --- |
| 3.7% | 97.2% | 0.626 | 0.945 |
| 10% | 95.2% | 0.711 | 0.905 |
| 20% | 92.1% | 0.724 | 0.841 |
| 50% | 82.5% | 0.651 | 0.651 |

So the 3.7% prevalence explains the height of the 97.2% agreement, not the lowness of kappa. With 313 database-negative cases, nearly all agreed on, raw agreement barely reflects the disagreement among positive cases. A kappa of 0.63 broadly reflects how weak the agreement is among cases called positive. PABAK 0.945 is sometimes described as an index with the effect of prevalence removed, but here it merely restates an agreement dominated by negative cases ([3](#ref-3)).

In an independently curated, blinded held-out cohort, the abstract reports agreement of 79.1% for drug exposure status (weighted kappa 0.74), 81.2% for active extramedullary disease, and 98.6% for PCL. It suggests that the held-out cohort being more class-balanced may account for the lower raw agreement despite a similar weighted kappa, but this explanation concerns drug status and the other features whose agreement fell ([1](#ref-1)). PCL agreement rose from 97.2% in the development cohort to 98.6%, the opposite direction. The held-out cohort's PCL prevalence and kappa are not in the abstract, so they cannot be compared with Table 2.

![Left: kappa, maximum kappa, and PABAK for the 10 2×2 tables consistent with 12 positives and 316 agreements for PCL in abstract 4333. Right: kappa and raw agreement across prevalence.](shared/llm-database-agreement-kappa-prevalence/figures/figure1.png)

Figure 1. A: \(2 \times 2\) tables consistent with 12/325 positives and 316/325 agreement. The horizontal axis is the number $b$ of database-positive, LLM-negative cases. Black circles: Cohen's kappa; white squares: maximum kappa given the marginals; dotted line: PABAK (0.945 for all tables); gray band: rounding range of the reported kappa 0.63. B: kappa with agreement fixed at 316/325 (dashed), and kappa (solid) and raw agreement (dotted) with sensitivity 8/12 and specificity 308/313 fixed. The vertical line marks 3.7% prevalence. The dashed curve falls below 0 at low prevalence and is cut at the bottom of the panel.


## Deauville scores as a comparison

Abstract 2572 compared Deauville scores (a 5-point scale) extracted by an LLM from PET/CT reports with scores built by separately processing clinical notes (C-scores); 1,398 of 1,495 reports (93.5%) agreed, with kappa 0.914 ([4](#ref-4)). Whether the kappa was weighted is not stated. The C-score is not an image-adjudicated reference, and the abstract lists reliance on it as the comparator as a limitation ([4](#ref-4)). Assuming unweighted kappa and solving Equation (1) backwards gives a chance agreement of 0.246. The theoretical minimum chance agreement for five categories is 0.20, so 0.246 requires scores spread almost evenly. That is possible if baseline reports (mostly scores 4 to 5) are mixed with post-treatment reports, but if the kappa was weighted, chance agreement would not be this value and the comparison below would not hold. If reports are spread widely across the five scores, chance agreement is small and kappa approaches raw agreement. The 5-category PABAK ($(5p_o-1)/4$) is 0.919, almost the same as the reported kappa.

For PCL in abstract 4333, chance agreement is 0.926 (Table 1), so only a small part of the 97.2% agreement exceeds chance. The gap between agreement and kappa is large in abstract 4333 and small in abstract 2572 because of the difference in chance agreement (0.926 versus 0.246). The kappa of 0.63 in abstract 4333 itself, however, reflects weak agreement among positive cases, as shown above, and is not explained by the distribution alone. Abstract 2572 does not report the score distribution either, so this interpretation depends on the assumption of unweighted kappa.

## A design that adjudicates only discordant cases

Abstract 4333 had a physician re-review the discordant cases to create an "adjudicated reference" and recalculated agreement with the LLM ([1](#ref-1)). For PCL, agreement rose from 97.2% to 99.4%. The only agreement count among 325 that rounds to 99.4% is 323, so 7 of the 9 discordant cases were adjudicated in the LLM's favor.

In this design, the 316 concordant cases are not re-reviewed and are taken as correct. Agreement after adjudication therefore cannot fall below agreement before it. Even if the adjudicator is always right, the only LLM errors that can be measured are those where the database was right and the LLM wrong; cases where both made the same error are invisible. For example, suppose the adjudicated reference has 13 positives, the LLM detects 12 of them, and 2 discordant cases remain. Agreement is 99.4% and apparent sensitivity is 12/13 (92.3%). If 2 further PCL cases were missed by both, true sensitivity is 12/15 (80.0%), while agreement stays at 99.4%.

For a feature like PCL with only a dozen or so positives, a few such invisible errors change sensitivity substantially. The rise in agreement is evidence that the LLM found omissions in the database, but it does not show that the LLM's accuracy is 99.4%. Abstract 2572 lists the absence of an image-adjudicated gold standard as a limitation and states that adjudicated validation is ongoing ([4](#ref-4)).

Kappa after adjudication is not reported for PCL in abstract 4333. With 2 discordant cases and 8 to 16 reference positives assumed, kappa would be 0.854 to 0.938. This range depends on the assumed number of positives.

The abstract contains other numbers whose consistency cannot be checked from the text alone. For active extramedullary disease, agreement was 80.3% among 142 patients (implying 28 discordant cases), yet 53 discordant cases were re-reviewed by a physician. For drug exposure and refractoriness, agreement before adjudication was 86.1%, while the post-adjudication comparison gives agreement with the original database as 88.6% ([1](#ref-1)). The units counted may differ between sections, but this cannot be verified from the abstract.

## Limitations

This note uses only the abstracts' summary values, not patient-level data. Table 1 is determined uniquely under the assumptions that the prevalence is one rater's positive proportion and that the kappa is unweighted Cohen's kappa. If the prevalence was calculated from the adjudicated reference or a different denominator, the table would change. The fixed-sensitivity-and-specificity calculation assumes that performance does not depend on prevalence. The chance agreement for abstract 2572 depends on the assumption that its kappa is unweighted. The adjudication example illustrates a property of the numbers and does not show that missed cases actually exist.

## Conclusion

Only one \(2 \times 2\) table, up to transposition, fits the PCL numbers of abstract 4333 (325 patients, agreement 97.2%, prevalence 3.7%, kappa 0.63): 8 cases positive by both and 9 discordant (4 and 5). The 3.7% prevalence explains the high agreement, not the low kappa. A kappa of 0.63 reflects that, of 12 to 13 positives, only 8 were agreed on by both. PABAK 0.945 hides this weakness. Agreement of 99.4% after adjudicating only the discordant cases cannot measure errors shared by both raters, so it can be read only as an upper bound on the LLM's accuracy.

## Data and code availability

Inputs are the abstracts' values, written in the code. `kappa_tables.py` performs the table reconstruction and calculates kappa, PABAK, the bootstrap interval, and the dependence on prevalence, writing `kappa_tables.json`; `figures.py` produces Figure 1. Python 3.12, numpy, and matplotlib were used. The random seed is 20261206. The code, results, and instructions are in the [companion archive](shared/llm-database-agreement-kappa-prevalence/llm-database-agreement-kappa-prevalence-companion.zip).

## References

1. <a id="ref-1"></a>Norberg, R., Bhabad, O., Kim, M., Grullon-Polanco, L., Duca, A., Merritt, E. C., et al. (2026, December 13). *Extracting trial-relevant myeloma phenotypes from longitudinal notes with a large language model in patients receiving BCMA-directed CAR T-cell therapy* [Abstract 4333]. 2026 ASH Annual Meeting. [https://onlineprogram.hematology.org/paper-details.aspx?pid=684341](https://onlineprogram.hematology.org/paper-details.aspx?pid=684341) [Cited 2026 Dec 6.]
2. <a id="ref-2"></a>Feinstein, A. R., & Cicchetti, D. V. (1990). High agreement but low kappa: I. The problems of two paradoxes. *Journal of Clinical Epidemiology*, *43*(6), 543–549. [https://doi.org/10.1016/0895-4356(90)90158-L](https://doi.org/10.1016/0895-4356%2890%2990158-L)
3. <a id="ref-3"></a>Byrt, T., Bishop, J., & Carlin, J. B. (1993). Bias, prevalence and kappa. *Journal of Clinical Epidemiology*, *46*(5), 423–429. [https://doi.org/10.1016/0895-4356(93)90018-V](https://doi.org/10.1016/0895-4356%2893%2990018-V)
4. <a id="ref-4"></a>Gaur, J., Gautam, V., Zhang, C., Long, J. P., Mescher, B., Neelapu, S. S., et al. (2026, December 12). *LLM-automated deauville score extraction from serial PET/CT reports reproduces overall survival stratification after CAR T-cell therapy for B-cell lymphoma* [Abstract 2572]. 2026 ASH Annual Meeting. [https://onlineprogram.hematology.org/paper-details.aspx?pid=684347](https://onlineprogram.hematology.org/paper-details.aspx?pid=684347) [Cited 2026 Dec 6.]

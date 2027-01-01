## Introduction

In vivo CAR-T therapy gives patients a vector that delivers a CAR gene to T cells, so that CAR-T cells are made inside the body. It needs no apheresis, no ex vivo cell manufacturing and no lymphodepleting chemotherapy. The first clinical data appeared in 2025 and 2026, all from phase 1 dose-escalation studies with a handful of patients per dose. One purpose of dose escalation is to choose the recommended phase 2 dose. When 6 of 6 patients respond in a six-patient cohort, how much can be said about whether that dose is enough, or whether a higher dose would raise the response rate?

I checked published in vivo CAR-T numbers against primary sources and, using only those numbers, made three calculations: exact Clopper–Pearson 95% confidence intervals for each dose cohort, the probability that two six-patient cohorts can detect a difference in response rate, and how far a Bayesian model that is monotone in dose narrows the recommended dose.

## Scope and sources

For four candidate products I checked the dose-level numbers in the original conference abstracts, papers and company releases (Table 1). Numbers that appear only in news articles are not used.

Table 1. Primary sources checked and availability of dose-level data

| Product (target, vector) | Primary source checked | Dose-level data | Used here |
| --- | --- | --- | --- |
| LB2501 (CD19/CD20, lentiviral) | Press release and EHA 2026 recap slides filed with the SEC; NCT07002112 ([1](#ref-1), [2](#ref-2)) | DL1 \(n = 6\) (4 at \(2 \times 10^{8}\) TU, 2 at \(5 \times 10^{8}\) TU), DL2 \(n = 6\) (\(1 \times 10^{9}\) TU) | ORR, CR, CRS, CAR-T expansion by dose |
| ESO-T01 (BCMA, lentiviral) | Nature Medicine phase 1 paper, abstract ([3](#ref-3)) | Single dose \(0.2 \times 10^{9}\) TU, \(n = 5\) | Confidence interval only |
| CT1182 (CD19/CD20, lentiviral) | Company press release via PR Newswire ([4](#ref-4)) | 6 patients pooled over \(1.2 \times 10^{8}\)–\(7.2 \times 10^{8}\) TU | Confidence interval only |
| KLN-1010 (BCMA, lentiviral) | Company press release (reprint); ASH 2025 abstract ([5](#ref-5), [6](#ref-6)) | 18 patients dosed; no responses by dose level | Not used |

Note: ORR, objective response rate; CR, complete response; CRS, cytokine release syndrome; TU, transducing units; DL, dose level.

LB2501 was the only product for which I could confirm responses by dose. According to the EHA 2026 recap slides that Legend Biotech filed with the US Securities and Exchange Commission (SEC) (covering abstract LB5006), 12 patients had been dosed by the 1 April 2026 cutoff: 6 at DL1, of whom 4 received \(2 \times 10^{8}\) TU and 2 received \(5 \times 10^{8}\) TU, and 6 at DL2, all at \(1 \times 10^{9}\) TU ([2](#ref-2)). The response rate is given as 6/6 at DL2 and 6/12 overall ([1](#ref-1), [2](#ref-2)), and subtracting these two ORRs, both with the number dosed as denominator, gives 0/6 at DL1. The sources do not state the number of response-evaluable patients, so this assumes that all 12 were evaluable, 6 at DL1 and 6 at DL2. The DL1 split (0/4 at \(2 \times 10^{8}\) TU and 0/2 at \(5 \times 10^{8}\) TU) follows from the same assumption. The planned DL3 is \(2 \times 10^{9}\)–\(4 \times 10^{9}\) TU and had not been dosed at the cutoff ([2](#ref-2)). CRS occurred in 33.3% (2/6) at DL1 and 100% (6/6) at DL2, all grade 1–2. CAR-T expansion by qPCR was detected in 5/6 at DL1 and 6/6 at DL2 ([2](#ref-2)). According to the slides, median follow-up was 2.3 months (range 2.0–4.5) at DL2 and 4.0 months (2.0–7.9) overall ([2](#ref-2)).

ESO-T01 was given at a single dose of \(0.2 \times 10^{9}\) TU; 4 of 5 patients responded, 3 with stringent complete remission ([3](#ref-3)). The trial was stopped early in 2025, and no further patients were enrolled ([3](#ref-3)). CT1182 produced 3 CRs and 2 PRs (partial responses) in 6 patients, but the numbers are pooled over \(1.2 \times 10^{8}\)–\(7.2 \times 10^{8}\) TU with no split by dose. The release says only that a CR was seen at the starting dose ([4](#ref-4)). KLN-1010 was given to 18 patients and reportedly produced responses in all evaluable patients, but the release gives neither responses by dose nor the number of evaluable patients ([5](#ref-5)). The ASH 2025 abstract covers the first 3 patients and gives no dose-level numbers ([6](#ref-6)). I therefore did not use KLN-1010 in the calculations. Dose units (TU per patient, IU/kg) and vectors differ across products, so I make no cross-product dose comparisons.

## Methods

Every proportion has a Clopper–Pearson 95% confidence interval. DL1 and DL2 of LB2501 were compared by Fisher's exact test (two-sided).

For power, for each pair of true response rates $p_L$ (lower dose) and $p_H$ (higher dose) in two six-patient cohorts, I computed the probability that a one-sided 5% Fisher's exact test is significant by enumerating all binomial outcomes.

I used two Bayesian models. The first is a logistic \(E_{\max}\)-type model in \(\log\,\mathrm{dose}\).

$$
p(d)=\frac{p_{\max}}{1+\exp\{-b(\log_{10}d-\log_{10}\mathrm{ED}_{50})\}},\quad b>0 \tag{1}
$$

Here $d$ is the dose in TU, $p_{\max}$ the maximum response rate, $\mathrm{ED}_{50}$ the dose giving half of $p_{\max}$, and $b$ the slope. Priors were $p_{\max}\sim\mathrm{Beta}(1,1)$, $\log_{10}\mathrm{ED}_{50}\sim N(9,1^2)$ and $b\sim\mathrm{LogNormal}(\log 4, 0.75^2)$. The constraint $b>0$ is the monotonicity assumption. The likelihood is the product of binomials for 0/4 at \(2 \times 10^{8}\) TU, 0/2 at \(5 \times 10^{8}\) TU and 6/6 at \(1 \times 10^{9}\) TU; I drew 2 million parameter sets from the prior and weighted them by the likelihood (random seed 20261206).

On the grid \(2 \times 10^{8}\), \(5 \times 10^{8}\), \(1 \times 10^{9}\), \(2 \times 10^{9}\), \(3 \times 10^{9}\) and \(4 \times 10^{9}\) TU, I defined the candidate recommended dose as the lowest dose whose response rate is within 10 percentage points of the rate at \(4 \times 10^{9}\) TU (the top of DL3), and computed the posterior probability that each dose is that dose. To represent "all patients keep responding", I repeated the calculation after adding a hypothetical cohort of 6 patients with 6/6 responses at \(3 \times 10^{9}\) TU, a representative DL3 dose.

The second model has no functional form: it places a uniform prior on $0\le p_1\le p_2\le p_3\le 1$ for DL1 (pooled 0/6), DL2 (6/6) and DL3 (not dosed). For prior sensitivity, I reran the \(E_{\max}\) model with a prior SD of 2 for $\log_{10}\mathrm{ED}_{50}$, with a slope prior of $\mathrm{LogNormal}(\log 2, 1^2)$, and with the $\mathrm{ED}_{50}$ prior centred at \(5 \times 10^{8}\) TU.

## Confidence intervals for six-patient cohorts

The LB2501 response rate was 0/6 at DL1 (95% confidence interval 0–45.9%) and 6/6 at DL2 (54.1–100%) (Figure 1A). The DL2 interval of 54.1–100% matches the value on Legend's slides ([2](#ref-2)). CR at DL2 was 5/6 (35.9–99.6%). The difference in response between DL1 and DL2 gave a two-sided Fisher \(p\) of 0.0022, so even with six patients per cohort the boundary between a dose with no responses and a dose with responses is detected.

On the other hand, 6/6 happens with probability 2.5% even if the true response rate is 54%. It happens with probability 4.7% at a true rate of 60%, 26.2% at 80% and 53.1% at 90%. A 6/6 result is evidence that the response rate is high, but it cannot distinguish 80% from 95%. The intervals for ESO-T01 at 4/5 (28.4–99.5%) and CT1182 at 5/6 (35.9–99.6%) are similarly wide.

Safety has the same limitation. CRS was 2/6 (4.3–77.7%) at DL1 and 6/6 (54.1–100%) at DL2; it appears to rise with dose, but the two-sided Fisher \(p\) was 0.061. CAR-T expansion was 5/6 versus 6/6, \(p = 1.0\). The press release describes "dose-dependent" expansion, citing the proportions with expansion (100% [6/6] at DL2 and 83% [5/6] at DL1) ([1](#ref-1)). That difference in incidence, however, has \(p = 1.0\) as shown above; the evidence that does relate to dose is the difference in amount, with the median peak CAR-T copy number larger at DL2 (109,117.5 copies/µg DNA) than at DL1 (1,068.0) ([2](#ref-2)).

## Power when every patient keeps responding

Choosing between DL2 and DL3 as the recommended dose requires knowing whether doses above DL2 raise the response rate. Comparing two six-patient cohorts with a one-sided 5% Fisher's exact test, if the lower dose is 6/6 the \(p\) value is 1 and no result can show a difference. Even with 6/6 at the higher dose, \(p < 0.05\) requires 2/6 or fewer responses at the lower dose (3/6 gives \(p = 0.091\)).

Counting power at assumed true rates gave 1.7% for 80% versus 100%, 4.1% for 70% versus 90%, 17.9% for 60% versus 100% and 34.4% even for 50% versus 100% (Table 2). Even with the true DL2 rate at the lower 95% limit of 54%, the power against 100% at DL3 is 27.0%, falling to 17.9% at 60%, 7.0% at 70% and 1.7% at 80%. And if DL2 is 6/6 as observed, the one-sided \(p\) is 1, so no DL3 result can show a difference.

Table 2. Probability that a one-sided 5% Fisher's exact test detects a difference between two six-patient dose cohorts

| True ORR, lower dose | True ORR, higher dose | Power |
| --- | --- | --- |
| 0.5 | 1.0 | 34.4% |
| 0.6 | 1.0 | 17.9% |
| 0.7 | 0.9 | 4.1% |
| 0.7 | 1.0 | 7.0% |
| 0.8 | 1.0 | 1.7% |
| 0.9 | 1.0 | 0.1% |

Note: exact values from enumerating all binomial outcomes.

## How far a monotone Bayesian model narrows the recommended dose

In the \(E_{\max}\) model posterior, the median response rate at \(1 \times 10^{9}\) TU (DL2) was 0.74 (90% credible interval 0.43–0.94) and at \(3 \times 10^{9}\) TU 0.86 (0.54–0.98) (Figure 1B). The median stays at 0.74 despite the observed 6/6 because the 0/2 at \(5 \times 10^{8}\) TU and the monotone curve shape leave open the possibility that \(1 \times 10^{9}\) TU sits on the rising part of the curve.

The posterior probabilities of being the candidate recommended dose (the lowest dose within 10 points of the rate at \(4 \times 10^{9}\) TU) were 0.52 for \(1 \times 10^{9}\) TU, 0.39 for \(2 \times 10^{9}\) TU, 0.050 for \(5 \times 10^{8}\) TU, 0.027 for \(3 \times 10^{9}\) TU and 0.009 for \(2 \times 10^{8}\) TU (Table 3). The DL1 doses are nearly excluded, but whether DL2 or the bottom of DL3 is enough is close to even. The posterior probability that the response rate at \(1 \times 10^{9}\) TU is 0.8 or higher was 0.35, and the posterior probability that the rate at \(3 \times 10^{9}\) TU exceeds that at \(1 \times 10^{9}\) TU by more than 10 points was 0.41.

Table 3. Posterior probability of being the candidate recommended dose (\(E_{\max}\) model)

| Dose (TU) | Observed DL1–DL2 | + hypothetical DL3 6/6 at \(3 \times 10^{9}\) TU |
| --- | --- | --- |
| \(2 \times 10^{8}\) | 0.009 | 0.001 |
| \(5 \times 10^{8}\) | 0.050 | 0.018 |
| \(1 \times 10^{9}\) | 0.52 | 0.54 |
| \(2 \times 10^{9}\) | 0.39 | 0.42 |
| \(3 \times 10^{9}\) | 0.027 | 0.016 |
| \(4 \times 10^{9}\) | <0.001 | <0.001 |

Note: the candidate recommended dose is the lowest grid dose whose response rate is within 10 percentage points of the rate at \(4 \times 10^{9}\) TU.

If the 6 DL3 patients also all respond, the median response rate rises to 0.82 (0.57–0.97) at \(1 \times 10^{9}\) TU and 0.93 (0.75–0.99) at \(3 \times 10^{9}\) TU. But the posterior probabilities of being the candidate recommended dose barely move, to 0.54 for \(1 \times 10^{9}\) TU and 0.42 for \(2 \times 10^{9}\) TU, and the posterior probability that \(3 \times 10^{9}\) TU exceeds \(1 \times 10^{9}\) TU by more than 10 points was 0.43 (Table 3). Adding another cohort with all patients responding pulls both doses towards a plateau near 100% and adds almost no information about the difference between them.

The model without a functional form points the same way. The median response rate was 0.80 (90% credible interval 0.53–0.95) at DL2 and 0.92 (0.69–0.99) at DL3, and the posterior probability that DL3 exceeds DL2 by more than 10 points was 0.43, or 0.45 after adding 6/6 at DL3. Before any DL3 data, the DL3 posterior is only pushed above DL2 by the monotonicity constraint and largely reflects the prior. In the three prior sensitivity runs, the posterior probability that \(1 \times 10^{9}\) TU is the candidate recommended dose was 0.49–0.53 with the observed data and 0.54–0.55 after adding 6/6 at DL3. Tightening the candidate definition to within 5 points of the rate at \(4 \times 10^{9}\) TU gave 0.34 for \(1 \times 10^{9}\) TU and 0.50 for \(2 \times 10^{9}\) TU with the observed data, and 0.34 and 0.56 after adding 6/6 at DL3, so the choice still lay between the two doses.

![Left: point estimates and 95% confidence intervals for LB2501 response rate, CR, CRS and CAR-T expansion by dose, and for the ESO-T01 and CT1182 response rates. Right: posterior median and 90% band of response probability against dose for LB2501 from the Emax model, with the observed data only and with a hypothetical 6/6 cohort at 3×10⁹ TU.](shared/invivo-cart-six-patient-dose-cohorts/figures/figure1.png)

Figure 1. A: observed proportions with Clopper–Pearson 95% confidence intervals. Open circles, DL1; filled circles, DL2 and other products. Counts at right. CT1182 is pooled over \(1.2 \times 10^{8}\)–\(7.2 \times 10^{8}\) TU. B: posterior median (line) and 90% credible band (shading) of response probability for LB2501 from the \(E_{\max}\) model. Solid line, observed data (0/4 at \(2 \times 10^{8}\) TU, 0/2 at \(5 \times 10^{8}\) TU, 6/6 at \(1 \times 10^{9}\) TU; filled squares); dashed line, after adding a hypothetical cohort of 6 patients with 6/6 at \(3 \times 10^{9}\) TU (open diamond). The \(E_{\max}\) model treats the two DL1 doses separately (the monotone model pools DL1 as 0/6). Curves stop at \(4 \times 10^{9}\) TU, the top of the grid; above \(1 \times 10^{9}\) TU they extrapolate beyond the data. Grey shading, planned DL3 range.

## Discussion

What a six-patient cohort can answer is whether a dose produces almost no responses or substantial responses. In this sense LB2501's 0/6 at DL1 and 6/6 at DL2 showed a clear difference. What it cannot answer is whether a higher dose is better once the response rate is already high. A cohort in which every patient responds has a lower confidence limit of only 54%, and a two-group comparison has no room to show a difference. Even with monotonicity assumed in a Bayesian model, each additional all-responder cohort only pulls both the higher and the lower dose towards 100%, and the recommended dose remained undecided between DL2 and the bottom of DL3.

What helps narrow the recommended dose is an endpoint with more information than response or no response. At LB2501 DL1, CAR-T cells expanded in 5/6 patients without any responses ([2](#ref-2)). Analysing the size of expansion (peak copy number), tumour shrinkage and duration of response as continuous quantities against dose may measure differences between doses even after the response rate has plateaued. On the safety side, CRS rose from 2/6 at DL1 to 6/6 at DL2 (all grade 1–2); when response cannot justify a higher dose, the frequency and severity of CRS carry more weight in the choice.

I made no cross-product comparisons. ESO-T01 produced responses at \(0.2 \times 10^{9}\) TU and CT1182 a CR from \(1.2 \times 10^{8}\) TU, which, set against the absence of responses at LB2501 DL1 (\(2 \times 10^{8}\)–\(5 \times 10^{8}\) TU), looks contradictory on the numbers alone. But the vector envelope, target, disease and TU assay differ, and TU values are not on a common scale across products.

## Limitations

All numbers come from company releases, conference recap slides and a paper's abstract. I could not read the full LB2501 EHA abstract or the full ESO-T01 paper. The number of responders at LB2501 DL1 was obtained by subtracting DL2 from the overall figures, assuming all 12 dosed patients were response-evaluable because the sources do not state the evaluable number. The data cutoff was 1 April 2026, DL2 follow-up was only about 2 months, and durability of response was not assessed. The Bayesian conclusions depend on the definition of the candidate recommended dose (within 10 points of the top of DL3) and on \(3 \times 10^{9}\) TU being taken as representative of DL3. Only three prior sensitivity runs were done. Cohorts were enrolled sequentially in a 3+3 design with backfill, and patient characteristics differed between cohorts (for example, median tumour burden was larger at DL2 than at DL1 ([2](#ref-2))).

## Conclusion

LB2501's six-patient cohorts clearly showed the boundary between 0/6 and 6/6, but the true response rate at DL2, with 6/6, could lie anywhere between 54% and 100%. Once DL2 has every patient responding, a difference in response rate from DL3 cannot be detected with six-patient cohorts (the one-sided \(p\) is always 1), and even assuming a true DL2 rate of 60–80% the power is only 2–18%. If DL3 also gives 6/6, the posterior probability that \(1 \times 10^{9}\) TU is the candidate recommended dose is still only 0.54 under a monotone Bayesian model. Response rate alone cannot narrow the recommended dose; the choice will rely on continuous measures such as CAR-T expansion and tumour shrinkage and on the frequency of CRS.

## Data and code availability

All inputs are numbers from the primary sources in Table 1 and are written in the code. `stats.py` computes the confidence intervals, Fisher's exact tests, power and Bayesian models and writes `stats.json`; `figures.py` produces Figure 1. I used Python 3.12.4 with numpy 2.2.6, scipy 1.14.0 and matplotlib 3.9.1. The random seed is 20261206. The code, results and run instructions are in the [companion archive](shared/invivo-cart-six-patient-dose-cohorts/invivo-cart-six-patient-dose-cohorts-companion.zip).

## References

1. <a id="ref-1"></a>Legend Biotech Corporation. (2026, June 15). *Legend Biotech establishes clinical proof-of-concept for LB2501, a potential first-in-class in vivo CD19/CD20 dual-targeting CAR-T, in relapsed/refractory B-cell non-Hodgkin lymphoma* [Press release]. Form 6-K, Exhibit 99.1, U.S. Securities and Exchange Commission. https://www.sec.gov/Archives/edgar/data/1801198/000117184326004120/exh_991.htm (Form 6-K filed 2026-06-15, accession no. 0001171843-26-004120)
2. <a id="ref-2"></a>Legend Biotech Corporation. (2026, June 15). *EHA 2026 recap* [Presentation slides]. Form 6-K, Exhibit 99.2, U.S. Securities and Exchange Commission. https://www.sec.gov/Archives/edgar/data/1801198/000117184326004120/exh_992.htm (Form 6-K filed 2026-06-15, accession no. 0001171843-26-004120)
3. <a id="ref-3"></a>An, N., Wang, D., Zhang, P., Zhang, J., Parone, P., Hu, J., Bao, Y., Xu, L., Ruan, H., Wan, Y., Wen, X., Gao, Y., & Li, C. (2026). In vivo generation of anti-BCMA CAR-T cells in relapsed or refractory multiple myeloma: A phase 1 study. *Nature Medicine*, *32*(4), 1257–1266. https://doi.org/10.1038/s41591-026-04244-6
4. <a id="ref-4"></a>CARsgen Therapeutics. (2026, November 22). *CARsgen presents first clinical data on its in vivo CAR-T product candidate CT1182* [Press release]. PR Newswire. https://www.prnewswire.com/news-releases/carsgen-presents-first-clinical-data-on-its-in-vivo-car-t-product-candidate-ct1182-302947651.html
5. <a id="ref-5"></a>Kelonia Therapeutics. (2026, June 1). *Kelonia Therapeutics presents updated first-in-human data from phase 1 inMMyCAR study of KLN-1010 in vivo BCMA CAR-T therapy at the 2026 American Society of Clinical Oncology (ASCO) Annual Meeting* [Press release]. Business Wire; text checked on the BioSpace reprint, as the Business Wire page could not be retrieved. Date is that of the BioSpace reprint. https://www.biospace.com/press-releases/kelonia-therapeutics-presents-updated-first-in-human-data-from-phase-1-inmmycar-study-of-kln-1010-in-vivo-bcma-car-t-therapy-at-the-2026-american-society-of-clinical-oncology-asco-annual-meeting
6. <a id="ref-6"></a>Harrison, S., Ho, P. J., Lim, S.-L., Talam, S., Pahl, H., Dingar, D., Currence, S., Quigley, T., & Spencer, A. (2025). Minimal residual disease (MRD)-negative outcomes following a novel, in vivo gene therapy generating anti–B-cell maturation antigen (BCMA) chimeric antigen receptor (CAR)-T cells in patients with relapsed and refractory multiple myeloma (RRMM): Preliminary results from inMMyCAR, the first-in-human phase 1 study of KLN-1010 [Abstract LBA-1]. *Blood*, *146*(Suppl. 2), Article LBA-1. https://doi.org/10.1182/blood-2025-LBA-1

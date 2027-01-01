## Introduction

When a new drug is developed in Japan, the oral clearance from a Japanese phase 1 study is often compared with values from Western studies. A ratio away from 1 can be taken as a reason to change the Japanese dose. In most cases, however, the comparison is between studies run at different sites, at different times and with different assays. If the difference that arises merely because the studies differ (interstudy variability) is large, the ratio moves away from 1 even when there is no ethnic difference.

Sato et al. collected 81 oral drugs with pharmacokinetics reported in both Japanese and Western subjects, from 673 studies (246 Japanese, 427 Western; 16,996 subjects). They classified the drugs into eight groups by clearance mechanism and used a hierarchical model to estimate, simultaneously, the ethnic ratio (Japanese/Western oral clearance), interindividual variability, interstudy variability and inter-drug variability within a group ([1](#ref-1)). A clear ethnic difference appeared only for CYP2C19 substrates (median ethnic ratio 0.58) and extremely low-absorption drugs (0.26), and the interstudy variability was about half the interindividual variability as a coefficient of variation. The paper also calculated that, for a CYP3A substrate, when a study with 10 subjects per panel observes a 1.5-fold difference, the probability that it is a false positive is 3% if interstudy variability is ignored but 22% when it is included ([Figure S3](https://pmc.ncbi.nlm.nih.gov/articles/PMC10431045/#_adsm93_) in Appendix S1) ([1](#ref-1)).

The variance decomposition, how much of the scatter in ratios is ethnic difference and how much is interstudy variability, has therefore already been done in the original paper. This article narrows the question to one point: when the true ratio is exactly 1, how often does a bridging ratio, from one Japanese study compared with one Western study, fall outside 0.8–1.25? The same range was used by the original paper as an inclusion criterion (tolerance for food and formulation effects) ([1](#ref-1)). Using the study-level data in the paper's Data S1, I computed this proportion for each mechanism group and checked it against the actual study pairs.

## Methods

### Data

Data S1 lists the 673 studies with drug, mechanism group, ethnicity, number of subjects, and the geometric mean and geometric standard deviation of oral clearance ([1](#ref-1)). Data S1 (`PSP4-12-1132-s002.xlsx`, CC BY-NC 4.0) was obtained from the Supplementary Materials of the paper's PubMed Central page (PMC10431045), and its SHA-256 is checked in the code. The extremely low-absorption group (2 drugs, 12 studies) was excluded because its inter-drug variability cannot be estimated (the original paper also fixed it to 0). The analysis covers 7 groups, 79 drugs and 661 studies.

### Hierarchical model

Let $y_s$ be the log of the geometric mean oral clearance in study $s$. The model has the same structure as Equations 1–4 of the original paper.

$$
y_s = a_d + \beta_d J_s + u_s + e_s,\quad u_s \sim N(0,\tau^2),\quad e_s \sim N\!\left(0,\ \frac{\sigma_s^2}{n_s}\right),\quad \beta_d \sim N(b,\ \omega^2) \tag{1}
$$

$J_s$ is 1 for a Japanese study, $a_d$ is the \(\log\,\mathrm{clearance}\) of drug $d$ in Western subjects, $\beta_d$ is the log ethnic ratio of drug $d$, $b$ is the group mean, $\omega$ is the inter-drug variability, and $\tau$ is the standard deviation of interstudy variability (log scale). $\sigma_s$ is the log of the geometric standard deviation in study $s$ (interindividual variability), $n_s$ is the number of subjects, and $e_s$ is the sampling error of the study mean. The original paper used Gibbs sampling ([1](#ref-1)); here $\tau$ and $\omega$ were estimated for each group by restricted maximum likelihood (REML), and the ethnic ratio of each drug was obtained as the best linear unbiased predictor (shrunk estimate). For comparison, each drug's ratio was also estimated without the prior on $\omega$ (interstudy variability still included). The 95% intervals for $\tau$ and $\omega$ come from a parametric bootstrap (200 replicates).

### Proportion outside by chance alone

When the true ratio is 1 and one Japanese and one Western study of $n$ subjects each are compared, the observed log ratio is normally distributed with mean 0 and variance $2\tau^2 + 2\sigma^2/n$, where $\sigma^2$ is the degrees-of-freedom-weighted mean of the within-study interindividual variances in the group. When both ethnicities are compared within one study (same protocol), the study effect cancels and the variance is $2\sigma^2/n$. I computed the probability that this distribution falls outside $\ln 0.8$ to $\ln 1.25$. In addition, a simulation that generates individual subjects (100,000 replicates each, random seed 20261206) gave the proportion of ratios outside 0.8–1.25 and the proportion of 90% confidence intervals from a t test on \(\log\,\mathrm{clearance}\) that exclude 1 (nominally 10%).

### Check with actual study pairs

For each drug, the ratio was computed for every pair of a Japanese and a Western study (1,528 pairs over the 7 groups), divided by that drug's shrunk ethnic ratio, and the proportion outside 0.8–1.25 was counted. If the model is right, this proportion should match the proportion predicted from each pair's variance $2\tau^2 + \sigma_i^2/n_i + \sigma_j^2/n_j$. Because the same study enters many pairs and the model was fitted to the same data, this is a consistency check, not an independent validation.

## Results

### Reproducing the original estimates

The group mean ethnic ratios were 0.99 for renal clearance, 0.91 for mixed renal and hepatic clearance, 0.99 for CYP3A, 0.81 for CYP2D6, 0.57 for CYP2C19, 0.91 for other hepatic metabolism and 0.72 for OATP1B, close to the original medians (1.01, 0.94, 0.98, 0.81, 0.58, 0.89, 0.74) ([1](#ref-1)). The standard deviation of interstudy variability $\tau$ (log scale; approximately the coefficient of variation for small values) was 0.105 (95% interval 0.081–0.123) for renal, 0.138 (0.118–0.157) for mixed, 0.221 (0.184–0.259) for CYP3A, 0.232 (0.143–0.305) for CYP2D6, 0.272 (0.209–0.327) for CYP2C19, 0.156 (0.125–0.185) for other hepatic metabolism and 0.172 (0.132–0.205) for OATP1B (Table 1).

Table 1. Estimates by mechanism group, and the probability that a bridging ratio with 12 subjects per arm falls outside 0.80–1.25 when the true ratio is 1

| Group | Drugs / studies | Group ratio (95% CI) | ISV SD $\tau$ | IIV SD $\sigma$ | IDV SD $\omega$ | Outside, separate studies | Outside, same protocol |
| --- | --- | --- | --- | --- | --- | --- | --- |
| Renal CL | 10 / 90 | 0.99 (0.94–1.05) | 0.105 | 0.196 | 0.022 | 18.7% | 0.5% |
| Mixed CL | 11 / 135 | 0.91 (0.83–0.99) | 0.138 | 0.281 | 0.101 | 32.3% | 5.2% |
| CYP3A | 25 / 152 | 0.99 (0.89–1.09) | 0.221 | 0.420 | 0.111 | 53.1% | 19.3% |
| CYP2D6 | 8 / 45 | 0.81 (0.68–0.97) | 0.232 | 0.713 | 0.000 | 61.1% | 44.3% |
| CYP2C19 | 6 / 62 | 0.57 (0.46–0.72) | 0.272 | 0.578 | 0.190 | 62.1% | 34.5% |
| Other hepatic metabolism | 12 / 107 | 0.91 (0.77–1.07) | 0.156 | 0.383 | 0.242 | 40.9% | 15.3% |
| OATP1B | 7 / 70 | 0.72 (0.59–0.88) | 0.172 | 0.360 | 0.209 | 43.2% | 12.8% |

Note: ISV, interstudy variability; IIV, interindividual variability; IDV, inter-drug variability within the group; all are standard deviations on the log scale. The interval for the group ratio is a normal approximation from the standard error of the REML fixed effect. "Outside" is the probability that, when the true ratio is 1, the observed ratio from a comparison of 12 Japanese and 12 Western subjects falls outside 0.80–1.25. Separate studies compares two different studies; same protocol compares within one study. The values assume equal numbers of subjects and equal interindividual variability in both studies; in the actual study pairs the numbers are unequal.

### Shrinkage removes many apparent ethnic differences

Estimated drug by drug, 33 of the 79 drugs had an ethnic ratio outside 0.8–1.25. With shrinkage, the number of drugs outside fell to 17 (Figure 1). These 17 are not a subset of the 33: 15 of the 33 stayed outside after shrinkage, and 2 drugs (rabeprazole 0.81→0.70, telmisartan 0.86→0.77) moved outside because they were pulled towards their group mean. In the CYP3A group, 10 of 25 drugs were outside, and none after shrinkage. The standard deviation of drug-specific log ethnic ratios in the CYP3A group is 0.235, while the estimated inter-drug variability $\omega$ is 0.111; most of the scatter is explained by estimation error from few studies and by interstudy variability. In contrast, after shrinkage 6 of 6 drugs were outside for CYP2C19 (5 drug by drug), 5 of 7 for OATP1B (4 drug by drug) and 5 of 12 for other hepatic metabolism. These three groups either have a group mean away from 1 or a large inter-drug variability, and for CYP2C19 and OATP1B, with group means of 0.57 and 0.72, shrinkage actually increased the number of drugs outside.

![For each mechanism group, drug-specific ethnic ratios (open circles) are joined by lines to shrunk estimates (filled circles), with the group mean shown as a red vertical line. The grey band is 0.8–1.25.](shared/ethnic-clearance-ratio-bridging/figures/figure1.png)

Figure 1. Drug-specific estimates of the Japanese/Western oral clearance ratio (open circles, no prior on inter-drug variability) and shrunk estimates from the hierarchical model (filled circles). Red vertical lines are the group mean ethnic ratios, the grey band is 0.80–1.25, and the horizontal axis is logarithmic. The number after each group name is the number of drugs. Data are Data S1 of the original paper ([1](#ref-1)) (CC BY-NC 4.0), reanalyzed here by REML.

### Bridging ratios often fall outside even when the true ratio is 1

When the true ratio is 1 and separate Japanese and Western studies with 12 subjects each are compared, the probability that the ratio falls outside 0.8–1.25 is 18.7% for renal clearance, 53.1% for CYP3A and 62.1% for CYP2C19 (Table 1). Adding subjects does not remove the part due to interstudy variability. The floors with infinitely many subjects are 13.4% for renal, 25.2% for mixed, 47.5% for CYP3A, 49.7% for CYP2D6, 56.2% for CYP2C19, 31.1% for other hepatic metabolism and 35.8% for OATP1B (Figure 2, left). Within one study, the probability with 12 subjects per arm falls to 0.5% for renal and 19.3% for CYP3A, and approaches 0 as subjects increase (Figure 2, right).

The subject-level simulation agreed with the analytic probabilities (CYP3A with 12 per arm: 52.8% for separate studies, 19.3% for same protocol). With 12 per arm, the proportion of 90% confidence intervals excluding 1 was 9.8–10.1% under the same protocol, as nominal, but 26.6–42.5% for separate studies. With 24 per arm it rises to 37.6–55.4% for separate studies, because the interval narrows with more subjects while interstudy variability remains. An interval that ignores interstudy variability shows a "significant difference" at this frequency even with no ethnic difference.

![Probability that the observed ratio falls outside 0.80–1.25 although the true ratio is 1, plotted against subjects per arm for each mechanism group; left for separate studies, right for comparison within one study.](shared/ethnic-clearance-ratio-bridging/figures/figure2.png)

Figure 2. Probability that the observed Japanese/Western ratio falls outside 0.80–1.25 when the true ethnic ratio is 1, versus subjects per arm. Left: comparison of separate studies (interstudy variability included). Right: comparison within one study (interstudy variability cancels). Each line is a mechanism group, computed analytically with $\tau$ and $\sigma$ from Table 1.

### Actual study pairs

Of the 1,528 raw pair ratios, 51.7% were outside 0.8–1.25. After dividing by each drug's shrunk ethnic ratio, 34.0% were outside, slightly below the model prediction (38.1%). By group, observed and predicted were close, for example 14.4% versus 17.3% for renal, 47.4% versus 51.9% for CYP3A and 37.9% versus 37.4% for other hepatic metabolism, and in no group did the observed proportion clearly exceed the prediction. In the actual study pairs too, the scatter of ratios after removing ethnic differences is broadly explained by the estimated interstudy variability and sampling error.

## Discussion

Even with a true ratio of 1, comparisons between separate studies put about half of CYP3A substrate ratios, and nearly one in five ratios for renally cleared drugs, outside 0.8–1.25. This proportion does not fall below a floor however many subjects are added. If a ratio outside the range is taken as evidence of an ethnic difference by itself, most false positives come from differences between studies, not from sample size. This article extends the original paper's result for a 1.5-fold difference ([Figure S3](https://pmc.ncbi.nlm.nih.gov/articles/PMC10431045/#_adsm93_)) ([1](#ref-1)) to the 0.8–1.25 range and to seven mechanism groups, and checks it against actual study pairs.

The shrinkage results show why group information matters when reading an individual drug's ratio. In the CYP3A group, 10 drugs were outside the range drug by drug, but none remained as an ethnic difference when seen against the scatter of the whole group. Conversely, in the CYP2C19 group the group mean itself (0.57) is away from 1, and drugs stay outside after shrinkage. The unit for judging an ethnic difference is not the ratio of a single study but the distribution of drugs sharing a mechanism and a drug's position within it.

Comparing both ethnicities within one study removes interstudy variability. The same-protocol column of Table 1 shows what remains from interindividual variability alone. For CYP2D6 and CYP2C19, with large interindividual variability, a ratio with 12 per arm falls outside with probability 34.5–44.3% even under the same protocol. As the original paper states, for substrates of polymorphic enzymes, adjustment by individual genotype matters more than the mean ratio ([1](#ref-1)).

## Limitations

The estimates rest on the summary values in Data S1. Oral clearance is the geometric mean of each study; the original paper collected geometric means and geometric standard deviations from the reports where available, with details in its Supplementary Methods ([1](#ref-1)). Any error from conversion or differences in summarizing the reported values is absorbed into interstudy variability. Interstudy variability was assumed common within a group, normally distributed, and of the same size for Japanese and Western studies. Clearances of CYP2C19 substrates are values weighted by genotype frequencies in the original paper ([1](#ref-1)). The estimation method is REML, unlike the original Gibbs sampling, and the inter-drug variability estimates have wide intervals (for CYP2D6 the estimate sat at 0). The original text gives interstudy variability of about 15% and about 10% as coefficients of variation for renal and mixed clearance (groups A and B in the paper's text labels) ([1](#ref-1)), the reverse order of the 0.105 and 0.138 found here. The difference in estimation method is a possible reason, but the cause was not established. The 95% intervals for the group ratios also disagree with the original paper. Here the intervals for CYP2D6, OATP1B and mixed clearance exclude 1, whereas the original paper used 99% credible intervals and reports that the group intervals intersect 1 except for CYP2C19 and the extremely low-absorption group ([1](#ref-1)). The intervals here are at the 95% level and are a normal approximation from the standard error of the REML fixed effect, which ignores the uncertainty in $	au$ and $\omega$ and is therefore too narrow. For this reason, this article does not use the group-ratio intervals to judge ethnic differences. The probabilities use one range, 0.8–1.25, and are not a regulatory decision criterion as such. The check with actual study pairs reuses the data used to fit the model and is not an independent validation.

## Conclusion

When the true ethnic ratio is 1 and separate Japanese and Western studies with 12 subjects each are compared, the observed oral clearance ratio falls outside 0.8–1.25 with probability 18.7% for renally cleared drugs, 53.1% for CYP3A substrates and 62.1% for CYP2C19 substrates. The part due to interstudy variability does not disappear with more subjects and falls sharply when the comparison is made within one study. In the reanalysis of Data S1, the number of drugs outside 0.8–1.25 fell from 33 drug by drug to 17 after shrinkage (15 of the 33 stayed outside and 2 moved outside). The ratios of the 18 drugs that moved inside did not remain as ethnic differences when read against their group distribution. The ratio from a single bridging study is not evidence of an ethnic difference unless it is read against the distribution of its mechanism group and the interstudy variability.

## Data and code availability

The input is Data S1 of the original paper (`PSP4-12-1132-s002.xlsx`), licensed under CC BY-NC 4.0 (non-commercial use only). It is not included in the companion archive. Obtain it from the Supplementary Materials on the paper's PubMed Central page (https://pmc.ncbi.nlm.nih.gov/articles/PMC10431045/ ) and place it in `data/`. Its SHA-256 is checked in the code. `fit.py` fits the hierarchical model, computes shrunk estimates, analytic probabilities and the study-pair check, and writes `fit.json`; `sim.py` runs the subject-level simulation and writes `sim.json`; `figures.py` draws Figures 1 and 2. Python 3.12, numpy, scipy, pandas, matplotlib and openpyxl were used. The random seed is 20261206. Code, results and run instructions are in the [companion archive](shared/ethnic-clearance-ratio-bridging/ethnic-clearance-ratio-bridging-companion.zip).

## References

1. <a id="ref-1"></a>Sato, H., Marutani, R., Takaoka, R., Mori-Fegan, D., Wang, X., Maeda, K., Kusuhara, H., Suzuki, H., Yoshioka, H., & Hisaka, A. (2023). Model-based meta-analysis of ethnic differences and their variabilities in clearance of oral drugs classified by clearance mechanism. *CPT: Pharmacometrics & Systems Pharmacology*, *12*(8), 1132–1142. https://doi.org/10.1002/psp4.12980 (Data S1, Supplementary Methods, and Figure S3 of Appendix S1 used.)

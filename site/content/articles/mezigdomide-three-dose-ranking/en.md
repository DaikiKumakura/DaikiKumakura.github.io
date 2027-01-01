## Introduction

Mezigdomide is an oral cereblon E3 ligase modulator (CELMoD). The phase 3 SUCCESSOR-2 trial compares mezigdomide plus carfilzomib and dexamethasone (Kd) with Kd alone in relapsed/refractory multiple myeloma previously exposed to an anti-CD38 antibody and lenalidomide. At the 2026 American Society of Hematology (ASH) Annual Meeting, Alkharabsheh et al. reported stage 1 of the trial, the dose-optimization stage ([1](#ref-1)). Patients were randomized 3:3:3:2 to Kd plus mezigdomide 1.0 mg, 0.6 mg or 0.3 mg, or to Kd alone, and the authors recommended 1.0 mg for stage 2 because it showed the most favorable efficacy ([1](#ref-1)).

When both response and toxicity rise with dose across three arms, the abstract's numbers allow a partial answer to whether the best-looking dose is truly best or simply ranked first by chance with about 60 patients per arm. I tested the strength of the dose trend for efficacy and safety endpoints and simulated, taking the observed rates as true, how often each dose would come out best. Two questions are addressed. How well can the apparently best dose, 1.0 mg, be distinguished from 0.6 mg? Is the dose trend stronger for efficacy or for toxicity?

## Scope and sources

The material is the text of ASH 2026 abstract 5775 ([1](#ref-1)). The data cutoff was January 15, 2026; the arms had 63 (1.0 mg), 63 (0.6 mg), 64 (0.3 mg) and 45 (Kd) patients; median follow-up was 20.3–22.1 months. The abstract reports overall response rate, the rate of complete response or better (≥CR), medians with 95% confidence intervals for progression-free survival (PFS) and duration of response, and grade 3/4 adverse event rates for the mezigdomide arms. It does not report Kd-arm safety, hazard ratios between doses, \(p\) values, the definition of a primary endpoint or a sample-size rationale. It states the aim of stage 1 as evaluating the totality of efficacy, safety, pharmacokinetics and pharmacodynamics at three dose levels before advancing to a single optimized dose. Dose selection was made by the independent data monitoring committee after reviewing the totality of the data ([1](#ref-1)).

My calculations were as follows.

- Back-calculated counts: each percentage was multiplied by the arm size and rounded, and I checked that the count reproduces the percentage to one decimal. The abstract does not state safety denominators; I used the randomized arm sizes (63, 63, 64), which reproduced every percentage.
- Dose-trend tests: a Cochran–Armitage test across the three mezigdomide arms, with the dose in mg (1.0, 0.6, 0.3) as the score, repeated with equally spaced scores (3, 2, 1). A positive \(z\) means the rate increases with dose. The 1.0 mg minus 0.3 mg difference has a Newcombe 95% confidence interval.
- Probability of being selected as best: taking the observed rates as true, I generated 200,000 trials from binomial distributions with the same arm sizes and counted how often each dose had the highest rate (ties split equally; random seed 20261206).
- PFS: with no patient-level data or hazard ratios, I assumed the log median is normally distributed and derived its standard error from the width of the 95% confidence interval. With this approximation I computed the probability of the longest median and a weighted regression slope of log median on dose.

All \(p\) values are nominal and unadjusted for multiplicity.

## Toxicity dose trends are easier to detect than efficacy trends

Table 1. Rates in the three mezigdomide arms and dose-trend tests

| Endpoint | 1.0 mg (\(n = 63\)) | 0.6 mg (\(n = 63\)) | 0.3 mg (\(n = 64\)) | Trend \(z\) | Trend \(p\) | \(1.0 - 0.3\) mg, points (95% CI) |
| --- | --- | --- | --- | --- | --- | --- |
| ORR | 49 (77.8%) | 48 (76.2%) | 43 (67.2%) | 1.31 | 0.19 | 10.6 (−5.0 to 25.4) |
| ≥CR | 23 (36.5%) | 18 (28.6%) | 14 (21.9%) | 1.82 | 0.069 | 14.6 (−1.2 to 29.5) |
| Grade 3/4 TEAE | 62 (98.4%) | 61 (96.8%) | 57 (89.1%) | 2.28 | 0.023 | 9.4 (0.5 to 19.4) |
| Grade 3/4 neutropenia | 45 (71.4%) | 36 (57.1%) | 34 (53.1%) | 2.16 | 0.031 | 18.3 (1.5 to 33.8) |
| Grade 3/4 thrombocytopenia | 30 (47.6%) | 19 (30.2%) | 13 (20.3%) | 3.31 | 0.0009 | 27.3 (10.9 to 41.8) |
| Grade 3/4 infection | 29 (46.0%) | 35 (55.6%) | 27 (42.2%) | 0.32 | 0.75 | 3.8 (−13.1 to 20.5) |
| Grade 3/4 pneumonia | 16 (25.4%) | 17 (27.0%) | 10 (15.6%) | 1.23 | 0.22 | 9.8 (−4.4 to 23.6) |
| Dose reduction due to TEAE | 30 (47.6%) | 21 (33.3%) | 14 (21.9%) | 3.06 | 0.0022 | 25.7 (9.2 to 40.5) |

Note: counts were back-calculated from the abstract's percentages. ORR, overall response rate; TEAE, treatment-emergent adverse event. Trend is the Cochran–Armitage test with dose in mg as the score (two-sided, nominal).

ORR and ≥CR were highest at 1.0 mg, then 0.6 mg, then 0.3 mg, so the direction was monotonic. The trend \(z\) was, however, 1.31 for ORR (\(p = 0.19\)) and 1.82 for ≥CR (\(p = 0.069\)). The 95% confidence interval for the 1.0 mg minus 0.3 mg difference includes 0 narrowly for ≥CR (lower limit −1.2 points) and more widely for ORR (−5.0 points). Not every efficacy measure was monotonic: the median duration of response was 18.9, 16.0 and 17.9 months, shortest at 0.6 mg, although its intervals are wide and several upper limits were not reached. Median PFS was monotonic at 18.0, 14.1 and 11.2 months, and the approximate slope of log median was 0.672 per mg (\(z = 1.71\), \(p = 0.087\)). The confidence intervals are asymmetric on the log scale, so I repeated the calculation with the standard error taken from the lower half-width only, the upper half-width only, or the larger of the two: the slope \(p\) was 0.107, 0.047 and 0.20, and the probability that 1.0 mg had the longest median was 0.75, 0.89 and 0.72 (`stats.json`).

Among toxicities, grade 3/4 thrombocytopenia (\(z = 3.31\)) and dose reduction due to adverse events (\(z = 3.06\)) had the strongest trends; the 1.0 mg minus 0.3 mg differences were 27.3 and 25.7 points, with confidence intervals well away from 0. Grade 3/4 neutropenia (\(z = 2.16\)) and any grade 3/4 adverse event (\(z = 2.28\)) were also nominally significant. Grade 3/4 infection and pneumonia were most frequent at 0.6 mg and were not monotonic (Table 1, Figure 1). With equally spaced scores, \(z\) changed by at most 0.13 and the ordering was unchanged (`stats.json`).

![Three panels: left, ORR and ≥CR across the three mezigdomide doses; centre, six safety endpoints with distinct markers and labels; right, the 1.0 mg minus 0.3 mg difference with its 95% confidence interval for each endpoint.](shared/mezigdomide-three-dose-ranking/figures/figure1.png)

Figure 1. A: efficacy rates from abstract 5775 against dose. B: safety rates (Grade 3/4, grade 3 or 4); each endpoint has its own marker, and labels are offset with leader lines where the values at 1.0 mg coincide (thrombocytopenia and dose reduction 47.6%, infection 46.0%). C: 1.0 mg minus 0.3 mg difference in percentage points with the Newcombe 95% confidence interval; dotted line, no difference.

The \(z\) statistic depends on the baseline rate and its variance as well as on the size of the difference, so \(z\) values cannot be compared across endpoints as measures of how strong the dose effect is. The comparison rests on the differences and their intervals (Figure 1C). In the same roughly 190 patients, the differences for thrombocytopenia (27.3 points, 10.9 to 41.8) and dose reduction (25.7 points, 9.2 to 40.5) have intervals well away from 0, whereas those for ORR (10.6 points) and ≥CR (14.6 points) include 0. With this sample size, the dose trends in these two toxicities were easier to detect than those in efficacy; for efficacy only the direction is consistent, and chance is not fully excluded.

The toxicity trend does not extend to every safety measure. In the abstract, treatment discontinuation was lowest at 1.0 mg (69.8%, 73.0% and 76.6% at 1.0, 0.6 and 0.3 mg; 84.4% with Kd), and mezigdomide interruptions due to adverse events showed no dose trend (87.3%, 93.7% and 81.3%; trend \(z = 0.88\), \(p = 0.38\)). The authors also state that high-grade infections did not increase with dose ([1](#ref-1)). The firm dose trends are confined to thrombocytopenia and dose reduction (with neutropenia and any grade 3/4 event nominally significant).

## How often the best-looking dose would be picked again

Table 2. Probability that each dose shows the highest value (longest, for PFS) when the observed values are taken as true

| Endpoint | 1.0 mg | 0.6 mg | 0.3 mg |
| --- | --- | --- | --- |
| ORR | 0.562 | 0.397 | 0.042 |
| ≥CR | 0.817 | 0.165 | 0.017 |
| Median PFS (log-normal approximation) | 0.809 | 0.164 | 0.027 |

Note: 200,000 simulations, random seed 20261206.

For ORR, 1.0 mg (77.8%) and 0.6 mg (76.2%) differed by only 1.6 points; even if the observed rates were true, repeating the trial with the same sizes would make 0.6 mg look best 40% of the time. For ≥CR and PFS, 1.0 mg came out best about 81–82% of the time, and almost all of the remainder went to 0.6 mg. The probability that 0.3 mg came out best was below 5% for every endpoint. The probability that 1.0 mg was uniquely best on both ORR and ≥CR was 0.416 when the two were treated as independent; if the two are positively correlated, as is likely, the joint probability would be expected to be higher than under independence.

These probabilities treat the observed values as true and are therefore biased in favor of 1.0 mg, because the observed best value includes whatever chance pushed it up. From the opposite direction, if all three arms had the same true ORR (the pooled 73.7%), the probability of the strict order 1.0 mg > 0.6 mg > 0.3 mg was 0.138. Any one of the six orders would arise about once in six trials by chance; excluding ties, the observed strict order would arise about once in seven trials even with no true difference.

## Discussion

The abstract's numbers give some support for 0.3 mg being less effective than the other two doses: its probability of being best is below 5%, and the ≥CR and PFS trends are close to nominal significance. The ranking of 1.0 mg against 0.6 mg, however, is nearly undetermined for ORR and flips about once in six trials even for ≥CR and PFS. On the toxicity side, the increase from 0.6 mg to 1.0 mg was 17.4 points for thrombocytopenia and 14.3 points for dose reduction, and these differences are more certain than the efficacy differences. Against this, discontinuation was lowest at 1.0 mg, and interruptions did not increase with dose.

The frequency of dose reduction also affects interpretation. Because 47.6% of the 1.0 mg arm had a dose reduction due to adverse events, the efficacy of the "1.0 mg arm" is the result of a strategy that starts at 1.0 mg and includes patients who were reduced. The abstract's title frames the analysis as one of starting dose ([1](#ref-1)). That is appropriate for comparing starting doses, but the abstract does not show how efficacy relates to the dose actually received after reduction.

The independent data monitoring committee chose 1.0 mg after reviewing the totality of data, including efficacy, depth of response and immunomodulatory activity ([1](#ref-1)). My calculations do not show that this decision was wrong. They show that, in a dose optimization with about 60 patients per arm, toxicity differences are easier to detect than the ranking produced by small efficacy differences, and that the case for 1.0 mg rests more on the ≥CR and PFS trends, and on information beyond efficacy, than on the ORR ranking.

## Limitations

I used only the abstract's summary values, not patient-level data. Counts were back-calculated from percentages, and safety denominators were assumed to equal the randomized arm sizes. PFS was handled with a log-normal approximation from the median's confidence interval, which ignores censoring and the shape of the survival curves and treats asymmetric intervals as symmetric on the log scale; the half-width sensitivity analysis moved the slope \(p\) between 0.047 and 0.20. The joint probability for ORR and ≥CR assumed independence. Tests across eight endpoints were not adjusted for multiplicity. The Kd arm was excluded from the trend tests because it has no safety data. The abstract reports a Kd ORR of 62.2% (28/45), ≥CR of 4.4% (2/45) and median PFS of 7.4 months, and every dose pointed in the direction of exceeding Kd alone.

## Conclusion

In stage 1 of SUCCESSOR-2, ORR, ≥CR and PFS were all ordered 1.0 mg, 0.6 mg, 0.3 mg (duration of response was not), but the 1.0 mg minus 0.3 mg differences in ORR and ≥CR had intervals including 0 (trend \(p\) 0.19 and 0.069). Thrombocytopenia and dose reduction had differences of 27.3 and 25.7 points with intervals away from 0. Even taking the observed values as true, 1.0 mg would be picked as best for ORR 56% of the time, and about 81–82% for ≥CR and PFS. The probability that 0.3 mg would be best is below 5%, which gives some support for its inferiority. The efficacy ranking of 1.0 mg versus 0.6 mg is not well distinguished from chance, while the differences in thrombocytopenia and dose reduction are more firmly established; discontinuation and interruptions did not show the same dose trend.

## Data and code availability

Inputs are the abstract's numbers, written in the code. `stats.py` back-calculates the counts and computes the Cochran–Armitage tests, the difference intervals, the probabilities of being best and the PFS approximation, writing `stats.json`; `figures.py` draws Figure 1. I used Python 3.12, numpy, scipy and matplotlib. The random seed is 20261206. The code, results and run instructions are in the [companion archive](shared/mezigdomide-three-dose-ranking/mezigdomide-three-dose-ranking-companion.zip).

## References

1. <a id="ref-1"></a>Alkharabsheh, O., Dimopoulos, M.-A. C., Schjesvold, F., Fu, C., White, D., Forsyth, C., Hungria, V., Kalaskar, P., Ho, P. J., Klaiber-Hakimi, M., Varga, G., Xia, Z., Teng, C.-L., Santoro, A., Chng, W. J., Clavero Sanchez, M. E., Hunter, H., Yuda, J., Kuroda, J., . . . Richardson, P. G. (2026, December 14). *SUCCESSOR-2 dose optimization: Stage 1 analysis of mezigdomide (Mezi) starting dose in combination with carfilzomib and dexamethasone (Kd) for relapsed/refractory multiple myeloma (RRMM)* [Abstract 5775]. 2026 ASH Annual Meeting & Exposition, New Orleans, LA, United States. https://onlineprogram.hematology.org/paper-details.aspx?pid=688083

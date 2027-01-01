## Introduction

For first-line treatment of chronic lymphocytic leukemia (CLL), the Bruton tyrosine kinase (BTK) inhibitor acalabrutinib can be given alone (A) or combined with obinutuzumab, an antibody against the B-cell surface antigen CD20 (A+O). The combination prolongs progression-free survival (PFS) at the population level but adds hematological toxicity. In abstract 4353 at the 2026 American Society of Hematology (ASH) Annual Meeting, del Olmo Linares et al. reported a machine-learning method to identify which patients gain most from adding obinutuzumab ([1](#ref-1)).

The central result of the abstract is that, when the 343 patients of the independent test cohort, the ELEVATE-TN trial, were split into 199 high-benefit and 144 low-benefit patients, the PFS hazard ratio (HR) of the combination was 0.27 (95% confidence interval 0.14–0.53, \(p < 0.001\)) in the high-benefit group and 0.999 (0.51–1.93, \(p = 0.997\)) in the low-benefit group ([1](#ref-1)).

The question here is how firm the difference between 0.27 and 0.999 is. Placing two subgroup HRs side by side is not the same test as showing that the treatment effect differs between the groups. Moreover, if the boundary between the groups was chosen while looking at the same data, the difference tends to look large. I computed the interaction from the abstract's numbers and used a null simulation to show how much optimizm a boundary search can create.

## Scope and sources

The source is the text of abstract 4353, checked in the ASH online program ([1](#ref-1)). According to the abstract, patient-level data from five AstraZeneca-sponsored trials were harmonized, giving 831 patients on A or A+O (590 A, 241 A+O). ELEVATE-TN (343 patients; 171 A, 172 A+O) was held out as an independent test set, and the remaining trials formed the discovery/calibration cohort. Cox, Lasso-Cox, random survival forest and XGBoost models were compared over 300 stratified 66/33 splits, and XGBoost with a Cox objective was selected. A "virtual-twin" approach estimated each ELEVATE-TN patient's counterfactual risk under A and under A+O, and an optimized linear boundary in log-risk space separated high-benefit and low-benefit profiles, with a constraint of at least 40 patients per group ([1](#ref-1)).

Two points could not be established from the abstract. First, it does not say on which cohort the boundary was optimized: whether it was set on the discovery/calibration cohort and then applied to ELEVATE-TN, or optimized on ELEVATE-TN itself. Second, it reports neither the objective of the optimization (HR difference, log-rank statistic or other) nor the number of PFS events. The abstract describes itself as a retrospective analysis and states that prospective validation is needed before clinical use ([1](#ref-1)).

I did two calculations.

- Interaction test: I back-calculated the standard error (SE) of each \(\log \mathrm{HR}\) from its 95% confidence interval and tested the difference between the two log HRs with a z test.
- Null simulation: I generated data in which every patient has the same treatment effect (no effect modification), searched for a boundary on the same data used to evaluate it, and counted how often a difference as large as the abstract's appeared.

## Interaction computed from the abstract's numbers

The SE of each \(\log \mathrm{HR}\) is the difference between the logs of the upper and lower 95% limits divided by \(2 \times 1.96\). It was 0.340 in the high-benefit group and also 0.340 in the low-benefit group. The \(p\) values back-calculated from these SEs were 0.000116 and 0.998, consistent with the printed \(p < 0.001\) and \(p = 0.997\). Applying the approximation \(\mathrm{SE} \approx 2/\sqrt{D}\) (\(D\), number of events) gives about 35 events per group, about 69 in total. The abstract does not report event counts, so this is an estimate.

The ratio of the high-benefit HR to the low-benefit HR (the interaction HR ratio) was 0.27 (95% confidence interval 0.11–0.69); because the low-benefit HR of 0.999 is almost 1, it happens to nearly equal the high-benefit HR of 0.27. The interaction z was −2.72 and the two-sided \(p\) was 0.0064. If the boundary was fixed in advance, this difference between groups is hard to explain by chance alone. The interval for the ratio is nevertheless wide, from 0.11 to 0.69. The high-benefit HR of 0.27 rests on about 35 events, and the true difference may be considerably smaller.

## When the boundary is searched on the same data

### Simulation set-up

I generated the same 171 A and 172 A+O patients as the test cohort and gave everyone a true HR of 0.52, the inverse-variance weighted mean of the two groups' log HRs. The abstract also reports an overall ELEVATE-TN HR of 0.58, but I used 0.52 to stay consistent with the two group estimates used in the interaction calculation. PFS was exponential, with six standard normal covariates each contributing 0.4 to the log hazard. Follow-up was censored at time 1, and the baseline hazard was chosen so that the mean number of events was 69 (achieved mean 69.0). No variable modified the treatment effect.

In place of model output I built two scores, each a random linear combination of the covariates plus noise, corresponding to the abstract's "risk under A" and "risk under A+O". Each group's HR was the exponential-model maximum likelihood estimate (the ratio of events over follow-up time between arms), with 0.5 added to groups with zero events. I compared three procedures.

- No search: split once at the 58% point of the first score.
- Threshold search on one score: among thresholds leaving at least 40 patients per group (264 options), pick the one with the largest interaction |z|.
- Linear boundary search in two dimensions: run the same threshold search along lines in 24 directions in the plane of the two scores.

Each was repeated 4,000 times (random seed 20261206).

### Results

Even without any true difference in effect, searched boundaries routinely produced large differences (Figure 1). The proportion with |z| above 1.96 was 4.8% with no search, 35.6% with a threshold search on one score and 90.1% with the two-dimensional linear boundary search. The proportion reaching the abstract's |z| of 2.72 or more was 5.2% for the threshold search and 28.3% for the two-dimensional search. For the two-dimensional search, the median |z| of the selected boundary was 2.45 and the 95th percentile was 3.31. The interaction HR ratio was 0.27 or below in 73.9% of runs (median ratio 0.22), and the abstract's pattern, one group with \(p < 0.001\) and the other not significant, appeared in 38.2%.

![Distribution of interaction |z| in the null simulation. No search concentrates near 0; the threshold search on one score and the two-dimensional linear boundary search shift progressively to the right. A vertical line marks the abstract's |z| of 2.72.](shared/ml-subgroup-hazard-ratio-cll/figures/figure1.png)

Figure 1. Distribution of the subgroup-by-treatment interaction |z| under the null of no effect modification (common HR 0.52, 343 patients, mean 69 events, 4,000 runs). Gray: prespecified split (no search). Blue solid line: maximum selected by a threshold search on one score. Red dashed line: maximum selected by a linear boundary search in two dimensions. Dotted line, 1.96; solid line, |z| of 2.72 in abstract 4353. Numbers in the legend are the proportions with |z|>1.96.

## Discussion

The conclusion depends on where the boundary was set.

If the boundary was set only on the discovery/calibration cohort and the fixed boundary was applied once to ELEVATE-TN, the gray distribution in Figure 1 applies. The interaction \(p\) of 0.0064 can then be read at face value, and there is reasonable evidence that the treatment effect differs between the high-benefit and low-benefit groups. The size of the difference remains uncertain, with a confidence interval for the HR ratio of 0.11–0.69. The abstract's description of ELEVATE-TN as an "independent test set" fits this reading.

If the boundary was optimized on ELEVATE-TN, the \(p\) of 0.0064 cannot be read at face value. In my set-up, the two-dimensional boundary search produced a |z| at least as large as the abstract's in 28.3% of null runs. This proportion depends on the freedom of the search; with a threshold search on one score it was 5.2%. The real model's search space is not the same as mine, so 28.3% should not be read as an adjusted \(p\) value for the abstract. What can be said is that, if the boundary is chosen on the same data, a split like HR 0.27 versus 1.0 is not unusual even without effect modification. In that case ELEVATE-TN was used to learn the boundary rather than to evaluate it, and "independent validation" would apply only to the model's risk predictions.

The relevant sentence in the abstract is "In the ELEVATE-TN test cohort, the optimized boundary \(\log(\mathrm{Risk}_{\mathrm{A+O}})=0.25\,\log(\mathrm{Risk}_{\mathrm{A}})-1.55\) classified 199 (58%) patients as high-benefit" ([1](#ref-1)). The boundary is a line with two coefficients, a slope of 0.25 and an intercept of −1.55, the same freedom as my two-dimensional search (direction and threshold). What the sentence establishes is that ELEVATE-TN patients were classified by this boundary. It can be read either as a boundary optimized on ELEVATE-TN or as an already optimized boundary applied to ELEVATE-TN, and because neither the cohort used for the optimization nor its objective is stated, the abstract alone cannot settle which reading is correct. Distinguishing them requires a record that the coefficients were fixed before ELEVATE-TN was analyzed. Because the equation is published, however, the same boundary can already be re-evaluated on the same model's risk estimates in a cohort other than ELEVATE-TN.

A further point concerns the profile of the high-benefit group. According to the abstract, high-benefit patients had lower rates of unmutated immunoglobulin heavy-chain variable region (IGHV) and complex karyotype, lower β2-microglobulin and lactate dehydrogenase (LDH), and higher platelet counts ([1](#ref-1)). The authors cite the group being "not simply enriched for conventional high-risk disease" as support for effect modification ([1](#ref-1)). These are, however, also features of patients with a good prognosis. If the boundary runs along prognosis, the number of events per group and the precision of the HR estimates also change with the boundary. In my simulation, too, the scores were built from linear combinations of prognostic factors. Separating prognosis from effect modification also needs the absolute PFS difference within each group (for example, the difference in PFS rate at a fixed time), which the abstract does not report.

## Limitations

The only inputs are the abstract's HRs and confidence intervals. Back-calculating the SE assumes the intervals were built on the normal approximation for the \(\log \mathrm{HR}\) (Wald type). The figure of about 35 events per group is an approximate estimate. The simulation is a simplified set-up with exponential survival, six covariates and random scores; it does not reproduce the XGBoost and virtual-twin procedure. The true null HR of 0.52 was chosen to match the mean of the two groups' estimates. The search proportions (such as 28.3%) change with the number of directions and thresholds searched. The cohort used to optimize the boundary could not be confirmed from the abstract, and the discussion treats the two possibilities separately.

## Conclusion

From the abstract's confidence intervals, the ratio of the high-benefit HR to the low-benefit HR is 0.27 (95% confidence interval 0.11–0.69), with an interaction \(p\) of 0.0064. If the boundary was set independently of ELEVATE-TN, this supports a difference in treatment effect, although the size of the difference is uncertain over a wide range. If the boundary was optimized on ELEVATE-TN, a difference of similar size appears in 28.3% of null runs without effect modification in my set-up, so the difference alone is weak evidence that the grouping is valid; the 28.3% applies to my simplified search space. The abstract does not state on which cohort the boundary was optimized, so which meaning the difference between 0.27 and 1.0 carries cannot be judged from the abstract alone. Because the boundary equation is published, re-evaluation in another cohort can settle it.

## Data and code availability

All inputs are numbers from the abstract and are written in the code. `stats.py` back-calculates the SEs and computes the interaction test and writes `stats.json`; `null_sim.py` runs the null simulation and writes `null_sim.json`; `figures.py` produces Figure 1. I used Python 3.12 with numpy, scipy and matplotlib. The random seed is 20261206. The code, results and run instructions are in the [companion archive](shared/ml-subgroup-hazard-ratio-cll/ml-subgroup-hazard-ratio-cll-companion.zip).

## References

1. <a id="ref-1"></a>del Olmo Linares M, Perez Miguez C, Crucitti D, Tarrío pérez A, Rojas Martínez JA, Díaz Arias JÁ, et al. Virtual-twin machine learning identifies CLL patients with superior benefit from adding obinutuzumab to acalabrutinib [Abstract 4353]. 2026 ASH Annual Meeting; 2026 Dec 13 [cited 2026 Dec 6]. Available from: https://onlineprogram.hematology.org/paper-details.aspx?pid=694449

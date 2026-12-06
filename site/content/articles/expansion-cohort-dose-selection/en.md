The FDA’s November 2026 draft guidance on early-phase investigational new drug applications (INDs) for solid tumors gives an example in which sponsors identify activity and safety signals in a specific tumor type and submit a new IND to the responsible division instead of expanding that cohort beyond 40 patients under the early-phase IND. The same section calls for randomized dose-optimization cohorts to have sufficient enrollment to characterize the doses ([1](#ref-1)). The 40-patient figure concerns the submission example. In a separate hypothetical design, I divided 40 patients equally between two doses and calculated how often the rule selects the higher-response dose.

## A two-arm calculation based on response counts

The two response counts follow independent binomial distributions. The rule selects the dose with more responders and breaks ties at random with equal probability. I fixed the true response probability at 30% for one dose and used 35%, 40%, or 50% for the other. For 10, 20, and 40 patients per arm, I enumerated the possible pairs of response counts and weighted them by their binomial probabilities.

Table 1 shows the probability of selecting the dose with the higher true response rate.

**Table 1. Correct selection by response-rate difference and arm size.**

| Patients per arm | 30% vs 35% | 30% vs 40% | 30% vs 50% |
| ---: | ---: | ---: | ---: |
| 10 | 59.3% | 67.8% | 81.9% |
| 20 | 63.1% | 74.5% | 90.3% |
| 40 | 68.3% | 82.6% | 96.7% |

With 40 patients split equally and a true difference of 10 percentage points, the rule selects the higher-response dose 74.5% of the time, including random tie-breaking. It selects the lower-response dose about once in four trials. Even with 80 patients in total, correct selection was 68.3% for a five-point difference. When response probabilities are equal, forcing a choice supplies no evidence that the doses differ.

## Group sizes in two published dose studies

A post hoc analysis of the phase 1/2 subcutaneous blinatumomab study included eight patients per regimen with relapsed or refractory Philadelphia chromosome–positive B-cell acute lymphoblastic leukemia. A single outcome changes the observed proportion by 12.5 percentage points. The abstract reports that 13 of 16 patients had complete remission or complete remission with partial hematologic recovery within two cycles. The number of patients receiving concomitant tyrosine kinase inhibitors also differed between regimens ([2](#ref-2)).

For alveltamig in small cell lung cancer, adding the independently confirmed response counts and denominators across prior-treatment strata for the 60 treated patients in the ASCO 2026 abstract of the randomized phase 2 trial gives 16 of 30 at 10 mg and 17 of 30 at 30 mg. One response in a group of 30 corresponds to 3.3 percentage points ([3](#ref-3)). These are observed values at the reporting cutoff. Evaluating how well the trial can distinguish a true difference requires assumptions such as those in Table 1.

The calculation assumes a constant response probability within each arm and independent outcomes observed for everyone at the same assessment time. It omits toxicity, duration of response, dose reductions and discontinuation, unevaluable outcomes, and early stopping. Table 1 describes the behavior of a rule based only on response counts. A trial designed to select a dose needs to define a meaningful difference and acceptable selection error in advance, and incorporate toxicity and duration of response into the decision.

## Reproduction materials

[Code and output](shared/expansion-cohort-dose-selection/expansion-cohort-dose-selection.zip) using the Python standard library.

## References

1. <a id="ref-1"></a>U.S. Food and Drug Administration. (2026, November). *Early-phase IND protocol recommendations for solid tumors: Draft guidance for industry*. [https://www.fda.gov/media/196814/download#page=13](https://www.fda.gov/media/196814/download#page=13) [Section III.D.]
2. <a id="ref-2"></a>Jabbour, E., et al. (2026). *Subcutaneous blinatumomab for patients with relapsed/refractory Philadelphia chromosome–positive B-cell acute lymphoblastic leukemia: Results from a phase 1/2 study* [Conference abstract PS1481]. EHA 2026. [https://library.ehaweb.org/eha/2026/eha-2026/4208034/elias.jabbour.subcutaneous.blinatumomab.for.patients.with.relapsed.refractory.html](https://library.ehaweb.org/eha/2026/eha-2026/4208034/elias.jabbour.subcutaneous.blinatumomab.for.patients.with.relapsed.refractory.html)
3. <a id="ref-3"></a>Ai, X., Yu, Y., Zhang, T., Yi, T., Li, M., Yao, W., Han, L., Sun, L., Liu, A., Mei, Q., Han, G., Zhang, Z., Li, Y., Li, L., Zheng, L., Fang, Y., Luo, Y., Lv, B., Zhu, A. X., & Lu, S. (2026). Updated results of the randomized phase 2 dose optimization study of alveltamig (ZG006), a trispecific T cell engager targeting DLL3/DLL3/CD3, as monotherapy in patients with advanced small cell lung cancer. *Journal of Clinical Oncology*, *44*(16_suppl), 8109–8109. [https://doi.org/10.1200/JCO.2026.44.16_suppl.8109](https://doi.org/10.1200/JCO.2026.44.16_suppl.8109)

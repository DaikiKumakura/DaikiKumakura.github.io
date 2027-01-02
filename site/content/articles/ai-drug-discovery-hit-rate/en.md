A 10% hit rate in AI drug discovery can mean that researchers selected 100 molecules, obtained interpretable results for 60 and confirmed activity in six. That gives 10% among the molecules they could evaluate and 6% among the molecules they selected. What happened to the other 40 matters to anyone comparing the two figures.

## What do 444 simulations of 72 proposed cancer drug candidates tell us?

On 31 December 2026, a public release described 72 computationally proposed molecules across 12 oncology target panels. It included 444 molecular dynamics simulations with explicit water molecules. Molecular dynamics uses a physical model to calculate how atoms move. The author states that the compounds still require synthesis and biological testing ([1](#ref-1)).

The release counts 72 candidates and 444 simulation runs. Running the same molecule under several conditions can increase the second number without changing the first. Even if each run covered a different condition, that would give us no evidence of 444 distinct molecules tested for activity in a laboratory. **The experimental hit rate cannot be calculated from these counts. There is no basis for reporting it as zero.**

This release illustrates why the distinction matters. The use of molecular dynamics alone does not establish that generative AI designed the molecules. What happens when a study does use generative AI and also reports experimental results? Does the hit rate then have a single meaning?

## What counts as a hit for an AI-designed molecule?

A hit here is a candidate that meets a prespecified criterion. Binding to a target protein, inhibiting an enzyme and producing a desired change in cells are three different criteria.

In a study that used a generative model to search for inhibitors of an enzyme called DDR1, four compounds showed activity in biochemical assays and two were validated in cell-based assays ([2](#ref-2)). Can we infer a 50% cellular hit rate from these two counts in the abstract alone? We would have to establish that all four biochemical hits went into cell testing, that all four gave interpretable results and that two of those four met the cellular criterion. Even then, the 50% would apply only to compounds that passed the first test.

There is also the question of how to count related molecules. In the first CACHE challenge, a prospective evaluation of computational compound selection, the organisers tested participants’ choices and then investigated structurally related molecules in light of the initial results. They reported several confirmed chemical series, all with weak binding ([3](#ref-3)). Finding several related molecules that bind can strengthen the case for investigating a series. Counting distinct starting points for further work calls for separate totals for molecules and chemical series.

## How can six hits give both 10% and 6%?

In a December 2026 commentary in *Nature*, Telenti and Leskovec proposed reporting unsuccessful and inconclusive outcomes alongside successes as candidates move from computational selection to experiments ([4](#ref-4)). Consider a hypothetical example of what that distinction buys us.

A generative model proposes 10,000 distinct structures. Researchers select 100 but cannot obtain samples of 40. All 60 remaining compounds give interpretable results. Six meet the same activity criterion. Table 1 changes only the denominator for those six hits.

**Table 1. Three denominators for the same six confirmed hits**

| Report | Numerator | Denominator | Result |
| --- | ---: | ---: | ---: |
| Confirmed among evaluable compounds | 6 | 60 | 10% |
| Confirmed among selected compounds | 6 | 100 | 6% |
| Confirmed among generated proposals | 6 | 10,000 | 0.06% |

Hypothetical example. Each row counts molecules and uses the same six hits. The figures are illustrative and do not describe the 72 candidates or any study cited above.

The first row answers a question about the molecules the team could evaluate. The second gives the yield from 100 selections. The last gives the fraction that made it all the way from proposal to confirmation. We still have no estimate from testing every proposed molecule.

That distinction can reverse the ranking of two models. Suppose researchers use another model with the same allowance of 100 selections. They obtain interpretable results for all 100 and confirm eight hits. Among evaluable molecules, the first model leads by 10% to 8%. With the same number of selection slots, the second model delivers eight confirmed hits to the first model’s six.

## How many of the 40 untested molecules would change the ranking?

Suppose we could evaluate all 40 under the same conditions. The first model’s 100 selections could contain as few as six active molecules or as many as 46. Two additional hits would tie the other model’s eight. Three or more would put the first model ahead. The range from 6% to 46% covers every possibility from all 40 being inactive to all 40 being active. It is not a statistical confidence interval. The observed counts remain six versus eight.

We cannot assume that all 40 were inactive. Assuming that 10% would have shown activity is also risky. If the molecules that were difficult to obtain shared structural features that influenced activity, the 60 tested molecules might poorly represent the 100 selected.

We can compare confirmed counts under the conditions of this example. Whether the difference would recur depends in part on why samples were unavailable. The structures a model favours might be hard to obtain, or a temporary supply interruption might explain the gap. A comparison of the models themselves would need to match the target, activity criterion and selection procedure as well as the time and money available to obtain samples.

For a real example, [the analysis of protein selection and terbium binding](lanmodulin-screening-denominators-en.html) traces how many selected candidates reached testing using published counts.

“We could not obtain 40 of the 100 compounds selected. All 60 remaining compounds gave interpretable results, and six met the activity criterion.” That sentence lets readers recover both the hit rate among evaluable molecules and the yield from 100 selections.

## References

1. <span id="ref-1"></span>Shuravin, A. (2026, December 31). *Anticancer small molecules: 72 low-strain mutant-selective leads across 12 human oncology targets* [Data set]. GitHub. Retrieved January 2, 2027, from [https://github.com/anton-shuravin/anticancer-molecules-72](https://github.com/anton-shuravin/anticancer-molecules-72)
2. <span id="ref-2"></span>Zhavoronkov, A., Ivanenkov, Y. A., Aliper, A., Veselov, M. S., Aladinskiy, V. A., Aladinskaya, A. V., Terentiev, V. A., Polykovskiy, D. A., Kuznetsov, M. D., Asadulaev, A., Volkov, Y., Zholus, A., Shayakhmetov, R. R., Zhebrak, A., Minaeva, L. I., Zagribelnyy, B. A., Lee, L. H., Soll, R., Madge, D., . . . Aspuru-Guzik, A. (2019). Deep learning enables rapid identification of potent DDR1 kinase inhibitors. *Nature Biotechnology*, *37*(9), 1038–1040. [https://doi.org/10.1038/s41587-019-0224-x](https://doi.org/10.1038/s41587-019-0224-x)
3. <span id="ref-3"></span>CACHE. (n.d.). *Results of CACHE challenge #1*. Retrieved January 2, 2027, from [https://cache-challenge.org/results-cache-challenge-1](https://cache-challenge.org/results-cache-challenge-1)
4. <span id="ref-4"></span>Telenti, A., & Leskovec, J. (2026). AI-designed molecules look impressive. How often do they work? *Nature*, *660*(8143), 34–36. [https://doi.org/10.1038/d41586-026-03887-2](https://doi.org/10.1038/d41586-026-03887-2)

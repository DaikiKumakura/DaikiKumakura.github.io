At PAGE 2026, the initial Claude Sonnet 4.5 evaluation of a population pharmacokinetic model-search workflow recovered the generating structure for seven of ten synthetic datasets and matched a published model in one of four clinical datasets ([1](#ref-1)). Both numerators count structural matches, but they use different references.

## A generating structure and a published reference

For synthetic data, the generating structure is known. The report found matches for four of four one-compartment structures, two of four two-compartment structures, and one of two three-compartment structures. The seven-of-ten result was consistent across five runs on the same datasets. The repeated runs do not provide 50 independent test cases.

For clinical data, the reference was a previously published model. For theophylline and warfarin, where the selected structures differed from the published models, the abstract reported improvements in Bayesian information criterion (BIC) of 61 and 200 respectively ([1](#ref-1)). The model favored by BIC did not match the published structure. A BIC difference alone cannot verify prediction in new settings or the biological mechanism. A re-evaluation with enhanced diagnostics and Claude Opus 4.5 resolved two of the three synthetic failures. Under a different condition in which the drug name was provided upfront, the workflow recovered the published irinotecan structure.

## How much uncertainty comes with small counts?

Table 1 gives 95% Clopper–Pearson intervals under the assumption of independent cases with a common success probability within each collection. The tasks differ in difficulty. The intervals illustrate how wide binomial intervals can be at these sample sizes under that assumption.

**Table 1. Illustrative binomial intervals for two criteria for a match.**

| Evaluation | Matches | Observed fraction | Illustrative exact 95% interval |
| --- | ---: | ---: | ---: |
| Recovery of generating structure in synthetic datasets | 7/10 | 70.0% | 34.8% to 93.3% |
| Agreement with published model in clinical datasets | 1/4 | 25.0% | 0.6% to 80.6% |

A chance baseline depends on the comparator search method, candidate structures, and compute budget. The aggregate counts in the abstract do not determine that baseline. Recording structure recovery, agreement with published models, and prediction on held-out data separately makes it possible to see which aspect of model search has been evaluated.

## Reproduction materials

[Binomial interval code and output](shared/llm-pk-structure-agreement/llm-pk-structure-agreement.zip).

## References

1. <a id="ref-1"></a>Ferrara R, Soucail M, Gertner V, Gattacceca F, Benzekry S. Large-language-model-guided discovery of population pharmacokinetic structural models: Evaluation across synthetic and real data. PAGE 34. 2026. Abstract 11949. [Conference abstract](https://www.page-meeting.org/Abstracts/large-language-model-guided-discovery-of-population-pharmacokinetic-structural-models-evaluation-across-synthetic-and-real-data/).

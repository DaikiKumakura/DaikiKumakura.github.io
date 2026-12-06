Of the 93 lanmodulin designs sent to screening after selection by structure confidence, 90 expressed at the level needed for the assay and 15 bound terbium. The same 15 successes yield different rates depending on where counting starts. I used [Figure 5](https://arxiv.org/html/2611.17391v1#S3.F5) and [Table 2](https://arxiv.org/html/2611.17391v1#A1.T2) from the preprint comparing three design strategies to calculate the number of confirmed binders per candidate sent to screening ([1](#ref-1)).

## Counting across expression and binding

The three design panels were screened for binding to terbium (Tb) and dysprosium (Dy). An assay-ready candidate reached the expression level needed for the assay. Binder counts use the authors’ terbium-binding classification within the assay range. The authors primarily report binding among assay-ready candidates. To capture yield across the expression and binding stages, I also divide confirmed binders by the full number of candidates sent to screening.

**Table 1.** Candidates screened, assay-ready candidates, and confirmed binders by selection method. Wilson intervals use all screened candidates as the denominator.

| Candidate panel | Entered screening | Assay-ready | Confirmed Tb binders | Tb binders among assay-ready | Tb binders per candidate (95% Wilson interval) |
| --- | ---: | ---: | ---: | ---: | ---: |
| Function-selected | 100 | 96 (96.0%) | 80 | 83.3% | 80.0% (71.1–86.7%) |
| Co-generation-selected | 104 | 76 (73.1%) | 47 | 61.8% | 45.2% (36.0–54.8%) |
| Structure-confidence-selected | 93 | 90 (96.8%) | 15 | 16.7% | 16.1% (10.0–24.9%) |

In the co-generation panel, 61.8% of assay-ready candidates showed binding. Counting all 104 candidates gives 45.2%, a drop of 16.6 percentage points calculated before rounding. Of the 104, 28 fell short of assay-ready expression, 29 reached measurement without confirmed binding at the threshold, and 47 showed binding. In the structure-confidence panel, 90 of 93 reached measurement, so the binding stage accounted for most of the loss in yield.

The Wilson intervals are reference values under a binomial model with independent candidates and a common success probability within each panel. They do not capture uncertainty from sequence similarity or differences in candidate selection. The panels describe the outcomes of three design and selection workflows. A comparison that applies different scores to the same candidate pool would answer a different question. The authors’ 84% refers to the probability of the function-selected panel outperforming natural lanmodulins in pairwise Tb/Dy selectivity comparisons. Binder yield per candidate is a separate quantity.

## Data and code availability

The [reproduction code](shared/lanmodulin-screening-denominators/companion.zip) uses the Python 3 standard library. Extract the archive and run `python analysis.py` to recalculate the rates and intervals.

## References

1. <a id="ref-1"></a> LoPrete, E., & Jeremić, P. (2026, November 12). *Confident and wrong: Structure confidence is a poor selection filter for protein function* (arXiv:2611.17391v1) [Preprint]. arXiv. [https://arxiv.org/html/2611.17391v1](https://arxiv.org/html/2611.17391v1) [Methods and results.]

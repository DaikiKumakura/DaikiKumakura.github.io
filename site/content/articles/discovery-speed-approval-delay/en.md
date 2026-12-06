Finishing discovery a year sooner changes the approval date only to the extent that clinical trials can start earlier. Wong et al. reported median durations of 1.6, 2.9, and 3.8 years for Phase I, II, and III trials using trial data from 2000 through 2015 ([1](#ref-1)). A scenario using these three values illustrates how waiting for the next stage affects the calendar saving.

## How much of the discovery saving reaches the clinical start?

Set discovery to two years in the reference case and one year after acceleration. Run the phases sequentially and allow one year for review. The discovery and review durations are illustrative assumptions. The 8.3-year sum of phase medians is a scenario input rather than an estimate of the median total clinical development time. Assume the reference candidate starts clinical development without a wait. Compare cases where the accelerated candidate loses 0%, 50%, or 100% of its one-year gain while waiting for a trial slot or trial drug supply.

**Table 1.** Times for one path that reaches approval. The reference path takes 11.30 years.

| Fraction of discovery savings absorbed by the downstream wait | Approval time (years) | Calendar saving (years) |
| ---: | ---: | ---: |
| 0% | 10.30 | 1.00 |
| 50% | 10.80 | 0.50 |
| 100% | 11.30 | 0.00 |

If the accelerated candidate waits six months, approval comes six months sooner. If the scheduled clinical start is fixed and the candidate waits a year, the approval date stays the same. These calculations hold phase durations and probabilities of success fixed. To assess whether acceleration produces more approvals within a period, one would also need candidate counts, transition probabilities, and clinical capacity. Time on a successful path and approvals across a portfolio answer different questions.

## Data and code availability

Run `analysis.py` under Python 3 after extracting the [reproducibility ZIP](shared/discovery-speed-approval-delay/companion.zip) to regenerate Table 1.

## References

1. <a id="ref-1"></a> Wong, C. H., Siah, K. W., & Lo, A. W. (2018). Estimation of clinical trial success rates and related parameters. *Biostatistics*, *20*(2), 273–286. [https://doi.org/10.1093/biostatistics/kxx069](https://doi.org/10.1093/biostatistics/kxx069)

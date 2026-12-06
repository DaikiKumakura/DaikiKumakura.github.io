In single-cell time series, measurements at different times can come from different cells. The scMTG preprint learns representations and transitions from such unpaired data and evaluates missing-time-point interpolation and transition inference as distinct tasks ([1](#ref-1)). A two-state example shows why those tasks need separate evaluation.

## Two models yield the same proportions at every time

Suppose the initial fractions in A and B are both 0.5. Let both continuous-time transition rates, from A to B and from B to A, equal $q$ per unit time. Inflow equals outflow for each state, so the fractions stay at 0.5 at every time. For a cell starting in A, the probability of being in B one unit later is $(1-e^{-2q})/2$. This is an endpoint probability and differs from the chance of switching at least once in the interval.

Compare $q=0$ with $q=\log(5)/2$. The distributions agree at every time. The second model gives probability 0.40 of observing state B next conditional on starting in A.

**Table 1.** Illustrative two-state models with observation interval 1.

| Model | One-step probability of ending in the other state | State B at next time | State B next given start A |
| --- | ---: | ---: | ---: |
| No switching | 0.00 | 0.50 | 0.00 |
| Symmetric switching | 0.40 | 0.50 | 0.40 |

The distribution error can be zero at every time in this example. For cells starting in A, the predicted destination probabilities differ by 40 percentage points. Matched observations or information restricting the possible transition rates can help distinguish the models. This stationary example illustrates identifiability. It does not train or rerun scMTG or compare its predictions with lineage data.

## Data and code availability

Run `python analysis.py` from the [reproducibility ZIP](shared/scmtg-state-lineage-identification/companion.zip) to regenerate Table 1.

## References

1. <a id="ref-1"></a> Cui, X., Wang, H., Gao, Z., Jiang, R., Wong, W. H., & Liu, Q. (2026, June 6). *scMTG reconstructs single-cell temporal dynamics with Markov transition generators* [Preprint]. openRxiv. [https://doi.org/10.64898/2026.06.04.730241v2](https://doi.org/10.64898/2026.06.04.730241v2) · [Code](https://github.com/liuq-lab/scMTG).

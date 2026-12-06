Spatial analysis in small-cell lung cancer can link tissue positions to annotated immune populations ([1](#ref-1)). Suppose a particular T-cell state is common across the specimen and the total number of nearby T cells is already known. Does this establish whether the state is enriched near the tumor?

## Knowing the nearby count still leaves room for different state mixes

Consider a hypothetical specimen with 100 annotated T cells. Of these, 80 are in state A and 40 are near a tumor cell. Count each T cell once and let $x$ denote the number in both state A and the nearby group. The four counts for nearby versus not nearby and state A versus another state are $x$, $40-x$, $80-x$, and $x-20$. Nonnegative counts require $20\le x\le40$. Both limits are attainable with the same whole-specimen state A fraction of 80%.

At $x=20$, state A constitutes 20/40 (50%) near the tumor and 60/60 (100%) elsewhere. At $x=40$, it constitutes 40/40 (100%) nearby and 40/60 (about 66.7%) elsewhere. The difference, nearby minus elsewhere, ranges from −50.0 to +33.3 percentage points. This is a logical range given hypothetical margins rather than a confidence interval for repeated specimens.

## What a specimen analysis must retain

Estimating enrichment requires distance and state labels linked for the same T cell. How to handle tumor cells beyond the observed field and T cells with unknown states should also be resolved before setting the denominators. This example does not estimate state differences in clinical tissue or a causal effect of proximity on cell state.

## Data and code availability

Run `python analysis.py` from the [reproducibility ZIP](shared/sclc-near-tcell-state-bounds/companion.zip) to reproduce the calculations.

## References

1. <a id="ref-1"></a> Zhang, Z., Wu, D., Chen, R., Zhai, M., Yang, F., Wang, J., Guo, L., Liu, L., Ying, J., Yang, L., & Zhou, M. (2026). Single-cell spatial transcriptomics reveals tumor microenvironment heterogeneity in primary and lymph node-metastatic small cell lung cancer. *Cell Reports Medicine*, *7*(4), Article 102713. [https://doi.org/10.1016/j.xcrm.2026.102713](https://doi.org/10.1016/j.xcrm.2026.102713)

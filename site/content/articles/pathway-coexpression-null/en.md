xGATE summarizes co-expression graph structure and uses random subgraphs as a comparison for pathway scoring ([1](#ref-1)). This example holds the distribution of each feature fixed and changes how features vary together. It compares what means and correlations can distinguish.

## Two datasets with the same feature means

Across four observations, let $x=(-1,-1,1,1)$ and $y=(-1,1,-1,1)$. Dataset A has columns $(x,x,y,y)$ and dataset B has $(x,y,x,y)$. The example pathway is the first two columns. Every column has mean zero and contains two instances each of −1 and 1. Averaging expression across pathway columns and then across observations gives zero for both datasets. The per-observation pathway means are $x$ in A and $(x+y)/2$ in B. Pearson correlation between the two pathway columns is 1 for A and 0 for B.

## What should strong correlation be compared with?

Four columns give six possible pairs. In A, 2/6 pairs have correlation at least as high as the pathway's value of 1. In B, 6/6 are at least as high as the pathway's value of 0. These fractions come from a hypothetical comparison with uniformly selected column pairs. They are not p-values for a measured pathway.

The overall expression mean and co-variation answer different questions. Interpreting co-expression requires checking comparison-pathway size and composition, the number of observations, and shared causes. The example uses a single correlation and enumerates column pairs. It does not reproduce xGATE's embedding or evaluation results.

## Data and code availability

Run `python analysis.py` from the [reproduction ZIP](shared/pathway-coexpression-null/companion.zip) to calculate the synthetic matrices' correlations and comparison fractions.

## References

1. <a id="ref-1"></a> Xie, Y., Ferrer, O., & Xie, J. (2026). Using gene co-expression graph topological fingerprints to enhance pathway activity scoring via xGATE. *Genome Biology*. [https://doi.org/10.1186/s13059-026-04341-2](https://doi.org/10.1186/s13059-026-04341-2)

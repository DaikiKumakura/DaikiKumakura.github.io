Zhang et al. reported clonal evidence that stem-like CD4 T cells differentiated into TH1-like cells after PD-1 blockade in colorectal cancer ([1](#ref-1)). Can a change in bulk tumor RNA identify why a TH1-like signal increased? This counterexample uses a simplified mixture without observed expression data.

## Two changes produce the same score

Let $p$ be the fraction of all sample RNA contributed by CD4 T cells and $q$ the fraction of that RNA from TH1-like cells. Suppose an idealized marker is expressed only in the TH1-like component at a constant level of 10. Its bulk score is $10pq$. At baseline, $p=0.10$ and $q=0.20$ give 0.20. Doubling $p$ to 0.20 while holding $q$ fixed, or doubling $q$ to 0.40 while holding $p$ fixed, gives 0.40. These fractions are RNA fractions. Converting them to cell fractions requires assumptions about RNA abundance per cell.

If a second idealized marker gives a constant signal per unit of CD4 RNA in every state, its bulk signal identifies $p$, which then allows estimation of $q$. Even with state fractions measured, identifying individual differentiation paths requires evidence across time, such as clonal links. The counterexample shows what information is missing. This note does not reanalyze the original patient data.

## Data and code availability

Run `python analysis.py` from the [reproducibility ZIP](shared/crc-cd4-bulk-state-identifiability/companion.zip) to reproduce the illustrative example.

## References

1. <a id="ref-1"></a> Zhang, Y., Nie, H., Dai, Z., Zhao, L., Wan, Y., Wang, Y., et al. (2026). Differentiation of stem-like CD4+ T cells modulates early effector responses in colorectal cancer. *Science*, *394*, eady7788. [https://pubmed.ncbi.nlm.nih.gov/43019438/](https://pubmed.ncbi.nlm.nih.gov/43019438/) [PubMed.]

Spatial profiling can measure cell-type abundance and spatial arrangement in small-cell lung cancer ([1](#ref-1)). Can a sample's T-cell fraction alone determine how many tumor cells are near a T cell?

## Keeping cell counts fixed

Place four tumor cells at 0, 10, 20, and 30 on an illustrative one-dimensional axis. If the two T cells are at 1 and 11, two of four tumor cells are within distance 2 of a T cell. Moving the T cells to 4 and 14 gives zero of four. In both arrangements, the T-cell fraction is two of six. Coordinates and distances use illustrative units.

## What real measurements require

Public coordinates and annotations can be converted into distances once the same cells are correctly matched within their samples. Distance units and field boundaries must be checked before handling tumor cells near unobserved regions. This example does not estimate proximity in patient specimens. It shows why removing location prevents abundance from uniquely determining proximity.

## Data and code availability

Run `python analysis.py` from the [reproducibility ZIP](shared/sclc-tcell-abundance-proximity/companion.zip) to obtain the values in the text.

## References

1. <a id="ref-1"></a> Zhang, Z., Wu, D., Chen, R., Zhai, M., Yang, F., Wang, J., et al. (2026). Single-cell spatial transcriptomics reveals tumor microenvironment heterogeneity in primary and lymph node-metastatic small cell lung cancer. *Cell Reports Medicine*, 102713. [https://pmc.ncbi.nlm.nih.gov/articles/PMC13130650/](https://pmc.ncbi.nlm.nih.gov/articles/PMC13130650/)

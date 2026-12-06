A higher interferon (IFN) response score in a bulk tumor profile can reflect a stronger response within cells or a greater contribution from cells that express those genes. I use public counts from cultured cancer-associated fibroblasts derived from one pancreatic ductal adenocarcinoma surgical specimen to illustrate the ambiguity ([1](#ref-1), [2](#ref-2)).

## Culture measurements and mixture assumptions

For three control and three IFN-γ-stimulated cultures, I divided gene counts by the library total and multiplied by one million to obtain counts per million (CPM). The illustrative score gives equal weight to STAT1, IRF1, CXCL9, CXCL10, GBP1, and ISG15. The mean scores were 79.64 for the controls and 786.70 after stimulation. The public file also includes an LPS condition. The mixture example uses the control and IFN-γ conditions. The three cultures per condition come from one patient.

The mixture was simulated. I set the background RNA score to one quarter of the control fibroblast score. With fibroblast RNA fraction $w$, fibroblast score $F$, and background score $B$, the score is $(1-w)B+wF$. This calculation uses the linear CPM scale. Where RNA content varies by cell, the RNA fraction and cell fraction can differ.

| Fibroblast condition | Fibroblast RNA share | Mixture score (mean CPM) |
|---|---:|---:|
| Control | 10% | 25.88 |
| Control | 30% | 37.83 |
| IFN-γ stimulated | 10% | 96.59 |
| IFN-γ stimulated | 2.337% | 37.83 |

Under these assumptions, increasing the unstimulated fibroblast RNA share from 10% to 30% raises the score from 25.88 to 37.83. A 30% share of unstimulated fibroblast RNA and about a 2.34% share of stimulated fibroblast RNA both give 37.83. These fractions illustrate the calculation. A background score higher than the fibroblast score would reverse the direction of the composition effect. Distinguishing stimulation from composition requires information about cell types or RNA contributions in addition to the mixture score.

## Data and code availability

Run `python analysis.py` to obtain the public counts and regenerate the CPM scores and mixtures.

[ZIP](shared/ifn-fibroblast-rna-mixture/companion.zip)

## References

1. <a id="ref-1"></a> Januszyk, M., Lu, J. M., Korah, M., Jing, S. L., Xie, P. Y., Fallah, M., Pham, B., Guo, J. L., Berry, C. E., Wang, H. H., Talbott, H. E., Nee, K., Le, T., Garcia, C. A., Gonçalves, A., Nosrati, F., Bauer-Rowe, K. E., Guo, C., Agolia, J. P., . . . Longaker, M. T. (2026). Conservation of the tumour microenvironment across organs and species. *Nature*. [https://doi.org/10.1038/s41586-026-11270-4](https://doi.org/10.1038/s41586-026-11270-4) Nature (2026), Fig. 4c,d.
2. <a id="ref-2"></a> NCBI GEO. (n.d.). *GSE348821* [Data set]. [https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE348821](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE348821) [Fibroblast stimulation experiment and counts.]

Does TNKS1 status shift the concentration response to the selective TNKS2 inhibitor TDI-012804 in WNT-dependent mouse intestinal organoids? I took the half-maximal effective concentrations (EC50s) of three groups compared on the same Apc-mutant background from Zimmerman et al., [Fig. 6d](https://www.nature.com/articles/s41589-026-02358-z#Fig6), and recalculated their ratios ([1](#ref-1)).

## Comparing knockout and heterozygous deletion separately

The reported EC50s were 59.1 nM for Tnks1 knockout, 199.6 nM for heterozygous loss, and 1.1 µM for the group retaining both alleles. Converting 1.1 µM to 1,100 nM gives ratios of 18.6 for retained alleles versus knockout, 5.5 for retained alleles versus heterozygous loss, and 3.4 for heterozygous loss versus knockout. The first two agree with the authors’ reported values of about 19 and 5.5. The inputs are rounded, so the ratios carry no additional precision.

Pooling both loss genotypes would hide the intermediate response of the heterozygous group. The concentration responses apply to this model and assay. \(\mathrm{EC}_{50}\) does not describe the maximum effect or the intracellular free concentration. Equating low expression in a human tumor with these genotypes, or estimating a clinical therapeutic window, requires additional evidence.

## Data and code availability

Run `python analysis.py` from the [reproducibility ZIP](shared/tnks1-status-tnks2-organoid/companion.zip) to reproduce the calculations.

## References

1. <a id="ref-1"></a> Zimmerman, J., Malone, B. F., Chu, K., Finkin-Groner, E., Sun, S., Liang, R., Bahadur, S., Foronda, M., Schatoff, E. M., Granowsky, E., Madorsky, F., Goswami, S., Katti, A., Leach, B., Alcorn, H., Tammela, T., Hopkins, B., Fukase, Y., Khan, T., . . . Dow, L. E. (2026). A selective TNKS2 inhibitor for tumor-restricted WNT suppression. *Nature Chemical Biology*. [https://doi.org/10.1038/s41589-026-02358-z](https://doi.org/10.1038/s41589-026-02358-z)

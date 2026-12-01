For EGFR variants reported in colorectal cancer, the team found that five of 60 tested antibody designs bound wild-type EGFR and all six single-mutant versions ([1](#ref-1), [2](#ref-2)). The count gives 8.3% complete coverage in the tested panel. It does not by itself give the mean number of recognized versions per design or the affinity for the weakest-binding variant.

## Bounds from the complete-coverage count

Count wild type and each of the six single mutants equally, scoring detected binding as 1 and its absence as 0. Five designs cover seven versions each. Each of the other 55 designs could cover anywhere from zero to six. The complete-coverage count alone therefore bounds the mean coverage across 60 designs between 35/60=0.58 versions and 365/60=6.08 versions. Both extremes are possible under this count, by assigning the other designs zero or six covered versions. These are logical bounds from one published aggregate, rather than confidence intervals or additional measurements.

The proportion covering all versions and the average number of versions covered serve different purposes. If complete coverage is required, each condition must be checked for each candidate even if mean coverage is used elsewhere. Ranking candidates by continuous affinities would require matched measurements across candidates and variants. This calculation does not infer signaling inhibition or therapeutic efficacy.

## Data and code availability

Run `python analysis.py` from the [reproducibility ZIP](shared/egfr-antibody-panel-coverage/companion.zip) to reproduce the calculations.

## References

1. <a id="ref-1"></a> Park S, Widatalla TM, Driscoll C, Mille-Fragoso LS, Specht I, Gao XJ, et al. Antibody design across observed and forecasted antigenic evolution [preprint]. bioRxiv. 2026. [DOI](https://doi.org/10.64898/2026.11.10.765734).
2. <a id="ref-2"></a> Hie B, Specht I, Park S, Widatalla T. antiGen and Germinal Multi. Arc Institute. 2026 Nov 17. [Researchers’ report, EGFR example](https://arcinstitute.org/news/antigen-and-germinal-multi).

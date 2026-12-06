A zero count in single-cell RNA sequencing can arise from absent expression or from failing to capture a transcript. Imputation can also introduce false signals in differential expression ([1](#ref-1)). Using paired control and stimulated cells from the same donors, this analysis tests whether a simple zero-filling rule preserves the direction and magnitude of treatment effects after reducing counts.

## Comparing control and stimulation within each donor

The analysis uses 5,385 CD14-positive monocyte singlets (2,785 control and 2,600 stimulated) from eight donors with systemic lupus erythematosus in Kang et al., comparing control with six hours of interferon-beta stimulation ([2](#ref-2)). The 500 genes with the highest total counts across the included cells were selected from the original data. Each count was independently thinned by binomial sampling at 25% retention, with 20 repetitions and random seed 96583.

Within each donor and condition, counts for each gene were summed across cells, divided by the pre-imputation total across all genes, multiplied by one million, and transformed with a base-2 logarithm after adding one. The stimulated-minus-control differences were averaged equally across donors. For zero filling, each zero was replaced with half the mean of the nonzero values for that donor, condition, and gene. All-zero groups stayed at zero. Both methods used the same denominator, so filled values are scores per million observed counts.

## Effect direction and magnitude

The unfilled score from the original counts served as a reference. Direction agreement used the 344 genes whose absolute reference difference was at least 0.5. Magnitude error was the median absolute difference from the reference across all 500 genes. For a comparison with no assigned treatment difference, the control cells of each donor were randomly split in two within each repetition, with randomly assigned group labels. Each gene was tested using the absolute sum of the eight differences over all 256 sign flips. The proportion of genes with two-sided p-values at or below 0.05 was recorded.

**Table 1.** Averages across 20 repetitions at 25% retention. The error is in units of the log-score difference defined above.

| Method | Direction agreement (344 genes) | Median absolute score error (500 genes) | Null calls (500 genes) |
| --- | ---: | ---: | ---: |
| Unfilled | 100.00% | 0.050 | 4.81% |
| Half of nonzero mean | 98.88% | 0.429 | 4.48% |

Filling zeros increased the deviation from the reference from 0.050 to 0.429. The amount added depends on both the nonzero mean and the number of zero cells. When detection fractions differ between the two groups, filling can shift their difference. Nominal calls in the randomized control split were approximately 5% for both methods. The split did not evaluate technical artifacts confined to one measurement condition.

The reference comes from original observations of the same cells. The analysis does not estimate error against true expression or reproducibility in external data. It covers monocytes, 500 relatively abundant genes, and one filling rule. Under these conditions, unfilled donor-level aggregation better preserved the direction and magnitude of treatment effects from the original counts.

## Data and code availability

The analysis used [reproducibility ZIP](shared/scrna-zero-imputation/companion.zip). Save the GEO supplementary files `GSE96583_RAW.tar` and `GSE96583_batch2.total.tsne.df.tsv.gz` in the same directory. Run `Rscript analysis.R <input-directory>` with R 4.5.3 and Matrix 1.7.4 to generate `replicates.csv`.

## References

1. <a id="ref-1"></a> Andrews, T. S., & Hemberg, M. (2019). False signals induced by single-cell imputation. *F1000Research*, *7*, 1740. [https://doi.org/10.12688/f1000research.16613.2](https://doi.org/10.12688/f1000research.16613.2)
2. <a id="ref-2"></a> Kang, H. M., Subramaniam, M., Targ, S., Nguyen, M., Maliskova, L., McCarthy, E., Wan, E., Wong, S., Byrnes, L., Lanata, C. M., Gate, R. E., Mostafavi, S., Marson, A., Zaitlen, N., Criswell, L. A., & Ye, C. J. (2017). Multiplexed droplet single-cell RNA-sequencing using natural genetic variation. *Nature Biotechnology*, *36*(1), 89–94. [https://doi.org/10.1038/nbt.4042](https://doi.org/10.1038/nbt.4042) · [GEO GSE96583](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE96583).

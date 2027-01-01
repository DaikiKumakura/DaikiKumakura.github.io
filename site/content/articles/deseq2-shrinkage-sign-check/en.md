When DESeq2 replaces outliers, it refits affected genes on replacement counts and retains the original counts. Issue #136 reports that `lfcShrink(type="normal")` uses the original counts, so a shrunken \(\log_2\) fold change (LFC) can have the opposite sign from the maximum likelihood estimate (MLE) from the replacement-count refit. The maintainer retained and documented the behavior ([1](#ref-1), [2](#ref-2)).

## Isolating the input difference on synthetic counts

Following the issue example, we generated 2,000 genes and eight samples per group with seed 7 and set one count-matrix entry in each of 60 sampled rows to 5,000. We ran `DESeq()` with default outlier handling in R 4.5.3 and DESeq2 1.50.2 and selected rows flagged for replacement. We compared normal shrinkage on the original object against a diagnostic run in which we assigned the `replaceCounts` matrix as counts on a copy. Both sign comparisons used the same refitted MLE. A negative product of the signs counted as opposite ([1](#ref-1)).

| Compared with refitted MLE | Opposite signs among flagged genes |
| --- | ---: |
| Normal shrinkage with original counts | 36/66 |
| Normal shrinkage with replacement-count diagnostic | 0/66 |

Of 2,000 rows, 66 were flagged for replacement. With original counts, 36 of these 66 genes (54.5%) had opposite signs in this example. The opposite signs disappeared when we switched the input on the copy. This diagnostic isolates the provenance of the counts in one synthetic example. It does not establish the appropriate handling of real datasets or estimate the prevalence of sign differences. When interpreting test results, check which counts entered the test statistic and which entered the shrunken effect estimate. This analysis did not run apeglm or ashr.

## Data and code availability

Run `Rscript reproduce.R` from the [recalculation ZIP](shared/deseq2-shrinkage-sign-check/companion.zip) to rerun the check on synthetic counts. Run `python analysis.py` to verify the proportion from the logged counts. The default dispersion trend automatically fell back to local regression in this run.

## References

1. <a id="ref-1"></a> The Love Lab. (2026). *DESeq2 issue #136*. GitHub. [https://github.com/thelovelab/DESeq2/issues/136](https://github.com/thelovelab/DESeq2/issues/136) [Issue and maintainer decision.]
2. <a id="ref-2"></a> Love, M. I., et al. (n.d.). *Analyzing RNA-seq data with DESeq2* [Bioconductor package vignette]. Bioconductor. [https://www.bioconductor.org/packages/release/bioc/vignettes/DESeq2/inst/doc/DESeq2.html#count-outlier-detection](https://www.bioconductor.org/packages/release/bioc/vignettes/DESeq2/inst/doc/DESeq2.html#count-outlier-detection) [Outlier handling.]

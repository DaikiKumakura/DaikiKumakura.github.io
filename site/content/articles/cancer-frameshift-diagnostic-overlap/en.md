In a −1 ribosomal frameshift, the reading frame shifts by one nucleotide during translation, changing the product without rewriting DNA. Wang and colleagues reported that −1 frameshifting occurred preferentially in cancer cells under particular translation conditions. Evaluating diagnostic performance requires measuring the same signal in independent tumour and non-tumour specimens ([1](#ref-1)).

## The means can differ while the specimens overlap

The table contains synthetic outputs in arbitrary units, with each value treated as an independent specimen.

| Group | 1 | 2 | 3 | 4 | 5 | Mean |
|---|---:|---:|---:|---:|---:|---:|
| Control | 1 | 2 | 3 | 4 | 8 | 3.6 |
| Tumour | 4 | 6 | 7 | 8 | 10 | 7.0 |

The tumour mean is 1.94 times the control mean. Subtracting the maximum control signal from the minimum tumour signal gives −4, so no cutoff that classifies higher values as positive can separate the groups perfectly. Classifying signals of 6 or above as positive flags 4/5 tumour specimens and 1/5 controls, giving 80% sensitivity and 80% specificity. These calculations are illustrative and use no experimental values from the study.

## The interpretation depends on what was measured

Reporter output, frame-specific footprints from ribosome profiling and changes in animal tumours are different observations. To estimate diagnostic performance, specify the specimen, measurement unit and positivity rule, then evaluate sensitivity and specificity on independent specimens measured with the same assay. Treating technical replicates within cell lines as independent specimens can overstate precision. The public abstract does not provide the corresponding specimen-level distributions needed for this analysis ([1](#ref-1)).

[Calculation code](shared/cancer-frameshift-diagnostic-overlap/companion.zip)

## References

<a id="ref-1"></a>
1. Wang, Q., Chen, A., Liu, Y., Yu, X., Zhang, H., Yu, Y., Chen, P., Zhang, Y., Chan, F. K.-M., Gao, X., & Mao, Y. (2026). Cancer-selective gene circuits via intrinsic ribosomal frameshifting. *Nature*, *659*(8141), 806–815. [https://doi.org/10.1038/s41586-026-11200-4](https://doi.org/10.1038/s41586-026-11200-4) Nature (2026).

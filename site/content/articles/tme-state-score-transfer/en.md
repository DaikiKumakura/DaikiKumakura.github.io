Tumor microenvironment atlases have reported immune and stromal cell populations shared across cancer types ([1](#ref-1)). Can a score threshold be transferred when the same state label is available? Consider a hypothetical example with unchanged RNA composition and a shift in baseline score within the same lineage.

## Ranking and threshold transfer answer different questions

Suppose an independent reference identifies one negative and one positive sample per cancer type. Assign scores of 0.10 and 0.40 in cancer A and 0.50 and 0.80 in cancer B. The positive score is 0.30 higher in each type. Counting the proportion of positive–negative pairs that rank correctly, the area under the receiver operating characteristic curve (AUROC) is 1/1 within each type. It is 3/4 after pooling because the positive from A scores below the negative from B.

Fix the threshold at 0.25, the midpoint in A. Sensitivity and specificity in A are both 1/1. Sensitivity in B is 1/1, but specificity is 0/1 because the negative is also called positive. A baseline shift due to measurement conditions or biological background can produce this pattern even within the same lineage. These numbers illustrate the logic. They are not estimates from the atlas or any particular cancer.

## What to verify in the destination study

When the purpose is within-cancer ranking, within-cancer discrimination directly evaluates that use. To transfer a binary classification, an independent study needs reference labels and must test the sensitivity and specificity of the same fixed threshold. Shared labels define what to compare. Independent validation measures misclassification at the threshold.

## Data and code availability

Run `python analysis.py` from the [reproducibility ZIP](shared/tme-state-score-transfer/companion.zip) to reproduce the calculations.

## References

1. <a id="ref-1"></a> Januszyk, M., Lu, J. M., Korah, M., Jing, S. L., Xie, P. Y., Fallah, M., Pham, B., Guo, J. L., Berry, C. E., Wang, H. H., Talbott, H. E., Nee, K., Le, T., Garcia, C. A., Gonçalves, A., Nosrati, F., Bauer-Rowe, K. E., Guo, C., Agolia, J. P., . . . Longaker, M. T. (2026). Conservation of the tumour microenvironment across organs and species. *Nature*. [https://doi.org/10.1038/s41586-026-11270-4](https://doi.org/10.1038/s41586-026-11270-4) · [Fig. 2](https://www.nature.com/articles/s41586-026-11270-4/figures/2).

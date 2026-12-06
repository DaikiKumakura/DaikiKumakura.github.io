When positives are rare, the same ranking can yield a different fraction of negatives among predicted positives. I compared this effect using average precision (AP) and area under the receiver operating characteristic curve (AUROC). Under class imbalance, the interpretation of precision–recall metrics depends on prevalence and the shape of the ROC curve ([1](#ref-1)).

## Holding the cell-image feature fixed while varying prevalence

I used the 569 public records in Wisconsin Diagnostic Breast Cancer (212 malignant and 357 benign). The score was the mean radius of the cell nuclei, with higher scores ranked as more likely malignant ([2](#ref-2)). I did not fit a model. I held the score distribution within each class fixed and varied positive prevalence by reweighting. At each threshold, precision is prevalence times the true positive rate divided by the sum of that term and the negative fraction times the false positive rate. AP is the sum of precision weighted by the increments in recall as the threshold falls.

**Table 1. Results as prevalence varies with fixed within-class distributions.**

| Positive prevalence | AUROC | Average precision | AP / prevalence |
| ---: | ---: | ---: | ---: |
| 0.1% | 0.938 | 0.482 | 482.10 |
| 1% | 0.938 | 0.593 | 59.27 |
| 10% | 0.938 | 0.802 | 8.02 |
| 37.3% | 0.938 | 0.923 | 2.48 |
| 50% | 0.938 | 0.948 | 1.90 |

In Table 1, raising prevalence from 1% to 10% increases AP from 0.593 to 0.802 while AUROC stays constant. Dividing AP by prevalence, the population precision for an uninformative score, still changes the result from 59.27 to 8.02. The ratio measures improvement relative to random ranking and remains prevalence-dependent. To compare rankings, one can calculate AP at a common prevalence and examine performance at decision thresholds relevant to that population.

One reason AP remains relatively high at low prevalence is that 97 of the 212 malignant records scored above the observed maximum for benign records. These cases contribute 97/212 (about 0.458) to AP on their own. The 357 negatives cannot establish a true false positive rate of zero. The prevalence scenarios are a reweighting exercise. Performance in another clinical population may differ, and AUROC can change if the within-class score distributions change.

## Reproduction materials

[Code and aggregate results](shared/average-precision-prevalence/average-precision-prevalence.zip). The script takes the public dataset ([2](#ref-2)) as input and uses its scores and class labels without fitting. Download the UCI ZIP file and pass it directly to python analysis.py uci.zip.

## References

1. <a id="ref-1"></a>McDermott, M., Zhang, H., Hansen, L., Angelotti, G., & Gallifant, J. (2024). A closer look at AUROC and AUPRC under class imbalance. In *Advances in Neural Information Processing Systems 37* (pp. 44102–44163). Neural Information Processing Systems Foundation, Inc. (NeurIPS). [https://doi.org/10.52202/079017-1400](https://doi.org/10.52202/079017-1400)
2. <a id="ref-2"></a>William Wolberg, O. M. (1993). *Breast cancer wisconsin (diagnostic)* [Data set]. UCI Machine Learning Repository. [https://doi.org/10.24432/C5DW2B](https://doi.org/10.24432/C5DW2B)

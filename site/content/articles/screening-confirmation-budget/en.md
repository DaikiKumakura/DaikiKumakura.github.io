A team screens 10,000 compounds with a model and has room to test 100 candidates, one assay per compound. Suppose a score threshold picks up 80% of active compounds and excludes 99% of inactive compounds. Will the follow-up assays cover the list?

## How 179 compounds make the list

Sensitivity counts the fraction of all active compounds selected. The false-positive rate counts the fraction of all inactive compounds selected. Both groups contribute to the list that reaches the lab. Precision is the fraction of compounds on that list that are active. Table 1 of Saito and Rehmsmeier gives the definitions ([1](#ref-1)).

Consider a hypothetical library in which 1%, or 100 compounds, are active. At 80% sensitivity, 80 active compounds make the list. A 1% false-positive rate among the 9,900 inactive compounds adds another 99. The list contains 179 compounds, with a precision of 80/179, about 44.69%. Testing them all would require 79 more assays than the team has available.

Table 1 accounts for the compounds on both sides of the threshold.

**Table 1.** Classification of the hypothetical library, in compounds.

| Assay activity | Selected | Excluded | Total |
| --- | ---: | ---: | ---: |
| Active | 80 | 20 | 100 |
| Inactive | 99 | 9,801 | 9,900 |
| Total | 179 | 9,821 | 10,000 |

## How many actives reach the top 100?

Truchon and Bayly studied how to evaluate rankings when the objective is to recover actives early ([2](#ref-2)). What if the team tests only the top 100? The counts say nothing about where the active compounds rank among the 179 above the threshold. If all 99 inactive compounds rank first, the top 100 include just one active compound. If all 80 active compounds rank first, the same budget recovers all 80.

## Working backward from the assay budget

Recovering 80 active compounds in 100 assays leaves room for 20 inactive compounds. The false-positive rate must therefore be at most 20/9,900, about 0.202%. This calculation specifies a requirement for the selection rule. Checking whether a higher threshold can still deliver 80% sensitivity requires scores paired with activity labels.

The calculation assumes a 1% active fraction and one follow-up assay per compound. If sensitivity and the false-positive rate were estimated in another sample, applying them at this active fraction gives an estimate of the expected candidate count, assuming both selection rates carry over to the target library. The actual count can exceed the budget. Taking the top 100 enforces a strict assay budget. The quantity to evaluate under that rule is the number of active compounds retained through rank 100.

## Data and code availability

All inputs are hypothetical and specified above. Run `python analysis.py` with the Python 3 standard library to reproduce Table 1, precision, excess assays, both limits on the top-100 hit count, and the allowable false-positive count and rate. [Calculation script (ZIP)](shared/screening-confirmation-budget/companion.zip)

## References

1. <a id="ref-1"></a> Saito, T., & Rehmsmeier, M. (2015). The precision-recall plot Is more informative than the ROC plot when evaluating binary classifiers on imbalanced datasets. *PLOS ONE*, *10*(3), e0118432. [https://doi.org/10.1371/journal.pone.0118432](https://doi.org/10.1371/journal.pone.0118432) · [Table 1](https://doi.org/10.1371/journal.pone.0118432.t001).
2. <a id="ref-2"></a> Truchon, J.-F., & Bayly, C. I. (2007). Evaluating virtual screening methods: Good and bad metrics for the “early recognition” problem. *Journal of Chemical Information and Modeling*, *47*(2), 488–508. [https://doi.org/10.1021/ci600426e](https://doi.org/10.1021/ci600426e)

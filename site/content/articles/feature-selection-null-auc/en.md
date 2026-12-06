With more genes than samples, a search over many candidate features can find a feature that happens to agree with class labels. The original Transformer Encoder Network (TEN) study reported areas under the ROC curve (AUCs) of 0.9746–1.0000 with a support vector machine on five gene-expression datasets ([1](#ref-1)). A separate example without signal shows why the labels used for selection must be kept separate from those used for evaluation.

## Selecting and evaluating features without signal

For each repetition, I generated 160 independent columns of standard normal values for 40 samples. The labels alternated between 0 and 1. The first 20 samples were used for training and the last 20 for evaluation. Each column served directly as a prediction score. AUC counted the fraction of positive–negative pairs in which the positive had the higher score, with half credit for a tie.

I compared choosing the column with the highest AUC on all 40 samples with choosing the column with the highest AUC on only the 20 training samples. Both choices were evaluated on the same last 20 samples and used the same simulated data within each repetition. Over 100 repetitions, the mean evaluation AUC was 0.728 with selection on all samples and 0.495 with selection using only the training samples.

## Keeping evaluation labels separate

Selecting a column on all samples gives columns that happen to agree with the evaluation labels a chance to be selected. With selection based on the training samples alone, the evaluation scores in the selected column are independent of the evaluation labels, so the expected evaluation AUC is 0.5. Repeating feature selection inside each training split lets a gene-expression study evaluate the entire prediction procedure, including the choice of features ([2](#ref-2)). This simulation cannot establish whether leakage affected the TEN implementation or its reported scores.

## Data and code availability

Extract the [reproduction code](shared/feature-selection-null-auc/companion.zip) and run `python analysis.py` using the Python standard library. The random seed is fixed in the script.

## References

1. <a id="ref-1"></a> Wu, H., Liu, Z., Xiao, X., Liu, X., Lin, W. Z., & Qiu, W.-R. (2026). An attention-based transformer feature selection method for high-dimensional, low-sample gene expression data. *BMC Bioinformatics*. [https://doi.org/10.1186/s12859-026-06747-y#Abs1](https://doi.org/10.1186/s12859-026-06747-y#Abs1)
2. <a id="ref-2"></a> Ambroise, C., & McLachlan, G. J. (2002). Selection bias in gene extraction on the basis of microarray gene-expression data. *Proceedings of the National Academy of Sciences of the United States of America*, *99*(10), 6562–6566. [https://pmc.ncbi.nlm.nih.gov/articles/PMC124442/](https://pmc.ncbi.nlm.nih.gov/articles/PMC124442/)

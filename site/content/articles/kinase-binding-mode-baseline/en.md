Can a binding mode assigned from a crystal structure be predicted from the compound alone? The original dataset contains 1,424 type I compounds, 394 type I½ compounds, and 190 type II compounds ([1](#ref-1)). The original dataset excluded compounds known to adopt multiple binding modes. Those counts show why overall accuracy alone is insufficient for selecting type II candidates.

## Always predicting type I

Calling every compound type I gives 1,424/2,008 correct predictions, or 70.9% accuracy. It retrieves none of the 190 type II compounds. Giving each class recall equal weight places this baseline at 33.3%.

Precision also matters when experimental slots are limited. Suppose a rule retrieved 80% of type II compounds and 10% of the other compounds at the same class proportions. The expected counts would be 152 true positives and 181.8 false positives, giving about 45.5% precision among selected candidates. These values illustrate the assumed operating point rather than an observed performance result.

## What the evaluation conditions allow

The authors examined ligand fingerprints and interaction fingerprints derived from known complexes. An evaluation for candidates with only a chemical structure needs ligand-only inputs and separate tests of generalization to unseen scaffolds or targets. The calculations specify what to report in such an evaluation.

## Data and code availability

Run `python analysis.py` from the [reproducibility ZIP](shared/kinase-binding-mode-baseline/companion.zip) to obtain the values in the text.

## References

1. <a id="ref-1"></a> Rodríguez-Pérez, R., Miljković, F., & Bajorath, J. (2020). Assessing the information content of structural and protein–ligand interaction representations for the classification of kinase inhibitor binding modes via machine learning and active learning. *Journal of Cheminformatics*, *12*(1), Article 36. [https://doi.org/10.1186/s13321-020-00434-7](https://doi.org/10.1186/s13321-020-00434-7)

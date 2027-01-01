The DeepRNAi developers describe prediction of direct expression changes from RNA interference (RNAi) as an evaluation problem ([1](#ref-1)). Can a measured expression change after treatment distinguish a direct contribution from downstream changes?

## Three explanations for the same observation

Let $Y$ be the base-2 log fold change. For illustration, suppose a direct contribution $D$ and a downstream contribution $S$ add as $Y=D+S$. An observation of $Y=-1$ means the final expression is half the baseline. The following three explanations give the same observation.

| Direct | Downstream | Observed \(\log_2\) fold change | Observed fold change |
| ---: | ---: | ---: | ---: |
| −1 | 0 | −1 | 1/2 |
| 0 | −1 | −1 | 1/2 |
| −2 | +1 | −1 | 1/2 |

More measurements under the same conditions can reduce uncertainty in $Y$. This equation alone leaves $D$ and $S$ undetermined. In a benchmark about direct effects, the interpretation of a score depends on whether the reference labels represent a total change or include independent evidence that distinguishes mechanisms. Accuracy against total change measures how well the predictions reproduce that total.

This illustrative calculation assumes additivity. Its values are hypothetical and do not measure DeepRNAi's performance or the size of any direct effect. The public material reviewed was the developers' article and project overview ([1](#ref-1), [2](#ref-2)).

## Data and code availability

Run `python analysis.py` from the [reproduction ZIP](shared/rnai-response-identifiability/companion.zip). The script uses only the Python standard library.

## References

1. <a id="ref-1"></a> Celaj, A. (2026). *Introducing DeepRNAi* [Developer report]. Deep Genomics. [https://www.deepgenomics.com/blog/introducing-deeprnai-a-transcriptome-wide-model-for-preventing-sirna-drug-failure](https://www.deepgenomics.com/blog/introducing-deeprnai-a-transcriptome-wide-model-for-preventing-sirna-drug-failure)
2. <a id="ref-2"></a> Masse, N. Y., Lau, T. T., Wintersinger, J., Slobodyanyuk, M., Li, R., Chu, V. S., Zhu, H., Kanuparthi, B., La, J., Fischbacher, B., Arseneault, K., Johnson, S., Lu, W.-T., Lorincz-Comi, N., Bohn, E., Cole, C. B., Hoffman, G. R., Lazar, N. H., Findlay, S. D., . . . Frey, B. J. (2026, November 13). *DeepRNAi: Predicting on- and off-target siRNA activity and establishing a benchmark* [Preprint]. openRxiv. [https://doi.org/10.64898/2026.11.12.766311](https://doi.org/10.64898/2026.11.12.766311) [Project overview and preprint citation](https://github.com/deepgenomics/DeepRNAi).

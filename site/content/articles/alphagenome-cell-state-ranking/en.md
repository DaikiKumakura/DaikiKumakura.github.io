AlphaGenome 2 conditions variant-effect predictions on a cell type or state. The developers’ TenK10K evaluation includes comparisons with a single-cell fine-tuned model based on the previous version and with specialized tools. In the reported evaluation, detection of candidate causal variants was 30% versus 16%, and detection of directional gene effects was 43% versus 23%. The published rounded figures differ by 14 and 20 percentage points, respectively. These metrics leave open whether the model can correctly rank unseen states for the same locus and gene ([1](#ref-1)).

## The ranking depends on the question

Use absolute effects to ask where an effect allele changes expression most. Use signed effects to ask where the allele increases expression most. The first row contains simulated eQTL effects, and the second simulated predictions. Both represent the same effect allele.

| A | B | C |
|---:|---:|---:|
| 0.20 | 0.12 | −0.30 |
| 0.18 | 0.10 | −0.24 |

Both absolute rankings are C → A → B and both signed rankings are A → B → C. If the observed A and B effects each have a standard error of 0.05 and their estimates correlate at 0.5, the signed difference of 0.08 has a standard error of 0.05 and an approximate normal 95% interval of −0.018 to 0.178. The point ranks match, yet the observations cannot clearly resolve that ordering. The calculation uses synthetic values throughout.

## What an independent evaluation requires

Nathan and colleagues showed that eQTL effects can vary along continuous memory T cell states. Before using their dataset for external evaluation, check for donor, sample and dataset overlap with training, model selection and published evaluations. The independence of this candidate dataset remains unverified ([1](#ref-1)) ([2](#ref-2)).

After verifying independence, specify how the continuous state coordinates map to model state labels and align genome builds and effect alleles. Compare with state-agnostic predictions and rankings based on baseline expression. Record unresolved pairs and estimate uncertainty at the linkage-disequilibrium block level to account for dependence among nearby variants. Agreement shows that the model reproduces the observed ranking of associations with gene expression. Establishing a disease-causal cell state also requires evidence such as colocalization with genome-wide association study (GWAS) signals and independent functional evidence.

[Calculation code](shared/alphagenome-cell-state-ranking/companion.zip)

## References

<a id="ref-1"></a>
1. Google DeepMind. (n.d.). *AlphaGenome 2*. [https://deepmind.google/blog/alphagenome-2-deciphering-how-cells-read-dna-to-better-understand-disease/](https://deepmind.google/blog/alphagenome-2-deciphering-how-cells-read-dna-to-better-understand-disease/)

<a id="ref-2"></a>
2. Nathan, A., et al. (2022). Single-cell eQTL models reveal dynamic T cell state dependence of disease loci. *Nature*, *606*, 120–128. [https://pmc.ncbi.nlm.nih.gov/articles/PMC9842455/](https://pmc.ncbi.nlm.nih.gov/articles/PMC9842455/)

Literature and public materials checked on 2026-10-14. This is a literature-based essay and contains no new analysis.

Suppose we know the response to knocking down a gene in one cell line. What happens when the same gene is knocked down in another? This cross-context prediction is becoming central to Virtual Cell models that predict cellular interventions. The 2026 Virtual Cell Challenge asks for zero-shot predictions in cell backgrounds without perturbation data ([1](#ref-1)).

Is cross-context prediction difficult because the models are immature, or because the responses themselves change with context? Before answering, there is a more basic question: **how reproducible is the response when the same experiment is repeated in the same cell line?**

## Error correction substantially changes the correlation between independent K562 screens {#_1}

A small correlation in public data does not by itself establish that responses change greatly across backgrounds. Reproducibility between repeated experiments in the same cell line and the effects of measurement error must first be distinguished.

On 2026-11-02, the numerical values below were checked against the public author manuscript of Nadig and colleagues' 2025 published study. The independent-screen correlations, perturbation counts and six cross-cell-line correlations agree with the previously checked 2024 preprint. The source checked was the PMC author manuscript associated with the published DOI, rather than the publisher's typeset version. Nadig and colleagues had already studied the question using essential-gene Perturb-seq in K562, RPE1, HepG2 and Jurkat ([2](#ref-2)). First, they compared log-fold-change correlations for the same knockdowns between two independent K562 screens: a genome-wide screen and an essential-gene screen. The median correlation between point estimates was only 0.16. Modeling estimation error with TRADE raised the estimated median correlation between true effects to 0.90.

Thus, even the same knockdown in the same cell line can have a low raw correlation. Read depth per cell is limited, and estimation error obscures changes in many genes. Uncorrelated errors attenuate correlation toward zero. A low raw correlation is not itself evidence of a large biological difference.

## Error correction also raises cross-cell-line correlations {#_2}

The paper also estimates corrected correlations across the four cell lines ([2](#ref-2)). Of 2,053 shared essential genes, the comparison uses 1,660 perturbations with detectable effects in all four lines under the permissive criterion \(Z > 0.5\). Median correlations were 0.74 for K562–Jurkat, 0.75 for HepG2–RPE1, 0.64 for K562–HepG2 and 0.69 for Jurkat–HepG2. K562–RPE1 (0.40) and Jurkat–RPE1 (0.56) were lower.

The authors describe K562 and Jurkat as p53-mutant suspension blood-cell lines, and HepG2 and RPE1 as p53-wild-type adherent epithelial lines. Response similarity appears structured by cell-line properties. With only four lines, however, p53 status, lineage, adherence and malignant status overlap, so their causal contributions cannot be separated. Experimental differences, including CRISPRi systems, may contribute too.

A useful comparator, alongside perfect correlation, is the estimated 0.90 between independent screens in the same cell line. That value is itself an estimate, not a universal prediction ceiling. Cross-line values of 0.40–0.75 are lower and are consistent with context-dependent responses. Yet the correlations may include responses shared by many perturbations; they do not reveal how similar the perturbation-specific component is.

The conclusion is neither that context changes responses enormously nor that it hardly changes them. **The size of the difference can be measured only after accounting for estimation error.**

## Reproducibility bounds and simple comparators {#_3}

This directly affects evaluation of cross-context prediction.

### Measurement reproducibility and prediction ceilings

A prediction–observation correlation of 0.2 cannot be judged without knowing the noise in the observations. The relevant bound depends on what is compared. For two measurements, such as copying an observed response from another cell line, the raw correlation \(r\) between within-context replicates is a reference. For a noise-free prediction against a noisy observation, the bound is approximately \(\sqrt{r}\) if both replicates measure the same true effect with independent additive errors of equal variance; \(r=0.16\) gives about 0.40. The value 0.16 belongs to this dataset and processing procedure, not to Perturb-seq generally. Reliability differs by perturbation, so the square root of the median 0.16 is not an exact ceiling for an aggregate metric across all perturbations. The measurement-noise bound must be estimated for each dataset. A random split of cells (split-half) estimates reproducibility within the same experiment and does not capture variability between independent experiments.

### Baselines depend on available information

Copying a response measured in another line is a minimal cross-context baseline. If other perturbations have been observed in the target background, its common response can also serve as a baseline. That second comparator is unavailable in settings such as the 2026 Virtual Cell Challenge, which excludes target-background perturbation data ([1](#ref-1)).

### Shared and perturbation-specific responses

Essential-gene knockdowns can produce common changes such as reduced proliferation and stress. Systema shows how predicting systematic variation can inflate evaluation scores ([3](#ref-3)). Miller and colleagues show that some metrics, conversely, have low sensitivity to predictions that contain real information ([4](#ref-4)). The distinction becomes especially relevant across backgrounds because the common response can itself differ between cell lines.

### Response strength and estimation error

For weak perturbations, much of the observed change is estimation error. Pooling weak and strong responses obscures both model performance and biological context differences.

In the [article on PIE's public evaluation tables](pie-deg-prioritization-en.html), performance declined when the background was held out. That decline may reflect model limitations, genuine response differences or measurement noise. Calling cross-context prediction difficult without distinguishing these three leaves the source of the difficulty unresolved.


## References {#_5}

1. <span id="ref-1"></span>Arc Institute. (2026, August 20). *The 2026 Virtual Cell Challenge* [Challenge announcement]. [https://arcinstitute.org/news/virtual-cell-challenge-2026](https://arcinstitute.org/news/virtual-cell-challenge-2026)
2. <span id="ref-2"></span>Nadig, A., Replogle, J. M., Pogson, A. N., Murthy, M., McCarroll, S. A., Weissman, J. S., Robinson, E. B., & O’Connor, L. J. (2025). Transcriptome-wide analysis of differential expression in perturbation atlases. *Nature Genetics*, *57*(5), 1228–1237. [https://doi.org/10.1038/s41588-025-02169-3](https://doi.org/10.1038/s41588-025-02169-3) [Published-study author manuscript and Figure 4](https://pmc.ncbi.nlm.nih.gov/articles/PMC13063516/#F4). [Earlier 2024 preprint](https://doi.org/10.1101/2024.07.03.601903).
3. <span id="ref-3"></span>Viñas Torné, R., Wiatrak, M., Piran, Z., Fan, S., Jiang, L., Teichmann, S. A., Nitzan, M., & Brbić, M. (2025). Systema: A framework for evaluating genetic perturbation response prediction beyond systematic variation. *Nature Biotechnology*, *44*(6), 1050–1059. [https://doi.org/10.1038/s41587-025-02777-8](https://doi.org/10.1038/s41587-025-02777-8)
4. <span id="ref-4"></span>Miller, H. E., Mejia, G. M., Leblanc, F. J. A., Swain, B., Wang, B., & de Lima Camillo, L. P. (2026). Deep learning perturbation models can outperform baselines on calibrated metrics. *Nature Biotechnology*. [https://doi.org/10.1038/s41587-026-03307-w](https://doi.org/10.1038/s41587-026-03307-w)

<span id="_4"></span>

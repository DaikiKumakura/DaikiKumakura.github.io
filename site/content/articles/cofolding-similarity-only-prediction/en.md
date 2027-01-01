## Introduction

Cofolding methods, which predict the structure of a protein and its ligand together, are entering structure-based drug discovery. Runs N' Poses is a benchmark of 2,600 high-resolution protein–ligand systems released after the training cutoff (30 September 2021) used by AlphaFold3, Chai-1, Protenix and Boltz-1. Its authors showed that success rates rise with similarity to the training data and concluded that current methods largely memorise ligand poses from that data ([1](#ref-1)).

What the original work shows is a trend across similarity bins. A user about to run a prediction on one system faces a different question: looking only at how similar that system is to the training data, how well can the outcome of that single prediction be anticipated? A clear trend across bins and a usable per-case predictor are not the same thing.

This article retrieves the per-system results released with that work and fits a logistic regression that uses training-set similarity as its only predictor. It evaluates discrimination (cross-validated area under the receiver operating characteristic curve, AUC), calibration, differences between methods, and the comparison with each method's own confidence score. This is a re-analysis; no structure predictions were run here.

## Methods

### Version retrieved

Of the Runs N' Poses data releases, the version published on 25 January 2026 (DOI [10.5281/zenodo.18366081](https://doi.org/10.5281/zenodo.18366081), CC BY 4.0) was retrieved on 8 December 2026 ([2](#ref-2)). That DOI is Zenodo record 18366081, the fifth version of the record; the DOI cited in the reference list of the original work, 10.5281/zenodo.14794785, is the concept DOI that stands for all versions (checked in the Zenodo record metadata). The releases differ: relative to the version of 7 February 2025 (v4), the record states that the PoseBusters checks were rerun in redock mode instead of dock mode and that missing AlphaFold3 systems were added ([2](#ref-2)). All counts below refer to the January 2026 version.

Three distributed files were used: `annotations.csv` (per-system similarity), `predictions.tar.gz` (per-model r.m.s.d., LDDT-PLI and ranking score) and `posebusters_results.tar.gz` (physical validity checks for the top-ranked model). The predicted structures themselves (about 39 GB) and the MSAs were not used.

### Definition of success

Success follows the original definition: for the top-ranked model of a system ligand, ligand r.m.s.d. < 2 Å and LDDT-PLI > 0.8 ([1](#ref-1)). The top-ranked model is taken here as the one with the highest ranking score among the 25 models each method produces (5 seeds × 5 diffusion samples). The Methods of the original work rank the 25 models by the ligand–protein chain-pair iPTM score and state that the default ranking score gave very similar results ([1](#ref-1)); this analysis uses the ranking score contained in the released files. That the distributed PoseBusters results correspond to that model was verified in `analyze.py`: the seed and sample index agree for all 2,364 system ligands for AlphaFold3, Protenix and Boltz-1, and for 2,363 of 2,364 for Chai-1. In the one Chai-1 system ligand that disagrees, the ranking score ties the maximum over the 25 models, so either choice leaves the released success verdict unchanged. A model that passes all 22 PoseBusters checks is counted as physically valid (PB-valid) ([4](#ref-4)).

### Similarity

The predictor is the SuCOS–pocket similarity used as the main metric in the original work. For the closest training system, it multiplies SuCOS ([3](#ref-3)), which measures how far two superposed ligand poses overlap in volume and in the placement of chemical features, by the binding-pocket coverage (the fraction of residues within 6 Å of the query ligand that align with residues of the training system), on a 0 to 100 scale ([1](#ref-1)). The 84 system ligands with no aligned training system were assigned a similarity of 0.

### Scope and statistics

The analysis uses the common subset of system ligands predicted by all four methods, restricted to proper ligands (ions and crystallisation artifacts excluded): 2,364 system ligands in 2,121 systems. Because all four methods share the same systems, differences between methods are not confounded by differences in the similarity distribution. The quartiles of similarity are 48.2, 66.2 and 82.5. The `cluster` column of the released annotations (graph clustering at a SuCOS–pocket similarity threshold of 50) gives 826 clusters here. The 789 clusters reported in the original work count cluster representatives in the common subset restricted to systems with distinct ligands (1,017 in all), whereas this analysis keeps every proper ligand, so the counts differ ([1](#ref-1)).

The model is a single-predictor logistic regression in similarity expressed per 10 points. Intervals come from 1,000 cluster bootstrap replicates that resample whole clusters. For the cross-validated quantities the out-of-fold predictions are held fixed while system ligands are resampled, so those intervals do not include the variability of model fitting and fold assignment. Discrimination and calibration are evaluated on predictions from 5-fold cross-validation in which no cluster is split between training and test folds. Calibration is summarised by the intercept and slope of a logistic regression of the outcome on the logit of the cross-validated probability, by the Brier score, and by the Brier skill score relative to predicting the base rate. Whether a linear logit in similarity suffices was checked against a restricted cubic spline with 3 knots, compared by cross-validated AUC. The random seed is 20261206.

## Results

### Regression on similarity alone

Success rates are 63.5% for AlphaFold3, 56.8% for Chai-1, 55.2% for Protenix and 54.8% for Boltz-1. The share of predictions that are successful and PB-valid is 47.0%, 44.7%, 41.5% and 33.7%, the drop being largest for Boltz-1.

The odds ratio per 10 similarity points is 1.51 to 1.74, so similarity matters strongly for every method (Table 1). Yet the share of the likelihood the regression explains (McFadden's pseudo \(R^{2}\)) is only 0.142 to 0.207. The fitted probability of success at similarity 90 is 79.6% to 85.2%, and at similarity 10 it is 6.1% to 17.3%: at neither end is the outcome settled.

Table 1. Logistic regression on similarity alone (\(n = 2{,}364\) system ligands)

| Method | Success rate | Odds ratio per 10 similarity points (95% CI) | Fitted success at similarity 10 (95% CI) | Fitted success at similarity 90 (95% CI) | McFadden \(R^{2}\) |
| --- | --- | --- | --- | --- | --- |
| AlphaFold3 | 63.5% | 1.51 (1.41–1.64) | 17.3% (12.0–23.1) | 85.2% (81.6–88.2) | 0.142 |
| Chai-1 | 56.8% | 1.63 (1.52–1.76) | 9.2% (5.9–13.0) | 83.1% (78.9–86.3) | 0.174 |
| Protenix | 55.2% | 1.74 (1.60–1.92) | 6.1% (3.3–10.1) | 84.4% (81.5–86.9) | 0.207 |
| Boltz-1 | 54.8% | 1.54 (1.43–1.69) | 10.8% (6.5–16.1) | 79.6% (74.9–83.4) | 0.146 |

Note: Success rate is the share of top-ranked models with r.m.s.d. < 2 Å and LDDT-PLI > 0.8. The 95% confidence intervals (CI) for odds ratios and fitted values come from 1,000 cluster bootstrap replicates. Similarity is SuCOS–pocket (0 to 100).

![A, observed success rate per similarity bin with Jeffreys 95% confidence intervals and the fitted logistic curve from similarity alone. B, receiver operating characteristic curves of the cross-validated predicted probabilities. C, mean predicted probability against observed success rate by quintile. AlphaFold3 black circles and solid line, Chai-1 blue squares and dashed line, Protenix orange triangles and dash-dotted line, Boltz-1 green diamonds and dotted line.](shared/cofolding-similarity-only-prediction/figures/figure1.png)

Figure 1. Fit and performance of the similarity-only prediction of success. A, observed success rate per similarity bin (symbols; error bars are Jeffreys 95% confidence intervals) with the fitted logistic curves. B, receiver operating characteristic curves of the probabilities from 5-fold cluster-disjoint cross-validation. C, mean predicted probability and observed success rate by quintile of the cross-validated probability; the grey line is the diagonal. \(n = 2{,}364\) system ligands.

### Discrimination and calibration

Cross-validated AUC is 0.753 to 0.801 (Table 2, Figure 1B). Calibration is good: the calibration slope is 0.98 to 1.00 and the intercept 0.01 to 0.02, and the quintile means lie close to the diagonal (Figure 1C). The Brier skill score, however, is only 18.0% to 26.4%. The similarity-only model therefore states a success probability without bias, but for many systems that probability is intermediate and does not settle the case.

The simplest decision rule, calling a prediction successful when similarity is at least 50, gives an accuracy of 68.1% to 72.0% against 54.8% to 63.5% for always answering the majority class, but a specificity of only 44.4% to 48.4%. Many systems above similarity 50 still fail.

Widening the relationship to a 3-knot spline leaves the cross-validated AUC unchanged (the largest difference is for AlphaFold3: 0.759 for the linear logit against 0.753 for the spline), so a linear logit suffices. In the observed bins, however, the lowest similarity bin, 0 to 20 (\(n = 136\)), has a higher success rate than the 20 to 40 bin (\(n = 240\)) for all four methods (for example 29.4% against 28.8% for AlphaFold3 and 22.1% against 14.6% for Chai-1). The original work notes that the 0 to 20 bin mixes cases with high SuCOS but low pocket coverage with cases of the opposite kind ([1](#ref-1)). From that, I take it that the product form of the metric may be losing information at the low end; that reading is mine, and the original work does not make this assessment.

Table 2. Discrimination and calibration

| Method | AUC, similarity only (95% CI) | AUC, own ranking score (95% CI) | Difference (95% CI) | AUC, similarity + ranking score | Brier score | Brier skill score | Calibration slope |
| --- | --- | --- | --- | --- | --- | --- | --- |
| AlphaFold3 | 0.759 (0.723–0.791) | 0.697 (0.667–0.725) | 0.062 (0.019–0.102) | 0.775 | 0.190 | 18.0% | 1.00 |
| Chai-1 | 0.780 (0.753–0.810) | 0.693 (0.662–0.725) | 0.087 (0.054–0.120) | 0.796 | 0.190 | 22.8% | 0.99 |
| Protenix | 0.801 (0.765–0.834) | 0.613 (0.582–0.645) | 0.188 (0.133–0.239) | 0.799 | 0.182 | 26.4% | 0.98 |
| Boltz-1 | 0.753 (0.711–0.792) | 0.708 (0.673–0.743) | 0.045 (−0.008–0.089) | 0.776 | 0.201 | 18.9% | 0.98 |

Note: AUC is the area under the receiver operating characteristic curve. Columns that use similarity are based on predictions from 5-fold cluster-disjoint cross-validation; the ranking-score column uses the score as produced by the method. Difference is the AUC from similarity minus the AUC from the ranking score. The Brier skill score is the improvement over predicting the base rate, which is the in-sample mean of the whole data set. The calibration slope is the slope of the regression of the outcome on the logit of the cross-validated probability; 1 is ideal. The 95% confidence intervals come from 1,000 cluster bootstrap replicates; the out-of-fold predictions are held fixed, so they do not include the variability of model fitting and fold assignment.

### Differences between methods concentrate at low similarity

Because the four methods are evaluated on the same 2,364 system ligands, differences in success rate are not explained by differences in what they were asked to predict. The differences concentrate at the low-similarity end. Among the 376 system ligands with similarity below 40, AlphaFold3 succeeds on 29.0% (95% confidence interval 24.6 to 33.7%), against 15.4% (12.1 to 19.3%) for Protenix, 17.3% (13.7 to 21.4%) for Chai-1 and 17.8% (14.2 to 21.9%) for Boltz-1. Among the 674 with similarity of 80 or more the rates converge: 87.7%, 86.5%, 84.9% and 80.6%. The regressions show the same thing, AlphaFold3 having the highest intercept and the smallest slope (Table 1). A likelihood-ratio test rejects a common slope across the four methods (\(\chi^{2} = 19.9\), 3 degrees of freedom, \(p = 0.0002\)), although that test treats the four predictions of one system ligand as independent and so gives a \(p\) value smaller than warranted.

### Similarity predicts the outcome better than a method's own confidence

For all four methods, the AUC of the similarity-only model exceeds the AUC of the method's own ranking score (Table 2). The difference is small for Boltz-1, 0.045 (95% confidence interval −0.008 to 0.089), but reaches 0.188 (0.133 to 0.239) for Protenix. Adding the ranking score to similarity raises the AUC by 0.016 to 0.023, and not at all for Protenix (0.799 against 0.801). The confidence scores do not substitute for the external information carried by distance from the training data. The original work also evaluates how well each method's chain-pair iPTM, thresholded at its optimal operating point, classifies successes within each similarity bin ([1](#ref-1), [Figure 6e,f](https://www.nature.com/articles/s41594-026-01797-5#Fig6)). What is added here is a measurement, by AUC on one shared set of system ligands, of how well those scores order outcomes across systems, set directly against the similarity-only logistic model. The three released files used here do not contain the chain-pair iPTM values themselves, so no AUC was computed for iPTM as a predictor.

## Discussion

A model built on similarity alone states well-calibrated probabilities, but discriminates single outcomes only at an AUC of 0.75 to 0.80. That level is consistent with being almost certain that more similar systems are predicted more accurately, while 12 to 19% of systems with a similarity score of at least 80 still fail and 15 to 29% below similarity 40 still succeed. The original conclusion of heavy reliance on memorisation ([1](#ref-1)) is clear as a trend across bins, and the regressions here reproduce it, but similarity is a coarse criterion for one case. Discarding a prediction merely because its system is far from the training data discards the one to three cases in ten at the low-similarity end that were in fact correct.

The practically striking result is that similarity anticipates the outcome better than the methods' own confidence. A ranking score is built to choose one of 25 candidate models, not to compare correctness across systems. That adding it to similarity barely raises the AUC suggests the two are largely different expressions of the same information, although these data cannot separate what the confidence score measures independently of similarity.

That differences between methods concentrate at low similarity is visible only because the comparison is on shared systems. On average success rate alone AlphaFold3 leads by 6.8 to 8.7 percentage points, but at similarity scores of at least 80 the lead narrows to 1 to 7 points. On a benchmark dominated by systems close to the training data, the ranking of methods can change.

## Limitations

This work uses the released per-system results and does not recompute the predicted structures, so the r.m.s.d., LDDT-PLI and PoseBusters values depend on the original calculations. Because the releases differ in counts and in the PoseBusters verdicts, the numbers here apply to the version of 25 January 2026 only.

Similarity is taken as the original SuCOS–pocket score. The original authors note that this calculation, which relies on alignment and superposition, can fail in edge cases and that the search covers only systems with protein–ligand interactions ([1](#ref-1)). A system whose similarity is underestimated appears as a success at low similarity.

A baseline that transplants the pose of the closest training system cannot be recomputed from the released files used here. The r.m.s.d. of such a transplanted pose is not in them, and SuCOS–pocket measures pose overlap rather than the 2 Å criterion, so it cannot stand in. The original work does make that comparison: HM-transplant, which transplants the ligand using the template ligand to constrain the pose, performs close to AlphaFold3 in the higher similarity bins, most clearly when success is defined by r.m.s.d. < 2 Å alone, and resembles the docking baselines in the lower bins ([1](#ref-1), [Figure 7a,b](https://www.nature.com/articles/s41594-026-01797-5#Fig7)). The limitation here is therefore not that the transplant comparison is missing from the literature, but that the aggregate files used here cannot reproduce it independently.

The cross-validation does not split clusters, but the clusters come from the original graph clustering at a SuCOS–pocket similarity threshold of 50 ([1](#ref-1)), so similarity across clusters remains. The test for differing slopes treats the four methods' predictions of one system ligand as independent. Results under the original Methods ranking by chain-pair iPTM were not examined. Changing the definition of success (2 Å r.m.s.d., 0.8 LDDT-PLI) would change both the success rates and the AUCs.

## Conclusion

On the 2,364 system ligands of Runs N' Poses, a logistic regression using SuCOS–pocket similarity to the training data as its only predictor discriminates success with a cross-validated AUC of 0.753 to 0.801 across four cofolding methods and is well calibrated (calibration slope 0.98 to 1.00). Its Brier skill score, however, is only 18.0% to 26.4%: 12 to 19% of systems with a similarity score of at least 80 fail and 15 to 29% below similarity 40 succeed. Similarity is the strongest single predictor of cofolding success, and a better one than each method's own confidence score, but it does not discriminate sharply enough to accept or reject an individual prediction. Differences between methods concentrate at the low-similarity end, so a comparison of average success rates does not describe how the methods perform on systems far from their training data.

## Data and code availability

The input is the Runs N' Poses release of 25 January 2026 (DOI [10.5281/zenodo.18366081](https://doi.org/10.5281/zenodo.18366081), CC BY 4.0), retrieved on 8 December 2026 ([2](#ref-2)). The AlphaFold3 predictions it contains are AlphaFold 3 Output. The AlphaFold 3 Output Terms of Use allow use of Output only by non-commercial organizations (universities, non-profit organizations and research institutes, educational, journalism and government bodies) for their non-commercial activities, and not by other types of organization even for non-commercial work ([5](#ref-5), Use restrictions 1.1). The terms expressly allow making Output publicly available through a scientific publication ([5](#ref-5), Use restrictions 1.1.3) while requiring conspicuous notice that published or distributed Output is provided under and subject to those terms ([5](#ref-5), Use restrictions 5). Because the definition of Output covers computational predictions and representations substantially derived from Output, the aggregate statistics and Figure 1 of this article are treated as falling under those terms as well. The input files are not redistributed, and the companion archive holds the code and the aggregate results only, with no per-system r.m.s.d., LDDT-PLI or ranking score; the same notice is carried in the archive and in `analysis/README.md`. The terms also require citing the AlphaFold 3 paper ([6](#ref-6)). `analyze.py` builds the analysis table and writes `results.json`; `figures.py` produces Figure 1 from it. Python 3.12.4, numpy 2.2.6, pandas 2.2.2, scipy 1.14.0 and matplotlib 3.9.1 were used, with random seed 20261206. The code, the aggregate results and the retrieval commands are in the [companion archive](shared/cofolding-similarity-only-prediction/cofolding-similarity-only-prediction-companion.zip).

## References

1. <a id="ref-1"></a>Škrinjar, P., Eberhardt, J., Studer, G., Tauriello, G., Schwede, T., & Durairaj, J. (2026). Evaluating generalization in protein–ligand cofolding methods. *Nature Structural & Molecular Biology*, *33*(5), 782–794. https://doi.org/10.1038/s41594-026-01797-5
2. <a id="ref-2"></a>Škrinjar, P., Eberhardt, J., Tauriello, G., Schwede, T., & Durairaj, J. (2026). *Have protein-ligand cofolding methods moved beyond memorisation?* (Version 5) [Data set]. Zenodo. https://doi.org/10.5281/zenodo.18366081 (record 18366081, published 2026-01-25, the fifth version of concept DOI 10.5281/zenodo.14794785; retrieved 2026-12-08. The changes from the version of 2025-02-07 are taken from the record description.)
3. <a id="ref-3"></a>Leung, S., Bodkin, M., von Delft, F., Brennan, P., & Morris, G. (2019, May 10). *SuCOS is better than RMSD for evaluating fragment elaboration and docking poses* [Preprint]. ChemRxiv. https://doi.org/10.26434/chemrxiv.8100203.v1
4. <a id="ref-4"></a>Buttenschoen, M., Morris, G. M., & Deane, C. M. (2024). PoseBusters: AI-based docking methods fail to generate physically valid poses or generalise to novel sequences. *Chemical Science*, *15*(9), 3130–3139. https://doi.org/10.1039/D3SC04185A
5. <a id="ref-5"></a>Google DeepMind. (2024, November 9). *AlphaFold 3 output terms of use*. GitHub. https://github.com/google-deepmind/alphafold3/blob/main/OUTPUT_TERMS_OF_USE.md (date of the Last Modified line of the document; retrieved 2026-12-08)
6. <a id="ref-6"></a>Abramson, J., Adler, J., Dunger, J., Evans, R., Green, T., Pritzel, A., Ronneberger, O., Willmore, L., Ballard, A. J., Bambrick, J., Bodenstein, S. W., Evans, D. A., Hung, C.-C., O'Neill, M., Reiman, D., Tunyasuvunakool, K., Wu, Z., Žemgulytė, A., Arvaniti, E., . . . Jumper, J. M. (2024). Accurate structure prediction of biomolecular interactions with AlphaFold 3. *Nature*, *630*(8016), 493–500. https://doi.org/10.1038/s41586-024-07487-w

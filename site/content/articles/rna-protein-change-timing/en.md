If RNA and protein are measured in the same cell, can we tell when the protein level rose? In a public bulk time course of mouse embryonic stem cell differentiation, a first-order model using RNA history had a lower median absolute prediction error for protein abundance than the same-time RNA model. Carrying forward the most recent protein measurement yielded the lowest median at all three evaluated times.

## Measuring the same cell and following it over time

Thielert et al. measured RNA and protein in the same cells. Using 3,904 matched genes from 318 HeLa cells, the median Pearson correlation was 0.45 when computed across genes within each cell and 0.038 when computed across cells for each gene ([1](#ref-1), [original Figure 2](https://www.researchgate.net/figure/Matched-single-cell-profiling-reveals-the-structure-and-limits-of-RNA-protein_fig2_413660308)). The first comparison asks whether genes with more RNA within a cell also have more protein. The second asks whether cells with more RNA for a given gene also have more of its protein.

During mouse embryonic stem cell differentiation, 1,199 of 3,674 pairs (32.6%) were classified as changing synchronously using five equal-count pseudotime bins. For Sall4, RNA led by one bin ([1](#ref-1), [original Figure 4](https://www.researchgate.net/figure/Joint-pseudotime-modeling-resolves-coupled-and-decoupled-RNA-protein-programs-along_fig4_413660308)). The experiment also has clock-time sampling labels. The equal-count bins are defined by where cells rank, with no prescribed duration in hours. When inferring dynamics from single-cell snapshots, clock time is one of several quantities that may be unidentifiable ([2](#ref-2)).

## The same RNA abundance can accompany different protein abundance

Let \(M(t)\) and \(P(t)\) be RNA and protein abundance divided by their respective baseline abundances. With production proportional to RNA and baseline assumed to be at equilibrium, a first-order model is

\[
\frac{dP}{dt}=k\{M(t)-P(t)\},\qquad k=\frac{\log 2}{h}.
\]

At baseline, \(M(0)=P(0)=1\). The model half-time \(h\) is in hours, and \(k\) is in inverse hours. If RNA doubled and stayed at that level for one half-time, the cell has \(M=2\) and \(P=1.5\). If RNA doubled just before the measurement, the cell also has \(M=2\), while \(P\) is still close to 1. The protein prediction accumulates the effects of past RNA input over time.

If only the ordering is available, stretching time by a factor \(c>0\) and dividing \(k\) by \(c\) produces the same ordered sequence of \(M\) and \(P\) values. Estimating a rate in clock units requires anchoring the time axis, for example with sampling times.

## Comparing abundance and direction at known times

I used the public time course of mouse embryonic stem cells differentiating into epiblast-like cells from Yang et al. ([3](#ref-3), [original Figure 1](https://pmc.ncbi.nlm.nih.gov/articles/PMC6544180/#F1), [Table S2](https://ars.els-cdn.com/content/image/1-s2.0-S2405471219301152-mmc3.xlsx), [Table S3](https://ars.els-cdn.com/content/image/1-s2.0-S2405471219301152-mmc4.xlsx)). Both layers were sampled at 0, 1, 6, 12, 24, 36, 48, and 72 hours. The analysis included 4,845 pairs with a unique gene-symbol row in each layer, finite RNA values at all times, and protein observed in at least three of four replicates at each time. I used the median \(\log_{2}\) intensity from non-pooled proteomics samples measured by label-free quantification and the published processed RNA \(\log_{2}\) fold changes, centering both at 0 hours.

I held out 36, 48, and 72 hours in turn. Each fit used protein measurements through the preceding sampling time and treated RNA through the prediction time as known. The four comparisons used baseline protein, the last protein measurement, a fitted coefficient times the same-time RNA \(\log_{2}\) change, and the first-order model using RNA history. For each gene pair and holdout time, I minimized squared errors on the \(\log_{2}\) scale against earlier protein measurements. I fitted the slope with a zero intercept for the same-time model. For the first-order model, I linearly interpolated RNA on the fold-change scale and selected \(h\) from 65 logarithmically spaced values from 0.25 to 128 hours. Table 1 shows abundance prediction errors.

Table 1. Median absolute prediction error for protein abundance in \(\log_{2}\) units across 4,845 pairs, evaluated separately at each time.

| Held-out time (h) | Baseline | Last protein | Same-time RNA | RNA history |
| ---: | ---: | ---: | ---: | ---: |
| 36 | 0.315 | 0.175 | 0.233 | 0.185 |
| 48 | 0.332 | 0.148 | 0.243 | 0.178 |
| 72 | 0.342 | 0.184 | 0.259 | 0.215 |

RNA history strictly improved on the same-time model for 56–60% of pairs, depending on the time. Among pairs with an observed change from baseline of at least 0.25 \(\log_{2}\) units in either direction, the direction was correct for 79.4–82.8% with same-time RNA, 78.1–79.3% with RNA history, and 91.2–95.9% with the last protein measurement. Restricting to the same 4,808 pairs and substituting the pooled protein sample did not change the ordering of median errors between the two RNA models.

For prediction at 36 hours, 42% of the estimated half-times (2,023/4,845) reached one of the two search bounds. The half-times represent effective loss rates in the model and have not been validated as individual protein degradation half-lives. The two RNA models differ in both their use of RNA history and the constraints on the equilibrium response to RNA. Combining RNA input with the last protein measurement is a separate comparison.

Eligibility was based on detection at all times, including the holdout times. I used the study's processed measurements without rerunning the study-wide preprocessing within each split. The evaluation concerns abundance and direction at the bulk sampling times within this experiment. The next section evaluates threshold-crossing time in a synthetic example.

## When to take one more protein measurement

I considered a synthetic example in which RNA doubles at time zero and remains at that level. Under the model, the time at which protein reaches 1.5 times baseline equals the half-time \(h\). I placed equal prior probability on 141 logarithmically spaced values between 2 and 64 hours and assumed normally distributed measurement errors on the \(\log_{2}\) scale. I drew 2,400 pairs with independent draws of \(h\) and measurement noise from their respective distributions. I reused the same draws to compare one measurement at 1, 6, 12, 24, 36, 48, or 72 hours (Figure 1).

![Additional protein sampling time versus mean width of the 90% posterior interval for threshold-crossing time. At all three error levels, the intervals are narrowest around 12–24 hours.](shared/rna-protein-change-timing/figures/sampling-time.svg)

Figure 1. Mean width of the central 90% posterior interval for the time to reach 1.5 times baseline after one additional protein measurement in the synthetic example. The horizontal axis is sampling time and the vertical axis is interval width. The horizontal dashed line is the interval width before measuring protein. Curve colors and line styles identify the standard deviations of \(\log_{2}\) measurement error.

[Open Figure 1 at full size](shared/rna-protein-change-timing/figures/sampling-time.svg)

At a measurement standard deviation of 0.15, the prior interval was 51.4 hours wide. Mean interval width was 24.8 hours with a measurement at 12 hours and 25.0 hours at 24 hours. Very early, there is little change to observe. Very late, curves with different half-times converge toward the new equilibrium. Measurements in between were more informative. When the true equilibrium is 1.8 times baseline, the true crossing time is approximately \(1.415h\). With a 12-hour measurement and the analysis still assuming a doubling, the mean interval width was 29.0 hours. Coverage of the true crossing time fell from 91.0% to 80.7%. Even a new measurement can leave uncertainty understated when the assumed response magnitude is wrong.

Single-cell snapshots of RNA and protein can order changes along a trajectory. Putting a delay in hours requires anchoring that order to clock time. In this experimental time course, median prediction error decreased from the same-time RNA model to the first-order model using RNA history, and was lowest when carrying forward the last protein measurement. Where to take a clock-timed measurement depends on the expected response rate, measurement variability, and what is known about the final response magnitude. This analysis used relative total protein abundance. Its use as a proxy for signaling activity or drug effect was not evaluated.

## Data and code availability

The reanalysis uses Yang and colleagues' public [Table S2](https://ars.els-cdn.com/content/image/1-s2.0-S2405471219301152-mmc3.xlsx) and [Table S3](https://ars.els-cdn.com/content/image/1-s2.0-S2405471219301152-mmc4.xlsx). The [companion archive](shared/rna-protein-change-timing/rna-protein-change-timing-companion.zip) includes the Python code, input digests, result summaries, and instructions for generating the figure.

## References

<span id="ref-1"></span>1. Thielert, M., Ugur, E., Zwiebel, M., Oeller, M., Diekmann, C., Eikmeier, N., Suppinger, S., Diedrich, L., Steigerwald, S., Sinha, A., Liberali, P., Ziegenhain, C., & Mann, M. (2026, August 26). *In the same cell, the proteome defines cellular state and the transcriptome marks transitions* [Preprint]. openRxiv. [https://doi.org/10.64898/2026.08.25.746940](https://doi.org/10.64898/2026.08.25.746940)

<span id="ref-2"></span>2. Weinreb, C., Wolock, S., Tusi, B. K., Socolovsky, M., & Klein, A. M. (2018). Fundamental limits on dynamic inference from single-cell snapshots. *Proceedings of the National Academy of Sciences*, *115*(10). [https://doi.org/10.1073/pnas.1714723115](https://doi.org/10.1073/pnas.1714723115)

<span id="ref-3"></span>3. Yang, P., Humphrey, S. J., Cinghu, S., Pathania, R., Oldfield, A. J., Kumar, D., Perera, D., Yang, J. Y., James, D. E., Mann, M., & Jothi, R. (2019). Multi-omic profiling reveals dynamics of the phased progression of pluripotency. *Cell Systems*, *8*(5), 427–445.e10. [https://doi.org/10.1016/j.cels.2019.03.012](https://doi.org/10.1016/j.cels.2019.03.012)

RASolute 302 was a phase 3 trial that assigned patients with previously treated metastatic pancreatic ductal adenocarcinoma to daraxonrasib or chemotherapy ([1](#ref-1)). In the ad hoc updated analysis of all 500 patients at the 15 June 2026 cutoff, the European product information reports median overall survival (OS) of 12.4 and 6.7 months, respectively ([2](#ref-2)). These are the times at which survival first falls to or below 50%. How much did mean survival differ during the first 12 months after randomization?

## Integrating the vector curves in the public figure

Restricted mean survival time (RMST) is the area under the survival curve from randomization to a specified time ([3](#ref-3)). The main comparison uses a 12-month horizon. Calculations at 6, 9 and 15 months show how the answer depends on the window. [Figure 1](https://ec.europa.eu/health/documents/community-register/2026/20261116171392/anx_171392_en.pdf#page=12) of the European product information provides the curves, and [Table 4](https://ec.europa.eu/health/documents/community-register/2026/20261116171392/anx_171392_en.pdf#page=11) of the same document provides the corresponding updated results for the overall population of 248 versus 252 patients. The primary analysis at the 10 February 2026 cutoff reported medians of 13.2 and 6.7 months. The calculations here use the updated cutoff ([2](#ref-2)).

I converted the PDF vectors to SVG and calibrated the coordinates using the horizontal ticks from 0 to 19 months and vertical ticks from 0 to 1. The black and gray step curves were drawn separately from censoring marks. I extracted each curve and summed the lengths of its horizontal segments multiplied by their survival probabilities. The reconstructed medians of 12.419 and 6.702 months match the updated reported values when rounded to one decimal.

I also kept only the integer-month survival probabilities. Because a survival curve is nonincreasing, the right and left endpoint probabilities bound the area for each one-month interval. I used the resulting arm-specific area bounds to obtain bounds on the difference.

## About 2.2 months through month 12

The 12-month RMST was 9.31 months with daraxonrasib and 7.08 months with chemotherapy. The difference calculated before rounding was 2.22 months. At month 12 the curves show survival probabilities of approximately 52% and 27%, respectively. The 5.7-month median difference compares the times at which the curves cross 50% survival. The 2.22-month RMST difference compares the average time alive within the 12-month window.

**Table 1.** Restricted mean survival time (RMST) from the public RASolute 302 updated OS figure. Differences are daraxonrasib minus chemotherapy. The monthly-grid bounds use integer-month probabilities and monotonicity. Risk counts come from the original figure.

| Horizon (months) | Daraxonrasib RMST (months) | Chemotherapy RMST (months) | Difference (months) | Monthly-grid bounds for difference (months) | At risk (daraxonrasib / chemotherapy) |
| ---: | ---: | ---: | ---: | ---: | ---: |
| 6 | 5.42 | 4.75 | 0.67 | 0.35–1.01 | 193 / 133 |
| 9 | 7.56 | 6.11 | 1.45 | 0.98–1.95 | 149 / 80 |
| 12 | 9.31 | 7.08 | 2.22 | 1.64–2.84 | 76 / 35 |
| 15 | 10.67 | 7.91 | 2.77 | 2.12–3.48 | 16 / 10 |

Keeping only the monthly landmarks widened the possible 12-month RMST difference to 1.64–2.84 months. This range reflects loss of curve detail. A confidence interval for trial sampling variability would answer a different question. At 15 months the risk sets had fallen to 16 and 10 patients. The interpretation centers on the 12-month result and uses no extrapolation beyond the plotted curves.

## Data and code availability

The [reproducibility ZIP](shared/ras-km-public-curve/companion.zip) contains the figure-derived coordinates and Python code. Run `python analysis.py` to reproduce the calculations. Regenerating the coordinates from the PDF requires Poppler's `pdftocairo`. The European product information provides the original figure ([2](#ref-2)).

## References

1. <a id="ref-1"></a> O’Reilly, E. M., Wainberg, Z. A., Hendifar, A. E., Borad, M. J., Pietrantonio, F., Pant, S., Hammel, P., Cremolini, C., Manji, G. A., Oberstein, P. E., Garrido-Laguna, I., Springfeld, C., Azad, N. S., Ueno, M., Chui, S. Y., Zhang, Y., Patel, H., Lee, Y., Salman, Z., & Wolpin, B. M. (2026). Daraxonrasib or chemotherapy in previously treated metastatic pancreatic cancer. *New England Journal of Medicine*, *395*(4), 325–337. [https://doi.org/10.1056/NEJMoa2605555](https://doi.org/10.1056/NEJMoa2605555)
2. <a id="ref-2"></a> European Commission. (2026). *Rasonque: Annex I: Summary of product characteristics*. [https://ec.europa.eu/health/documents/community-register/2026/20261116171392/anx_171392_en.pdf#page=12](https://ec.europa.eu/health/documents/community-register/2026/20261116171392/anx_171392_en.pdf#page=12) [Section 5.1, Table 4 and Figure 1.]
3. <a id="ref-3"></a> Uno, H., Claggett, B., Tian, L., Inoue, E., Gallo, P., Miyata, T., Schrag, D., Takeuchi, M., Uyama, Y., Zhao, L., Skali, H., Solomon, S., Jacobus, S., Hughes, M., Packer, M., & Wei, L.-J. (2014). Moving beyond the hazard ratio in quantifying the between-group difference in survival analysis. *Journal of Clinical Oncology*, *32*(22), 2380–2385. [https://doi.org/10.1200/JCO.2014.55.2208](https://doi.org/10.1200/JCO.2014.55.2208)

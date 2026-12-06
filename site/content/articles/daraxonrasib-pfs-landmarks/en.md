In an early trial of daraxonrasib, median progression-free survival (PFS) was 8.5 months in the second-line pancreatic ductal adenocarcinoma cohort with RAS G12 mutations. An exponential curve fitted to that median gives a 12-month PFS of 37.6%. The Kaplan–Meier (KM) estimate in the FDA review was 13.1% ([1](#ref-1)).

## The same median allows different landmark estimates

PFS measures time to protocol-defined progression or death. The table uses investigator-assessed KM estimates published in the FDA review. The exponential model assumes a constant hazard and uses $S(t)=2^{-t/m}$, where $m$ is the median. The difference is the published estimate minus the model value ([1](#ref-1)).

Table 1 compares the reported values with the exponential estimates.

**Table 1.** Reported early-trial PFS and estimates from the median-based exponential curve.

| Month | Published KM estimate (95% CI) | Exponential model | Difference (percentage points) |
| ---: | ---: | ---: | ---: |
| 6 | 77.5% (54.0–90.0%) | 61.3% | +16.2 |
| 9 | 46.5% (24.3–66.1%) | 48.0% | −1.5 |
| 12 | 13.1% (1.1–39.9%) | 37.6% | −24.5 |

At 12 months, the exponential estimate lies within the reported pointwise 95% confidence interval. The differences are descriptive. No goodness-of-fit test was performed against a curve fitted using the same cohort's median.

## Bounding the area between months 6 and 12

A KM curve is nonincreasing. On each of the intervals from 6 to 9 and 9 to 12 months, the right endpoint gives a lower rectangle and the left endpoint gives an upper rectangle. Using the rounded published values gives a lower bound of $3(0.465+0.131)=1.788$ months and an upper bound of $3(0.775+0.465)=3.720$ months. The exponential model gives 2.909 months, within these bounds. These are deterministic bounds from the published points and monotonicity. A confidence interval for the population quantity would require accounting for sampling uncertainty. This area is the portion of expected progression-free time that falls within the 6–12 month window.

## What the phase 3 median identifies

In the RAS G12 population of RASolute 302, blinded independent central review gave median PFS of 7.3 months with daraxonrasib and 3.5 months with chemotherapy. If the KM median is the first time the curve reaches 50% or lower, the 9- and 12-month estimates in the daraxonrasib arm are each at most 50%. The median alone leaves their exact values unidentified. The trials and assessment methods differ, so use trial-specific curves or landmark estimates for phase 3 ([2](#ref-2), [3](#ref-3)).

## Data and code availability

The inputs are public aggregate data from the FDA review. The calculation script is in the [companion ZIP](shared/daraxonrasib-pfs-landmarks/companion.zip).

## References

1. <a id="ref-1"></a> U.S. Food and Drug Administration. (2026). *Daraxonrasib multidisciplinary review, NDA 220910*. [https://www.accessdata.fda.gov/drugsatfda_docs/nda/2026/220910Orig1s000MultidisciplineR.pdf#page=156](https://www.accessdata.fda.gov/drugsatfda_docs/nda/2026/220910Orig1s000MultidisciplineR.pdf#page=156)
2. <a id="ref-2"></a> O’Reilly, E. M., Wainberg, Z. A., Hendifar, A. E., Borad, M. J., Pietrantonio, F., Pant, S., Hammel, P., Cremolini, C., Manji, G. A., Oberstein, P. E., Garrido-Laguna, I., Springfeld, C., Azad, N. S., Ueno, M., Chui, S. Y., Zhang, Y., Patel, H., Lee, Y., Salman, Z., & Wolpin, B. M. (2026). Daraxonrasib or chemotherapy in previously treated metastatic pancreatic cancer. *New England Journal of Medicine*, *395*(4), 325–337. [https://doi.org/10.1056/NEJMoa2605555](https://doi.org/10.1056/NEJMoa2605555) *N Engl J Med*. 2026.
3. <a id="ref-3"></a> U.S. Food and Drug Administration. (2026). *Daraxonrasib* [Package insert]. [https://www.accessdata.fda.gov/drugsatfda_docs/label/2026/220910Orig1s000lbl.pdf#page=16](https://www.accessdata.fda.gov/drugsatfda_docs/label/2026/220910Orig1s000lbl.pdf#page=16) [Section 14.]

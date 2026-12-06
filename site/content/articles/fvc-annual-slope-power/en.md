In the phase 2a trial of rentosertib for idiopathic pulmonary fibrosis, the reported change from baseline in forced vital capacity (FVC) at week 12 was +98.4 mL with 60 mg once daily and −20.3 mL with placebo. The respective week-12 sample sizes shown in Figure 2 were 10 and 14, and the unadjusted difference between the observed group means was 118.7 mL. The contrast between adjusted means using all randomized patients with multiple imputation was 97.4 mL. FVC was a secondary endpoint in phase 2a ([1](#ref-1)). The published phase 3 design plans to randomize about 320 patients and evaluate the annual rate of FVC decline over 52 weeks ([2](#ref-2)). The October 2026 sponsor deck shows a 3:2 allocation of 192 to 128 and describes the endpoint as change from baseline at week 52. I use those group sizes for a sensitivity analysis of annual slopes, the outcome specified in the public trial registry.

## Varying the slope difference and its variability

After a 118.7 mL gap at week 12, the two curves could run in parallel, separate further, or converge. Multiplying the gap by 52/12 assumes that it widens linearly from baseline to week 52. I therefore varied the true difference in annual slopes and the variability separately.

I used a two-group normal model with 192 patients in the treatment group and 128 controls and independently measured patient slopes. I set the common slope standard deviation to 250, 275, or 300 mL per year and calculated power under a two-sided 5% normal test. INPULSIS also evaluated the annual rate of decline in FVC over 52 weeks. The standard deviations in Table 1 are assumptions for the sensitivity analysis ([3](#ref-3)).

**Table 1. Power by assumed slope difference and standard deviation.**

| Assumed SD (mL/year) | Effect 50 mL/year | Effect 75 mL/year | Effect 100 mL/year |
| ---: | ---: | ---: | ---: |
| 250 | 41.8% | 74.8% | 93.9% |
| 275 | 35.7% | 66.6% | 89.0% |
| 300 | 30.9% | 59.1% | 83.2% |

At a standard deviation of 275 mL per year, doubling the assumed effect from 50 to 100 mL per year raises power from 35.7% to 89.0%. The week-12 difference from phase 2a cannot determine which column to use.

In the actual phase 3 trial, repeated measurements and handling of missing values, death, and treatment discontinuation affect precision. Table 1 describes a simplified model with an observed slope for each patient. It does not estimate power for the registered analysis or the probability of trial success.

## Reproduction materials

[Power calculation code and results](shared/fvc-annual-slope-power/fvc-annual-slope-power.zip).

## References

1. <a id="ref-1"></a>Xu, Z., et al. (2025). A generative AI-discovered TNIK inhibitor for idiopathic pulmonary fibrosis: A randomized phase 2a trial. *Nature Medicine*. [https://www.nature.com/articles/s41591-025-03743-2.pdf#page=5](https://www.nature.com/articles/s41591-025-03743-2.pdf#page=5) [Figure 2.]
2. <a id="ref-2"></a>Insilico Medicine. (2026, July 8). *Voluntary announcement on initiation of a phase 3 clinical trial of rentosertib* [Issuer disclosure]. Hong Kong Exchanges and Clearing. [https://www1.hkexnews.hk/listedco/listconews/sehk/2026/0708/2026070800129.pdf](https://www1.hkexnews.hk/listedco/listconews/sehk/2026/0708/2026070800129.pdf) [[Trial registration](https://clinicaltrials.gov/study/NCT07687459); [Sponsor presentation, slide 32](https://insilico-medicine-ir-umb.azurewebsites.net/media/famb05gl/ism_2026-corporate-deck_cn_2026-oct-wo-appendix.pdf#page=32).]
3. <a id="ref-3"></a>Richeldi, L., du Bois, R. M., Raghu, G., Azuma, A., Brown, K. K., Costabel, U., et al. (2014). Efficacy and safety of nintedanib in idiopathic pulmonary fibrosis. *New England Journal of Medicine*, *370*, 2071–2082. [https://doi.org/10.1056/NEJMoa1402584](https://doi.org/10.1056/NEJMoa1402584)

The February 26, 2025 interim analysis of DESTINY-Breast09 compared first-line trastuzumab deruxtecan (T-DXd) plus pertuzumab in 383 patients with taxane, trastuzumab, and pertuzumab (THP) in 387 patients with HER2-positive advanced or metastatic breast cancer. Median progression-free survival (PFS) was 40.7 versus 26.9 months. The hazard ratio for progression or death was 0.56 (95% confidence interval 0.44–0.71) ([1](#ref-1), [2](#ref-2)).

The comparison includes the drugs and how they were managed in the trial. The label describes three-week dosing until progression or unacceptable toxicity. After toxicity-related discontinuation of T-DXd, patients could switch to trastuzumab and continue study treatment. The taxane could be discontinued in THP, and endocrine therapy was permitted under specified conditions. The public Kaplan–Meier curves contain no arm assigned to stop T-DXd after eight cycles ([2](#ref-2)).

## How much does the post-stop assumption change the prediction?

For illustration, place the stop at the end of eight cycles, 168 days or about 5.52 months. Fix the hazard before this time and apply a multiplier only afterward. The reference constant hazard is \(\ln(2)/40.7\) per month, which reproduces the reported median in the T-DXd combination arm. The model uses the median alone and was not fitted to the full trial curve. Adding the cumulative hazards before and after the stop and exponentiating their negative gives 24-month PFS.

**Table 1.** Model-based PFS under different post-stop hazard assumptions.

| Post-stop hazard multiplier | Scenario median PFS (months) | Scenario 24-month PFS |
| ---: | ---: | ---: |
| 1.0 | 40.7 | 66.4% |
| 1.5 | 29.0 | 56.8% |
| 2.0 | 23.1 | 48.5% |

A 1.5-fold post-stop hazard moves the median from 40.7 to 29.0 months. The trial did not estimate that multiplier. The aggregate curves compare the assigned treatment policies. Isolating a stopping effect would require a comparison designed around stopping versus continuing, or patient-level follow-up of disease status and toxicity at the decision time plus additional assumptions.

## Data and code availability

Run `analysis.py` under Python 3 after extracting the [reproducibility ZIP](shared/destiny-breast09-duration-sensitivity/companion.zip) to regenerate Table 1.

## References

1. <a id="ref-1"></a> Tolaney, S. M., Jiang, Z., Zhang, Q., Barroso-Sousa, R., Park, Y. H., Rimawi, M. F., Saura, C., Schneeweiss, A., Toi, M., Chae, Y. S., Kemal, Y., Chaudhari, M., Şendur, M. A., Yamashita, T., Casalnuovo, M., Danso, M. A., Liu, J., Shetty, J., Herbolsheimer, P., & Loibl, S. (2026). Trastuzumab deruxtecan plus pertuzumab for HER2-positive metastatic breast cancer. *New England Journal of Medicine*, *394*(6), 551–562. [https://doi.org/10.1056/NEJMoa2508668](https://doi.org/10.1056/NEJMoa2508668)
2. <a id="ref-2"></a> U.S. Food and Drug Administration. (2026). *Enhertu prescribing information* [Package insert]. [https://www.accessdata.fda.gov/drugsatfda_docs/label/2026/761139s041s043lbl.pdf#page=48](https://www.accessdata.fda.gov/drugsatfda_docs/label/2026/761139s041s043lbl.pdf#page=48) [Section 14, DESTINY-Breast09, Table 28 and Figure 2.]

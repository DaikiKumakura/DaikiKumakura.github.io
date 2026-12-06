The two dose-escalation cohorts in the neratinib CONTROL study had different rates of severe diarrhea. Does the difference also appear in treatment completion? I recalculated each outcome from published counts and estimated how much a baseline imbalance would have to favor one cohort to erase the observed difference in severe diarrhea.

## What the published cohorts show

CONTROL enrolled sequential, noncomparative cohorts receiving neratinib following therapy for HER2-positive early breast cancer. L, BL, CL, and CL-PRN used different diarrhea management approaches and started at a fixed dose. DE1 and DE2 shared an as-needed loperamide policy and used different escalation schedules. I focused on those two cohorts and tabulated all six in Table 1. Severe diarrhea here was treatment-emergent grade 3 diarrhea. The original paper reported no grade 4 events ([1](#ref-1), [original Figure 1](https://escholarship.org/content/qt3nz3p0p8/qt3nz3p0p8_noSplash_7f193decb7ce2c98e5009c33e7a71704.pdf#page=2), [original Table 3](https://escholarship.org/content/qt3nz3p0p8/qt3nz3p0p8_noSplash_7f193decb7ce2c98e5009c33e7a71704.pdf#page=4), [original Table 4](https://escholarship.org/content/qt3nz3p0p8/qt3nz3p0p8_noSplash_7f193decb7ce2c98e5009c33e7a71704.pdf#page=5)).

Table 1. Published counts in the CONTROL safety population, with relative dose intensity as a percentage. L is loperamide, BL is budesonide plus loperamide, CL is colestipol plus loperamide, and CL-PRN is colestipol plus as-needed loperamide. DE1 and DE2 are dose-escalation cohorts.

| Cohort | Safety population | Grade 3 diarrhea | Stopped for diarrhea | Completed one year | Median relative dose intensity |
| --- | ---: | ---: | ---: | ---: | ---: |
| L | 137 | 42 | 28 | 76 | 98% |
| BL | 64 | 18 | 7 | 52 | 98% |
| CL | 136 | 28 | 5 | 97 | 98% |
| CL-PRN | 104 | 34 | 8 | 75 | 95% |
| DE1 | 60 | 8 | 2 | 47 | 99% |
| DE2 | 62 | 17 | 4 | 46 | 98% |

## Diarrhea and remaining on treatment

Grade 3 diarrhea affected 8/60 (13.3%) in DE1 and 17/62 (27.4%) in DE2, an absolute difference of −14.1 percentage points. The difference was −3.1 points for stopping because of diarrhea and +4.1 points for completing a year. Table 2 gives Newcombe intervals assuming independent binomial samples. The interval for severe diarrhea also includes zero. These intervals reflect sampling variation in the counts ([2](#ref-2)). They exclude potential differences from enrolling the cohorts sequentially.

Table 2. Absolute differences, DE1 minus DE2, in percentage points.

| Outcome | Difference | 95% interval |
| --- | ---: | ---: |
| Grade 3 diarrhea | −14.1 | −27.8 to 0.3 |
| Stopped for diarrhea | −3.1 | −12.4 to 5.8 |
| Completed one year | +4.1 | −11.0 to 18.9 |

Severe diarrhea, stopping, and completion describe different outcomes. Differences in treatment duration and discontinuation can also change how long diarrhea remains observable on treatment. Median relative dose intensity was 98–99% across the two escalation cohorts even though some participants stopped before one year. Using relative dose intensity as a proxy for blood exposure or recurrence prevention requires separate evidence.

## How large an imbalance could erase the difference?

Suppose an unmeasured binary baseline factor raises the risk of grade 3 diarrhea by the same amount \(\delta\) in both cohorts. If the high-risk factor is \(\Delta p\) more prevalent in DE2, it contributes \(-\delta\Delta p\) to the observed DE1-minus-DE2 difference. To explain the observed −14.1 points entirely by this factor, a 25-point risk increase would require a 56.3-point prevalence gap. A 40-point risk increase would require a 35.2-point gap. This calculation describes conditions that would erase the observed point estimate. It does not estimate the actual distribution of an unmeasured factor.

CONTROL shows differences in observed diarrhea, stopping, and treatment duration across cohorts. A comparison intended to isolate the contribution of the escalation schedule could hold the as-needed medication and management policy constant and measure severe diarrhea and discontinuation over the same window. These aggregates do not establish effects on recurrence or how an individual patient should be treated.

## Data and code availability

The inputs are the published counts from Tables 3 and 4. The [companion archive](shared/neratinib-control-escalation/neratinib-control-escalation.zip) includes the code with transcribed inputs, instructions, and results.

## References

<span id="ref-1"></span>1. Chan, A., Ruiz-Borrego, M., Marx, G., Chien, A. J., Rugo, H. S., Brufsky, A., Thirlwell, M., Trudeau, M., Bose, R., García-Sáenz, J. A., Egle, D., Pistilli, B., Wassermann, J., Cheong, K. A., Schnappauf, B., Semsek, D., Singer, C. F., Foruzan, N., DiPrimeo, D., . . . Barcenas, C. H. (2023). Final findings from the CONTROL trial: Strategies to reduce the incidence and severity of neratinib-associated diarrhea in patients with HER2-positive early-stage breast cancer. *The Breast*, *67*, 94–101. [https://doi.org/10.1016/j.breast.2022.12.003](https://doi.org/10.1016/j.breast.2022.12.003)

<span id="ref-2"></span>2. Newcombe, R. G. (1998). Interval estimation for the difference between independent proportions: Comparison of eleven methods. *Statistics in Medicine*, *17*(8), 873–890. [https://pubmed.ncbi.nlm.nih.gov/9595617/](https://pubmed.ncbi.nlm.nih.gov/9595617/) [PMID: 9595617.]

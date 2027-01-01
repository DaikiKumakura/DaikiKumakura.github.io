HARMONi compared chemotherapy plus ivonescimab with chemotherapy plus placebo in locally advanced or metastatic epidermal growth factor receptor (EGFR)-mutated nonsquamous non-small cell lung cancer after progression on a third-generation EGFR inhibitor. Public reports give overall survival (OS) hazard ratios (HRs) for North America and Europe and for Asia. Later analyses extended follow-up only in North America and Europe. The calculations below compare the regions at a common cutoff and quantify the gain in precision from the additional follow-up ([1](#ref-1), [2](#ref-2)).

## Comparing regions at a common cutoff

North America and Europe enrolled 165 patients, and Asia enrolled 273, in distinct geographic groups. The Asia estimate in Table 1 comes from the subgroup forest plot in the September 2025 presentation. Asian data remained locked at the April 2025 primary analysis, so the comparison uses the April estimate for North America and Europe. Even at a common calendar cutoff, differing enrollment periods gave the two regions different follow-up durations ([1](#ref-1), [2](#ref-2)).

**Table 1.** OS HR by region of enrollment. CI is the reported 95% confidence interval. Approximate standard error (SE) is the log width of the reported interval divided by 3.92.

| Region | Data cutoff | Median follow-up (months) | OS HR (95% CI) | Approx. SE of \(\log \mathrm{HR}\) |
| --- | --- | ---: | ---: | ---: |
| North America and Europe | April 2025 | 9.2 | 0.98 (0.55–1.73) | 0.292 |
| Asia | April 2025 | 32.7 | 0.76 (0.58–0.99) | 0.136 |
| North America and Europe | September 2025 | 13.7 | 0.84 (0.53–1.32) | 0.233 |
| North America and Europe | June 2026 | 23.2 | 0.76 (0.52–1.10) | 0.191 |

The April ratio of HRs (North America and Europe divided by Asia) was 1.29. Treating the two regional log HRs as approximately independent gives the square root of their summed variances as the standard error of the difference. The resulting approximate 95% interval on the ratio was 0.69–2.43. This spans ratios below and above 1. The published values are rounded. If the hazard ratio varies over time, different follow-up durations can themselves affect the regional estimates. This is a descriptive comparison from aggregate data rather than a patient-level interaction test using a common follow-up duration.

## What extra follow-up added

From April 2025 to June 2026, median follow-up in North America and Europe rose from 9.2 to 23.2 months and the approximate standard error of the \(\log \mathrm{HR}\) fell by about 35%. The June HR for North America and Europe was 0.76, equal after rounding to the locked Asian estimate of 0.76. These estimates use different data cutoffs. The broad interval from the common April cutoff leaves the size of any regional difference poorly constrained.

## Data and code availability

Extract the [reproducibility ZIP](shared/harmoni-regional-os/companion.zip) and run `python analysis.py` using the Python 3 standard library to regenerate the standard errors, the April HR ratio and interval, and the reduction in standard error.

## References

1. <a id="ref-1"></a> Summit Therapeutics Inc. (2026, September 15). *Updated HARMONi data presented at WCLC 2026* [Form 8-K, Exhibit 99.1]. U.S. Securities and Exchange Commission. [https://www.sec.gov/Archives/edgar/data/1599298/000159929826000081/a2026_prx0915xharmoniltf.htm](https://www.sec.gov/Archives/edgar/data/1599298/000159929826000081/a2026_prx0915xharmoniltf.htm)
2. <a id="ref-2"></a> Summit Therapeutics Inc. (2025, September 5). *HARMONi longer-term follow-up and overall survival subgroup analysis* [Conference presentation]. [https://www.sec.gov/Archives/edgar/data/1599298/000159929825000137/a20250905wclcupdatecallp014.jpg](https://www.sec.gov/Archives/edgar/data/1599298/000159929825000137/a20250905wclcupdatecallp014.jpg) [Presentation and original subgroup forest plot.]

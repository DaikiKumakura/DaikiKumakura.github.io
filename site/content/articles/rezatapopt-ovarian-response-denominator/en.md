The November 2026 ENA presentation updated the phase 2 PYNNACLE data for rezatapopt monotherapy in TP53 Y220C-mutant advanced solid tumors. In platinum-resistant or platinum-refractory ovarian cancer, the confirmed response rate was 48%, and the median duration of response (DoR) was 10.4 months. The presentation shows how the population was defined and when the two outcomes start counting ([1](#ref-1), [2](#ref-2)).

## From 180 treated patients to 65 in the primary analysis

At the September 4, 2026 cutoff, 180 patients had received at least one dose and made up the safety population. Excluding 12 patients who were still on treatment without a first post-baseline scan left 168 efficacy-evaluable patients. The efficacy population included patients who discontinued early. The ovarian cancer efficacy population contained 101 patients. The primary analysis included the first 65 efficacy-evaluable patients with platinum-resistant or platinum-refractory disease previously treated with standard of care ([1](#ref-1)).

| Efficacy population | Reported responses | Unconfirmed partial responses included | Rate |
| --- | --- | --- | --- |
| All cohorts | 61/168 | 4 | 36.3% |
| Ovarian cancer | 45/101 | 4 | 44.6% |
| Ovarian cancer primary analysis | 31/65 | 0 | 47.7% |

In the primary analysis, investigators assessed one complete response and 30 partial responses under Response Evaluation Criteria in Solid Tumors (RECIST) v1.1. The presentation reported a 95% confidence interval of 35.1–60.5%. The exact binomial Clopper–Pearson interval for 31/65 matches those endpoints to one decimal place. The interval describes sampling uncertainty under the binomial model. How patients became evaluable and the absence of a control group remain separate limitations ([1](#ref-1)).

## When the 10.4-month clock starts

The 10.4-month median describes how long response lasted after it was first documented among responders in the primary analysis. Progression-free survival measured from treatment initiation across all 65 patients would use a different group and a different time origin. The presentation table counts unconfirmed partial responses. Four are included in the overall rate of 36.3%, whereas all responses contributing to the primary-analysis rate of 47.7% were confirmed. The populations also differ in composition. The populations also overlap. The difference cannot establish a selective treatment effect in ovarian cancer ([1](#ref-1), [2](#ref-2), [3](#ref-3)).

## Data and code availability

The [calculation code](shared/rezatapopt-ovarian-response-denominator/companion.zip) uses published counts to calculate the response proportions and the primary analysis confidence interval. The DoR is the reported value and was not recalculated.

Extract the ZIP and run `python analysis.py` with the Python standard library.

## References

<span id="ref-1"></span>1. Schram, A. M., et al. (2026). *Efficacy, molecular activity and safety from the pivotal PYNNACLE Phase 2 trial assessing rezatapopt in TP53 Y220C-positive advanced solid tumors* [Conference presentation]. ENA 2026. [https://pmvpharma.gcs-web.com/static-files/ffda1577-14e6-4844-8fbc-febb4094369e#page=5](https://pmvpharma.gcs-web.com/static-files/ffda1577-14e6-4844-8fbc-febb4094369e#page=5) [Analysis populations; [response table](https://pmvpharma.gcs-web.com/static-files/ffda1577-14e6-4844-8fbc-febb4094369e#page=8); [duration of response](https://pmvpharma.gcs-web.com/static-files/ffda1577-14e6-4844-8fbc-febb4094369e#page=10).]

<span id="ref-2"></span>2. PMV Pharmaceuticals. (2026, November 20). *Updated data from the PYNNACLE Phase 2 pivotal trial of rezatapopt monotherapy* [Press release]. [https://pmvpharma.gcs-web.com/news-releases/news-release-details/pmv-pharmaceuticals-announces-promising-updated-data-pynnacle](https://pmvpharma.gcs-web.com/news-releases/news-release-details/pmv-pharmaceuticals-announces-promising-updated-data-pynnacle)

<span id="ref-3"></span>3. Eisenhauer, E., Therasse, P., Bogaerts, J., Schwartz, L., Sargent, D., Ford, R., Dancey, J., Arbuck, S., Gwyther, S., Mooney, M., Rubinstein, L., Shankar, L., Dodd, L., Kaplan, R., Lacombe, D., & Verweij, J. (2009). New response evaluation criteria in solid tumours: Revised RECIST guideline (version 1.1). *European Journal of Cancer*, *45*(2), 228–247. [https://doi.org/10.1016/j.ejca.2008.10.026](https://doi.org/10.1016/j.ejca.2008.10.026)

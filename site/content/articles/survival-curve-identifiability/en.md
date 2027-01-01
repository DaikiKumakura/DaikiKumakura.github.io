## Introduction

Time-to-event results of clinical trials are usually reported as Kaplan–Meier (KM) curves and hazard ratios (HRs) by arm ([1](#ref-1)). Individual patient data can be approximately reconstructed from a published KM curve and its numbers at risk (the Guyot method) ([2](#ref-2)), which is implemented in the R package IPDfromKM ([3](#ref-3)). Reconstructed data are used in meta-analyses, cross-trial comparisons and patient-level models.

How much of between-patient differences (heterogeneity) and dose response, then, does a population KM curve determine? To address this question, I used simulation to show the general structure and then checked it on one randomized trial of adjuvant therapy for colon cancer whose patient-level data and covariates are public. The conclusion separates quantities that a curve determines from those it does not; it does not recommend a dose for any drug.

## Abstract

A population survival function is the average of patient-level survival functions over the distribution of patient characteristics, and only this average is observed. A population whose patients share a constant individual HR of 0.6 and have gamma-distributed frailty (unobserved patient-level differences in risk) gave the same population survival curve as a population without frailty whose individual HR rises from 0.60 to 0.81 over 36 months. In data from a trial of adjuvant therapy for colon cancer included in the R package survival (929 patients, death as the event), 3-year survival in the observation arm was 0.745 with four or fewer positive lymph nodes and 0.414 with more than four. Yet the HR of levamisole plus fluorouracil (Lev+5FU) versus observation barely changed with adjustment for five covariates, from 0.696 to 0.697 (906 patients). Individual data reconstructed with IPDfromKM from the KM coordinates and numbers at risk reproduced the population curves almost exactly (maximum survival difference 0.0051; HR 0.690 versus 0.689 in the original data for the same two arms) but contained no covariate columns. In simulated trials with an $E_{\max}$ model (highest dose 100), a comparison of control with one dose could not determine the \(\mathrm{ED}_{50}\) (the dose giving half the maximal effect) in principle. With control plus two doses and 600 patients in total, the 95% profile-likelihood range for \(\mathrm{ED}_{50}\) closed inside the search range of 1 to 2,000 in none of 100 replicates, and its upper side closed below 500 in 14. Reconstructing a curve accurately and determining the distribution of patients or the dose response are separate problems.

## Methods

### Population survival and patient models

Let $z$ denote patient characteristics, $p(z)$ their distribution in the population and $S(t\mid z)$ the survival function of a patient with characteristics $z$. The population survival function is

$$
S(t)=\int S(t\mid z)\,p(z)\,dz \tag{1}
$$

and the KM curve estimates this $S(t)$. The combination on the right-hand side of Equation (1) is not uniquely determined by the left-hand side. As a concrete example I compared two mechanisms.

In mechanism (i), the hazard of patient $i$ is $h_i(t)=\lambda_0 Z_i\,\mathrm{HR}^{a}$, where $a$ is 1 in the treated arm and 0 in the control arm and $Z_i$ is a gamma-distributed frailty with mean 1 and variance $\theta$. The population survival function is then $S_a(t)=\left(1+\theta\,\mathrm{HR}^a\lambda_0 t\right)^{-1/\theta}$ and the population HR is

$$
\mathrm{HR}_{\mathrm{marg}}(t)=\mathrm{HR}\,\frac{1+\theta\lambda_0 t}{1+\theta\,\mathrm{HR}\,\lambda_0 t}. \tag{2}
$$

Patients with high frailty die early and the composition of the survivors diverges between arms, so the population HR approaches 1 over time even though the individual HR is constant ([4](#ref-4), [5](#ref-5)). In mechanism (ii), all patients share the same hazard; the control hazard equals the population hazard of (i), and the HR between arms equals $\mathrm{HR}_{\mathrm{marg}}(t)$ in Equation (2). By construction the survival function of (ii) equals the population survival function of (i). I set $\lambda_0=0.05$ per month, $\theta=1$ and $\mathrm{HR}=0.6$, and generated 300 patients per arm from each mechanism with uniform censoring between 12 and 36 months (random seed 20261204).

### Data

I used the `colon` data in the R package survival 3.8-6 ([6](#ref-6)). The trial compared observation, levamisole (Lev) and Lev+5FU as adjuvant therapy after resection of stage B/C colon cancer ([7](#ref-7), [8](#ref-8)). According to the package documentation, the data are closest to the 1995 final report by Moertel et al. ([9](#ref-9)) ([6](#ref-6)). I analysed the 929 death records (`etype = 2`). The covariates were more than four positive lymph nodes (`node4`), extent of local spread, differentiation, time from surgery to registration and obstruction; HRs with covariates were estimated in the 906 patients without missing values in these five variables. The HRs in Table 1 are the Lev+5FU-versus-observation coefficients from Cox proportional hazards models including all three arms (R `coxph`, Efron method for ties), with Wald 95% confidence intervals.

### Reconstruction of individual data

For the observation and Lev+5FU arms, I reconstructed individual data with IPDfromKM 0.1.10 from all step coordinates of the original KM curve and the numbers at risk every 365 days. This is an idealized input that corresponds to reading the figure without error. As a check, I also reconstructed the data from the same input with my own simplified Python implementation of the Guyot method and compared the results. Comparisons used the maximum survival difference on a grid of 501 points between 0 and 2,500 days, restricted mean survival time (RMST) up to 2,500 days and the HR. For the HR, original and reconstructed data were compared under the same conditions with a Cox model of the two arms only (619 patients).

### Identifiability of dose response

I set up simulated trials in which the hazard of the arm receiving dose $d$ was $\lambda_0\exp\{-E_{\max}\,d/(\mathrm{ED}_{50}+d)\}$ ($\lambda_0=0.05$ per month, $E_{\max}=0.7$, $\mathrm{ED}_{50}=50$, uniform censoring between 12 and 36 months). I compared control plus one dose (doses 0 and 100, 300 patients each) with control plus two doses (0, 25 and 100, 200 patients each). With $\mathrm{ED}_{50}$ fixed, the likelihood was maximized over $\lambda_0$ and an unconstrained $E_{\max}$, and the resulting profile likelihood was computed on a logarithmic grid of 120 points from 1 to 2,000. The 95% profile-likelihood range was the set where the profile deviance was at most 3.841 (the 95th percentile of the $\chi^2$ distribution with one degree of freedom). The figure shows one simulated data set (seed 20261204). In addition, in 100 replicates (seed 20261205, 60 grid points) I counted how often the lower side of the range closed (deviance above 3.841 at $\mathrm{ED}_{50}=1$) and how often the upper side closed below 2,000 and below 500 (five times the highest dose). Because the minimum was taken on the grid in the replicates, judgements that a range closed are conservative. The replicated designs were control plus two doses with 600 patients in total, control plus two doses with 2,400 in total (0, 25 and 100, 800 patients each) and control plus four doses with 600 in total (0, 10, 25, 50 and 100, 120 patients each).

## Results

### Two mechanisms, one population curve

KM curves of the data simulated from mechanisms (i) and (ii) overlapped around the same population survival curve in each arm (Figure 1A). The individual HR was constant at 0.6 in (i) and rose in (ii) to 0.600, 0.706, 0.767 and 0.808 at 0, 12, 24 and 36 months (Figure 1B). The two mechanisms make different claims about how treatment acts on patients, but the population survival curves cannot distinguish them.

![Two panels: KM curves from mechanisms (i) and (ii) overlap the same population survival curves, while the individual HR is constant in (i) and rises in (ii).](shared/survival-curve-identifiability/figures/figure1.png)

**Figure 1.** Two simulated mechanisms that give the same population survival curve. (A) KM curves of 300 patients per arm generated from mechanism (i) (gamma frailty, constant individual HR, grey solid lines) and mechanism (ii) (no frailty, time-varying HR, black dashed lines). Thin lines show the control arm and thick lines the treated arm. Blue dotted lines are the theoretical population survival curves shared by both. (B) Individual-level HR. The HR of (ii) equals the population HR in Equation (2). $\lambda_0=0.05$ per month, $\theta=1$, $\mathrm{HR}=0.6$.

### Heterogeneity hidden by the population curve

In the observation arm of `colon`, 3-year survival was 0.745 in the 228 patients with four or fewer positive lymph nodes, 0.414 in the 87 patients with more than four and 0.653 in all 315. In the Lev+5FU arm the corresponding values were 0.809 (225 patients), 0.557 (79) and 0.743 (304) (Figure 2). The population curve is a weighted average of two groups with very different prognoses.

![Two panels: KM curves for the whole arm and for patients with four or fewer or more than four positive nodes, in the observation and Lev+5FU arms.](shared/survival-curve-identifiability/figures/figure2.png)

**Figure 2.** KM curves of death in `colon`. (A) Observation arm. (B) Lev+5FU arm. Solid lines show the whole arm, dashed lines patients with four or fewer positive lymph nodes (`node4 = 0`) and dotted lines those with more than four (`node4 = 1`).

The HR of Lev+5FU versus observation nevertheless barely changed with covariate adjustment (Table 1).

**Table 1.** HR of Lev+5FU versus observation.

| Model | Patients | HR | 95% CI |
| --- | ---: | ---: | --- |
| Treatment only | 929 | 0.690 | 0.546–0.870 |
| Treatment only | 906 | 0.696 | 0.550–0.879 |
| Treatment + 5 covariates | 906 | 0.697 | 0.551–0.883 |

Note: Lev+5FU-versus-observation coefficients from Cox proportional hazards models including the three arms (observation, Lev, Lev+5FU). Efron method, Wald 95% confidence intervals (CI). The 5 covariates are `node4`, extent of local spread, differentiation, time from surgery to registration and obstruction. The 906 patients have no missing values in the five covariates.

### What reconstruction recovers and what it cannot

The data reconstructed with IPDfromKM matched the original numbers of patients and events in both arms (observation 315 patients and 168 events; Lev+5FU 304 and 123). The maximum survival difference was 0.0051 in the observation arm and 0.0021 in the Lev+5FU arm, and RMST up to 2,500 days was 1,666.5 days in the observation arm (original 1,666.7) and 1,861.4 days in the Lev+5FU arm (original 1,862.2) (Figure 3). The two-arm Cox HR was 0.690 (95% CI 0.547–0.871) in the reconstructed data and 0.689 (0.546–0.869) in the original data. The maximum survival difference between my own implementation and IPDfromKM was 0.0074 in the observation arm and 0.0003 in the Lev+5FU arm.

![KM curves of the original and IPDfromKM-reconstructed data almost coincide in both arms.](shared/survival-curve-identifiability/figures/figure3.png)

**Figure 3.** KM curves of the original data (thick grey lines) and of data reconstructed with IPDfromKM (thin black dashed lines). The upper pair shows the Lev+5FU arm and the lower pair the observation arm (Observation). The input was all step coordinates of the original KM curve and the numbers at risk every 365 days.

The reconstructed data have only three columns: time, event status and arm. Neither the stratification in Figure 2 nor the adjustment in Table 1 can be reproduced from them.

### Dose response with added dose arms

In the comparison of control with one dose, the profile deviance was 0 at every value of $\mathrm{ED}_{50}$ (Figure 4). With one dose, the likelihood depends on dose only through the single quantity $E_{\max}d/(\mathrm{ED}_{50}+d)$, and when $E_{\max}$ is unconstrained, for every $\mathrm{ED}_{50}$ there is an $E_{\max}$ that gives the same value. With control plus two doses (600 patients in total), the minimum was at $\mathrm{ED}_{50}=24.4$, but the maximum deviance within the search range was 3.11 and the 95% range did not close.

![Profile deviance of ED50: flat for control plus one dose and below 3.841 for control plus two doses.](shared/survival-curve-identifiability/figures/figure4.png)

**Figure 4.** Profile deviance of $\mathrm{ED}_{50}$ in simulated trials (one data set). The solid line shows control plus one dose (300 patients each) and the dashed line control plus two doses (200 patients each). The horizontal line marks 3.841 and the vertical dotted line the true value $\mathrm{ED}_{50}=50$. The horizontal axis is logarithmic.

Table 2 shows the results of the 100 replicates. With control plus two doses and 600 patients in total, the lower side closed in 35 replicates and the upper side closed below 500 in 14, and both sides never closed together. Both sides closed in 37 replicates with 2,400 patients in total, and in 3 with four dose arms at the same 600 patients.

**Table 2.** Number of the 100 replicates in which the 95% profile-likelihood range closed.

| Design | Patients per arm | Lower side closed | Upper side closed below 500 | Upper side closed below 2,000 | Both sides closed (1–2,000) |
| --- | ---: | ---: | ---: | ---: | ---: |
| Control + 2 doses (0, 25, 100) | 200 | 35 | 14 | 18 | 0 |
| Control + 2 doses (0, 25, 100) | 800 | 90 | 45 | 47 | 37 |
| Control + 4 doses (0, 10, 25, 50, 100) | 120 | 58 | 9 | 10 | 3 |

Note: true values $\mathrm{ED}_{50}=50$ and $E_{\max}=0.7$. Search range 1–2,000, logarithmic grid of 60 points. Lower side closed counts replicates with profile deviance above 3.841 at $\mathrm{ED}_{50}=1$.

## Discussion

Figure 1 shows that a population KM curve and HR do not determine a unique patient model. An effect that is constant in each patient and an effect that weakens over time can give the same curve, depending on the degree of heterogeneity. A population HR that drifts towards 1 over time does not distinguish waning of the effect from selection by frailty ([4](#ref-4), [5](#ref-5)). Conversely, the individual HR of 0.6 in (i) is itself not estimable from randomized data unless a frailty distribution is assumed ([4](#ref-4)).

In `colon`, the HR barely changed with covariate adjustment despite strata with very different prognoses (Table 1). This agreement is not evidence that the patients were homogeneous (Figure 2). The HR can change when covariates are added (non-collapsibility), and omitting strongly prognostic covariates biases the estimate towards 1 ([10](#ref-10)). The size of that change depends on the effect size, the proportion of patients with events and the prognostic strength of the covariates; it was small in this trial, but it need not be small in others. Moreover, the adjusted HR is conditional only on the five observed covariates, and unobserved differences remain.

Reconstruction extracts the information in the population curve almost without loss (Figure 3). It does not, however, create information that the curve lacks. When reconstructed data are entered into a patient-level model, the distribution of patients and the individual effects remain partly determined by the model's assumptions.

For dose response, a comparison with one dose carries no information about the shape of the dose response (Figure 4). Even with added dose arms, the range for $\mathrm{ED}_{50}$ did not close on both sides at 600 patients (Table 2). The upper side rarely closes because when $\mathrm{ED}_{50}$ is far above the highest dose the dose response becomes nearly linear and is hard to separate from $E_{\max}$; lowering the upper search limit to 500 changed the count of closed upper sides little. Dose-finding trials use methods that do not fix a single dose-response shape in advance but use several candidate models for testing and estimation (MCP-Mod) ([11](#ref-11)). The result depends on the simulated setting: an $E_{\max}$ model, exponential survival and the doses and effect size chosen here. A wider dose range, measured exposure or prior information could change it, but I did not compute those conditions.

The limitations are as follows. Reconstruction used an idealized input, and the error of reading coordinates from an actual figure was not evaluated. The real data come from a single trial. In `colon`, `nodes` (the number of positive lymph nodes) and `node4` disagree in 12 of the 911 patients with both recorded (12 of 888 among the 906 analysed patients). The package documentation states that it is unknown which is correct ([6](#ref-6)), and I used `node4` as provided. The dose-response calculation rests on a simple simulated model.

## Conclusion

A population KM curve and HR are compatible with several patient models that give the same curve. The distribution of patient characteristics, the individual-level effect and its change over time, and the dose response are therefore not determined by the curve alone. In public individual-level data, large prognostic differences by the number of positive lymph nodes lay behind the population curves and an HR that was almost the same with and without adjustment. Individual data reconstructed from the curves reproduce the population curves accurately but do not recover patient characteristics. A dose response requires dose contrasts, and in the $E_{\max}$ setting of this article, two dose arms with 600 patients did not close the range for $\mathrm{ED}_{50}$ on both sides.

## Data and code availability

The `colon` data are included in the R package survival (LGPL (>= 2)) and can be loaded directly in R. The analysis code consists of `colon.R` (R 4.5.3, survival 3.8-6, IPDfromKM 0.1.10), `analysis.py` and `fig4_replicates.py` (Python 3.12, numpy, scipy, pandas, matplotlib, lifelines 0.30.3). Running `colon.R`, `analysis.py` and `fig4_replicates.py` in this order regenerates Figures 1–4, the values in Tables 1 and 2, `results.json` and `fig4_replicates.json`. `guyot_check.py` is my own implementation for cross-checking IPDfromKM; it is called from `analysis.py` and its comparison is written to `results.json`. Random seeds are 20261204 and 20261205. The code, the JSON outputs and a README with the run steps are in the [companion archive](shared/survival-curve-identifiability/survival-curve-identifiability-companion.zip). No data file is included; `colon.R` loads the data from the R package.

## References

<a id="ref-1"></a>1. Kaplan, E. L., & Meier, P. (1958). Nonparametric estimation from incomplete observations. *Journal of the American Statistical Association*, *53*(282), 457–481. [https://doi.org/10.1080/01621459.1958.10501452](https://doi.org/10.1080/01621459.1958.10501452)

<a id="ref-2"></a>2. Guyot, P., Ades, A., Ouwens, M. J., & Welton, N. J. (2012). Enhanced secondary analysis of survival data: Reconstructing the data from published Kaplan-Meier survival curves. *BMC Medical Research Methodology*, *12*(1), Article 9. [https://doi.org/10.1186/1471-2288-12-9](https://doi.org/10.1186/1471-2288-12-9)

<a id="ref-3"></a>3. Liu, N., Zhou, Y., & Lee, J. J. (2021). IPDfromKM: Reconstruct individual patient data from published Kaplan-Meier survival curves. *BMC Medical Research Methodology*, *21*(1), Article 111. [https://doi.org/10.1186/s12874-021-01308-8](https://doi.org/10.1186/s12874-021-01308-8)

<a id="ref-4"></a>4. Aalen, O. O., Cook, R. J., & Røysland, K. (2015). Does Cox analysis of a randomized survival study yield a causal treatment effect? *Lifetime Data Analysis*, *21*(4), 579–593. [https://doi.org/10.1007/s10985-015-9335-y](https://doi.org/10.1007/s10985-015-9335-y)

<a id="ref-5"></a>5. Hernán, M. A. (2010). The hazards of hazard ratios. *Epidemiology*, *21*(1), 13–15. [https://doi.org/10.1097/EDE.0b013e3181c1ea43](https://doi.org/10.1097/EDE.0b013e3181c1ea43)

<a id="ref-6"></a>6. Therneau, T. (2026). *A package for survival analysis in R* (Version 3.8-6) [Computer software]. CRAN. [https://CRAN.R-project.org/package=survival](https://CRAN.R-project.org/package=survival)

<a id="ref-7"></a>7. Laurie, J. A., Moertel, C. G., Fleming, T. R., Wieand, H. S., Leigh, J. E., Rubin, J., McCormack, G. W., Gerstner, J. B., Krook, J. E., & Malliard, J. (1989). Surgical adjuvant therapy of large-bowel carcinoma: An evaluation of levamisole and the combination of levamisole and fluorouracil. The north central cancer treatment group and the mayo clinic. *Journal of Clinical Oncology*, *7*(10), 1447–1456. [https://doi.org/10.1200/JCO.1989.7.10.1447](https://doi.org/10.1200/JCO.1989.7.10.1447)

<a id="ref-8"></a>8. Moertel, C. G., Fleming, T. R., Macdonald, J. S., Haller, D. G., Laurie, J. A., Goodman, P. J., Ungerleider, J. S., Emerson, W. A., Tormey, D. C., Glick, J. H., Veeder, M. H., & Mailliard, J. A. (1990). Levamisole and fluorouracil for adjuvant therapy of resected colon carcinoma. *New England Journal of Medicine*, *322*(6), 352–358. [https://doi.org/10.1056/NEJM199002083220602](https://doi.org/10.1056/NEJM199002083220602)

<a id="ref-9"></a>9. Moertel, C. G., Fleming, T. R., Macdonald, J. S., Haller, D. G., Laurie, J. A., Tangen, C. M., Ungerleider, J. S., Emerson, W. A., Tormey, D. C., Glick, J. H., Veeder, M. H., & Mailliard, J. A. (1995). Fluorouracil plus levamisole as effective adjuvant therapy after resection of stage III colon carcinoma: A final report. *Annals of Internal Medicine*, *122*(5), 321–326. [https://doi.org/10.7326/0003-4819-122-5-199503010-00001](https://doi.org/10.7326/0003-4819-122-5-199503010-00001)

<a id="ref-10"></a>10. GAIL, M. H., WIEAND, S., & PIANTADOSI, S. (1984). Biased estimates of treatment effect in randomized experiments with nonlinear regressions and omitted covariates. *Biometrika*, *71*(3), 431–444. [https://doi.org/10.1093/biomet/71.3.431](https://doi.org/10.1093/biomet/71.3.431)

<a id="ref-11"></a>11. Bretz, F., Pinheiro, J. C., & Branson, M. (2005). Combining multiple comparisons and modeling techniques in Dose‐Response studies. *Biometrics*, *61*(3), 738–748. [https://doi.org/10.1111/j.1541-0420.2005.00344.x](https://doi.org/10.1111/j.1541-0420.2005.00344.x)

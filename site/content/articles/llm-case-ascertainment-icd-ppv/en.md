## Introduction

Registries of polycythemia vera (PV) and essential thrombocythemia (ET) often find cases through International Classification of Diseases (ICD) codes and confirm them by manual chart review. At the 2026 American Society of Hematology (ASH) Annual Meeting, Khan et al. reported applying a case-ascertainment framework built on the large language model (LLM) GPT-4o to 38,250 patients with an ICD code ([1](#ref-1)). The framework confirmed PV or ET in 13,364 patients (35%), and in a 1,000-patient validation sample its sensitivity was 96.5% and specificity 85.4%. The abstract estimates the positive predictive value (PPV) of ICD codes alone at 31%.

Whether the true figure is below or above 35% depends on the direction of the framework's errors. Many false positives among confirmed patients would put the true share below 35%; many missed cases among unconfirmed patients would put it above. This note checks whether the 31% follows from the abstract's sensitivity, specificity and counts. Because the validation sample was drawn by stratum, the answer depends on whether sensitivity and specificity were computed directly in the sample or weighted to the cohort. The abstract does not say which.

## Scope and sources

The source is the text of ASH 2026 abstract 5535 ([1](#ref-1)). According to the abstract, the validation sample was 1,000 randomly sampled ICD-flagged patients, stratified by workflow classification and coded disease: 500 workflow-confirmed and 500 unconfirmed, each including 250 PV-coded and 250 ET-coded patients. Clinicians blinded to the workflow output reviewed each case, and discordant or indeterminate cases (193) were adjudicated, with the reconciled classification used as the reference standard. The PPV was estimated by "applying stratum-specific reference rates to the full ICD-flagged cohort". The abstract does not give the stratum rates themselves, whether weights were used for sensitivity and specificity, or the PV/ET split of the 24,886 unconfirmed patients.

Let $p$ be the share of true PV or ET among workflow-confirmed patients and $q$ the same share among unconfirmed patients. The cohort counts are $C=13{,}364$ confirmed, $U=24{,}886$ unconfirmed and $N=38{,}250$ in total. The PPV of ICD codes is the share of true cases in the whole cohort,

$$
\mathrm{PPV_{ICD}}=\frac{Cp+Uq}{N} \tag{1}
$$

Two readings of how sensitivity and specificity were computed were considered.

- Sample-level reading: the 500 and 500 patients of the validation sample are treated as one \(2 \times 2\) table. Sensitivity is $p/(p+q)$ and specificity is $(1-q)/\{(1-q)+(1-p)\}$.
- Cohort-weighted reading: each stratum is scaled to the cohort counts $C$ and $U$. Sensitivity is $Cp/(Cp+Uq)$ and specificity is $U(1-q)/\{U(1-q)+C(1-p)\}$.

Under either reading, the two equations for sensitivity 96.5% and specificity 85.4% determine a single pair $p$ and $q$, and Equation (1) gives the PPV. Because the numbers of true cases $a$ and $b$ in each 500-patient stratum must be integers, all integer pairs that round to 96.5% and 85.4% were also enumerated. Sampling error was assessed by a parametric bootstrap that resampled the two strata independently from binomial distributions (100,000 draws, random seed 20261206).

## Checking the two readings

Under the sample-level reading, $p=0.834$ and $q=0.0303$, and Equation (1) gives a PPV of 31.1%. Only one integer pair fits, $a=417$ and $b=15$, giving sensitivity 417/432 (96.53%) and specificity 485/568 (85.39%). The PPV for this pair is also 31.1%, matching the abstract's 31%. The bootstrap 95% interval was 29.6–32.6%.

Under the cohort-weighted reading, $p=0.686$ and $q=0.0134$, and the PPV is 24.8%, which does not match 31%. No integer pair reproduces 96.5% and 85.4% after rounding. Conversely, a cohort-weighted sensitivity of 96.5% together with a PPV of 31% would require a specificity of 92.7%, which conflicts with the abstract's 85.4% (Figure 1).

![The horizontal axis is p, the share of true cases among confirmed patients; the vertical axis is q, the share among unconfirmed patients. Lines satisfying sensitivity 96.5% and specificity 85.4% are drawn under the sample-level reading (solid) and the cohort-weighted reading (dashed), with their intersections and contours of the ICD-code PPV.](shared/llm-case-ascertainment-icd-ppv/figures/figure1.png)

Figure 1. Pairs of $p$ and $q$ satisfying sensitivity 96.5% and specificity 85.4%. Solid lines, sample-level reading; dashed lines, cohort-weighted reading; black, sensitivity; blue, specificity. The filled circle and open square mark the intersections. Grey lines are contours of the ICD-code PPV from Equation (1) (31% dotted).

The abstract's numbers are mutually consistent under the sample-level reading. The numbers fit if sensitivity and specificity are values in the validation sample, which drew confirmed and unconfirmed patients 1:1, and only the PPV is weighted to the cohort. The abstract does not state this method.

## Cohort-level performance and the gap from 35%

If the sample-level reading is correct, scaling its integer solution ($a=417$, $b=15$) to the cohort makes the framework's performance look different from the abstract's values. The values below use this integer solution. The share of true cases among confirmed patients (the framework's PPV) is 83.4%, so about 2,218 of the 13,364 confirmed patients are expected to be false positives. About 747 true cases remain among the 24,886 unconfirmed patients. Cohort-level sensitivity is 93.7% and specificity 91.6%: sensitivity is lower and specificity higher than in the abstract. The validation sample reduces the unconfirmed stratum from 65% of the cohort to 50%, which shrinks the contribution of missed cases and enlarges that of false positives.

The gap between 35% and 31% arises because the roughly 2,218 false positives outnumber the roughly 747 missed cases. The expected number of true cases is about 11,892, or 31.1% of ICD-flagged patients. If all 13,364 confirmed patients were entered into a registry as they are, about 17% of them would have neither PV nor ET.

## Effect of the disease strata

The abstract also stratified by coded disease, but the calculation here uses only the confirmed and unconfirmed strata. Among confirmed patients the cohort PV:ET split is 7,041:6,323, close to the sample's 250:250. The PV/ET split of the unconfirmed stratum is not in the abstract. Splitting $a=417$ and $b=15$ arbitrarily between the PV-coded and ET-coded halves and moving the PV share of the unconfirmed stratum from 0 to 1 kept the PPV within 28.8–33.4% even in the extreme cases. This range includes 31%, but because the disease-specific reference rates are unknown, the value under four-stratum weighting cannot be checked.

## Limitations

This note uses only summary values from the abstract, not individual classifications in the validation sample. The integer pair is back-calculated from rounding and is not a count reported in the abstract. That sensitivity and specificity were computed at sample level is an inference from numerical consistency and is not stated in the abstract. The abstract states that the reconciled classification was the reference standard, but the values could also shift with the details of how the 193 adjudicated cases were handled and whether indeterminate cases were excluded, which cannot be checked from the abstract. The bootstrap interval resamples binomially with $a=417$ and $b=15$ taken as true, so it reflects only error from drawing the validation sample. It does not include uncertainty over other pairs allowed by rounding (small, because the integer solution is unique) or errors in the clinicians' reference classifications.

## Conclusion

In abstract 5535, the sensitivity of 96.5%, specificity of 85.4%, counts and ICD-code PPV of 31% are consistent if sensitivity and specificity were computed directly in the validation sample of 500 confirmed and 500 unconfirmed patients. True cases are then 417/500 in the confirmed stratum and 15/500 in the unconfirmed stratum, and the PPV is 31.1% (bootstrap 95% interval 29.6–32.6%). Read as cohort-weighted values, they give a PPV of 24.8%, which does not match. If this reading is correct, the true share of cases among ICD-flagged patients (31%) is lower than the share the framework confirmed (35%), because false positives among confirmed patients (about 17%) outnumber missed cases among unconfirmed patients. Under the same condition, the framework's cohort-level sensitivity is about 94% and specificity about 92%, and the abstract's sensitivity and specificity are performance in the validation sample.

## Data and code availability

Inputs are numbers from the abstract, written in the code. `consistency.py` computes $p$ and $q$ under both readings, the integer pairs, the disease-stratum range and the bootstrap, and writes `consistency.json`; `figures.py` produces Figure 1. Python 3.12, numpy and matplotlib were used. The random seed is 20261206. The code, results and run instructions are in the [companion archive](shared/llm-case-ascertainment-icd-ppv/llm-case-ascertainment-icd-ppv-companion.zip).

## References

1. <a id="ref-1"></a>Khan MA, Khan AA, Abrar Z, Cheema U, Khakwani ZR, Tahir T, et al. Multicenter validation of a large language model framework for automated case ascertainment and longitudinal phenotyping in polycythemia vera and essential thrombocythemia [Abstract 5535]. 2026 ASH Annual Meeting; 2026 Dec 14 [cited 2026 Dec 6]. Available from: https://onlineprogram.hematology.org/paper-details.aspx?pid=684677

## Introduction

Galinpepimut-S (GPS) is a vaccine made of four peptides derived from the Wilms tumour 1 (WT1) protein ([1](#ref-1)). On 17 November 2026, its developer SELLAS announced that the Phase 3 REGAL trial, which compared GPS with investigator's choice of best available treatment (BAT) as maintenance in acute myeloid leukaemia (AML) in second or later remission, was statistically significant for its primary endpoint, overall survival (OS) ([1](#ref-1)). The announced numbers are a median OS of 24.0 versus 14.7 months, a hazard ratio (HR) of 0.59 and a two-sided \(p = 0.035\).

The announcement is available as an exhibit to a filing with the U.S. Securities and Exchange Commission (SEC) ([1](#ref-1)). It is neither a peer-reviewed paper nor a conference presentation, and it gives no confidence interval, events per arm, survival curves or follow-up. Using only the published numbers, I examined how far the OS result can be read. The four issues are the uncertainty in the size of the effect, the stability of the medians, the nature of the control arm and the selection bias that landmark analyses can introduce.

## Scope and sources

The primary source is the SELLAS press release (Exhibit 99.1 of the SEC filing) ([1](#ref-1)). According to the release, REGAL is a randomised, open-label Phase 3 trial that assigned 1:1 126 patients who had reached a second or later complete remission (CR2 or later) or complete remission with insufficient platelet recovery (CRp2 or later) after second- or later-line salvage therapy and who were ineligible for, or unable to undergo, allogeneic stem cell transplantation. BAT was observation, a hypomethylating agent, venetoclax or low-dose cytarabine, alone or combined. The primary endpoint was OS from study entry, analysed at the pre-specified 80 events (deaths). Secondary endpoints include safety and tolerability, leukaemia-free survival, landmark OS and relapse-free survival in patients with prior allogeneic transplant, antigen-specific T-cell immune response dynamics, measurable residual disease, and other molecular and clinical assessments.

In the trial registration (ClinicalTrials.gov NCT04229979), OS is defined as the time from randomisation to death from any cause, enrolment is 127 patients and the start was February 2021 ([2](#ref-2)). The registered secondary outcomes are leukaemia-free survival, OS rate and leukaemia-free survival rate. The sources do not explain the difference between the 127 registered and the 126 randomised in the release. In the GPS arm, the first six injections are given every 2 weeks (weeks 0–10), followed by a 4-week break, and booster injections continue from the seventh injection at week 14. GPS is mixed with the adjuvant Montanide and injected subcutaneously, and GM-CSF is given 2 days before and on the day of each injection ([2](#ref-2)). The comparison is therefore not GPS alone versus BAT but a regimen including the adjuvant and GM-CSF versus BAT.

I made four calculations, all with inputs from the release.

- From the HR and p value, I back-calculated the standard error of the \(\log \mathrm{HR}\) and the 95% confidence interval (Wald approximation).
- I computed the power with 80 events and the mean HR estimate among trials that turn out significant, using Schoenfeld's approximation ([3](#ref-3)). The standard error of the \(\log \mathrm{HR}\) was the approximation for 80 events with 1:1 allocation, \(2/\sqrt{80} = 0.224\). The mean estimate is the mean of the \(\log \mathrm{HR}\) among significant trials (the mean of a truncated normal distribution) transformed back by exponentiation, that is, the geometric mean of the HR.
- Assuming exponential survival with medians of 24.0 and 14.7 months, I simulated the spread of the Kaplan–Meier (KM) medians when the analysis is done at the 80th death (4,000 runs, random seed 20261206).
- Under a hypothetical condition with no treatment effect, I computed the apparent HR when the GPS arm is restricted to patients alive at a fixed time (200,000 patients).

## Uncertainty in the size of the effect

From HR 0.59 and two-sided \(p = 0.035\), the standard error of the \(\log \mathrm{HR}\) back-calculates to 0.250 and the 95% confidence interval to 0.36–0.96. The data are compatible with effects ranging from a 64% to a 4% reduction in the hazard of death. The upper limit is close to 1.

This standard error is larger than Schoenfeld's approximation for 80 events with 1:1 allocation, 0.224 ([3](#ref-3)). With the approximation, HR 0.59 would give \(p = 0.018\) and a 95% confidence interval of 0.38–0.91. The approximation holds under the null hypothesis, but even if deaths split about 35 and 45 between the arms at HR 0.59, the standard error is 0.225, almost unchanged. The effective number of events corresponding to the announced \(p\) value is 64. A stratified log-rank test, deriving the \(p\) value and HR by different methods, or rounding could explain this, but the release does not give details of the test or model.

The probability that a two-sided 5% test with 80 events is significant (power) is 66% if the observed HR of 0.59 is taken as the true value, 36% if it is 0.70 and 17% if it is 0.80. Power of 80% at a true HR of 0.59 would require about 113 events. The design has adequate power only if a large effect of around HR 0.5 is assumed (87% at HR 0.50).

In a trial with low power, looking only at significant results makes the effect look larger. Assuming the \(\log \mathrm{HR}\) estimate is normally distributed, the geometric mean of the HR estimate among significant trials is 0.55 when the true HR is 0.70 and 0.57 when it is 0.80 (Figure 1A). The observed HR of 0.59 is also consistent with a true effect smaller than that.

## Stability of the medians and censoring

Of 126 patients, 80 had died and 46 (37%) were censored at the analysis. The ratio of medians (\(14.7/24.0 = 0.61\)) is close to HR 0.59, and the two nearly coincide under exponential survival. However, the release gives no deaths per arm, median follow-up or confidence intervals for the medians.

In a simulation assuming exponential survival and uniform enrolment, with an enrolment period of 36, 48 or 60 months, the GPS arm had on average about 35 deaths and the BAT arm about 45 at the 80th death. The 5th–95th percentiles of the KM median were 17.0–33.1 months in the GPS arm (48-month enrolment) and 10.7–19.7 months in the BAT arm, and the difference between medians ranged from 0.9 to 19.0 months (Figure 1B shows the distribution in each arm; the difference is not plotted). Even if the true GPS median is 24.0 months, the estimate moves from 17 to 33 months. The 9.3-month difference is one realization carrying this degree of uncertainty.

This simulation is an optimistic condition in which follow-up is sufficient and the median can almost always be estimated (estimable in 99.95% of runs even with 36-month enrolment). If the actual survival curve has a plateau or the effect appears late, the median is determined in a region where the curve is shallow and becomes even less stable. Because a vaccine takes time to induce immunity, a delayed effect is possible in principle. In that case the proportional hazards assumption also fails, and HR 0.59 is only an average summary over the whole follow-up. This cannot be checked unless the survival curves are shown.

![Left: power with 80 events against the true HR (solid line) and the geometric mean HR estimate among significant trials (dashed line). Right: median and 5th–95th percentiles of the KM medians in both arms for enrolment periods of 36, 48 and 60 months.](shared/regal-galinpepimut-os/figures/figure1.png)

Figure 1. A: Probability that a two-sided 5% test with 80 events and 1:1 allocation finds GPS significantly better (solid line, left axis) and the geometric mean HR estimate when significant (the back-transformed mean of the \(\log \mathrm{HR}\); dashed line, right axis). The dotted line is the observed HR of 0.59. Based on Schoenfeld's approximation. B: With exponential survival with medians of 24.0 months (GPS, filled circles) and 14.7 months (BAT, open squares), 126 patients enrolled uniformly and the analysis at the 80th death, the median (symbols) and 5th–95th percentiles (vertical lines) of the KM medians. 4,000 simulations. The dotted and dashed lines are the announced medians.

## What the control arm represents

BAT includes options of different intensity, from observation to a hypomethylating agent combined with venetoclax ([1](#ref-1), [2](#ref-2)). The release does not give the proportion of BAT patients who received each option. If observation dominated, the comparison approaches "GPS versus a control close to no treatment". If hypomethylating agents and venetoclax dominated, it approaches "GPS versus current standard low-intensity therapy". The clinical meaning of HR 0.59 depends on which.

The trial is open-label, and the primary endpoint is death from any cause. Ascertaining death itself is little affected by the open-label design. However, treatment after relapse and moving to transplant depend on decisions by physicians and patients, so OS is a comparison that includes differences in subsequent treatment. The release says that patients who proceeded to transplant were few and equally distributed between arms, but gives no numbers ([1](#ref-1)).

## Landmark analyses and immortal time

The primary analysis is OS from randomisation, and as long as it is intention-to-treat (analysis as randomised), no bias from selecting survivors enters. Care is needed with the secondary landmark OS and with analyses that split patients by later states such as immune response, transplant or maintained remission. Antigen-specific T-cell immune response dynamics are among the secondary endpoints ([1](#ref-1)).

As an example, suppose there is no treatment effect at all, and the GPS arm is restricted to patients alive at week 14 (about 3.2 months), when the six induction injections (weeks 0–10) and the 4-week break are complete and the seventh injection is due, and their survival from randomisation is compared with the whole BAT arm. With exponential survival with a median of 14.7 months, 14% of the BAT arm dies by that time. In the GPS arm those patients are removed, and the first 3.2 months of the remaining patients are added as "immortal time" during which they cannot die ([4](#ref-4)). The simulated apparent HR was 0.87, matching the analytic expression $1/(1+\lambda L)$ (where $\lambda$ is the hazard of death and $L$ the time to the landmark), 0.87. Restricting both arms to survivors at week 14 and counting time from that point returned the HR to 1.00.

The same structure appears in analyses that split the GPS arm by immune response and in comparisons of patients who did and did not receive a transplant, because a patient must survive and remain in remission to have a response assessed or to receive a transplant. If such analyses appear in later detailed reports, it needs to be checked whether the origin is aligned to the landmark time or the state is treated as a time-dependent covariate.

## Discussion

The announced numbers show that the REGAL primary analysis was significant at the pre-specified 80 events. However, the 95% confidence interval of the HR is wide at 0.36–0.96, with an upper limit close to 1. Even if the true HR with 80 events were the observed 0.59, power would be only 66% (computed with a standard error of 0.224), and looking only at significant results tends to overstate the effect. The 9.3-month difference in medians also moves from under 1 month to 19 months under the same true values. The result is compatible with "OS improved", but the published numbers alone hardly narrow down how large the improvement is.

Between the release and the standard approximation there is a discrepancy between the effective number of events implied by the \(p\) value (64) and the actual number of events (80). Knowing the test method will likely resolve it, but for now it cannot be decided whether the width of the confidence interval is the approximation's 0.38–0.91 or the back-calculated 0.36–0.96. Either way, the interpretation above does not change.

Reading the meaning of this result further requires the breakdown of BAT, deaths and follow-up per arm, survival curves with the timing of censoring, and the definition of the origin in landmark analyses. The release says these will be presented at a future conference and in a paper ([1](#ref-1)).

## Limitations

The inputs are only the summary values in the press release, without individual patient data or survival curves. The confidence interval is a back-calculation by Wald approximation and may differ from the trial's analysis method. The median simulation assumes exponential survival, uniform enrolment and fixed 1:1 numbers (63 per arm), with only administrative censoring at the analysis time and no censoring from dropout, and does not reproduce the actual enrolment rate or shape of the survival curves. The immortal time example is a hypothetical condition with no treatment effect and does not represent the actual definitions of REGAL's secondary analyses.

## Conclusion

The 95% confidence interval of the HR back-calculated from REGAL's announced numbers (HR 0.59, \(p = 0.035\), 80 events) is 0.36–0.96, so the size of the OS improvement is widely uncertain. Power with 80 events was only 66% even taking the observed HR of 0.59 as the true value, and significant results tend to make the effect look large. With 37% censored, the difference between medians of 24.0 and 14.7 months could vary from under 1 month to 19 months. The primary analysis is intention-to-treat from randomisation and so is not affected by immortal time, but an analysis restricted to survivors at week 14 produces an apparent benefit of about HR 0.87 even without an effect. Until the breakdown of BAT and the survival curves are published, the size of the effect and the meaning of the control cannot be settled.

## Data and code availability

All inputs are numbers from the press release and are written in the code. `regal_stats.py` computes the confidence interval, power, estimates when significant, median simulation and immortal time example and writes `regal_stats.json`; `figures.py` produces Figure 1. I used Python 3.12 with numpy, scipy and matplotlib. The random seed is 20261206. The code, results and run instructions are in the [companion archive](shared/regal-galinpepimut-os/regal-galinpepimut-os-companion.zip).

## References

1. <a id="ref-1"></a>SELLAS Life Sciences Group, Inc. (2026, November 17). *SELLAS Life Sciences announces positive pivotal Phase 3 REGAL trial data showing immunotherapeutic cancer vaccine, galinpepimut-S (GPS), demonstrated a statistically significant and clinically meaningful improvement in overall survival in patients with acute myeloid leukemia* [Press release; Exhibit 99.1]. U.S. Securities and Exchange Commission. [https://www.sec.gov/Archives/edgar/data/1390478/000110465926128825/tm2629947d1_ex99-1.htm](https://www.sec.gov/Archives/edgar/data/1390478/000110465926128825/tm2629947d1_ex99-1.htm)
2. <a id="ref-2"></a>SELLAS Life Sciences Group. (2025, October 1). *Galinpepimut-S versus investigator's choice of best available therapy for maintenance in AML CR2/CRp2 (REGAL)* (ClinicalTrials.gov Identifier NCT04229979). ClinicalTrials.gov. [https://clinicaltrials.gov/study/NCT04229979](https://clinicaltrials.gov/study/NCT04229979)
3. <a id="ref-3"></a>Schoenfeld, D. A. (1983). Sample-size formula for the proportional-hazards regression model. *Biometrics*, *39*(2), 499–503. [https://doi.org/10.2307/2531021](https://doi.org/10.2307/2531021)
4. <a id="ref-4"></a>Suissa, S. (2008). Immortal time bias in pharmacoepidemiology. *American Journal of Epidemiology*, *167*(4), 492–499. [https://doi.org/10.1093/aje/kwm324](https://doi.org/10.1093/aje/kwm324)

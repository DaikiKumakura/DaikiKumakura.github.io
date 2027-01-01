## Introduction

Mogamulizumab is an antibody against CCR4 used for relapsed or refractory mycosis fungoides (MF) and Sézary syndrome (SS). The US prescribing information specifies 1 mg/kg by intravenous infusion weekly during the first 28-day cycle and every 2 weeks thereafter ([1](#ref-1)). At the 2026 American Society of Hematology (ASH) Annual Meeting, Vuppugalla et al. presented an abstract that used population pharmacokinetic (PK) analysis to evaluate switching to 2 mg/kg every 4 weeks after the first cycle ([2](#ref-2)). According to the abstract, at steady state 2 mg/kg every 4 weeks gave a 46.7% higher maximum concentration $C_{\max}$, a 34.7% lower minimum concentration $C_{\min}$, and an almost identical average concentration $C_{\mathrm{avg}}$ (0.2% higher) than 1 mg/kg every 2 weeks ([2](#ref-2)).

Doubling both the interval and the dose leaves the average concentration unchanged under linear PK. What changes is the difference between the peak (maximum) and trough (minimum) concentrations. The simplest view is that this difference is set by the elimination rate, and the label gives a terminal half-life of 17 days ([1](#ref-1)). Can a 17-day half-life alone explain $+46.7\%$ and $-34.7\%$? If not, what do the two percentages reveal? I checked both questions by calculation, using only the PK values in the label and the percentages in the abstract.

## Methods

### One-compartment model

A terminal half-life of 17 days corresponds to an elimination rate constant $k=\ln 2/17=0.0408$ per day. At steady state with repeated bolus doses at interval $\tau$, $C_{\max}=D/\{V(1-e^{-k\tau})\}$ and $C_{\min}=C_{\max}e^{-k\tau}$. With $r=e^{-14k}$, the ratios of 2 mg/kg every 4 weeks to 1 mg/kg every 2 weeks are

$$
\frac{C_{\max,\mathrm{Q4W}}}{C_{\max,\mathrm{Q2W}}}=\frac{2}{1+r},\qquad
\frac{C_{\min,\mathrm{Q4W}}}{C_{\min,\mathrm{Q2W}}}=\frac{2r}{1+r} \tag{1}
$$

(Q2W, every 2 weeks; Q4W, every 4 weeks) and do not depend on the volume $V$ or body weight.

### Two-compartment model

Starting from the label's clearance of 12 mL/h (0.288 L/day) and central volume of 3.6 L ([1](#ref-1)), I added a peripheral volume $V_2$ and an intercompartmental clearance $Q$ to form a linear two-compartment model, and repeated 60-minute infusions to steady state. The abstract's population PK model is also a two-compartment model with linear clearance, but it reports no parameter values ([2](#ref-2)). I therefore set $Q$ from $V_2$ under the condition that the terminal rate constant equals $\ln 2/17$, and varied $V_2$ in steps of 0.1 L. A 17-day terminal half-life is possible only when $V_1+V_2$ is smaller than the ratio of clearance to the terminal rate constant (7.06 L), so with $V_1$ 3.6 L, $V_2$ can be at most 3.4 L. As $V_2$ approaches this limit, $Q$ grows and the model approaches the one-compartment model. I then also varied the central volume $V_1$ from 2 to 8 L in 0.1-L steps and searched for the $(V_1, V_2)$ pair closest to the two percentages in the abstract. Body weight was set to 70 kg. The ratios do not depend on weight, but absolute concentrations do.

To check the effect of between-patient variability, I generated 2,000 patients with log-normal clearance (coefficient of variation 84%) and central volume (20%) as stated in the label, and compared both the ratios of median concentrations between the regimens and the median of the individual percentage changes (random seed 20261206). $V_2$ and $Q$ were fixed at typical values. I calculated this for the model with $V_1$ 3.6 L and $V_2$ 1.8 L and for the selected model with $V_1$ 4.2 L and $V_2$ 1.5 L.

## Results

### A 17-day half-life is not enough

Inserting $k=0.0408$ per day into Equation (1), 2 mg/kg every 4 weeks gives a 27.8% higher $C_{\max}$ and a 27.8% lower $C_{\min}$. In a one-compartment model, the changes in peak and trough are equal in size and opposite in sign. The abstract's values, $+46.7\%$ for $C_{\max}$ and $-34.7\%$ for $C_{\min}$, are both larger than the one-compartment prediction and unequal in size (Figure 1).

![Concentration over 56 days at steady state. Left: one-compartment model. Right: two-compartment model. Each panel overlays 1 mg/kg every 2 weeks (solid) and 2 mg/kg every 4 weeks (dashed).](shared/mogamulizumab-q4w-peak-trough/figures/figure1.png)

Figure 1. Predicted serum mogamulizumab concentrations at steady state (70 kg). Left: one-compartment model (terminal half-life 17 days, volume 7.06 L). Right: two-compartment model ($V_1$ 4.2 L, $V_2$ 1.5 L, $Q$ 0.128 L/day, clearance 0.288 L/day). Solid: 1 mg/kg every 2 weeks. Dashed: 2 mg/kg every 4 weeks.

### The distribution phase fixed by the two percentages

With the label's $V_1=3.6$ L and $V_2$ varied, bringing the $C_{\min}$ change close to $-34.7\%$ ($-35.1\%$ at $V_2$ 1.8 L) gave a $C_{\max}$ change of $+53.4\%$. Moving the $C_{\max}$ change towards $+46.7\%$ ($V_2$ 3.4 L) returned the $C_{\min}$ change to $-27.8\%$. With $V_1=3.6$ L, no $V_2$ satisfied both percentages at once (solid line in Figure 2).

When $V_1$ was also varied, $V_1$ 4.2 L, $V_2$ 1.5 L and $Q$ 0.128 L/day gave $C_{\max}$ $+47.0\%$ and $C_{\min}$ $-34.3\%$, nearly reproducing both values in the abstract (dashed line in Figure 2). Under a linear model $C_{\mathrm{avg}}$ is identical by construction, so the abstract's $+0.2\%$ is not a fitting target. In this model the distribution half-life is 4.8 days, and the distribution phase accounts for 27% of the area under the concentration–time curve (AUC) after a single dose. $V_1$ of 4.2 L is 17% larger than the label's 3.6 L (coefficient of variation 20%).

![A plane with the change in Cmin on the horizontal axis and the change in Cmax on the vertical axis, showing two curves traced by varying V2 with V1 fixed at 3.6 L and 4.2 L, a star for the abstract's values and a square for the one-compartment model.](shared/mogamulizumab-q4w-peak-trough/figures/figure2.png)

Figure 2. Changes in $C_{\min}$ and $C_{\max}$ for 2 mg/kg every 4 weeks relative to 1 mg/kg every 2 weeks (steady state, typical patient). Each curve fixes $V_1$ and traces $V_2$ from 0.3 L to its upper limit (3.4 L for $V_1$ 3.6 L, 2.8 L for 4.2 L) while keeping the terminal half-life at 17 days. The end near the limit approaches the one-compartment model. Black dots mark $V_2$ of 1 and 2 L. Star: abstract. Square: one-compartment model.

### Comparison with values not used in the fit

In the model with $V_1$ 4.2 L, 1 mg/kg every 2 weeks gave steady-state $C_{\max}$ 27.5 µg/mL, $C_{\min}$ 10.9 µg/mL and $C_{\mathrm{avg}}$ 17.4 µg/mL. The label's geometric means are $C_{\max,ss}$ 32 µg/mL, $C_{\min,ss}$ 11 µg/mL and $\mathrm{AUC}_{ss}$ 5,577 µg·h/mL; dividing the AUC by 14 days (336 h) gives an average concentration of 16.6 µg/mL ([1](#ref-1)). Trough and average agree closely, and the peak is 14% lower. The label's peak-to-trough ratio (\(32/11 = 2.9\)) is matched better by the model with $V_1$ 3.6 L and $V_2$ 1.7 L (2.9); the model with $V_1$ 4.2 L gives 2.5.

The abstract also reports ratios for cycle 2 (the 4 weeks right after the weekly loading doses of cycle 1): $C_{\max}$ $+46.4\%$, $C_{\min}$ $-23.5\%$ and $C_{\mathrm{avg}}$ $+16.1\%$ ([2](#ref-2)). Calculating from the loading doses with the $V_1$ 4.2 L model gave $C_{\max}$ $+45.1\%$ and $C_{\min}$ $-22.6\%$, so the peak and trough values not used in the fit agreed well. $C_{\mathrm{avg}}$ was $+8.5\%$, about half the abstract's value. Against the label's accumulation ratio of 1.6, this model gives 1.8 for 1 mg/kg every 2 weeks, and the one-compartment model with a 17-day half-life gives 2.3 ([1](#ref-1)).

### With between-patient variability

Generating 2,000 patients with the $V_1$ 4.2 L and $V_2$ 1.5 L model, the medians of the individual changes were $+47.2\%$ for $C_{\max}$ and $-34.2\%$ for $C_{\min}$, almost the same as in the typical patient. Taking the ratio of the median concentrations of each regimen gave $+52.9\%$ for $C_{\max}$ and $-33.6\%$ for $C_{\min}$, a larger difference in $C_{\max}$. The model with $V_1$ 3.6 L and $V_2$ 1.8 L showed the same pattern: $+53.6\%$ for the individual median and $+58.8\%$ for the ratio of medians. The back-calculated $V_1$ and $V_2$ can change depending on which summary the abstract's percentages are.

## Discussion

The two percentages in the abstract depart from the one-compartment $\pm 27.8\%$. The departure is asymmetric, with the change in peak larger than the change in trough, which is characteristic of a two-compartment model with a distribution phase. For a few days after each dose the concentration falls quickly in the distribution phase, and afterwards it falls with the 17-day terminal half-life. With a distribution phase, the most recent dose contributes more to the peak concentration and the accumulation of earlier doses contributes less. Doubling the dose therefore shows up strongly in the peak, and the difference in $C_{\max}$ exceeds the one-compartment prediction. On the trough side, after the quick early fall the concentration descends the terminal phase for longer, so doubling the interval shows up strongly and the difference in $C_{\min}$ also grows.

Within this structure and the typical-patient assumption, fixing the terminal half-life narrowed the pairs of distribution parameters satisfying both percentages to one. In other words, the changes in $C_{\max}$ and $C_{\min}$ shown in the abstract cannot be predicted from the fact that a drug with a 17-day half-life had its interval doubled. They depend on the size (here 27% of the AUC) and speed (half-life 4.8 days) of the distribution phase. This result back-calculates PK parameters from the abstract's values; it does not reproduce the values used in the abstract's analysis. That $V_1$ came out 17% larger than in the label could be explained by any of the following: the typical values in the abstract's analysis differ from the label's summary values; the percentages are summary statistics of a simulated population rather than a typical patient; or my model ignores clearance that changes over time. Public information does not allow these to be distinguished.

How this difference matters clinically depends on which concentration metric is linked to efficacy and safety. The abstract's exposure–response analyses used cycle 2 $C_{\min}$ for response rate and progression-free survival, and cycle 2 $C_{\max}$ for adverse events ([2](#ref-2)). Exposure was positively related to response rate, and the predicted response rates for 1 mg/kg every 2 weeks versus 2 mg/kg every 4 weeks were 21.3% versus 18.3% in MF and 41.1% versus 36.3% in SS, with overlapping uncertainty intervals ([2](#ref-2)). The slightly lower response rate with every 4 weeks is consistent with a cycle 2 $C_{\min}$ that is 23.5% lower. At steady state the difference in $C_{\min}$ widens to 34.7%, so the difference evaluated with the cycle 2 metric is smaller than the trough difference after longer treatment. How much it widens is also set by the size of the distribution phase.

## Limitations

I used only summary values in the label and three percentages in the abstract. I did not use individual patient data, the abstract's model parameters or covariates (body weight, albumin, sex, race, hepatic function). Clearance was assumed to be linear and time-invariant. I used the cycle 2 values as a check, but could not reproduce the difference in $C_{\mathrm{avg}}$ (abstract $+16.1\%$, mine $+8.5\%$). The back-calculated $V_1$ and $V_2$ are one pair that explains the abstract's values; other structures (for example, clearance changing over time) could produce the same percentages.

## Conclusion

A one-compartment model with a 17-day terminal half-life predicts changes of $\pm 27.8\%$ in both steady-state $C_{\max}$ and $C_{\min}$ for 2 mg/kg every 4 weeks, and cannot explain the abstract's $+46.7\%$ and $-34.7\%$. The two percentages were reproduced almost simultaneously by a two-compartment model with a distribution phase ($V_1$ 4.2 L, $V_2$ 1.5 L, distribution half-life 4.8 days), with the average concentration unchanged. When comparing concentrations for a longer dosing interval, the size and speed of the distribution phase, not only the terminal half-life, set the difference in peaks and troughs.

## Data and code availability

All inputs are numbers from the cited sources and are written in the code. `model.py` compares the one- and two-compartment models (`results.json`), `joint.py` searches $V_1$ and $V_2$ jointly (`joint.json`), `population.py` and `check.py` check between-patient variability, cycle 2 and the accumulation ratio (`population.json`, `check.json`), and `figures.py` produces Figures 1 and 2. I used Python 3.12 with numpy, scipy and matplotlib. The random seed is 20261206. The code, results and run instructions are in the [companion archive](shared/mogamulizumab-q4w-peak-trough/mogamulizumab-q4w-peak-trough-companion.zip).

## References

1. <a id="ref-1"></a>Kyowa Kirin, Inc. (2026, February). *POTELIGEO (mogamulizumab-kpkc) injection, for intravenous use* [Package insert]. DailyMed. [https://dailymed.nlm.nih.gov/dailymed/drugInfo.cfm?setid=e53960ab-42a1-40d1-9c7d-eb013fe7f18f](https://dailymed.nlm.nih.gov/dailymed/drugInfo.cfm?setid=e53960ab-42a1-40d1-9c7d-eb013fe7f18f) [Cited 2026 Dec 6.]
2. <a id="ref-2"></a>Vuppugalla, R., Sepulveda, C., Patel, D., Aavani, P., Hruska, M. W., & Marsteller, D. (2026, December 14). *Population pharmacokinetics and exposure–response analyses to support an alternate mogamulizumab dosing regimen (2 mg/kg Q4W) in cutaneous T-cell lymphoma* [Abstract 5367; Conference presentation]. 2026 ASH Annual Meeting. [https://onlineprogram.hematology.org/paper-details.aspx?pid=690426](https://onlineprogram.hematology.org/paper-details.aspx?pid=690426) [Cited 2026 Dec 6.]

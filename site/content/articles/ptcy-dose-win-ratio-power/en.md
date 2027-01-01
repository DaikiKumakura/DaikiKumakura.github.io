## Introduction

NCT07972640 (BMT CTN 2503, PROGRESS V), first posted on ClinicalTrials.gov on December 3, 2026, is a phase 3 trial that randomizes patients aged 1 year or older undergoing myeloablative allogeneic hematopoietic cell transplantation (HCT) with peripheral blood stem cells from a 7/8 or 8/8 HLA-matched related or unrelated donor 1:1 to post-transplant cyclophosphamide (PTCy) for graft-versus-host disease (GVHD) prophylaxis at 25 mg/kg/day or 50 mg/kg/day (on Days +3 and +4, both with tacrolimus and mycophenolate mofetil) ([1](#ref-1)). The registry describes 50 mg/kg as the current standard and states that the trial evaluates whether 25 mg/kg is superior to it. Planned enrolment is 356 participants, with 306 in the main efficacy analysis.

The primary endpoint is a hierarchical composite analysed with a win ratio. The registry ranks the outcomes as "time to death, time to relapse, occurrence of grade 3-4 acute GVHD, occurrence of moderate/severe chronic GVHD, development of grade 3-4 cardiac toxicity, development of BMT CTN grade 2-3 infection, and time to neutrophil engraftment," assessed over 1 year ([1](#ref-1)). The win ratio pairs every patient in one arm with every patient in the other, compares each pair on the components in order, assigns a win or loss at the first component that differs, and divides the number of wins by the number of losses ([2](#ref-2)).

If dose reduction lessens toxicity, the difference should appear mainly in the lower-ranked components. Yet putting death at the top makes the win ratio read as if it prioritizes survival. I simulated the trial repeatedly under assumed event rates to address two questions. How large a difference can 306 (or 356) patients detect? How much of the win ratio reflects a difference in death, and how much is decided by lower-ranked components?

## Methods

### Assumed event rates

The component rates were not estimated from the literature; they are assumed scenarios for illustration. In the 50 mg/kg (control) arm, 1-year probabilities were death 20%, relapse 20%, grade 3–4 acute GVHD 5%, moderate/severe chronic GVHD 8%, grade 3–4 cardiac toxicity 10%, grade 2–3 infection 50%, median neutrophil engraftment 17 days (log-normal, SD of the log 0.20, rounded to whole days) and graft failure 2%. The 25 mg/kg arm followed six scenarios.

Table 1. Scenarios for the 25 mg/kg arm (unlisted components equal the control)

| Scenario | Changes in the 25 mg/kg arm |
| --- | --- |
| S0 null | none |
| S1 toxicity only | cardiac 10% → 5%, infection 50% → 40%, median engraftment 17 → 15 days |
| S2 mortality only | death 20% → 15% |
| S3 toxicity + mortality | S1 + death 20% → 15% |
| S4 toxicity + more GVHD | S1 + acute GVHD 5% → 8%, chronic GVHD 8% → 12% |
| S5 toxicity + more relapse | S1 + relapse 20% → 25% |

Times to death and relapse were drawn from exponential distributions whose 1-year cumulative incidence equals the assumed value; times beyond 1 year were treated as no event in the year. Components were generated independently, with no dropout or censoring.

### Win ratio and test

Within a pair, a later death (or 1-year survival) wins, likewise for relapse; for binary components the patient without the event wins; for engraftment the earlier time wins (graft failure loses); equal values pass to the next component, and a pair still equal on engraftment (rounded to whole days) is a tie. Pairs not decided by death consist of two 1-year survivors, so every lower component is observed. Binary components were generated independently of death and can occur in patients who die, but they are not used in pairs decided by death and so do not affect the results. The test was the normal approximation to the Finkelstein–Schoenfeld permutation test based on pooled-sample scores (two-sided 5%) ([3](#ref-3)). I generated 4,000 trials per scenario with 153 per arm (306 total) and 178 per arm (356 total) (random seed 20261206). The Monte Carlo standard error of power is at most 0.8 percentage points.

To decompose the win ratio, I tallied (wins − losses) as a proportion of all pairs (net benefit) by component and computed each component's share of the total. For comparison I also computed the win ratio based on death alone. In a sensitivity analysis, I changed the spread of engraftment time (SD of the log, common to both arms) to 0.10 and 0.30 for S1 and S3 with 306 patients, 4,000 trials each (random seed 20261207).

## Results

### Power

Under S0 (no difference), the median win ratio was 0.996 (2.5th–97.5th percentile 0.771–1.292) and 4.5% of trials were significant (5.4% with 356), so the test held its nominal level (Figure 1A). With 306 patients, power was 27% under S1, where only toxicity improves (median win ratio 1.19); 12% under S2, where only death falls by 5 percentage points (1.12); and 59% under S3, where both improve (1.34). S4, with better toxicity but more GVHD, gave 13%, and S5, with more relapse, gave 12%. Increasing to 356 patients raised power by only 0.8–4.6 percentage points; the largest gain was in S3, from 58.8% to 63.4%.

![Left: median and 2.5th–97.5th percentile of the win ratio in six scenarios for 306 (filled circles) and 356 (open squares) patients, with power at the right edge. Right: net benefit at 306 patients stacked by component.](shared/ptcy-dose-win-ratio-power/figures/figure1.png)

Figure 1. A: median (symbol) and 2.5th–97.5th percentile (line) of the win ratio (25 vs 50 mg/kg) over 4,000 simulated trials; numbers at right are two-sided 5% power. B: contribution of each component to the net benefit (wins − losses as a proportion of all pairs) at 306 patients (mean over 4,000 trials); red diamonds are totals. All event rates are assumed.

### Which component decides the pair

Under S0, 36% of pairs were decided by death, 23% by relapse, 3.9% by acute GVHD, 5.5% by chronic GVHD, 5.7% by cardiac toxicity, 13.0% by infection and 11.9% by engraftment; 1.0% remained tied. With 20% mortality, \(0.8 \times 0.8 = 64\%\) of pairs consist of two 1-year survivors, and all of them are decided by lower components.

Under S1, 50% of the net benefit of 0.088 came from engraftment, 31% from infection and 18% from cardiac toxicity (Figure 1B). Under S3, death contributed only 36%, and the remaining 64% came from cardiac toxicity, infection and engraftment. Under S4, the negative contributions of acute and chronic GVHD (−0.012 and −0.014) offset 15% and 18% of the summed positive contributions of 0.081, and under S5 the negative contribution of relapse (−0.032) offset 39% of the summed positive contributions of 0.083. The gains in engraftment, infection and cardiac toxicity still outweighed them, and the median win ratio was 1.11 in both.

### Dilution of the mortality difference

Under S2, the median death-only win ratio was 1.39, but the hierarchical win ratio was 1.12. Ninety-seven percent of the net benefit came from death, so the value does reflect the mortality difference. It moves toward 1 because the 64% of pairs not decided by death split almost evenly on the lower components, adding similar counts to both numerator and denominator.

## Discussion

Under these assumptions, a win ratio above 1 does not necessarily mean fewer deaths. The median win ratios of S1, S4 and S5 were 1.11–1.19, indistinguishable from S2 (1.12), which differs only in death, yet S4 and S5 have worse GVHD or relapse. It is true that a higher-ranked component takes priority within a pair, but which components drive the overall win ratio depends on how many pairs each component decides and how large the difference is. In a population with 20% mortality, two-thirds of pairs are not decided by death, and many are decided by the frequent infection component and by time to engraftment, which has a value for almost everyone. Engraftment 2 days earlier produced a net benefit similar to 5 percentage points lower mortality (engraftment 0.044 in S1 vs death 0.051 in S2).

None of the scenarios assumed here reached 80% power with 306 patients; even S3, with better mortality and toxicity, gave 59%. The event rates, effect sizes, independence of components and pairwise rules here may differ from those assumed at design, so these results cannot be read as an estimate of the trial's power. The registry reports neither the assumed effect size nor the power ([1](#ref-1)).

When the win ratio is significant, the component-level breakdown matters as much as the ratio itself. Pocock et al. also presented the win ratio together with the numbers of wins and losses for each component ([2](#ref-2)). Without such a breakdown, cases like S4 and S5, where the arm loses on higher components but the overall ratio exceeds 1 through wins on lower ones, cannot be recognized.

## Limitations

All event rates and effect sizes are assumptions, not estimates of the true difference between PTCy 25 and 50 mg/kg. Components were independent; dependence such as GVHD or infection increasing death was not modelled. Such dependence would change which pairs are decided by death and how large the lower-component differences are. The engraftment contribution depends strongly on the assumed spread of engraftment time. Lowering the SD of the log from 0.20 to 0.10 raised the engraftment net benefit in S1 from 0.044 to 0.079 and power at 306 patients from 26% (the baseline recomputed with the sensitivity seed) to 46% (S3, from 58% to 79%); raising it to 0.30 lowered the engraftment net benefit to 0.030 and power to 19% (S3, 50%). Engraftment days were rounded to whole days with equal days tied, but the actual rule (such as how the engraftment day is defined) cannot be confirmed. I assumed no dropout or censoring and complete 1-year follow-up. The registry gives the ordering and the assessment window, but not the details of the engraftment comparison, stratification, the test, or how event times are compared, so the pairwise rules here are assumptions. The reason for the difference between 356 and 306 patients (for example, a relation to the resistant potato starch substudy) cannot be confirmed from the registry.

## Conclusion

With the registry's hierarchy and assumed event rates, the probability that a 306-patient trial shows a significant win ratio was 27% for improved toxicity alone, 12% for a 5-percentage-point reduction in death alone, and 59% for both; 356 patients changed little. About one-third of pairs are decided by death and the rest by relapse, infection, engraftment and other components. A mortality-only difference was diluted from 1.39 to 1.12 in the hierarchical win ratio, and the win ratio could exceed 1 through lower-component gains even when GVHD or relapse worsened. Results of this trial need to be read with the component-level breakdown, not the win ratio alone.

## Data and code availability

The assumed inputs are written in the code. `winratio_sim.py` runs the simulation and writes `winratio_sim.json`; `figures.py` draws Figure 1. I used Python 3.12, numpy and matplotlib, with random seed 20261206 (20261207 for the sensitivity analysis, run with `winratio_sim.py --sens`, which writes `winratio_sens.json`). Code, results and run instructions are in the [companion archive](shared/ptcy-dose-win-ratio-power/ptcy-dose-win-ratio-power-companion.zip).

## References

1. <a id="ref-1"></a>Medical College of Wisconsin. (2026, December 3). *PTCy dose optimization after HLA-matched allogeneic HCT (BMT CTN 2503)* (ClinicalTrials.gov Identifier NCT07972640). ClinicalTrials.gov. https://clinicaltrials.gov/study/NCT07972640 (Version first posted 2026-12-03; accessed 2026-12-07 via API v2.)
2. <a id="ref-2"></a>Pocock, S. J., Ariti, C. A., Collier, T. J., & Wang, D. (2012). The win ratio: A new approach to the analysis of composite endpoints in clinical trials based on clinical priorities. *European Heart Journal*, *33*(2), 176–182. https://doi.org/10.1093/eurheartj/ehr352
3. <a id="ref-3"></a>Finkelstein, D. M., & Schoenfeld, D. A. (1999). Combining mortality and longitudinal measures in clinical trials. *Statistics in Medicine*, *18*(11), 1341–1354. https://doi.org/10.1002/(SICI)1097-0258(19990615)18:11<1341::AID-SIM129>3.0.CO;2-7

## Introduction

The first-in-human dose of a bispecific antibody that binds CD3 (a T-cell engager) is often set from the minimum anticipated biological effect level (MABEL). MABEL is a dose expected to produce a minimal biological effect in humans, determined from pharmacologic activity and receptor binding data in human cells ([1](#ref-1)). In the Federal Register of 24 June 2026, the US Food and Drug Administration (FDA) gave notice of the availability of a draft guidance on estimating MABEL with quantitative systems pharmacology (QSP) models (Docket No. FDA-2026-D-6539; comments by 24 July 2026) ([1](#ref-1)). The notice states that "a model-based approach that considers all available data (e.g., in vitro, in vivo, disease progression, clinical experience from compounds with both similar structure and similar mechanism of action, and in silico) may be more appropriate to estimate a starting dose in the FIH trial" ([1](#ref-1)).

A MABEL calculation rests on many assumptions that are either not measurable or are fixed by the assay design. Zhou et al. developed a modified MABEL approach that integrates target biology, indication, toxicology, in vitro and in vivo pharmacological evaluations and translational PK/PD modelling, and, as one element of it, used an optimized effector-to-target (E:T) cell ratio that better reflects the tumour microenvironment in place of the high E:T ratios typically used in the traditional approach ([2](#ref-2)). For a half-life extended T-cell engager for gastric cancer, this integrated approach enabled a 10-fold higher starting dose and saved at least two dose-escalation cohorts before reaching the projected efficacious dose ([2](#ref-2)). The abstract gives neither the E:T ratio used nor the escalation increments.

[A separate note on the choice of E:T ratio](mabel-effector-target-ratio-en.html) showed, with the same model, that the cytotoxicity concentration giving 20% effect (\(\mathrm{EC}_{20}\)) is nearly inversely proportional to the E:T ratio, moving about 10-fold from 10:1 to 1:1, and that 10-fold corresponds, as a continuous quantity, to 3.3 cohorts of doubling and 2.0 of half-log escalation. This note adds two things. One is the fold change in starting dose when assumptions other than the E:T ratio (the dissociation constants \(K_D\) for CD3 and the target antigen, the receptor copies per cell and the enhancement of binding at the cell contact) are changed one at a time. The other is the conversion of those fold changes into the integer cohort counts of an actual escalation, compared across doubling, half-log and modified Fibonacci schemes.

## Methods

### Equilibrium ternary-complex model

The model is the same as in the separate note. Per mL of assay there are $n_T$ target cells and $n_E = (\mathrm{E{:}T})\,n_T$ T cells, with $R_T$ antigen molecules per target cell and $R_E$ CD3 molecules per T cell. Drug $D$ binds target antigen $T$ with dissociation constant $K_{dT}$ and CD3 $E$ with $K_{dE}$; the enhancement of the second arm's binding at the cell-cell interface is lumped into a factor $\alpha$. At equilibrium

$$
[DTE]=\frac{\alpha[D][T][E]}{K_{dT}K_{dE}}
$$

and the free concentrations were solved numerically from the mass balances of drug, antigen and CD3. The fraction of target cells killed was $x_T/(x_T+500)$ from the number of ternary complexes per target cell $x_T$, and the fraction of T-cell activation was $x_E/(x_E+3.4)$ from the number per T cell $x_E$. The value 3.4 is the middle of the per-T-cell ternary-complex count for half-maximal activation (2.12–4.6) estimated by Yuan et al. with an in vitro QSP model ([3](#ref-3)). For each readout, the \(\mathrm{EC}_{20}\) was the lowest concentration at which the readout reached 20% on the rising limb.

### Base values and ranges

The base values were $5\times10^5$ target cells/mL, E:T ratio 10:1, $R_T$ 20,000, $R_E$ 50,000, $K_{dT}$ 1 nM, $K_{dE}$ 16 nM and $\alpha$ 100. The 10:1 E:T ratio is an assumption standing for the high ratio of the traditional approach described by Zhou et al. Each assumption was changed, one at a time, to two values (called the first and second value):

- E:T ratio: 1:1 and 1:10 (a revision to a lower E:T ratio; values assumed)
- $K_{dE}$: 683 nM and 4 nM. 683 nM and 16 nM are the CD3 KDs of the two CD3×5T4 antibodies used by Yuan et al. ([3](#ref-3)); 4 nM is an assumed value 4-fold tighter than the base
- $K_{dT}$: 10 nM and 0.1 nM (assumed)
- $R_T$: 9,447 and 61,686, the range of 5T4 expression across the 14 cell lines of Yuan et al. ([3](#ref-3))
- $R_E$: 20,000 and 100,000 (assumed)
- $\alpha$: 10 and 1,000 (assumed)

### From a fold change in starting dose to cohorts

The starting dose was assumed proportional to the in vitro \(\mathrm{EC}_{20}\), so the fold change in \(\mathrm{EC}_{20}\), $r$, was taken as the fold change in the starting dose. Escalation was assumed to continue until a target dose (the projected efficacious dose) of $M$ times the starting dose, and the number of cohorts, including the starting cohort, needed to reach or exceed the target dose was counted. Three increment schemes were used:

- Doubling: 2-fold every step
- Half-log: $10^{0.5}\approx3.16$-fold every step
- Modified Fibonacci: 2, 1.67, 1.5 and 1.4-fold, then 1.33-fold thereafter

The cohorts saved by raising the starting dose $r$-fold were the cohorts needed to go from the original starting dose to $M$-fold minus those needed to go from the new starting dose to $M/r$-fold. From the new starting dose the increment sequence restarts from its beginning (from 2-fold for modified Fibonacci). Because modified Fibonacci increments change from step to step, a second count was made that keeps the original dose grid (1, 2, 3.34, 5.01, 7.01, 9.33, 12.4-fold, ...) and starts at the first grid dose of at least $r$-fold. For doubling and half-log the increments are constant, so the two counts coincide. Because $M$ is not a measured value, it was varied from 10 to about 3,200, and set to 100 in Table 1.

## Results

### Which assumptions move the starting dose

At the base values the \(\mathrm{EC}_{20}\) was 0.0026 nM for cytotoxicity and 0.00018 nM for T-cell activation. Figure 1 shows the fold change in the cytotoxicity \(\mathrm{EC}_{20}\) when each assumption was changed.

![Horizontal bars on a log axis showing the fold change from base in the cytotoxicity EC20 for six assumptions. The bars for the E:T ratio and the CD3 KD are longest.](shared/mabel-start-dose-cohorts/figures/figure1.png)

Figure 1. Fold change from base (log axis) in the cytotoxicity \(\mathrm{EC}_{20}\), to which the starting dose is assumed proportional, when each assumption is changed alone. The base value is in parentheses on each row; the value after the arrow is the first value (solid bar) and the value after the vertical bar is the second value (hatched). Triangles show the fold change in the T-cell activation \(\mathrm{EC}_{20}\) at the first value. Dotted lines mark 2-fold and 10-fold.

The E:T ratio moved the \(\mathrm{EC}_{20}\) most: 9.7-fold from 10:1 to 1:1 and 131-fold to 1:10. Next was the CD3 \(K_D\): 44-fold from 16 nM to 683 nM and 0.30-fold at 4 nM. $\alpha$ (9.9-fold at 10, 0.14-fold at 1,000) and the target \(K_D\) (9.5-fold at 10 nM, 0.15-fold at 0.1 nM) each moved it by about 1.8 orders of magnitude over the assumed 100-fold range. The receptor copies per cell moved it by less than one order of magnitude, both for antigen over the published range (2.1-fold at 9,447, 0.36-fold at 61,686) and for the assumed CD3 copies (2.4-fold at 20,000, 0.53-fold at 100,000).

The T-cell activation \(\mathrm{EC}_{20}\) moved by nearly the same fold as cytotoxicity for every assumption except the E:T ratio (for example 40-fold at a CD3 \(K_D\) of 683 nM). At E:T ratios of 1:1 and 1:10 the activation \(\mathrm{EC}_{20}\) was 0.94-fold in both cases, hardly moving. Lowering the E:T ratio raises the starting dose only when the MABEL rests on a readout set on the target-cell side, such as cytotoxicity.

### The same fold change gives different cohort counts by scheme

With a 10-fold higher starting dose, the cohorts saved over target-dose multiples $M$ of 10 to about 3,200 were always 2 for half-log escalation and 3 or 4 for doubling (Figure 2). For modified Fibonacci the value depended on the counting rule: 5 to 9 when the increments restart from 2-fold at the new starting dose (8 or 9 at $M$ above about 52), and 6 regardless of $M$ when the original dose grid is kept. Restarting the increments brings a large step back right after the new starting dose, which makes more cohorts appear saved. Under either rule, because modified Fibonacci increments shrink to 1.33-fold in later steps, the same 10-fold change is worth more cohorts than under half-log or doubling.

![Step plot with the target-dose multiple on the horizontal axis and the cohorts saved by a 10-fold higher start on the vertical axis. Half-log is constant at 2, doubling alternates between 3 and 4, and modified Fibonacci ranges from 5 to 9.](shared/mabel-start-dose-cohorts/figures/figure2.png)

Figure 2. Cohorts saved by a 10-fold higher starting dose against the target-dose multiple $M$ (ratio to the original starting dose, log axis). Solid blue line, doubling; dashed grey line, half-log; dash-dotted red line, modified Fibonacci with increments restarted; dotted red line, modified Fibonacci with the original dose grid kept.

Table 1 converts each fold change in Figure 1 into cohorts at $M=100$: cohorts saved when the starting dose rises and cohorts added when it falls. The continuous doubling equivalent ($\log_2$ of the fold change) is shown alongside.

Table 1. Fold change in the cytotoxicity \(\mathrm{EC}_{20}\) by assumption and the change in cohort count at a target dose of $M=100$

| Assumption | Value | Fold change in \(\mathrm{EC}_{20}\) | \(\log_2\) (fold change) | Doubling | Half-log | Modified Fibonacci (restarted) | Modified Fibonacci (grid kept) |
| --- | --- | --- | --- | --- | --- | --- | --- |
| E:T ratio | 1:1 | 9.7 | 3.3 | −3 | −1 | −8 | −6 |
| E:T ratio | 1:10 (a) | 131 | 7.0 | −7 | −4 | −14 | −14 |
| CD3 \(K_D\) | 683 nM | 44 | 5.5 | −5 | −3 | −12 | −11 |
| CD3 \(K_D\) | 4 nM | 0.30 | −1.8 | +2 | +2 | +4 | +4 |
| Target \(K_D\) | 10 nM | 9.5 | 3.3 | −3 | −1 | −8 | −6 |
| Target \(K_D\) | 0.1 nM | 0.15 | −2.7 | +3 | +2 | +6 | +6 |
| Antigen/cell | 9,447 | 2.1 | 1.1 | −1 | 0 | −3 | −2 |
| Antigen/cell | 61,686 | 0.36 | −1.5 | +2 | +1 | +3 | +3 |
| CD3/T cell | 20,000 | 2.4 | 1.3 | −1 | 0 | −3 | −2 |
| CD3/T cell | 100,000 | 0.53 | −0.9 | +1 | +1 | +2 | +2 |
| Alpha | 10 | 9.9 | 3.3 | −3 | −1 | −8 | −6 |
| Alpha | 1,000 | 0.14 | −2.9 | +3 | +2 | +7 | +7 |

Note: base values were E:T ratio 10:1, CD3 \(K_D\) 16 nM, target \(K_D\) 1 nM, 20,000 antigens/cell, 50,000 CD3/T cell and alpha 100. Negative values are cohorts saved and positive values cohorts added. Modified Fibonacci (restarted) restarts the increments at the new starting dose; (grid kept) keeps the original dose grid. For rows where the starting dose falls, the cohorts added to reach the original target dose with increments starting at the new starting dose were counted (the two counts coincide). In the E:T 1:10 row (a), the 131-fold change exceeds $M=100$, so the new starting dose is above the target dose; the values there mean that all escalation cohorts up to the target dose become unnecessary, which differs in meaning from the other rows.

Because cohorts are counted as integers, a fold change just short of a step changes the count. The 9.7-fold change for an E:T ratio of 1:1 is about two half-log steps as a continuous quantity ($\log_{10}9.7\times2=1.97$), but counted in integers it saves one cohort.

### Comparison with Zhou et al.

The check that a roughly 10-fold lower E:T ratio gives about 10-fold was made in the [separate note](mabel-effector-target-ratio-en.html), so only integer cohort counts are discussed here. A 10-fold change saves at least 2 cohorts under every scheme here (2 for half-log, 3 or 4 for doubling, 5 to 9 or 6 for modified Fibonacci), so the lower bound "at least two cohorts" ([2](#ref-2)) is met by all of them, and the statement cannot distinguish between the schemes. The continuous value of the separate note (2.0 half-log steps) and the integer count here ([2](#ref-2)) agree at exactly 10-fold, but a change just short of it, such as the 9.7-fold for an E:T ratio of 1:1, counts as one cohort.

## Discussion

Within the ranges used here, four assumptions could move the starting dose by an order of magnitude: the E:T ratio, the CD3 \(K_D\), $\alpha$ and the target \(K_D\). The E:T ratio is chosen in the assay design, and the CD3 \(K_D\) is measured but can differ more than 40-fold between molecules. The ranges for $\alpha$ and the target \(K_D\) are assumptions, and the length of their bars in Figure 1 is set by those ranges. The receptor copies per cell did not reach one order of magnitude even over the published 5T4 range. The ternary-complex count depends roughly on the product of total antigen and total CD3, so antigen copies varied over a 6.5-fold range move the \(\mathrm{EC}_{20}\) less than the assumptions varied 10-fold or more.

Comparing sensitivities in cohorts makes the escalation scheme decisive. The same 10-fold change was worth 2 cohorts under half-log escalation and, under modified Fibonacci, up to 9 with the increments restarted or 6 with the original grid kept. Under modified Fibonacci the value changes with the counting rule even within one scheme. Stating the value of a revised starting dose in cohorts is not comparable unless the fold change, the escalation scheme and its counting rule, and the position of the target dose are given together. The fold change itself, or its continuous $\log_2$, does not depend on the scheme.

The FDA notice outlines a framework for estimating MABEL with QSP models that consider the available data from in vitro to clinical ([1](#ref-1)). The present calculation shows that, within such a model, the E:T ratio, the CD3 \(K_D\) and the choice of readout on which the MABEL rests can move the starting dose by an order of magnitude or more. Lowering the E:T ratio raised the starting dose only with cytotoxicity as the readout; with T-cell activation, the starting dose hardly changed when the E:T ratio was lowered.

## Limitations

The model is an equilibrium in vitro calculation without time course, target-cell depletion, T-cell proliferation or non-specific binding. Antigen and CD3 were treated as uniform concentrations, and binding at the interface was lumped into one factor $\alpha$. Sensitivity was examined one assumption at a time, so interactions between assumptions (for example, the weaker E:T effect in combinations with high affinities where antigen saturates; see the 162-combination calculation in the [separate note](mabel-effector-target-ratio-en.html)) are not in Table 1. The assumption that the starting dose is proportional to the \(\mathrm{EC}_{20}\) omits the conversion from in vitro concentration to a human dose (handling of distribution volume or plasma volume). The cohort counts follow a rule of advancing one step per cohort and do not cover accelerated titration, intra-patient escalation, step-up dosing or Bayesian dose finding. The target-dose multiple $M$ is not a measured value. The FDA draft guidance was checked through the text of the Federal Register notice; the guidance document itself was not read. The results of Zhou et al. and Yuan et al. are limited to what was checked in their abstracts (the values 2.12–4.6, 9,447–61,686, 14 cell lines and CD3 KDs of 16 and 683 nM of Yuan et al. all appear in the abstract).

## Conclusion

Changing assumptions one at a time in an equilibrium ternary-complex model, the starting dose, assumed proportional to the cytotoxicity \(\mathrm{EC}_{20}\), moved 9.7-fold for an E:T ratio of 10:1 to 1:1, 131-fold to 1:10 and 44-fold for a CD3 \(K_D\) of 16 nM to 683 nM, while the receptor copies per cell moved it by less than one order of magnitude even over the published range. When the target dose is 10 to about 3,200 times the starting dose, a 10-fold change in the starting dose corresponds to 2 cohorts under half-log escalation and 3 or 4 under doubling, and under modified Fibonacci to 5 to 9 (increments restarted) or 6 (original dose grid kept) depending on the counting rule. The lower bound in the "10-fold, at least two cohorts" of Zhou et al. is met under every scheme, so that statement cannot identify the escalation scheme.

## Data and code availability

All inputs are written in the code, with literature values and assumptions distinguished in comments. `model.py` computes the equilibrium model, the EC20s, the fold changes by assumption and the cohort counts and writes `results.json`; `figures.py` draws Figures 1 and 2. Python 3.12.4, numpy 2.2.6, scipy 1.14.0 and matplotlib 3.9.1 were used. No random numbers are drawn (seed 20261206 is set by convention). The code, results and run instructions are in the [companion archive](shared/mabel-start-dose-cohorts/mabel-start-dose-cohorts-companion.zip).

## References

1. <a id="ref-1"></a>U.S. Food and Drug Administration. (2026, June 24). Quantitative systems pharmacology (QSP)-based dose selection for minimum anticipated biological effect level (MABEL) in first-in-human (FIH) trials; draft guidance for industry; availability. *Federal Register*, *91*(120), 38004–38006. https://www.govinfo.gov/content/pkg/FR-2026-06-24/pdf/2026-12619.pdf (Docket No. FDA-2026-D-6539; FR Doc. 2026-12619; notice of availability; text checked December 8, 2026)
2. <a id="ref-2"></a>Zhou, D., Kischel, R., Stienen, S., Townsley, D., Sternjak, A., Lutteropp, M., Bailis, J., Friedrich, M., Rattel, B., Mehta, K., & Upreti, V. V. (2025). An innovative approach to optimize first-in-human minimal anticipated biological effect level based starting dose in oncology trials for bispecific T-cell engagers: Experience from a solid tumor bispecific T-cell engager. *Clinical Pharmacology & Therapeutics*, *117*(1), 225–231. https://doi.org/10.1002/cpt.3431 (published online September 16, 2024; abstract checked)
3. <a id="ref-3"></a>Yuan, X., Thalhauser, C., Afzal, N., Kemper, K., An, G., & Li, T. (2026). An in vitro quantitative systems pharmacology platform for characterizing CD3-bispecific antibody-mediated T-cell activation and tumor cell cytotoxicity. *The AAPS Journal*, *28*(5), Article 123. https://doi.org/10.1208/s12248-026-01259-2 (abstract checked December 8, 2026)

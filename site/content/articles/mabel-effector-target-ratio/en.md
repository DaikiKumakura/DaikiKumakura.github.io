## Introduction

The first-in-human dose of a bispecific antibody that binds CD3, part of the T-cell receptor complex (a T-cell engager), is often set not from the no-observed-adverse-effect level (NOAEL) in toxicology studies but from the minimum anticipated biological effect level (MABEL). MABEL is a dose expected to produce a minimal biological effect in humans and is determined from pharmacological activity and receptor binding data in human cells ([1](#ref-1)). In June 2026 the US Food and Drug Administration (FDA) announced a draft guidance on estimating MABEL with quantitative systems pharmacology (QSP) models ([1](#ref-1)).

Saber et al. reviewed 17 CD3 bispecific constructs submitted to the FDA and reported that first-in-human doses based on receptor occupancy or toxicology studies were close to or above the maximum tolerated doses and were therefore unacceptable, whereas doses giving 10–30% of pharmacological activity were acceptable ([2](#ref-2)). Pharmacological activity is usually measured in an in vitro cytotoxicity assay that mixes target cells and T cells. In this assay the experimenter chooses the ratio of effector to target cell numbers (E:T ratio). Zhou et al. reported that recalculating MABEL with an E:T ratio closer to the tumour microenvironment allowed a 10-fold higher starting dose and saved at least two dose-escalation cohorts for a half-life-extended T-cell engager ([3](#ref-3)). The abstract does not give the E:T values used.

How much does changing the E:T ratio move MABEL? And how does that size depend on the drug's affinities and the number of receptors per cell? I calculated how the lowest in vitro concentration giving a 20% effect (\(\mathrm{EC}_{20}\)) depends on the E:T ratio with an equilibrium model of the ternary complex (target, drug and CD3).

## Methods

### Equilibrium model of the ternary complex

Suppose a well contains $n_T$ target cells and $n_E = (\mathrm{E{:}T})\,n_T$ T cells per mL, with $R_T$ antigen molecules per target cell and $R_E$ CD3 molecules per T cell. The drug $D$ binds target antigen $T$ with dissociation constant $K_{dT}$ and CD3 $E$ with $K_{dE}$. Because binding of the second arm is favoured at the interface between cells, its dissociation constant was set to $1/\alpha$ times that for binding alone. At equilibrium

$$
[DT]=\frac{[D][T]}{K_{dT}},\quad [DE]=\frac{[D][E]}{K_{dE}},\quad [DTE]=\frac{\alpha[D][T][E]}{K_{dT}K_{dE}} \tag{1}
$$

and the free concentrations were solved numerically from the mass balances of drug, antigen and CD3. Membrane antigen and CD3 were treated as concentrations uniformly distributed in the well. The ternary-complex model follows the same idea as the target-mediated drug disposition model for bispecific antibodies of Schropp et al. ([4](#ref-4)); I use only its equilibrium part.

### Readouts

I compared two readouts.

- Cytotoxicity: from the number of ternary complexes per target cell $x_T$, the fraction killed is $x_T/(x_T+500)$.
- T-cell activation: from the number of ternary complexes per T cell $x_E$, the fraction activated is $x_E/(x_E+3.4)$. The value 3.4 is the middle of the number of ternary complexes per T cell needed for half-maximal activation (2.12–4.6) estimated by Yuan et al. with an in vitro QSP model ([5](#ref-5)).

The basis for MABEL was the \(\mathrm{EC}_{20}\) of each readout. Because concentration–response curves can be bell-shaped, falling at high concentrations, I searched $10^{-9}$ to $10^{4}$ nM in log steps of 0.25 and took the first concentration reaching 20% on the rising limb. If 20% was not reached within this range, \(\mathrm{EC}_{20}\) was treated as undefined.

### Parameters

Base values were $5\times10^5$ target cells/mL ($10^5$ cells in 0.2 mL), $R_T$ 20,000, $R_E$ 50,000, $K_{dT}$ 1 nM, $K_{dE}$ 16 nM and $\alpha$ 100. $R_T$ lies within the expression of 5T4 in 14 cell lines reported by Yuan et al. (9,447–61,686 molecules per cell), and $K_{dE}$ was taken from the CD3 dissociation constants in the same report (16 and 683 nM) ([5](#ref-5)). $R_E$, $K_{dT}$, $\alpha$ and the cytotoxicity threshold of 500 are assumptions of this note. In the sensitivity analysis I calculated the \(\mathrm{EC}_{20}\) at E:T 1:1 divided by the \(\mathrm{EC}_{20}\) at E:T 10:1 for all 162 combinations of $R_T$ (10,000, 20,000, 60,000), $R_E$ (20,000, 50,000, 100,000), $K_{dT}$ (0.1, 1, 10 nM), $K_{dE}$ (16, 683 nM) and $\alpha$ (10, 100, 1,000). I also calculated the cytotoxicity threshold at 100 and 2,000 in addition to the base value of 500.

The number of escalation cohorts saved was $\log r/\log s$, where $r$ is the factor on the starting dose and $s$ the escalation step.

## Results

### The cytotoxicity \(\mathrm{EC}_{20}\) is nearly inversely proportional to the E:T ratio

With base values, the cytotoxicity \(\mathrm{EC}_{20}\) was 0.0026 nM at E:T 10:1, 0.026 nM at 1:1 and 0.34 nM at 1:10 (Figure 1). The 10-fold change from 10:1 to 1:1 increased \(\mathrm{EC}_{20}\) 9.7-fold, close to a line of slope −1. The lower the E:T ratio (the fewer T cells), the larger the \(\mathrm{EC}_{20}\) and therefore MABEL. At 1:10 the maximum fraction killed was only 38%.

The T-cell activation \(\mathrm{EC}_{20}\) was nearly constant across E:T ratios (0.00017–0.00018 nM), about one fifteenth of the cytotoxicity \(\mathrm{EC}_{20}\) at 10:1. This 15-fold gap is set by the assumed cytotoxicity threshold: it became 2.9-fold with a threshold of 100 and 61-fold with 2,000. The cytotoxicity \(\mathrm{EC}_{20}\) ratio from E:T 10:1 to 1:1, by contrast, was 9.5 with a threshold of 100 and 10.5 with 2,000, hardly depending on the threshold.

![Log–log plot of EC20 against E:T ratio. The cytotoxicity EC20 falls along a reference line of slope −1, while the T-cell activation EC20 is almost flat.](shared/mabel-effector-target-ratio/figures/figure1.png)

Figure 1. \(\mathrm{EC}_{20}\) against E:T ratio with base values (log–log). Circles and solid line: cytotoxicity (set by ternary complexes per target cell). Squares and dashed line: T-cell activation (set by ternary complexes per T cell). Dotted line: slope −1 through the cytotoxicity \(\mathrm{EC}_{20}\) at E:T 1:1.

The cytotoxicity \(\mathrm{EC}_{20}\) is inversely proportional to the E:T ratio because, at low drug concentrations where most CD3 is unoccupied, $[DTE]$ in Equation (1) is proportional to the number of T cells (total CD3). The number of ternary complexes per target cell is then proportional to the E:T ratio, and the concentration reaching a given number is inversely proportional to it. The number per T cell is divided by the number of T cells and does not depend on the E:T ratio. This proportionality follows directly from my assumption that antigen and CD3 are uniform concentrations.

### Changing the parameters

In 48 of the 162 combinations, cytotoxicity did not reach 20% at E:T 1:1 or 10:1 and \(\mathrm{EC}_{20}\) was undefined. Most of these were weak-binding combinations with $\alpha$ of 10 (32 combinations) or $K_{dE}$ of 683 nM (43 combinations). In the remaining 114, the \(\mathrm{EC}_{20}\) at E:T 1:1 divided by that at 10:1 had a median of 10.1, an interquartile range of 8.8–11.9 and a range of 1.5–70 (Figure 2). All 10 combinations with a ratio below 5 had $K_{dE}$ 16 nM, 9 had $K_{dT}$ 0.1 nM and 8 had $\alpha$ 1,000: cases in which both arms bind tightly and target antigen saturates easily. The 7 combinations with a ratio above 20 reached a maximum fraction killed of only 21–28% at E:T 1:1, barely above 20%. In these cases the \(\mathrm{EC}_{20}\) at 1:1 is set near the plateau of the concentration–response curve and comes out large.

The same ratio for the T-cell activation \(\mathrm{EC}_{20}\) had a median of 0.98 and a range of 0.15–1.00. With activation as the readout, lowering the E:T ratio hardly raised MABEL and in some cases lowered it.

![Dot plot of 114 parameter sets sorted by the size of the ratio. Most lie around the 10-fold dashed line, falling to 1.5 at the left end and rising to 70 at the right end.](shared/mabel-effector-target-ratio/figures/figure2.png)

Figure 2. Cytotoxicity \(\mathrm{EC}_{20}\) at E:T 1:1 divided by that at 10:1 (log axis). The 114 parameter sets with a defined \(\mathrm{EC}_{20}\) are sorted from smallest to largest ratio. Symbols show the target-arm dissociation constant $K_{dT}$. Dashed line: the ratio of the E:T values (10-fold).

### Conversion to starting dose and cohorts

A 10-fold higher \(\mathrm{EC}_{20}\) gives a 10-fold higher MABEL-based starting dose. With escalation steps of 2-fold, 3-fold and half-log (about 3.16-fold), this saves 3.3, 2.1 and 2.0 cohorts. The "10-fold, at least two cohorts" of Zhou et al. ([3](#ref-3)) matches in size my calculation for lowering the E:T ratio about 10-fold.

## Discussion

In my model, MABEL derived from a cytotoxicity assay was nearly inversely proportional to the E:T ratio under most conditions. The choice of E:T ratio translates directly into the factor on the starting dose. An assay at E:T 10:1 gives a low (conservative) MABEL, and one at 1:1 gives about 10 times more. The 10-fold increase of Zhou et al. matches in size a roughly 10-fold lower E:T ratio. Their approach, however, also integrated toxicology, in vivo pharmacology and PK/PD modelling, and the abstract does not allow the contribution of the E:T ratio alone to be separated. Which E:T ratio represents a patient's tumour or blood cannot be decided by in vitro calculation.

The choice of readout also matters greatly. The activation readout, set by ternary complexes per T cell, hardly depended on the E:T ratio. Its gap to the cytotoxicity \(\mathrm{EC}_{20}\) moved from 3 to 61-fold with the assumed threshold, but activation reached 20% at a lower concentration regardless of the threshold. In my model, an activation-based MABEL does not rise when the E:T ratio is lowered. Cytotoxicity is a target-cell readout, achieved with less drug the more T cells there are. Raising MABEL by changing the E:T ratio cannot be separated from deciding which response counts as the "minimal biological effect".

The FDA draft guidance calls for estimating MABEL with QSP models that integrate in vitro, in vivo and clinical data ([1](#ref-1)). My calculation shows that within such a model, the E:T ratio and the readout can be among the largest assumptions. With base values, changing the E:T ratio 10-fold or switching the readout alone changed \(\mathrm{EC}_{20}\) by an order of magnitude. The "10–30% of pharmacological activity" that Saber et al. found acceptable ([2](#ref-2)) can also point to quite different doses, depending on which readout at which E:T ratio it refers to.

## Limitations

My model is an in vitro equilibrium calculation and does not include time courses, depletion of target cells by killing, T-cell proliferation or nonspecific binding of the drug. Antigen and CD3 were treated as uniform concentrations in the well, and binding at the cell–cell interface was lumped into a single factor $\alpha$. The main result, that the cytotoxicity \(\mathrm{EC}_{20}\) is inversely proportional to the E:T ratio, follows from this assumption and could be weaker in models that represent cell–cell encounters or receptor density per cell explicitly. CD3 copies, the target-arm dissociation constant, $\alpha$ and the cytotoxicity threshold are assumptions rather than measurements from the literature, and behaviour outside the ranges in the sensitivity analysis was not checked. I did not address the conversion of in vitro concentrations to a human starting dose (for example, dividing by plasma volume) or measured E:T ratios in tumours. For the FDA draft guidance I checked only the text of the notice and could not read the guidance document itself. The results of Zhou et al. and Saber et al. are limited to what I checked in their abstracts.

## Conclusion

In an equilibrium model of the ternary complex, the \(\mathrm{EC}_{20}\) from a cytotoxicity assay was nearly inversely proportional to the E:T ratio; changing the E:T ratio from 10:1 to 1:1 raised it by a median of 10.1-fold (interquartile range 8.8–11.9-fold) across 114 parameter sets. This corresponds to about two cohorts of half-log escalation. Combinations with a factor below 5 were concentrated where both arms bind tightly and target antigen saturates easily. The activation \(\mathrm{EC}_{20}\), set by ternary complexes per T cell, hardly depended on the E:T ratio. Raising MABEL through the E:T ratio is a decision about which E:T ratio and which readout represent the minimal biological effect.

## Data and code availability

All inputs are written in the code, with literature values and assumptions distinguished in comments. `model.py` computes the equilibrium model, \(\mathrm{EC}_{20}\) and sensitivity analysis and writes `results.json`; `sens.py` writes the sensitivity to the cytotoxicity threshold and the plateau values to `sens.json`; `figures.py` produces Figures 1 and 2. I used Python 3.12 with numpy, scipy, pandas and matplotlib. No random numbers are used. The code, results and run instructions are in the [companion archive](shared/mabel-effector-target-ratio/mabel-effector-target-ratio-companion.zip).

## References

1. <a id="ref-1"></a>Food and Drug Administration. (2026, June 24). Quantitative Systems Pharmacology (QSP)-based dose selection for Minimum Anticipated Biological Effect Level (MABEL) in first-in-human (FIH) trials; draft guidance for industry; availability. *Federal Register*, *91*(120), 38004–38006. [https://www.govinfo.gov/content/pkg/FR-2026-06-24/pdf/2026-12619.pdf](https://www.govinfo.gov/content/pkg/FR-2026-06-24/pdf/2026-12619.pdf) [Docket No. FDA-2026-D-6539; cited 2026 Dec 6.]
2. <a id="ref-2"></a>Saber, H., Del Valle, P., Ricks, T. K., & Leighton, J. K. (2017). An FDA oncology analysis of CD3 bispecific constructs and first-in-human dose selection. *Regulatory Toxicology and Pharmacology*, *90*, 144–152. [https://doi.org/10.1016/j.yrtph.2017.09.001](https://doi.org/10.1016/j.yrtph.2017.09.001)
3. <a id="ref-3"></a>Zhou, D., Kischel, R., Stienen, S., Townsley, D., Sternjak, A., Lutteropp, M., Bailis, J., Friedrich, M., Rattel, B., Mehta, K., & Upreti, V. V. (2025). An innovative approach to optimize first-in-human minimal anticipated biological effect level based starting dose in oncology trials for bispecific T-cell engagers: Experience from A solid tumor bispecific T‐Cell engager. *Clinical Pharmacology & Therapeutics*, *117*(1), 225–231. [https://doi.org/10.1002/cpt.3431](https://doi.org/10.1002/cpt.3431)
4. <a id="ref-4"></a>Schropp, J., Khot, A., Shah, D. K., & Koch, G. (2019). Target‐Mediated drug disposition model for bispecific antibodies: Properties, approximation, and optimal dosing strategy. *CPT: Pharmacometrics & Systems Pharmacology*, *8*(3), 177–187. [https://doi.org/10.1002/psp4.12369](https://doi.org/10.1002/psp4.12369)
5. <a id="ref-5"></a>Yuan, X., Thalhauser, C., Afzal, N., Kemper, K., An, G., & Li, T. (2026). An in vitro quantitative systems pharmacology platform for characterizing CD3-bispecific antibody-mediated T-cell activation and tumor cell cytotoxicity. *The AAPS Journal*, *28*(5), Article 123. [https://doi.org/10.1208/s12248-026-01259-2](https://doi.org/10.1208/s12248-026-01259-2)

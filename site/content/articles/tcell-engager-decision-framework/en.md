<span id="_1"></span>

## Abstract {#abstract}

Public clinical pharmacology evidence can inform regimen questions before molecule-specific data become available, but its evidential limits must remain visible. I reconstructed a reference-covariate two-compartment tarlatamab model, propagated published interindividual variability in 5,000 virtual subjects, and used published ORR and DCR \(E_{\max}\) parameters. Nine generalized Bayesian model and sensitivity conditions examined three overlapping aggregate CRS windows. Fourteen step-up schedules were compared, followed by steady-state maintenance simulations. A separate, explicitly hypothetical model explored dimensionless molecule feasibility, approximate decision value of measurements, and PK/cytokine sampling designs. Initial mean exposures were reasonably close to label summaries, whereas steady-state trough agreement remained incomplete. Exposure-history and administration-category models both described the three CRS summaries; the history timescale remained prior-sensitive despite satisfactory sampling diagnostics. Equal dose intensity preserved average exposure while changing peaks and troughs. In hypothetical decision scenarios, priming measurements had substantial value, but rankings depended on assumed utility and measurement models. Local information calculations showed weak CL identification from early-only sampling. These results support a reproducible route from evidence to testable measurement requirements, rather than identification of a clinically optimal schedule. No individual clinical data were used, and neither the CRS extrapolations nor hypothetical assay rankings are validated clinical predictions.

## Introduction {#1-regimen-design-is-more-than-choosing-a-target-dose}

A schedule must address efficacy exposure, acute immune activation, and pharmacologic coverage over time. A small initial dose can reduce an acute stimulus but may also fail to produce a sufficient priming response. A longer maintenance interval can preserve average exposure while changing its waveform.

The preceding PK analysis ([1](#ref-1)) separated these questions. Here, I extend the analysis to a history model and to the decision value of additional measurements. These extensions deliberately add assumptions. Their purpose is to expose which assumptions drive decisions, not to make sparse public data appear more informative.

![Evidence-to-measurement workflow.](shared/tcell-engager-decision-framework/figures/01-workflow.png)

**Figure 1.** Analytical workflow. Clinical reconstruction and hypothetical decision scenarios are separate evidence streams; a fitted clinical posterior is not automatically transferred to a new molecule.

### Question and intended use {#2-question-of-interest-and-context-of-use}

The question of interest (QoI) is: Which parts of a T-cell engager regimen comparison are supported by public evidence, which depend on assumptions about exposure history and priming, and which measurements could resolve those assumptions?

The context of use (CoU) is: Public-data reconstruction, methodological scenario comparison, and preparation of measurement requirements. The framework does not choose a patient dose, a first-in-human starting dose, or a clinical step-up/maintenance schedule. The hypothetical scores below are not clinical success or CRS probabilities.

This framing is consistent with the emphasis on efficacy, safety, and tolerability in FDA Project Optimus ([2](#ref-2)) and its Oncology Dosing Tool Kit ([3](#ref-3)). ICH M15, issued as final FDA guidance in June 2026 ([4](#ref-4)), provides a context for defining model use and supporting evidence. None of these resources endorses this particular simulation.

## Methods and results {#article-methods-results}

### Evidence, reconstructions, and assumptions {#3-evidence-reconstructions-and-assumptions}

**Table 1. Sources and limits of their use**

| Evidence | Use | Limits |
| --- | --- | --- |
| FDA tarlatamab review, [Tables 66–67](https://www.accessdata.fda.gov/drugsatfda_docs/nda/2024/761344Orig1s000MultidisciplineR.pdf) ([5](#ref-5)) | Structural PK and IIV | Reference parameters do not recover the trial covariate distribution |
| Tarlatamab PopPK ([6](#ref-6)) and label [Table 17](https://dailymed.nlm.nih.gov/dailymed/drugInfo.cfm?setid=1e7b6163-5d83-42ea-82c9-cf7620cdc782) ([7](#ref-7)) | Model context and exposure benchmarks | Benchmarks are model-derived means, not raw observations |
| Formal tarlatamab E–R, [Supplementary Table S1](https://doi.org/10.1158/1078-0432.30618111) ([8](#ref-8)) | ORR/DCR \(E_{\max}\) | Patient-level dosing records and outcomes unavailable |
| DeLLphi-301 AE-management [Figure 2](https://pmc.ncbi.nlm.nih.gov/articles/PMC11775405/) ([9](#ref-9)) | 54/133, 39/133, 10/133 all-grade CRS | Repeated subjects; windows are 7, 7, and 14 days |
| Epcoritamab RTTE analysis ([10](#ref-10)) | Structural comparison | Grade ≥2 CRS, CD20 disease, SC administration; no numeric parameter transfer |
| Teclistamab modeling ([11](#ref-11)) | Example of a pharmacologic exposure margin | Different molecule, endpoint and responder population |
| Mosunetuzumab step-up analysis ([12](#ref-12)) | Example of drug-specific PK/RO/CRS linkage | Anti-CD20 competition and exposure metrics are not interchangeable |

No individual participant-level clinical data were used. I label published counts **observed**, source parameter estimates **published model-derived**, my calculations **reconstructed**, and untested regimens/hypothetical molecules **exploratory**. Sources were checked on 2026-10-03. Public source material is retained for audit but excluded from the downloadable package; source URLs are included.

### Reference-covariate two-compartment PopPK {#4-reference-covariate-two-compartment-poppk}

For amounts in mg, volumes in L, and time in days:

\[
\dot A_c=R_{in}-(CL+Q)A_c/V_c+QA_p/V_p,\qquad
\dot A_p=QA_c/V_c-QA_p/V_p,\qquad C=A_c/V_c.
\]

The infusion duration is 1 hour. FDA values are \(\mathrm{CL} = 0.649\) L/day, \(V_c = 3.44\) L, \(V_p = 5.06\) L, and \(Q = 1.11\) L/day ([5](#ref-5)). The reference is 73 kg, White, binding ADA-negative. CL and \(V_c\) are lognormally distributed with \(\eta\) SDs 0.437 and 0.387 and correlation 0.535. These are **SD/correlation values**, not CV values requiring a second transformation. Residual error is not added to latent exposure.

The analytical infusion solution was checked against a matrix exponential, numerical AUC integration, and repeated-dose accumulation. The reference terminal half-life is approximately 11.2 days. All 5,000 subjects retain reference covariates, and the same subject is used across schedules. This reproduces the full two-compartment **structure**, not all covariate distributions or actual trial dosing histories.

![Published and reconstructed reference-covariate mean exposures.](shared/tcell-engager-decision-framework/figures/02-pk-validation.png)

**Figure 2.** Concentrations in ng/mL. `1` and `10` denote the first 1 mg and first 10 mg intervals; SS denotes steady 10 mg Q2W. Published means and virtual means refer to different populations. No interval is implied for the published point summaries.

**Table 2. Published and reconstructed exposures**

| Period | Metric | Published mean | Virtual mean | Difference |
| --- | --- | ---: | ---: | ---: |
| First 1 mg | \(C_{\mathrm{avg}}\) | 106 | 106.2 | +0.2% |
| First 1 mg | \(C_{\max}\) | 314 | 308.1 | −1.9% |
| First 1 mg | \(C_{\mathrm{trough}}\) | 49 | 51.6 | +5.4% |
| First 10 mg | \(C_{\mathrm{avg}}\) | 1,100 | 1,103.4 | +0.3% |
| First 10 mg | \(C_{\max}\) | 3,190 | 3,132.8 | −1.8% |
| First 10 mg | \(C_{\mathrm{trough}}\) | 517 | 550.0 | +6.4% |
| Steady Q2W | \(C_{\mathrm{avg}}\) | 1,040 | 1,211.7 | +16.5% |
| Steady Q2W | \(C_{\max}\) | 3,640 | 3,742.4 | +2.8% |
| Steady Q2W | \(C_{\mathrm{trough}}\) | 472 | 662.5 | +40.4% |

The steady trough discrepancy in Figure 2 and Table 2 prevents qualification as a complete reproduction of label population exposure. At \(\eta = 0\), the corresponding discrepancy is about +16%; adding IIV changes the mean. Matching a typical value to a population mean would conceal this distinction. Relative within-model comparisons remain computable, but absolute threshold claims are not justified by this benchmark.

The source reports weight, ADA and race effects ([5](#ref-5), [6](#ref-6)). A separate covariate bracket uses the reported proportional coefficients with both linear and exponential weight forms, because the exact weight functional form was not independently confirmed. These calculations are labeled assumptions and are not called a reproduction of the full covariate model.

### Formal efficacy E–R {#5-formal-efficacy-er}

The published model is

\[
p(E)=E_{max}E/(EC_{50}+E),\qquad E=C_{avg,\mathrm{first\ cycle}}.
\]

[Supplementary Table S1](https://doi.org/10.1158/1078-0432.30618111) gives ORR \(E_{\max} = 0.339\) and \(\mathrm{EC}_{50} = 57.4\) ng/mL (95% CI 22.5–146), and DCR \(E_{\max} = 0.650\) and \(\mathrm{EC}_{50} = 49.4\) ng/mL (20.9–117) ([8](#ref-8)). These formal estimates are used throughout the reconstructed efficacy calculations.

![Formal ORR and DCR curves, with reconstructed exposure positions.](shared/tcell-engager-decision-framework/figures/03-efficacy.png)

**Figure 3.** Published \(E_{\max}\) parameters; vertical lines are reconstructed Cycle-1 median \(C_{\mathrm{avg}}\) for a common 1 mg→target→target schedule. They are not observed cohort exposure medians. Curves show point estimates, not prediction bands.

At the reconstructed medians for 3/10/100 mg shown in Figure 3, ORR is 28.2/31.7/33.7%, compared with the original paper's reported 26.2/31.4/33.6%. DCR is 55.3/61.4/64.6%, compared with 52.0/60.8/64.5% ([8](#ref-8)). The common schedule and reference-covariate population do not reconstruct the original pooled actual dosing records. I therefore reproduce the **function**, but do not claim exact reproduction of all cohort predictions.

An E90 of \(9 \times \mathrm{EC}_{50}\) means 90% of the model maximum, not 90% response. Neither this Cycle-1 average-exposure relation nor its plateau supplies a maintenance trough threshold. A response model transferred to a new schedule is an exploratory calculation, not demonstrated efficacy equivalence. One-at-a-time \(\mathrm{EC}_{50}\) endpoint sensitivity for every schedule is supplied in `results/efficacy-sensitivity.csv`; it does not propagate a joint \(E_{\max}\)–\(\mathrm{EC}_{50}\) posterior.

### What the CRS summaries motivate {#6-what-the-crs-summaries-motivate}

The observed all-grade proportions are 40.6%, 29.3% and 7.5% across D1–7, D8–14 and D15–28 ([9](#ref-9)). Reference-model peaks increase across the corresponding administrations.

![Exposure peaks and observed CRS windows, shown separately.](shared/tcell-engager-decision-framework/figures/04-crs-evidence.png)

**Figure 4.** Left: virtual median peaks in µg/mL. Right: observed aggregate window proportions. These are not patient-matched exposure–event pairs. The last window is twice as long as the first two.

A model in which CRS probability increases with exposure alone cannot reproduce the ordering in Figure 4. An unconstrained exposure-only model can instead learn a negative slope. Neither result proves biological adaptation: prophylaxis, changing disease burden, selection, timing and repeated events remain possible explanations. Administration-category terms provide another descriptive solution.

Epcoritamab RTTE modeling in 600 subjects used stimulation and inhibition components and included prophylaxis and prior CAR-T effects ([10](#ref-10)). It supports considering exposure history, but its Grade ≥2 hazard parameters cannot be inserted into an all-grade tarlatamab probability model. No quantitative epcoritamab prior was borrowed here.

### A generalized Bayesian history model {#7-a-generalized-bayesian-history-model}

For normalized peak \(x_{ik}=C_{max,ik}/(1\,\mu g/mL)\):

\[
H_{ik}=\sum_{m<k}\frac{x_{im}}{r+x_{im}}
\exp\{-\ln(2)(t_k-t_m)/T_H\},
\qquad p_{ik}=\operatorname{logit}^{-1}(\alpha+\beta\log x_{ik}-\gamma H_{ik}).
\]

I average \(p\) over a fixed 256-subject reference-covariate integration sample. \(H\) is a phenomenological exposure-history state, not established immune tolerance. Its effect may absorb unmeasured differences between periods.

**Table 3. Baseline priors for the history model**

| Parameter | Baseline prior | Interpretation |
| --- | --- | --- |
| \(\alpha\) | \(\mathrm{Normal}(\operatorname{logit}(0.4),\ 1.5^{2})\) | Exploratory baseline log-odds |
| \(\log \beta\) | \(\mathrm{Normal}(\log(0.43),\ 0.7^{2})\) | Assumed positive acute slope; not an external estimate |
| \(\log \gamma\) | \(\mathrm{Normal}(\log(2),\ 0.7^{2})\) | Assumed attenuation strength |
| log TH | \(\mathrm{Normal}(\log(20),\ 0.8^{2})\) | Assumed history timescale, days |
| log \(r\) | \(\mathrm{Normal}(\log(0.1),\ 1.5^{2})\) | Assumed dimensionless saturation scale |

Because the same patients occur in different windows, the product of three binomial likelihoods is not a recovered joint likelihood. I instead use an explicitly exploratory **power composite likelihood**:

\[
q(\theta\mid y)\propto p(\theta)
\left\{\prod_{k=1}^3\mathrm{Binomial}(y_k;133,\bar p_k(\theta))\right\}^{w},\quad w=0.5.
\]

Sensitivity uses \(w = 0.25\) and 1. Down-weighting does not solve the unknown dependence; it only exposes sensitivity to an assumed information scale. The resulting intervals are generalized-posterior intervals, not calibrated patient-risk confidence intervals.

I fit positive-slope exposure-only, unconstrained exposure-only, administration-category and continuous-history models, plus wider-prior and fast/slow-history conditions. Each uses four NUTS chains, 1,500 tuning and 1,200 retained draws per chain. Across nine fits, maximum R-hat is below 1.008, minimum bulk ESS exceeds 816, and there are zero divergences. These diagnostics assess sampling, not model identification.

### Fit is easier than identification {#8-fit-is-easier-than-identification}

![Marginal fitted CRS probabilities and prior-sensitive history timescales.](shared/tcell-engager-decision-framework/figures/05-crs-posterior.png)

**Figure 5.** Left: generalized-posterior medians and 90% intervals for each window; crosses are observed proportions. Right: history-timescale intervals under different priors. These are fitted marginal probabilities, not joint longitudinal validation or out-of-sample checks.

**Table 4. Observed and fitted CRS proportions**

| Window | Observed | Positive exposure-only | Category | History |
| --- | ---: | ---: | ---: | ---: |
| D1–7 | 40.6% | 22.8% | 38.8% | 39.9% |
| D8–14 | 29.3% | 27.2% | 29.3% | 28.5% |
| D15–28 | 7.5% | 27.5% | 8.2% | 8.4% |

Figure 5 and Table 4 show marginal fits; Figure 6 shows prior sensitivity and chain behavior. Marginal replicated-count checks are saved in `results/crs-ppc.csv`. Each window is simulated conditional on its fitted probability; these checks do not recover the unknown joint dependence between windows. Both category and history models can describe these summaries. This does not select the history model as a unique mechanism. Baseline history-model medians (90% intervals) are \(\beta = 0.334\) (0.121–0.751), \(\gamma = 2.38\) (1.42–4.42), \(\mathrm{TH} = 24.1\) days (8.3–81.0), and \(r = 0.088\) (0.0087–0.549).

With prior centers of 5 versus 60 days, TH intervals shift to approximately 4.7–29.1 versus 17.6–231.5 days. A plausible fit to three summaries therefore does not establish a 20-day adaptation constant.

![History-timescale prior, generalized posterior and four-chain traces.](shared/tcell-engager-decision-framework/figures/11-prior-trace.png)

**Figure 6.** Prior/posterior overlap and chain behavior. Broad intervals and prior sensitivity remain despite converged traces. Results are stored in chain-ordered NPZ files and diagnostic tables.

### Step-up scenarios and their uncertainty {#9-step-up-scenarios-and-their-uncertainty}

Fourteen prefixes are tested at 7-day spacing. After the first 10 mg target administration, another 10 mg is given 7 days later, then every 14 days. Thus the 1→10 prefix reproduces D1/D8/D15; direct 10 uses D1/D8/D22. This rule defines a hypothetical schedule for direct dosing. Cycle 1 is days 0–28 for every comparison.

**Table 5. Selected step-up scenarios**

| Prefix | Target day | Transferred DCR median | Maximum marginal CRS median |
| --- | ---: | ---: | ---: |
| Direct 10 | 0 | 62.3% | 59.0% |
| 0.1→10 | 7 | 61.2% | 46.8% |
| 0.5→10 | 7 | 61.3% | 38.2% |
| 1→10 | 7 | 61.4% | 40.7% |
| 3→10 | 7 | 61.7% | 49.5% |
| 0.3→1→10 | 14 | 60.6% | 31.7% |
| 0.3→1→3→10 | 21 | 58.2% | 31.5% |

CRS summaries combine 400 posterior draws with 250 virtual subjects; sensitivity comparisons use 200 draws and 100 subjects. Marginal \(p\) intervals for every administration, full exposure distributions, and sensitivity results are supplied in the result tables. Maximum marginal probability is **not** the probability of any CRS over the complete schedule; event dependence prevents that calculation. The extension associates one peak with each observed window without fitting event-time hazards. Its administration outputs are not risks over a common follow-up duration: the 7/14-day observation-window difference cannot be corrected from these summaries.

![Exploratory trade-off across step-up schedules.](shared/tcell-engager-decision-framework/figures/06-step-up.png)

**Figure 7.** Points are medians, color is target day and size reflects step count. Labels are limited for legibility; all 14 schedules and intervals are available in CSV. The axes are transferred model outputs, not clinically validated outcomes. The Pareto analysis includes DCR, maximum marginal CRS, target day and administration count; being non-dominated is not a clinical recommendation.

Figure 7 shows the exploratory trade-off across schedules. For a direct 10 mg first dose, the sensitivity run gives approximately 59.6% (47.1–80.7%) in the baseline condition. This interval is conditional on the stated priors, likelihood treatment, virtual population and dosing schedule; it is not an externally validated risk estimate.

Very small priming doses do not necessarily minimize predicted CRS: a 0.1 mg prefix leaves less history attenuation before the target dose in this model. Conversely, this model cannot establish how much priming is sufficient. Changes in absolute CRS values or rankings under assumptions should be treated as fragility, not optimization evidence.

### Priming adequacy is a missing measurement {#10-priming-adequacy-is-a-missing-measurement}

A candidate bounded priming response is

\[
P(E)=E^{h_p}/(P_{50}^{h_p}+E^{h_p}).
\]

This notation is a response index unless a probabilistic endpoint and observation model are specified. A useful experiment would measure initial stimulation, washout, and rechallenge under a fixed target-cell/T-cell configuration. It must assess both the reduction in the second cytokine response and retained cytotoxic function. A reduction in cytokines caused by cell loss or impaired killing is not adequate priming.

The data needed include dose/concentration, exposure duration, interchallenge interval, viability, CD69/CD25, cytokines and TDCC. Donor and target-density variation should be paired across conditions. Safety-only optimization is incomplete, but adding an arbitrary priming cutoff does not make it clinically complete.

### Maintenance exposure and a drug-specific margin {#11-maintenance-exposure-and-a-drug-specific-margin}

Figure 8 compares the population simulated at steady state under six conditions. For each subject, metrics are divided by their own 10 mg Q2W value.

![Maintenance within-subject exposure ratios.](shared/tcell-engager-decision-framework/figures/07-maintenance.png)

**Figure 8.** Median and 5–95% IIV ranges. Equal-dose-intensity schedules preserve \(C_{\mathrm{avg}}\), but 15 mg Q3W raises peaks by approximately 38% and lowers troughs by approximately 22%; 20 mg Q4W raises peaks by approximately 78% and lowers troughs by approximately 40%. These are PK comparisons, not efficacy-equivalence claims.

Teclistamab supplies an example of a different evidence chain: median estimated troughs of 20.4, 14.4 and 11.7 µg/mL were compared with an ex-vivo cytotoxicity \(\mathrm{EC}_{90}\),max of 6.039 µg/mL ([11](#ref-11)). The resulting calculated margins are 3.38, 2.38 and 1.94. The threshold came from five patient bone-marrow samples, and the switching analysis concerned responders. It is neither a universal TCE threshold nor a sufficient condition for every patient. No such validated tarlatamab maintenance margin is introduced here.

### A dimensionless molecule feasibility map {#12-a-dimensionless-molecule-feasibility-map}

I separately define a hypothetical one-compartment bolus model. Normalized TDCC E90 is 1; functional TI is cytokine E50/TDCC E90. Its units are not convertible to tarlatamab mg. The model has no fitted clinical CRS likelihood.

For dose \(D\), volume scale \(V\), interval \(\tau\) and elimination \(k=\ln 2/t_{1/2}\) (\(t_{1/2}\): half-life):

\[
C_{max,ss}=\frac{D/V}{1-e^{-k\tau}},\quad
C_{trough,ss}=C_{max,ss}e^{-k\tau},\quad C_{avg,ss}=\frac{D}{Vk\tau}.
\]

I use 160 grid actions: normalized doses 1/2/4/8; intervals 3/7/14/21/28 days; priming fractions 0.03/0.1/0.3/0.5; and one/two priming administrations separated by 7 days. Hypothetical immune stimulation is \(S(C)=\dfrac{C}{E_{50,\mathrm{cytokine}}+C}\), attenuated at rechallenge by exp(−γH). \(P_{50} = 0.3\), \(\gamma = 2\) and history half-life = 10 days are assumed. Peak residual drug and each previous priming administration are included; the worst early stimulation score is retained.

For the feasibility map in Figure 9, across \(\mathrm{TI} = 1\text{–}100\) and half-life = 1–21 days, each condition uses 500 virtual subjects with log-SDs 0.35 for half-life and 0.30 for volume. A grid action is called feasible only if at least 90% have \(\text{trough}/E_{90} > 1\), at least 80% have early stimulation below the stated limit, and at least 80% meet the priming-response limit. These are illustrative constraints.

![Hypothetical molecule feasibility under three constraint sets.](shared/tcell-engager-decision-framework/figures/08-feasibility.png)

**Figure 9.** Binary existence of at least one feasible candidate in a finite grid. Blue does not indicate a probability of clinical success. White does not establish that no feasible schedule exists outside the grid. Broader TI and longer half-life can help in this structure, but dose grid, variability, priming and thresholds materially affect the boundary.

### Measurement value under three utility assumptions {#13-decision-value-of-the-next-measurement}

The purpose of an assay is to change or stabilize a defined decision. I therefore evaluate expected utility, rather than labeling a reduction in parameter variance as value of information.

For normalized efficacy score \(E\), stimulation score \(S\), priming index \(P\), maintenance margin \(M\), number of priming administrations \(N\) and interval \(\tau\):

\[
U=E-w_S S-w_P\max(0.8-P,0)
-w_M\frac{\max(1-M,0)}{1+\max(1-M,0)}-0.02N-0.02(7/\tau).
\]

Here \(E = C_{\mathrm{avg}}/(C_{\mathrm{avg}} + E_{90}/9)\), including an assumed target-density multiplier. All weights are dimensionless preferences, not health utilities. I evaluate (wS,wP,wM)=(1,1,0.3), (2,1,0.3), and (1,2,0.6).

Eight independent lognormal uncertainties are assigned to half-life, TDCC E90, cytokine E50, priming P50, history half-life, history strength, target-density factor and volume scale. Their assumed medians/log-SDs are in `data/generic-assumptions.json`. Independent training and test sets of 6,000 draws each prevent choosing and evaluating the same conditional decision on one sample.

EVPI is estimated as \(E[\max_a U(a,\theta)]-E[U(a_0,\theta)]\). Partial information uses 12 bins of one parameter or its noisy log-measurement, selects an action in each training bin and evaluates that action out-of-sample. I report this as **binned EVPPI/EVSI approximation**, not exact posterior integration. Assay log-error SDs 0.15 and 0.40 are hypothetical.

![Approximate measurement value under three utility scenarios.](shared/tcell-engager-decision-framework/figures/09-information-value.png)

**Figure 10.** Test-set mean utility gain, with Monte Carlo ±1.96 SE for the fixed trained policy. These bars do not include training-policy or structural uncertainty. They are not assay-cost-adjusted investment rankings.

**Table 6. Approximate value of measurements**

| Measurement, log-error SD 0.15 | Utility scenario 1 | Scenario 2 | Scenario 3 |
| --- | ---: | ---: | ---: |
| Priming P50 | 0.0277 | 0.0138 | 0.0394 |
| Cytokine E50 | 0.0109 | 0.0091 | 0.0020 |
| PK half-life | 0.0058 | 0.0043 | 0.0118 |
| TDCC E90 | 0.0001 | 0.0005 | 0.0045 |

Priming information has value in the scenarios in Figure 10 and Table 6 because priming uncertainty and inadequacy carry explicit penalties. This is a conditional result, not a universal ranking of experiments. A nearly zero or slightly negative approximate gain reflects finite-sample/binning error and an imperfect decision rule; exact information value cannot be negative when retaining the old decision remains allowed. I do not convert these gains into percentages of uncertainty reduction or financial benefit.

Tumor-growth/kill measurements are not given a numeric information-value rank: this toy utility has no fitted tumor-growth component. Assigning a value anyway would manufacture a decision model that was not analyzed.

### PK and cytokine sampling designs {#14-pk-and-cytokine-sampling-designs}

I calculate local Fisher information for \(\log(\mathrm{CL},\ V_c,\ Q,\ V_p)\), with assumed independent log-concentration error SD 0.30. Concentrations follow 1→10→10 mg at days 0/7/14; the residual SD is an **assumed design value**, not the FDA's reported residual SD. Information is per subject and excludes BLQ, random effects, dropout and between-occasion variation. Pre-dose zero concentrations contribute no log-information.

**Table 7. Local PK sampling information**

| Design | Postdose sampling times | Reference SE \(\log(\mathrm{CL})\) |
| --- | --- | ---: |
| Sparse early | 1/6/24 h, day 7 | 85.16 |
| Intermediate early | 1/4/8/24/48 h, day 7 | 12.49 |
| Dense early | 1/2/4/8/24/48/72 h, day 7 | 5.39 |
| Sparse + late | Sparse plus days 14 and 28 | 0.324 |
| Dense + late | Dense plus days 14 and 28 | 0.278 |

For the designs in Figure 11 and Table 7, day-7 and day-14 samples are before their infusions. Extremely large early-design values indicate ill-conditioning; the local approximation is not a usable precision forecast in that range. Fixing \(Q\) and \(V_p\) would give an artificially easier problem. CL multipliers 0.5 and 3.33 are also tested; these alter terminal half-life through the two-compartment system and are not literal half-life multipliers.

![Sampling information and hypothetical cytokine-peak capture.](shared/tcell-engager-decision-framework/figures/10-sampling.png)

**Figure 11.** Left: \(\log(\mathrm{CL})\) SE under three CL conditions; early sample density alone is insufficient. Right: peak capture in an assumed cytokine scenario, not observed clinical kinetics.

For cytokines, I assume peak time uniformly distributed from 2–12 h and response \(\exp\{-0.5\,[\log(t/t_{\mathrm{peak}})/0.6]^2\}\), with no measurement error. Capturing at least 80% of the true peak occurs in 49.2% of simulations for 0/6/24 h, 89.6% for 0/2/6/12/24 h and 100% for 0/2/4/6/12/24 h. The last value follows the smooth assumed peak shapes and timing range; it does not guarantee clinical peak capture. Kinetic and assay noise sensitivity is required before using a real sampling recommendation.

## Discussion {#article-discussion}

### Measurements and the decisions they inform {#15-experiment-parameter-decision}

**Table 8. Measurements and their decision relevance**

| Experiment | Information | Decision it can support |
| --- | --- | --- |
| TDCC concentration-response, multiple donors | E50/E90, Hill shape | Target-exposure assumptions |
| Target-density panel | Potency shift and donor variability | Coverage robustness across disease states |
| Cytokine response alongside TDCC | Separation of killing and stimulation | Functional TI hypotheses |
| Priming/washout/rechallenge | P50, retained killing, history/time dependence | Step fraction and interval hypotheses |
| Mouse PK, concentrations and repeated-dose tumor volumes | PK and growth/kill dynamics | Exposure–efficacy and maintenance hypotheses |
| Tumor immune-cell infiltration/activation | Tissue PD and time course | Mechanistic plausibility, not a standalone efficacy threshold |
| Relevant NHP repeated-dose PK/cytokines | Cross-species stimulation and repeat-response patterns | Discountable translational assumptions |
| Connected human dose/PK/PD/CRS records | Drug-specific longitudinal model | Updating clinical regimen comparisons |

Cell experiments should include antigen-low/medium/high targets, multiple donors, concentration-response, time-dependent killing and cytokines, and controlled rechallenge. Mouse studies need a suitable human immune/target setting, vehicle controls, serial tumor volume and matched exposure/PD times. Groups should separate total dose, frequency and step-up effects. Mouse cytokine measurements do not by themselves establish human CRS risk.

NHP information is useful only when target and CD3 cross-reactivity and pharmacologic relevance are supported. Non-reactive species cannot supply a relevant stimulation prior. Even reactive species do not guarantee human CRS prediction.

### Updating for a molecule with new data {#16-updating-for-a-molecule-with-new-data}

The progression is external structural knowledge → molecule-specific in-vitro data → relevant animal data → human longitudinal observations. Numeric borrowing requires an endpoint/scale correspondence and an exchangeability argument. A robust or discounted prior must permit contradictory molecule-specific data to dominate.

Replacing PK alone is insufficient. Cytokine potency, target density, tissue distribution, priming and efficacy relationships may all change. The external tarlatamab history model is an exploratory reference, not a portable clinical prior. A candidate's measurement costs and consequences must also replace the hypothetical utility before information-value results can guide resource allocation.

### Validation and boundaries {#17-validation-and-boundaries}

**Table 9. Classification of the conclusions**

| Conclusion | Classification | Reason |
| --- | --- | --- |
| Two-compartment reference implementation is internally consistent | Robust mathematical check | Independent solution, integration and accumulation checks |
| Label population exposure is completely recovered | Unsupported | Steady trough mean remains approximately 40% high |
| Formal \(E_{\max}\) saturates over increasing exposure | Reconstructed, conditional on source model | Parameters verified in [Supplementary Table S1](https://doi.org/10.1158/1078-0432.30618111) |
| One positive monotone exposure term fits the CRS ordering | Unsupported under tested assumptions | Category/history terms or a negative slope fit better |
| Clinical biological adaptation is established | Unsupported | Sparse overlapping aggregates and unmeasured period changes |
| Equal dose intensity preserves average, not waveform | Robust within the linear PK structure | Analytical identity and paired simulation |
| A particular step-up is clinically superior | Unsupported | Untested schedules and unqualified safety/efficacy translation |
| Priming assays have high decision value | Exploratory | Assumed distributions, utility and measurement precision |
| Early-only sampling identifies four PK parameters well | Unsupported in tested design | Ill-conditioned Fisher information |

Limitations include missing IPD and event timing, unknown window dependence, differing prophylaxis, target/disease/route differences, incomplete covariate reconstruction, prior-driven history parameters and finite candidate grids. Matching three proportions is not external validation. No new molecule, clinical recommendation, causal mechanism or optimal regimen is claimed.

## Conclusion {#19-measurements-needed-next}

The history timescale remained prior-sensitive, while late PK samples improved CL information only within the tested local approximation. Neither result establishes an optimal clinical step-up or maintenance schedule.

The generalized CRS model cannot separate exposure history from other period effects in the aggregate records. The sampling calculation also omits assay error beyond its assumed model, BLQ, random effects and dropout. These are boundaries of the reported results, not a validated protocol for a subsequent study.

## Data and code availability {#18-reproduce-the-analysis}

[Download code, executed notebook, input tables, posterior draws and result tables](shared/tcell-engager-decision-framework/tcell-decision-analysis.zip). Original figures were generated from these calculations; no journal figures were copied.

```bash
python -m pip install -r requirements.txt
python bayes.py
python design.py
python analysis.py
python scientific_checks.py
```

Seeds are fixed at 20261006. Cached fits are reused; remove a named cached fit's draws/diagnostics to refit it. The notebook reruns PK, regimen/design calculations and checks and displays the saved NUTS diagnostics/draws; the full nine NUTS fits are executed separately by `bayes.py`. Source manifests, model assumptions, session versions and outputs are included.

## References {#references}

1. <span id="ref-1"></span>Kumakura, D. (2026, October 5). *Can matching average exposure alone set the tarlatamab dosing interval?* [Technical note]. [https://daikikumakura.github.io/writing/tcell-engager-regimen-design-en.html](https://daikikumakura.github.io/writing/tcell-engager-regimen-design-en.html)
2. <span id="ref-2"></span>US Food and Drug Administration. (n.d.). *Project Optimus*. [https://www.fda.gov/about-fda/oncology-center-excellence/project-optimus](https://www.fda.gov/about-fda/oncology-center-excellence/project-optimus) [Official resource; cited 2026 Oct 28.]
3. <span id="ref-3"></span>US Food and Drug Administration. (n.d.). *Oncology dosing tool kit*. [https://www.fda.gov/about-fda/oncology-center-excellence/oncology-dosing-tool-kit](https://www.fda.gov/about-fda/oncology-center-excellence/oncology-dosing-tool-kit) [Official resource; cited 2026 Oct 28.]
4. <span id="ref-4"></span>US Food and Drug Administration. (2026, June). *M15 general principles for model-informed drug development* [Final guidance]. [https://www.fda.gov/regulatory-information/search-fda-guidance-documents/m15-general-principles-model-informed-drug-development](https://www.fda.gov/regulatory-information/search-fda-guidance-documents/m15-general-principles-model-informed-drug-development) [Cited 2026 Oct 28.]
5. <span id="ref-5"></span>US Food and Drug Administration. (2024). *Tarlatamab multidisciplinary review*. [https://www.accessdata.fda.gov/drugsatfda_docs/nda/2024/761344Orig1s000MultidisciplineR.pdf](https://www.accessdata.fda.gov/drugsatfda_docs/nda/2024/761344Orig1s000MultidisciplineR.pdf) [Tables 66–67, printed pp. 294–295; Table 71, pp. 310–311.]
6. <span id="ref-6"></span>Kong, S., Minocha, M., Chen, P.-W., Martinez, P., Anderson, E. S., Parkes, A., Houk, B. E., & Lin, C.-W. (2025). Population pharmacokinetics of tarlatamab, a half-life extended DLL3-directed bispecific T-cell engager in patients with previously treated small cell lung cancer. *Clinical Pharmacokinetics*, *64*(5), 729–741. [https://doi.org/10.1007/s40262-025-01499-z](https://doi.org/10.1007/s40262-025-01499-z)
7. <span id="ref-7"></span>Amgen Inc. (n.d.). *IMDELLTRA (tarlatamab-dlle)* [Package insert]. DailyMed. [https://dailymed.nlm.nih.gov/dailymed/drugInfo.cfm?setid=1e7b6163-5d83-42ea-82c9-cf7620cdc782](https://dailymed.nlm.nih.gov/dailymed/drugInfo.cfm?setid=1e7b6163-5d83-42ea-82c9-cf7620cdc782) [Sections 2 and 12.3, Table 17; cited 2026 Oct 3.]
8. <span id="ref-8"></span>Chen, P.-W., Minocha, M., Kong, S., Jiang, T., Anderson, E. S., Parkes, A., Martinez, P., Houk, B. E., & Lin, C.-W. (2025). Tarlatamab exposure–efficacy and exposure–safety relationships to inform dose selection in patients with small cell lung cancer. *Clinical Cancer Research*, *31*(22), 4688–4697. [https://doi.org/10.1158/1078-0432.CCR-25-2134](https://doi.org/10.1158/1078-0432.CCR-25-2134) [Full text and supplementary materials](https://pmc.ncbi.nlm.nih.gov/articles/PMC12616239/). [Supplementary Table S1](https://doi.org/10.1158/1078-0432.30618111).
9. <span id="ref-9"></span>Sands, J. M., Champiat, S., Hummel, H., Paulson, K. G., Borghaei, H., Alvarez, J. B., Carbone, D. P., Carlisle, J. W., Choudhury, N. J., Clarke, J. M., Gadgeel, S. M., Izumi, H., Navarro, A., Lau, S. C. M., Lammers, P. E., Huang, S., Hamidi, A., Mukherjee, S., & Owonikoko, T. K. (2025). Practical management of adverse events in patients receiving tarlatamab, a delta‐like ligand 3–targeted bispecific T‐cell engager immunotherapy, for previously treated small cell lung cancer. *Cancer*, *131*(3), Article e35738. [https://doi.org/10.1002/cncr.35738](https://doi.org/10.1002/cncr.35738) [Full text, Figure 2](https://pmc.ncbi.nlm.nih.gov/articles/PMC11775405/).
10. <span id="ref-10"></span>Li, T., Tredennick, A., Polhamus, D., Putnins, M., Liu, S., Sanghavi, K., Thalhauser, C. J., Parikh, A., Noorani, B., Mohamed, M. F., Le Gallo, C., Elliott, B., Gupta, M., & Xu, S. (2026). Epcoritamab Step‐Up dosing regimen selection and optimization using repeated Time‐to‐Event modeling for cytokine release syndrome risk mitigation. *Clinical Pharmacology & Therapeutics*, *120*(2), 542–551. [https://doi.org/10.1002/cpt.70362](https://doi.org/10.1002/cpt.70362)
11. <span id="ref-11"></span>Guo, Y., Niu, J., Cardé, N. A. Q., Wu, L., Miao, X., Hanson, S., Su, Y., Ruixo, C. P., Vishwamitra, D., Chastain, K., Samtani, M. N., Wang, W., & Haddish-Berhane, N. (2025). Teclistamab dosing in responders: Modeling and simulation results from the MajesTEC-1 study in Relapsed/Refractory multiple myeloma. *Targeted Oncology*, *20*(4), 651–661. [https://doi.org/10.1007/s11523-025-01149-1](https://doi.org/10.1007/s11523-025-01149-1)
12. <span id="ref-12"></span>Li, C., Bender, B., Wilkins, J., Li, F., Turner, D. C., Wang, B., Deng, R., Vadhavkar, S., Li, Z., Kwan, A., Huang, H., Peng, K., Penuel, E., Huw, L., Chanu, P., Li, C., Yin, S., & Wei, M. C. (2024). A novel Step‐Up dosage regimen for enhancing the Benefit‐to‐Risk ratio of mosunetuzumab in relapsed or refractory follicular lymphoma. *Clinical Pharmacology & Therapeutics*, *117*(2), 465–474. [https://doi.org/10.1002/cpt.3445](https://doi.org/10.1002/cpt.3445)

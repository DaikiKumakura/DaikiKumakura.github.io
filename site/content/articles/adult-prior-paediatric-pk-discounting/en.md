## Abstract {#article-abstract}

When a paediatric pharmacokinetic (PK) study has only a few samples per child, the adult posterior is an obvious source of prior information, and the question is how much to discount it. I compared, by simulation with known truth, a weakly informative default prior and three lognormal priors centred on the adult typical clearance (CL) and volume (\(V\)) scaled by weight, with log-scale standard deviations (SDs) of 0.05 (the adult posterior as it is), 0.25 and 0.5. Each simulated study had 12 or 36 children of 10 to 40 kg, a single oral dose and three samples per child, and the true paediatric CL was the allometric prediction from adults times 0.5, 0.7, 1, 1.4 or 2. Each of the 1,000 datasets was fitted with all four priors in Stan through the R package bayespk (4,000 fits, none failed). With the default prior the typical CL was estimated with little bias and with 88% to 95% coverage of the 90% credible interval in every scenario. The adult posterior used as it is reduced the error of typical CL about five-fold with 12 children and about two-fold with 36 when the allometric prediction was right, but biased the estimate by 20% to 94% whenever the truth departed by 30% or more. With an SD of 0.25 and 12 children the gain without a departure was small and a two-fold departure left a bias of 10% to 15% (4% to 5% with 36 children); with an SD of 0.5 the results were close to the default prior. A normal–normal approximation based on the prior's share of the information reproduced the bias of the discounted priors to within about 3 percentage points, about twice the Monte Carlo standard error. The power-scaling check of priorsense flagged the full adult prior as influential whether or not it was wrong, and for the SD 0.25 prior it flagged a prior–likelihood conflict mostly when the departure was two-fold. None of the tested SDs gave both a large gain when the adult prediction held and a small bias when it did not. The results come from one simple, correctly specified model and do not set a discounting rule for real studies.

## Introduction {#article-introduction}

Paediatric PK studies are often sparse: few children, a few samples each, and a weight range that spans several-fold. Adult data are usually rich by comparison, and allometric scaling gives a prediction for children that is right on average but can miss maturation or disease effects. A Bayesian analysis can carry the adult information into the paediatric analysis through the prior distribution. The United States Food and Drug Administration (FDA) draft guidance on Bayesian methodology names paediatric extrapolation as a setting where "Bayesian methods can be considered to borrow data from adults in the analysis of a pediatric trial by using an informative prior distribution constructed based on results from previous adult trials" ([1, p. 4](#ref-1)). The same guidance notes that a prior derived from adult results without discounting would often overwhelm the paediatric data, and that it will often be more reasonable to keep the centre of the prior but give it greater variability ([1, pp. 15–16](#ref-1)). It also asks that the effect of a possible prior–data conflict be explored by simulation at the design stage ([1, p. 12](#ref-1)). The guidance is written for clinical trials of efficacy and safety and mentions pharmacometric models only as one way to build a prior; it does not treat a PK parameter as the target of inference. Here I apply its reasoning to typical CL.

In population PK, Weber described an approach in which a population model was fitted to dense data of about 600 adults, and its posterior, rescaled by allometry, was used as the prior for 22 children after a discount that allowed the weight-standardized parameters to deviate by at most 100% from the adult values ([2](#ref-2)). The abstract does not report how other degrees of discounting would have changed the result. The guidance distinguishes static discounting, which borrows the same amount whatever the new data show, from dynamic discounting, which borrows less when the new data look different ([1, p. 16](#ref-1)); power priors with a fixed power ([3](#ref-3)) and robust mixture priors ([4](#ref-4)) are examples of the two kinds. Widening the SD of a lognormal prior is the simplest static discount, and it is the one that a PK analyst can apply in most software by changing one number.

The question of this article is: **for a sparse paediatric PK design, how much does an adult prior on typical CL improve the estimate when the allometric prediction is right, how much bias does it cause when the prediction is wrong, and does a prior sensitivity check reveal the second case?** I answer it by simulation with known truth for one design, not for real studies. The sensitivity check is power-scaling of the prior and the likelihood ([5](#ref-5)), as implemented in the R package priorsense and called from the package bayespk.

## Methods {#article-methods}

### Simulation design

Table 1 lists the settings. Adult typical values at 70 kg were CL 5 L/h, \(V\) 50 L and an absorption rate constant (\(K_A\)) of 1 /h. With oral data only, CL and V are apparent values (\(\mathrm{CL}/F\) and \(V/F\), where \(F\) is the bioavailability), so using the adult values as a prior also assumes the same bioavailability in children; I write CL and V for brevity. The adult posterior was represented by lognormal distributions centred on these values with a log-scale SD of 0.05, that is, a precise adult estimate. The weights of the children were drawn uniformly on the log scale between 10 and 40 kg and rounded to 0.1 kg. The true paediatric typical CL was the adult value times a ratio and times \((\mathrm{WT}/70)^{0.75}\), where WT is body weight in kg; the true \(V\) was the adult value times WT/70, so only CL departed from allometry. The ratio stands for a departure that allometry does not capture, such as immature elimination (ratio below 1) or faster elimination than predicted (ratio above 1). Between-child variability was lognormal with SDs of 0.3 for CL and 0.2 for \(V\), the residual error was proportional with an SD of 0.2, and each child received one oral dose of 4 mg/kg with three samples near 1, 4 and 12 h (each time multiplied by a random factor between \(\exp(-0.2)\) and \(\exp(0.2)\), about ±20%). There were 100 replicate datasets for each of the 10 combinations of the number of children and the ratio.

**Table 1.** Simulation settings.

| Item | Value |
| --- | --- |
| Model | One compartment, first-order absorption, single oral dose of 4 mg/kg |
| Adult typical values at 70 kg | CL 5 L/h, \(V\) 50 L, \(K_A\) 1 /h |
| Allometry | \(\mathrm{CL} \times (\mathrm{WT}/70)^{0.75}\), \(V \times (\mathrm{WT}/70)\), exponents fixed in data generation and fitting |
| True paediatric CL / allometric prediction (ratio) | 0.5, 0.7, 1, 1.4, 2 |
| Children per study | 12 or 36; WT log-uniform on 10–40 kg |
| Sampling | 3 samples per child near 1, 4 and 12 h (±20% jitter) |
| Between-child SD (log scale) | CL 0.3, \(V\) 0.2 |
| Residual error | Proportional, SD 0.2 |
| Replicates | 100 datasets per scenario, 1,000 in total; each fitted with 4 priors |

CL, clearance; \(V\), volume of distribution; \(K_A\), absorption rate constant; WT, body weight; SD, standard deviation.

### Priors and fitting

Each dataset was fitted four times with the same model, changing only the priors on the typical CL and V (a paired comparison). The default prior of bayespk has a log-scale SD of 2, a factor of about 7 per SD ([6](#ref-6)), and is centred on rough values from the data: the median over children of dose/AUC for CL and dose/\(C_{\max}\) for \(V\), where AUC is the area under the concentration–time curve and \(C_{\max}\) the highest observed concentration. These centres are not scaled to 70 kg, so for children of 10 to 40 kg they lie a few-fold away from the 70 kg typical values; with an SD of 2 this matters little. The other three priors were centred on the adult values (CL 5 L/h and V 50 L at 70 kg) with log-scale SDs of 0.05 (the adult posterior used as it is), 0.25 and 0.5. \(K_A\), the between-child SDs and the residual SD kept the defaults of bayespk in all four fits (the \(K_A\) prior is centred on 3 divided by the time of the highest concentration). The option of bayespk that constrains \(K_A\) to exceed the elimination rate constant (`ka_faster`) was left off. The fitted model was the data-generating model with fixed allometric exponents, so the only misspecification was the prior. Fitting used bayespk 0.2.0 ([6](#ref-6)) with rstan 2.32.7 ([7](#ref-7)) in R 4.5.3 ([8](#ref-8)): 4 chains of 1,000 iterations, half of them warm-up (2,000 retained draws), and a target acceptance rate (adapt_delta) of 0.95. Each of the 1,000 jobs (scenario and replicate) had the seed \(20261130 + k\), where \(k\) is the job number; the same seed generated the dataset and was used for all four fits.

### Outcomes

The main outcome was the posterior median of the typical CL divided by the true typical CL. I report its median and 5th to 95th percentile over the 100 datasets of a scenario, the RMSE (root mean squared error) of its logarithm, and the share of datasets in which the 90% equal-tailed credible interval contained the true value (coverage). For a dosing decision: if the dose is chosen to reach a target AUC with the estimated typical CL, the AUC actually reached by a typical child divided by the target equals the estimated CL divided by the true CL. Because the allometric exponent is fixed, this holds at any weight. I report the share of datasets in which that ratio lies between 0.8 and 1.25. Between-child variability is not part of this outcome.

For the prior sensitivity check, bayespk passes the posterior draws to priorsense 1.4.0 ([9](#ref-9)), which estimates by importance sampling how much the posterior of each parameter would change if all priors, or the likelihood, were raised to a power slightly above or below 1 ([5](#ref-5)). It reports a sensitivity for the prior and for the likelihood. When the prior sensitivity is 0.05 or more, it gives a diagnosis: "potential prior-likelihood conflict" when the likelihood sensitivity is also 0.05 or more, and "potential strong prior / weak likelihood" when it is not. I recorded both numbers and the diagnosis for the typical CL. The prior is scaled as a whole, including the default priors on \(K_A\) and the variability parameters.

Sampler diagnostics were recorded for every fit: the largest rank-normalized R-hat over all parameters and the number of divergent transitions. No fit was excluded; I report how the main outcome changes when fits with an R-hat above 1.05 are removed. Monte Carlo standard errors (MCSEs) of the scenario summaries were estimated by resampling the 100 datasets of each scenario 1,000 times.

### Approximation of the bias

To see whether the bias of a discounted prior can be anticipated before data are collected, I used a normal–normal approximation on the log scale. The information in the data alone was summarized by the median width of the 90% credible interval of the default-prior fits at a ratio of 1, divided by \(2 \times 1.645\), which gives an SD for the data of 0.112 with 12 children and 0.058 with 36. A prior with log-scale SD \(s\) then carries the weight \(w = s^{-2}/(s^{-2} + \mathrm{SD}_{\mathrm{data}}^{-2})\), and with \(r\) the ratio, the expected estimate divided by the truth is about \(\exp(-w \log r)\). This ignores the correlation of CL with the other parameters, the non-normal shape of the posterior, and the fact that the precision of the data changes with the ratio.

## Results {#article-results}

### Estimates of typical clearance

All 4,000 fits finished without an error. With the default prior, the median error of typical CL was between −4.0% and −0.4% in every scenario, the RMSE of its logarithm was 0.09 to 0.20 with 12 children and 0.05 to 0.08 with 36 children, and coverage was 88% to 95% (Table 2, Table S1, Figure 1). The median errors were all negative; they are within two MCSEs (at most 2.1 percentage points) of zero except at a ratio of 0.5 with 12 children, and may reflect the skewed posterior or the data-centred prior. Three samples per child over a four-fold weight range were therefore enough to estimate typical CL without adult information in this design.

The adult posterior used as it is (SD 0.05) behaved as expected for a precise prior. When the allometric prediction was right, the RMSE fell from 0.108 to 0.022 with 12 children and from 0.050 to 0.022 with 36, and the 90% credible interval was about 2.5 times narrower on the log scale (median width 0.148 against 0.367 with 12 children). When the truth departed, the estimate stayed close to the adult value: the median estimate divided by the truth was 1.94 at a ratio of 0.5 and 0.52 at a ratio of 2 with 12 children, and 1.81 and 0.56 with 36 children. Its coverage was 0% in all eight scenarios with a departure. With 12 children the dose criterion was met in none of the datasets at any departure; with 36 children it was met in 25% and 58% at ratios of 0.7 and 1.4 and in none at 0.5 and 2.

The discounted priors lay between these two. With an SD of 0.25 and 12 children, the RMSE without a departure was 0.091 against 0.108 for the default prior, about one sixth lower, and the bias at ratios of 0.5 and 2 was +15.0% and −10.0% with coverage of 69% in both. With an SD of 0.5 the RMSE without a departure was 0.103 and the bias at ratios of 0.5 and 2 was +2.6% and −3.5%, close to the default prior. With 36 children, the same priors gave biases of +4.7% and −3.6% (SD 0.25) and +0.9% and −1.1% (SD 0.5) at ratios of 0.5 and 2, and the RMSE without a departure was 0.048 and 0.050, the same as that of the default prior (0.050) within the MCSE (about 0.003 in these scenarios). The dose criterion was met in 83% to 100% of datasets with either discounted prior in every scenario. At a ratio of 0.5 with 12 children the default prior met it in 80%, fewer than either discounted prior (83% and 94%), because its estimates were more variable there.

![Estimated typical clearance relative to the truth for four priors, by departure from the allometric prediction](shared/adult-prior-paediatric-pk-discounting/figures/figure-1-clearance-error.png)

**Figure 1.** Posterior median of the typical clearance (CL) divided by the true typical CL, by the true paediatric CL divided by the allometric prediction from adults (log axes). Points are medians and vertical lines the 5th to 95th percentiles over 100 simulated datasets per scenario; points are shifted horizontally for legibility. The dashed lines mark 0.8 and 1.25. Default (weak), the default prior of bayespk; Adult, SD x, a lognormal prior centred on the adult value with log-scale standard deviation x.

**Table 2.** Typical clearance with 12 children: median error, RMSE, coverage, dose criterion and conflict flag over 100 datasets per scenario.

| Ratio | Prior | Median error | RMSE (log) | 90% CrI coverage | Dose within 0.8–1.25 | Conflict flag |
| --- | --- | --- | --- | --- | --- | --- |
| 0.5 | Default | −4.0% | 0.203 | 91% | 80% | 12% |
| 0.5 | Adult, SD 0.05 | +93.8% | 0.661 | 0% | 0% | 25% |
| 0.5 | Adult, SD 0.25 | +15.0% | 0.163 | 69% | 83% | 89% |
| 0.5 | Adult, SD 0.5 | +2.6% | 0.117 | 95% | 94% | 67% |
| 0.7 | Default | −2.8% | 0.129 | 89% | 93% | 1% |
| 0.7 | Adult, SD 0.05 | +36.9% | 0.312 | 0% | 0% | 49% |
| 0.7 | Adult, SD 0.25 | +4.3% | 0.100 | 91% | 98% | 79% |
| 0.7 | Adult, SD 0.5 | −0.1% | 0.109 | 90% | 95% | 13% |
| 1 | Default | −1.3% | 0.108 | 89% | 97% | 0% |
| 1 | Adult, SD 0.05 | 0.0% | 0.022 | 100% | 100% | 60% |
| 1 | Adult, SD 0.25 | −0.8% | 0.091 | 92% | 99% | 9% |
| 1 | Adult, SD 0.5 | −0.9% | 0.103 | 91% | 99% | 0% |
| 1.4 | Default | −0.8% | 0.091 | 93% | 98% | 0% |
| 1.4 | Adult, SD 0.05 | −25.4% | 0.294 | 0% | 0% | 56% |
| 1.4 | Adult, SD 0.25 | −4.7% | 0.098 | 92% | 99% | 66% |
| 1.4 | Adult, SD 0.5 | −1.8% | 0.090 | 93% | 99% | 2% |
| 2 | Default | −0.4% | 0.103 | 89% | 97% | 0% |
| 2 | Adult, SD 0.05 | −48.2% | 0.657 | 0% | 0% | 48% |
| 2 | Adult, SD 0.25 | −10.0% | 0.141 | 69% | 90% | 82% |
| 2 | Adult, SD 0.5 | −3.5% | 0.102 | 90% | 98% | 19% |

Ratio, true paediatric clearance (CL) divided by the allometric prediction from adults. SD, log-scale standard deviation of the prior. Median error, median over datasets of (posterior median of typical CL / true typical CL) − 1. RMSE (log), root mean squared error of \(\log(\mathrm{estimate}/\mathrm{truth})\). CrI, equal-tailed credible interval. Dose within 0.8–1.25, share of datasets in which the area under the concentration–time curve (AUC) reached by a typical child, with a dose chosen from the estimated CL, is 0.8 to 1.25 times the target. Conflict flag, share of fits with the priorsense diagnosis "potential prior-likelihood conflict" for typical CL. Monte Carlo standard errors are up to 2.1 percentage points for the median error, 0.024 for the RMSE and 5 percentage points for the shares. Table S1 gives the results with 36 children.

**Table S1.** Typical clearance with 36 children (same columns as Table 2).

| Ratio | Prior | Median error | RMSE (log) | 90% CrI coverage | Dose within 0.8–1.25 | Conflict flag |
| --- | --- | --- | --- | --- | --- | --- |
| 0.5 | Default | −1.3% | 0.082 | 91% | 99% | 0% |
| 0.5 | Adult, SD 0.05 | +80.6% | 0.590 | 0% | 0% | 86% |
| 0.5 | Adult, SD 0.25 | +4.7% | 0.080 | 83% | 100% | 97% |
| 0.5 | Adult, SD 0.5 | +0.9% | 0.073 | 91% | 100% | 15% |
| 0.7 | Default | −0.4% | 0.059 | 92% | 100% | 0% |
| 0.7 | Adult, SD 0.05 | +26.3% | 0.234 | 0% | 25% | 100% |
| 0.7 | Adult, SD 0.25 | +1.9% | 0.057 | 88% | 100% | 59% |
| 0.7 | Adult, SD 0.5 | +0.2% | 0.057 | 91% | 100% | 1% |
| 1 | Default | −1.2% | 0.050 | 95% | 100% | 0% |
| 1 | Adult, SD 0.05 | −0.5% | 0.022 | 99% | 100% | 87% |
| 1 | Adult, SD 0.25 | −1.1% | 0.048 | 97% | 100% | 0% |
| 1 | Adult, SD 0.5 | −1.1% | 0.050 | 95% | 100% | 2% |
| 1.4 | Default | −0.4% | 0.059 | 88% | 100% | 0% |
| 1.4 | Adult, SD 0.05 | −19.7% | 0.218 | 0% | 58% | 99% |
| 1.4 | Adult, SD 0.25 | −1.9% | 0.059 | 85% | 100% | 24% |
| 1.4 | Adult, SD 0.5 | −0.8% | 0.058 | 89% | 100% | 0% |
| 2 | Default | −0.4% | 0.053 | 93% | 100% | 0% |
| 2 | Adult, SD 0.05 | −43.7% | 0.574 | 0% | 0% | 99% |
| 2 | Adult, SD 0.25 | −3.6% | 0.063 | 81% | 100% | 95% |
| 2 | Adult, SD 0.5 | −1.1% | 0.055 | 92% | 100% | 0% |

Abbreviations and Monte Carlo standard errors as in Table 2.

### How much the prior weighs

The bias of the discounted priors followed the share of information that the prior carries. In the normal–normal approximation, the SD 0.25 prior carried a weight of 0.17 with 12 children and 0.05 with 36, and the SD 0.5 prior 0.05 and 0.01 (Table 3). The predicted bias at ratios of 0.5, 0.7, 1.4 and 2 was within 3 percentage points of the simulated median bias for both discounted priors and both study sizes. The largest gap (+12.2% predicted against +15.0% simulated, SD 0.25, 12 children, ratio 0.5) is about twice its MCSE, so the agreement is close to the resolution of the simulation. It also involves errors that partly cancel: at a ratio of 0.5 the data are less precise than at a ratio of 1 (the default-prior interval is 0.575 wide instead of 0.367 on the log scale), which would raise the weight, while the default-prior estimates themselves were 4% low in that scenario. For the full adult prior (weight 0.83 and 0.57) the approximation predicted the direction but underestimated large departures (+78% predicted against +94% simulated with 12 children at a ratio of 0.5, and +49% against +81% with 36 children). When the prior dominates, the fit moves the other parameters as well, which the one-parameter approximation does not describe.

**Table 3.** Weight of the adult prior in the normal–normal approximation, and predicted and simulated median error at ratios of 0.5 and 2.

| Children | Prior | Weight \(w\) | Ratio 0.5: predicted | Ratio 0.5: simulated | Ratio 2: predicted | Ratio 2: simulated |
| --- | --- | --- | --- | --- | --- | --- |
| 12 | Adult, SD 0.05 | 0.83 | +78.1% | +93.8% | −43.8% | −48.2% |
| 12 | Adult, SD 0.25 | 0.17 | +12.2% | +15.0% | −10.9% | −10.0% |
| 12 | Adult, SD 0.5 | 0.05 | +3.3% | +2.6% | −3.2% | −3.5% |
| 36 | Adult, SD 0.05 | 0.57 | +48.7% | +80.6% | −32.8% | −43.7% |
| 36 | Adult, SD 0.25 | 0.05 | +3.6% | +4.7% | −3.5% | −3.6% |
| 36 | Adult, SD 0.5 | 0.01 | +0.9% | +0.9% | −0.9% | −1.1% |

SD, log-scale standard deviation. Weight \(w = s^{-2}/(s^{-2} + \mathrm{SD}_{\mathrm{data}}^{-2})\), with \(s\) the prior SD and \(\mathrm{SD}_{\mathrm{data}}\) 0.112 (12 children) or 0.058 (36 children), estimated from the default-prior fits at a ratio of 1. Predicted error, \(\exp(-w \log r) - 1\), with \(r\) the ratio.

The approximation also shows why the gain and the risk move together. With 12 children the SD 0.25 prior carries 0.17 of the information. Without a departure it reduced the RMSE by about one sixth; with a two-fold departure the approximation says that it pulls the estimate 0.17 of the way, on the log scale, towards the adult value. The bias grows in proportion to the weight, and the gain also grows with it, although not in proportion. A static discount that keeps most of the adult information keeps most of the bias when the adult prediction is wrong.

### What the sensitivity check showed

For the full adult prior, the prior sensitivity of the typical CL was above 0.05 in 100% of fits in every scenario except 36 children without a departure (92%). The diagnosis was split between "prior-likelihood conflict" and "strong prior / weak likelihood", and the conflict label appeared in 60% of fits with 12 children and 87% with 36 children even when the prior was right (Figure 2). For this prior, the check says that the prior dominates, which is true, but it does not separate a right prior from a wrong one.

For the SD 0.25 prior, the conflict label tracked the departure. It appeared in 9% of fits with 12 children and 0% with 36 when the prior was right, and in 82% to 97% at ratios of 0.5 and 2. Moderate departures were detected less often: 79% and 66% at ratios of 0.7 and 1.4 with 12 children, and 59% and 24% with 36 children, where the bias was also small (+1.9% and −1.9%). For the SD 0.5 prior the label appeared in at most 19% of fits except at a ratio of 0.5 with 12 children (67%), and for the default prior it appeared in at most 12% of fits.

![Share of fits flagged as a prior-likelihood conflict for typical clearance](shared/adult-prior-paediatric-pk-discounting/figures/figure-2-conflict-flag.png)

**Figure 2.** Share of the 100 fits per scenario in which the power-scaling check of priorsense gave the diagnosis "potential prior-likelihood conflict" for the typical clearance (CL), by the true paediatric CL divided by the allometric prediction from adults (log axis), for the three adult-centred priors. SD, log-scale standard deviation of the prior.

### Sampler diagnostics

The largest R-hat over all parameters had a median of 1.010; it exceeded 1.01 in 2,051 of 4,000 fits, 1.05 in 125 and 1.1 in 89. Of the 125 fits above 1.05, 109 used the default prior (81 with 12 children and 28 with 36), 11 the SD 0.5 prior, 4 the full adult prior and 1 the SD 0.25 prior. In 12 of these 109 default-prior fits the posterior median of \(V\) at 70 kg was more than 50% away from the true 50 L, against 3 of the other 891 default-prior fits, while CL stayed close to the truth. This suggests that some chains moved between modes in which absorption and elimination swap roles (flip-flop). I did not check this chain by chain, and the `ka_faster` option, which was left off, would probably have removed such modes. Removing the fits with an R-hat above 1.05 changed the RMSE of the default prior pooled over ratios from 0.133 to 0.136 with 12 children and left it at 0.062 with 36 children. At least one divergent transition occurred in 130 fits (at most 41 of 2,000 draws). The comparison of CL is therefore not driven by these fits, but the default prior did not always give a well-mixed posterior for \(V\) and \(K_A\) in a design with a single oral dose.

## Discussion {#article-discussion}

The answer to the question depends on how well the paediatric data alone identify the parameter. In this design the data alone left little room for the adult prior to help. The full adult posterior helped a great deal when the allometric prediction was right and was harmful whenever it was not. Discounting to an SD of 0.5 made the prior nearly irrelevant, and an SD of 0.25 kept a small gain and a moderate risk with 12 children. Among the tested SDs, none gave both a large gain without a departure and a small bias with one, and the approximation explains why: a larger weight raises both.

The approximation turns this into a quantity that can be estimated at the design stage. Fitting simulated datasets of the planned design with a weak prior gives the precision of the data alone; the prior SD then fixes the weight of the adult information, and the weight times the logarithm of a plausible departure gives a first estimate of the bias. With 12 children, keeping that estimate at about 10% for a two-fold departure requires a weight of about 0.14 or less, which here means an SD of about 0.28 or more. Because the approximation underestimated the bias of the SD 0.25 prior at a ratio of 0.5, the actual bias at an SD of 0.28 is likely to be somewhat higher, and a design simulation like this one is needed to confirm it. These numbers belong to this design. The approximation also implies, without my having simulated it, that in a sparser design (for example one sample per child or a narrower weight range) the same SD carries more weight, so that both the gain and the risk grow.

The sensitivity check was informative only for a prior that does not dominate. For the full adult prior it flagged almost every fit, right or wrong, because a prior that carries more than half of the information is influential by construction. For the SD 0.25 prior it separated two-fold departures from none, which is where the bias was largest, but it missed many moderate departures, especially with 36 children. The check is therefore a useful report of how much the prior drives the result, and a partial alarm for conflict, not a test that the prior is correct. Dynamic discounting methods, such as robust mixture priors that put part of the prior mass on a vague component ([4](#ref-4)), are designed to borrow less when the data disagree ([1, p. 16](#ref-1)); I did not test them here, so I cannot say how much of the trade-off they remove in this PK setting.

### Limitations

The results rest on one simple design: a correctly specified one-compartment model with fixed allometric exponents, one oral dose, three samples per child and a departure in CL only. The adult prior on \(V\) was correctly centred in every scenario, which probably helped the adult-centred priors identify \(K_A\) and CL and favours them in this comparison; a departure in V or in bioavailability was not studied. Real paediatric data bring misspecified structure, maturation that varies with age rather than a constant ratio, assay limits and dosing histories, any of which can change both the precision of the data and the effect of the prior. The adult posterior was represented by independent lognormal distributions with an assumed SD of 0.05, not by a fitted adult model; correlations between parameters and uncertainty in the allometric exponents were not carried over. The default prior of bayespk is centred on values computed from the same data, so it is not a fully data-independent reference. The dose criterion concerns a typical child and ignores between-child variability. With 100 datasets per scenario, the MCSEs are up to 2.1 percentage points for median errors and up to 5 percentage points for coverage and flag shares, and differences of that size between priors are not meaningful. About 3% of fits, mostly with the default prior, had an R-hat above 1.05; they did not change the CL results, but they show that a single-dose oral design can leave \(V\) and \(K_A\) poorly identified.

## Conclusion {#article-conclusion}

In this simulated sparse paediatric design, the paediatric data identified typical CL well on their own, so an adult prior could add little and could cost a lot. Used as it is, the adult posterior was useful only when the allometric prediction was right. A static discount reduced the bias and the gain together, in step with the prior's share of the information, and that share can be estimated before the study from the planned design. The power-scaling check showed how strongly the prior drove the estimate, but separated a wrong prior from a right one only for a moderately informative prior and a large departure. No discounting rule for real studies follows from these results.

## Data and code availability {#reproduce}

The companion archive [adult-prior-paediatric-pk-discounting-companion.zip](shared/adult-prior-paediatric-pk-discounting/adult-prior-paediatric-pk-discounting-companion.zip) contains the simulation (`simulate.R`), the summary (`summarize.R`), the approximation (`approximation.R`), the Monte Carlo standard errors (`mcse.R`), the figures (`figures.R`), the raw results of the 4,000 fits (`results/raw.csv`), the summary tables (`results/summary.csv`, `results/approximation.csv`, `results/mcse.csv`), the session information (`results/session-info.txt`) and a README with the commands. All data are simulated; no external data are used. The simulation needs R 4.5.3 with bayespk 0.2.0, rstan 2.32.7, posterior 1.7.0 and priorsense 1.4.0, and is run as `Rscript simulate.R 100 4 results/raw.csv` (100 replicates per scenario, 4 parallel workers); each job is saved separately, so an interrupted run resumes. Sampling with Stan is reproducible with the same seeds, software versions and platform, but results can differ in the last digits across compilers and operating systems.

## References {#article-references}

1. <span id="ref-1"></span>U.S. Food and Drug Administration. (2026, January). *Use of Bayesian methodology in clinical trials of drug and biological products: Guidance for industry* (Draft; Docket FDA-2025-D-3217). [https://www.fda.gov/regulatory-information/search-fda-guidance-documents/use-bayesian-methodology-clinical-trials-drug-and-biological-products](https://www.fda.gov/regulatory-information/search-fda-guidance-documents/use-bayesian-methodology-clinical-trials-drug-and-biological-products) [Cited 2026 Dec 01.]
2. <span id="ref-2"></span>Weber, S. (2017). *Bayesian pharmacokinetic extrapolation from dense adult to sparse pediatric data* [Conference abstract 7130]. PAGE 26. [https://www.page-meeting.org/Abstracts/bayesian-pharmacokinetic-extrapolation-from-dense-adult-to-sparse-pediatric-data/](https://www.page-meeting.org/Abstracts/bayesian-pharmacokinetic-extrapolation-from-dense-adult-to-sparse-pediatric-data/) [Cited 2026 Dec 01.]
3. <span id="ref-3"></span>Chen, M.-H., & Ibrahim, J. G. (2000). Power prior distributions for regression models. *Statistical Science*, *15*(1), 46–60. [https://doi.org/10.1214/ss/1009212673](https://doi.org/10.1214/ss/1009212673)
4. <span id="ref-4"></span>Schmidli, H., Gsteiger, S., Roychoudhury, S., O'Hagan, A., Spiegelhalter, D., & Neuenschwander, B. (2014). Robust meta‐analytic‐predictive priors in clinical trials with historical control information. *Biometrics*, *70*(4), 1023–1032. [https://doi.org/10.1111/biom.12242](https://doi.org/10.1111/biom.12242)
5. <span id="ref-5"></span>Kallioinen, N., Paananen, T., Bürkner, P.-C., & Vehtari, A. (2023). Detecting and diagnosing prior and likelihood sensitivity with power-scaling. *Statistics and Computing*, *34*(1), Article 57. [https://doi.org/10.1007/s11222-023-10366-5](https://doi.org/10.1007/s11222-023-10366-5)
6. <span id="ref-6"></span>Kumakura, D. (2026). *bayespk: Bayesian population pharmacokinetics without writing Stan* [Computer software]. Zenodo. [https://doi.org/10.5281/zenodo.24395746](https://doi.org/10.5281/zenodo.24395746)
7. <span id="ref-7"></span>Guo, J., Gabry, J., Goodrich, B., Johnson, A., Weber, S., & Badr, H. S. (2025). *rstan: R interface to Stan* (Version 2.32.7) [Computer software]. CRAN. [https://CRAN.R-project.org/package=rstan](https://CRAN.R-project.org/package=rstan)
8. <span id="ref-8"></span>R Core Team. (2026). *R: A language and environment for statistical computing* (Version 4.5.3) [Computer software]. [https://www.R-project.org/](https://www.R-project.org/)
9. <span id="ref-9"></span>Kallioinen, N., Paananen, T., Bürkner, P. C., & Vehtari, A. (2026). *priorsense: Prior diagnostics and sensitivity analysis* (Version 1.4.0) [Computer software]. CRAN. [https://CRAN.R-project.org/package=priorsense](https://CRAN.R-project.org/package=priorsense)

Can patients with advanced or metastatic cancer who had a complete or partial response after about six months of standard immune checkpoint inhibitors maintain the benefit if the same dose is given every 12 weeks? MOIO was a randomized phase 3 trial comparing standard and extended dosing intervals. The noninferiority margin for progression-free survival (PFS) was a hazard ratio (HR) of 1.30 ([1](#ref-1)). I examined how the first interim data presented at ESMO 2026 related to the margin and the stopping criterion.

## The interim and final analyses used different criteria

The slides specify that at the final analysis, the upper bound of the 90% confidence interval for HR had to be 1.30 or lower in both the modified intention-to-treat population and the randomized-and-treated population. The first interim analysis considered early stopping if the one-sided \(P\) value for a PFS HR above one was below 0.0192 ([2](#ref-2)).

Among the 308 patients in the modified intention-to-treat population, the PFS HR for the 12-week group versus the standard group was 1.35 (96.16% confidence interval 0.90–2.04), with a one-sided \(P\) value of 0.0635. The HR among 339 randomized and treated patients was 1.28 (96.16% confidence interval 0.86–1.90). The prespecified interim PFS stopping boundary was not crossed. For the secondary endpoint of overall survival (OS), there were 16 deaths among 152 patients with standard dosing and 31 among 156 with 12-week dosing in the modified intention-to-treat population. The OS HR was 2.04 (95% confidence interval 1.08–3.85). The trial team reported that the independent data monitoring committee recommended stopping enrollment after the interim OS imbalance favored standard dosing ([2](#ref-2), [3](#ref-3)).

## Approximating the distance from the margin

I assumed a normal approximation for \(\log \mathrm{HR}\) centered on the reported estimate and recovered its standard error from the width of the 96.16% interval on the log scale. Table 1 gives the upper bound after converting to an approximate 90% interval. It also gives the probability that HR is below 1.30 under an improper prior flat on \(\log \mathrm{HR}\).

**Table 1. Approximation from the published first interim PFS estimates.**

| Analysis population | Reported PFS HR | Upper bound of approximate two-sided 90% interval | Approximate posterior \(P(\mathrm{HR} < 1.30)\), flat log-HR prior |
| --- | ---: | ---: | ---: |
| Modified intention-to-treat | 1.35 | 1.87 | 42.4% |
| Randomized and treated | 1.28 | 1.75 | 53.2% |

In Table 1, the point estimate of 1.28 falls below the margin while the upper bound is 1.75. These are Wald-type approximations based on the rounded interim summaries. They do not reproduce the planned final analysis or predict a future trial’s success. The two populations overlap, so their probabilities cannot be multiplied to estimate a joint probability.

The 12-week group did not compensate for the longer interval with a higher dose. Under linear pharmacokinetics with fixed clearance, the steady-state mean concentration is therefore inversely proportional to the dosing interval. The trial included several drugs and cancer types. The aggregate hazard ratio cannot tell us whether exposure or persistence of effect for a particular drug caused a difference in survival. The interim data were too imprecise to establish noninferiority, and a difference in OS was also observed.

## Reproduction materials

[Approximation script and aggregate results](shared/moio-reduced-frequency-pk/moio-reduced-frequency-pk.zip).

## References

1. <a id="ref-1"></a>Gravis, G., Marino, P., Olive, D., Penault-LLorca, F., Delord, J.-P., Simon, C., Lamrani-Ghaouti, A., Sabatier, R., Ciccolini, J., & Boher, J.-M. (2023). A non-inferiority randomized phase III trial of standard immunotherapy by checkpoint inhibitors vs. reduced dose intensity in responding patients with metastatic cancer: The MOIO protocol study. *BMC Cancer*, *23*(1), Article 393. [https://doi.org/10.1186/s12885-023-10881-8](https://doi.org/10.1186/s12885-023-10881-8)
2. <a id="ref-2"></a>Gravis, G., Barthelemy, P., Korakis, I., Monnet, I., Falkowski, S., Billemont, B., et al. (2026, October 26). *MOIO: Interim analyses of a phase III randomized non-inferiority trial assessing reduced-frequency immune checkpoint inhibitors in responding patients with advanced/metastatic cancer* [Conference presentation, LBA10]. ESMO Congress. [https://oncologypro.esmo.org/congress-resources/esmo-congress-2026?presentation=moio__interim_analyses_of_a_phase_iii_randomized_n](https://oncologypro.esmo.org/congress-resources/esmo-congress-2026?presentation=moio__interim_analyses_of_a_phase_iii_randomized_n) [Analysis plan slide: [https://pbs.twimg.com/media/HVkcFm8XMAEeKZC.jpg](https://pbs.twimg.com/media/HVkcFm8XMAEeKZC.jpg); PFS slide: [https://pbs.twimg.com/media/HVkcFnHWYAAy6Qe.jpg](https://pbs.twimg.com/media/HVkcFnHWYAAy6Qe.jpg); OS slide: [https://pbs.twimg.com/media/HVkbLn3WAAAoblB.jpg](https://pbs.twimg.com/media/HVkbLn3WAAAoblB.jpg).]
3. <a id="ref-3"></a>Institut Paoli-Calmettes. (2026). *ESMO 2026: MOIO study presentation by Gwenaëlle Gravis*. [https://www.institutpaolicalmettes.fr/esmo-2026-etude-moio-gwenaelle-gravis/](https://www.institutpaolicalmettes.fr/esmo-2026-etude-moio-gwenaelle-gravis/) [Trial team report.]

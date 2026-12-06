Single-dose measurements of total exposure and peak concentration can be similar for two prolonged-release tablets. How tightly does that constrain the concentration immediately before the next dose at steady state? Using a desvenlafaxine study as the starting point, I calculated absorption profiles with the same single-dose metrics and different steady-state troughs.

## Observed single-dose data and a predicted trough

Mangas-Sanjuán et al. compared prolonged-release 100 mg tablets in 32 healthy adults under fasting conditions. The test-to-reference geometric mean ratio was 111.67% for the observed-time area under the concentration–time curve (AUC) and 97.29% for peak concentration. It was 125.51% for the 24-hour concentration. The model for dosing every 24 hours predicted a steady-state trough ratio of 123.41% (90% confidence interval 111.08–137.10%). The steady-state result came from the model. The study did not measure it after repeat dosing ([1](#ref-1), [original Table 1](https://www.mdpi.com/1999-4923/15/2/409#pharmaceutics-15-00409-t001), [Table 2](https://www.mdpi.com/1999-4923/15/2/409#pharmaceutics-15-00409-t002), [Table 4](https://www.mdpi.com/1999-4923/15/2/409#pharmaceutics-15-00409-t004)).

## How the single-dose profile contributes to the trough

Under linear, time-invariant kinetics with the same dose every 24 hours, the steady-state pre-dose concentration sums the single-dose concentrations at 24, 48, 72 hours and beyond. For a model in which absorption ends by 48 hours and elimination thereafter is monoexponential with rate \(k\),

\[
C_{\mathrm{trough,ss}}=C(24)+\frac{C(48)}{1-\exp(-24k)}.
\]

The 48-hour concentration can therefore matter even when the 24-hour concentration is known. If absorption has already ended by 24 hours and the elimination rate is shared, the 24-hour value also determines later concentrations. The geometric tail in the equation requires absorption to have ended by 48 hours.

## Troughs compatible with the same AUC and peak

I used a one-compartment model with the ratio of clearance to volume from original Table 3 as the elimination rate (half-life 3.10 hours) ([1](#ref-1), [original Table 3](https://www.mdpi.com/1999-4923/15/2/409#pharmaceutics-15-00409-t003)). The synthetic reference delivered 55%, 30%, and 15% of absorbed mass at constant rates over 0–8, 8–24, and 24–36 hours. Candidate inputs were nonnegative and constant within each one-hour interval. I fixed the total input, required the same peak at 8 hours, and capped the rest of the profile at that peak. Other times could tie the eight-hour peak. Matching total input also matches AUC to infinite time in this model. I computed the minimum and maximum troughs by linear programming. Each added measurement was matched exactly to the synthetic reference.

Table 1. Steady-state trough ratios relative to the synthetic reference. Each entry gives the minimum and maximum across admissible inputs.

| Matched quantities | Release through 48 h | Release through 36 h |
| --- | ---: | ---: |
| AUC and peak at 8 h | 0.096–5.544 | 0.096–2.955 |
| Plus 24 h concentration | 0.962–3.736 | 0.962–1.146 |
| Plus AUC from 24 to 48 h | 0.970–3.736 | 0.970–1.065 |
| Plus 48 h concentration | 1.000–1.000 | 1.000–1.000 |

In Table 1, allowing absorption through 48 hours left an upper bound of 3.736 times the reference even after matching the 24-hour concentration. Matching AUC from 24 to 48 hours raised the lower bound but did not change that upper bound. The same area can accompany a larger value at 48 hours when absorption is concentrated near the end of the interval. If absorption ended by 36 hours, the same 24-hour concentration and late AUC narrowed the range to 0.970–1.065 times the reference. Adding the 48-hour concentration fixed the trough under this model, as the equation predicts. A half-hour release grid preserved the main result and the upper bound when release could extend to 48 hours. A six-hour elimination half-life also left a range after matching the 24-hour concentration alone.

These are extrema from a synthetic model with nonnegative input, an assumed release cutoff, and a common elimination rate. They are neither fitted desvenlafaxine curves nor bioequivalence intervals, and they do not describe the distribution of feasible commercial release profiles. If absorption could extend well past the next dosing time, judging steady-state troughs depends on how far into the tail the single-dose study measures.

## Data and code availability

The article uses the public tables as context and synthetic absorption inputs for the calculations. The [companion archive](shared/desvenlafaxine-single-dose-trough/desvenlafaxine-single-dose-trough.zip) contains the code, instructions, and results.

## References

<span id="ref-1"></span>1. Mangas-Sanjuán, V., Simón, M., González-Rojano, E., Ochoa, D., Abad-Santos, F., Román, M., Ramos, M., Govantes, C., & García-Arieta, A. (2023). Alternative pharmacokinetic metrics in single-dose studies to ensure bioequivalence of prolonged-release products at steady State—A case study. *Pharmaceutics*, *15*(2), 409. [https://doi.org/10.3390/pharmaceutics15020409](https://doi.org/10.3390/pharmaceutics15020409)

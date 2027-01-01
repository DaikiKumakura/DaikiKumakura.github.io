Should brain-wave response be expected to track blood concentration immediately after an infusion ends? I compared a direct concentration–response model with a model using an effect-site concentration in public remifentanil data. The effect-site model tended to reduce errors in the first 10 minutes after infusion. The size of the improvement varied across participants and time windows.

## Linking infusion records with EEG

Minto et al. modeled pharmacokinetics (PK) and pharmacodynamics (PD) using concentrations and the electroencephalogram (EEG) spectral edge frequency in healthy adults ([1](#ref-1)). The public demo CSV contains infusion records and concentrations for 65 participants, of whom 61 also had EEG. I used 1,861 concentration observations and 3,989 EEG observations in those 61 participants. Infusion duration was calculated as amount divided by rate and ranged from 4 to 20 minutes. EEG was divided by each participant's median measurement at or before infusion start ([2](#ref-2)).

## Holding out participants for post-infusion prediction

I used five participant-level folds. For each training participant, I fitted a biexponential PK model on the \(\log\,\mathrm{concentration}\) scale, with infusion rate standardized by lean body mass. I took median parameter values as the population prediction in this two-stage procedure. Both PD models used the same PK parameters and predicted plasma concentration. The lag model maps plasma concentration \(C_p\) to an effect-site concentration \(C_e\) by \(dC_e/dt=k_{e0}(C_p-C_e)\). Both models used the same sigmoid concentration–response form for EEG depression, by minimizing the sum of within-participant mean squared errors, giving each participant equal weight. The modeled maximum depression could not exceed 100% of baseline. Prediction used each held-out participant's infusion record, lean body mass, and baseline EEG. Their concentrations and post-start EEG were excluded from model estimation.

I used mean absolute error within participant for EEG level. I added the recovery-time comparison after inspecting the initial EEG-level results. I retained traces that fell below 85% of baseline within five minutes after the infusion and subsequently reached 90% or more for three consecutive observations within 30 minutes. I used the time of the first observation in that run. On the model's 0.1-minute grid, I used the point after the last prediction below 90%, capping the time at 30 minutes.

## Early prediction improved for many participants

Table 1. Held-out participant errors. EEG values are medians of within-participant mean absolute errors. The recovery row gives median absolute error for times capped at 30 minutes.

| Evaluation window | Participants | Direct response | Effect-site lag |
| --- | ---: | ---: | ---: |
| EEG level, (0, 10] min | 61 | 0.165 | 0.134 |
| EEG level, (10, 30] min | 60 | 0.173 | 0.168 |
| 90% EEG return, min | 38 | 12.75 | 10.10 |

In Table 1, the effect-site model reduced error in 42 of 61 participants in the first 10 minutes after the infusion. The median paired change in error (effect-site minus direct) was −0.049. Across folds, median paired changes ranged from −0.078 to +0.022. The median paired change was +0.012 in 33 participants under 50 and −0.079 in 28 participants aged 50 or older. The age comparison is descriptive. Of the 38 participants eligible for the recovery comparison, the effect-site model had smaller timing error in 28. The 30-minute cap was reached for 32 direct and eight effect-site predictions. This cap affects the error comparison.

The median across participants of mean absolute \(\log\,\mathrm{concentration}\) error was 0.249. One of 61 individual PK fits and two of five direct PD fits reached a search bound. The effect-site transfer rate ranged from 0.44 to 0.57 per minute across training folds. This range describes variation across folds.

In a model comparison at each training fold's median infusion rate per lean body mass, a four-minute infusion gave predicted return times of 20.8–27.8 minutes with the direct model and 16.4–22.1 minutes with the effect-site model. For a 12-minute infusion, all five direct-model and four of five effect-site predictions reached the 30-minute cap. Even within the observed range of infusion durations, the timing estimate depends on duration and model choice.

Recovery here means normalized EEG reaching a specified threshold. The held-out comparison is within one data set of healthy adults. Its scope differs from validation at another site or prediction of clinical awakening. Sampling frequency, baseline variation, and conditioning on a sustained return within 30 minutes also affect the timing comparison.

## Data and code availability

The CSV is available from the [official data page](https://monolixsuite.slp-software.com/monolix/2024R1/remifentanil-data-set). The [companion archive](shared/remifentanil-post-infusion-eeg/remifentanil-post-infusion-eeg.zip) contains the source digest, analysis code, instructions, and aggregate results. It excludes the original participant-level records.

## References

<span id="ref-1"></span>1. Minto, C. F., Schnider, T. W., Egan, T. D., Youngs, E., Lemmens, H. J. M., Gambus, P. L., Billard, V., Hoke, J. F., Moore, K. H. P., Hermann, D. J., Muir, K. T., Mandema, J. W., & Shafer, S. L. (1997). Influence of age and gender on the pharmacokinetics and pharmacodynamics of remifentanil: I. Model development. *Anesthesiology*, *86*(1), 10–23. [https://doi.org/10.1097/00000542-199701000-00004](https://doi.org/10.1097/00000542-199701000-00004)

<span id="ref-2"></span>2. Simulations Plus. (n.d.). *Remifentanil data set* [Data set]. MonolixSuite 2024R1 Documentation. [https://monolixsuite.slp-software.com/monolix/2024R1/remifentanil-data-set](https://monolixsuite.slp-software.com/monolix/2024R1/remifentanil-data-set) [Data documentation and download.]

When a few coefficients approximate an oncology trial’s Kaplan–Meier (KM) curve, can those coefficients predict survival in another trial? The public KMDATA database provides event and censoring times reconstructed from published KM curves ([1](#ref-1)). I used its overall survival (OS) curves to compare fitting a curve using its own values with prediction that holds out an entire trial group.

## Holding out whole trial groups

I selected OS curves with time measured in months from the versioned workbook. For each arm with reconstructed records extending through at least 18 months, I estimated KM survival at 6, 12, and 18 months ([2](#ref-2)). I linked records sharing a workbook trial identifier, registration ID, or PubMed ID. This yielded 176 curves in 78 trial groups. All curves in a held-out group were excluded together.

I estimated two Weibull coefficients for each curve by fitting a straight line to log cumulative hazard versus \(\log\,\mathrm{time}\) at the three landmarks. Before transformation, I clipped survival to the interval from 0.001 to 0.999. For each held-out curve, I counted matches on cancer type and intervention class, kept the training curves with the most matches, and averaged their coefficients within each training trial group before giving the contributing groups equal weight. I compared this method with the KM mean of the same matched curves and the KM mean of all training groups. Trial results, reported hazard ratios, and survival estimates from held-out curves were excluded from the predictors.

## Small fitting errors can coexist with substantial prediction errors

Table 1 compares the approximation error with the three held-out prediction errors.

**Table 1. Mean absolute error at 6, 12, and 18 months.**

| Evaluation | Mean absolute error |
|---|---:|
| Weibull approximation fitted to the same three points | 0.96 percentage points |
| Held-out prediction using the training-trial KM mean | 17.02 percentage points |
| Held-out prediction using the feature-matched KM mean | 16.01 percentage points |
| Held-out prediction using Weibull coefficients matched on cancer type and intervention class | 15.91 percentage points |

Errors were averaged over landmarks and curves within each trial group, then across groups. For 160 of 176 curves, the training data contained a match on both features. The transfer method reduced mean error by 1.11 percentage points relative to the overall KM mean and had lower error in 46 of 78 trial groups. Its advantage over the feature-matched KM mean was 0.09 percentage points, calculated before rounding. The first row measures fit to the same three points used to estimate the coefficients. The other rows measure prediction in held-out trial groups.

The transferred coefficients use cancer type and intervention class. Treatment and control arms from the same figure receive the same prediction. The model omits differences in line of therapy, control treatment, and patient composition. The comparison covers curves with records through at least 18 months, and its reference values depend on reconstruction from published figures. This experiment tests prediction at three landmarks for trial groups within this database. It does not evaluate extrapolation beyond the landmarks or accuracy for clinical decisions.

## Reproduction materials

[Analysis code and aggregate results](shared/km-trial-transfer/km-trial-transfer.zip). The source workbook is available from the versioned record ([2](#ref-2)).

## References

1. <a id="ref-1"></a>Fell, G., Redd, R. A., Vanderbeek, A. M., Rahman, R., Louv, B., McDunn, J., Arfè, A., Alexander, B. M., Ventz, S., & Trippa, L. (2021). KMDATA: A curated database of reconstructed individual patient-level data from 153 oncology clinical trials. *Database*, *2021*, Article baab037. [https://doi.org/10.1093/database/baab037](https://doi.org/10.1093/database/baab037)
2. <a id="ref-2"></a>Fell, G., Redd, R., Ventz, S., Trippa, L., & Rifaquat Rahman. (2021). *Phase 3 clinical trial data* [Data set]. figshare. [https://doi.org/10.6084/m9.figshare.14642247.v1](https://doi.org/10.6084/m9.figshare.14642247.v1)

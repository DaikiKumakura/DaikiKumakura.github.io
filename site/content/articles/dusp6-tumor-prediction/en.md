The preclinical study of daraxonrasib (RMC-6236) used tumor DUSP6 mRNA as a pharmacodynamic (PD) readout of RAS pathway suppression. The original [Figure 6](https://pmc.ncbi.nlm.nih.gov/articles/PMC11149917/#F6) presents tumor volume, drug concentration, and DUSP6 results ([1](#ref-1)). This analysis asks two questions. Which concentration better predicts DUSP6, whole blood or tumor? Can adding DUSP6 improve tumor-volume prediction at a different dose?

## Comparing DUSP6 prediction errors from whole-blood and tumor concentrations

I extracted rows with whole-blood concentration, tumor concentration, and DUSP6 expression measured at the same single-dose time point in the NCI-H441 xenograft model from [Supplementary Table S9](https://doi.org/10.1158/2159-8290.25970237.v1) ([2](#ref-2)). The original modeling averaged sparse measurements from several animals at each time point ([1](#ref-1)). The analysis unit here is likewise an arm-by-time row. I fitted the models in development study8 (four usable rows each at 25 and 40 mg/kg) and held out all of validation study6 (three, three, and four usable rows at 10, 25, and 50 mg/kg, respectively). I used complete rows shared by the two models, with no imputation.

I predicted DUSP6 expression as a percentage of control by dividing 100 by one plus the ratio of measured concentration to the half-response concentration. The slope was fixed at 1 and the prediction at zero concentration at 100%. I selected the half-response concentration by minimizing squared error in the development data over 2,001 logarithmically spaced candidates from 0.1 to 1,000,000 nM. I weighted each row equally and report root mean squared error (RMSE) in percentage points (pp).

**Table 1.** NCI-H441 DUSP6 prediction given measured concentrations, with eight development and ten held-out rows.

| Measured concentration | Fitted half-response (nM) | Development RMSE (pp) | Held-out RMSE (pp) |
| --- | ---: | ---: | ---: |
| Whole blood | 0.56 | 26.28 | 22.03 |
| Tumor | 298.88 | 16.80 | 13.37 |

With measured tumor concentrations, held-out RMSE fell from 22.03 to 13.37 pp. The direction was the same at 10, 25, and 50 mg/kg, although RMSE at 10 mg/kg was still 21.46 pp when using tumor concentrations. The fitted blood half-response concentration of 0.56 nM is below the smallest observed development blood concentration of 7.71 nM. It is an extrapolated fit parameter. These errors describe prediction conditional on measured tumor exposure. Each study contributes arm-by-time summaries from a single tumor model, so I did not estimate sampling uncertainty in the error difference. The original indirect-response model includes a time delay, so the half-response value in this instantaneous model has a different definition from the original pharmacological parameter ([1](#ref-1)).

## Linking repeat-dose PD to tumor volume

The NCI-H441 tumor-volume series in [Supplementary Table S9](https://doi.org/10.1158/2159-8290.25970237.v1) has measurements at 672 h (28 days) for the 5, 10, and 25 mg/kg groups. Relative to the value at 0 h, changes were +141.5%, −31.8%, and −87.5%, respectively. The last measurements for vehicle and 1 mg/kg were at 576 h, so I left those groups out of the 28-day comparison ([2](#ref-2)).

Complete repeat-dose rows with blood, tumor, and DUSP6 measurements appear at 25 and 40 mg/kg, at 217, 218, 224, and 240 h. Only the 25 mg/kg nominal dose appears in both the 28-day volume series and the repeat-dose PD profiles. The table provides no animal identifiers linking DUSP6 and volume. Applying the 10 mg/kg single-dose PD values to the 28-day group would require assuming the same PD during repeated dosing ([2](#ref-2)). The differences in Table 1 therefore leave the incremental benefit of DUSP6 for tumor-volume prediction undetermined.

## Conclusion

Measured tumor concentration predicted DUSP6 in a separate preclinical study with smaller errors than measured whole-blood concentration. To estimate the incremental contribution to volume prediction, multiple repeat-dose groups would need PD measurements at documented times and a defined correspondence with groups followed for tumor volume. Some dose groups would then need to be held out from model fitting.

## Data and code availability

Extract the [reproducibility ZIP](shared/dusp6-tumor-prediction/companion.zip) and run `python analysis.py` with the Python 3 standard library to regenerate Table 1 values and volume ratios from the derived CSV. To regenerate the CSV as well, download the original workbook separately and run `python analysis.py s9.xlsx`.

## References

1. <a id="ref-1"></a> Jiang, J., Jiang, L., Maldonato, B. J., Wang, Y., Holderfield, M., Aronchik, I., Winters, I. P., Salman, Z., Blaj, C., Menard, M., Brodbeck, J., Chen, Z., Wei, X., Rosen, M. J., Gindin, Y., Lee, B. J., Evans, J. W., Chang, S., Wang, Z., . . . Singh, M. (2024). Translational and therapeutic evaluation of RAS-GTP inhibition by RMC-6236 in RAS-driven cancers. *Cancer Discovery*, *14*(6), 994–1017. [https://doi.org/10.1158/2159-8290.CD-24-0027](https://doi.org/10.1158/2159-8290.CD-24-0027)
2. <a id="ref-2"></a> Jiang, J., Jiang, L., Maldonato, B. J., Wang, Y., Holderfield, M., Aronchik, I., Winters, I. P., Salman, Z., Blaj, C., Menard, M., Brodbeck, J., Chen, Z., Wei, X., Rosen, M. J., Gindin, Y., Lee, B. J., Evans, J. W., Chang, S., Wang, Z., . . . Singh, M. (2024, June 4). *Supplementary table S9 from translational and therapeutic evaluation of RAS-GTP inhibition by RMC-6236 in RAS-driven cancers* [Preprint]. American Association for Cancer Research (AACR). [https://doi.org/10.1158/2159-8290.25970237.v1](https://doi.org/10.1158/2159-8290.25970237.v1)

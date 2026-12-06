The STEP 1 and 2 semaglutide trials measured serum proteins at baseline and week 68 and reported a change in a cardiovascular risk score based on 27 proteins ([1](#ref-1)). A SELECT conference abstract examined a different, 70-protein score in relation to major adverse cardiovascular events (MACE) ([2](#ref-2)). Connecting the findings requires matching the score, time point and analysis population.

## Fixed event counts leave prediction undetermined

In the primary SELECT report, 569 of 8,803 participants assigned to semaglutide experienced MACE ([3](#ref-3)). For an **illustrative calculation** using those counts, suppose a binary marker were positive in 1,761 participants, about 20%. This is an assumed count. In a simplified setting with a marker and an event indicator for everyone, the number of marker-positive participants with an event can range from 0 to 569. If all events are in the positive group, the event fractions are 32.3% among marker-positive and 0% among marker-negative participants. If all events are in the negative group, those fractions are 0% and 8.1%. The marginal counts are identical in both cases.

SELECT analyzed time to event and follow-up. The illustrative table omits time and censoring and does not estimate SELECT's predictive performance or treatment effect. Validating a post-treatment marker requires linking measurements with subsequent outcomes among participants alive and event-free at the measurement time. The treatment-induced marker change, individual prognosis and the validity of a marker as a surrogate for a treatment effect are separate questions.

## Data and code availability

Run `python analysis.py` from the [reproducibility ZIP](shared/step-select-proteomic-prediction-gap/companion.zip) to reproduce the illustrative example.

## References

1. <a id="ref-1"></a> Maretty, L., Gill, D., Simonsen, L., Soh, K., Zagkos, L., Galanakis, M., et al. (2025). Proteomic changes upon treatment with semaglutide in individuals with obesity. *Nature Medicine*, *31*(1), 267–277. [https://pmc.ncbi.nlm.nih.gov/articles/PMC11750704/](https://pmc.ncbi.nlm.nih.gov/articles/PMC11750704/) [Article and Figures 1–3.]
2. <a id="ref-2"></a> Dermit, M., et al. (2026). 1685-P: Exploring semaglutide's effect on the ASCVD-related proteomic signature and their prediction of MACE in SELECT [Conference abstract]. *Diabetes*, *75*(Suppl 1), 1685-P. [https://diabetesjournals.org/diabetes/article/75/Supplement_1/1685-P/167714/1685-P-Exploring-Semaglutide-s-Effect-on-the-ASCVD](https://diabetesjournals.org/diabetes/article/75/Supplement_1/1685-P/167714/1685-P-Exploring-Semaglutide-s-Effect-on-the-ASCVD)
3. <a id="ref-3"></a> Lincoff, A. M., Brown-Frandsen, K., Colhoun, H. M., Deanfield, J., Emerson, S. S., Esbjerg, S., Hardt-Lindberg, S., Hovingh, G. K., Kahn, S. E., Kushner, R. F., Lingvay, I., Oral, T. K., Michelsen, M. M., Plutzky, J., Tornøe, C. W., & Ryan, D. H. (2023). Semaglutide and cardiovascular outcomes in obesity without diabetes. *New England Journal of Medicine*, *389*(24), 2221–2232. [https://doi.org/10.1056/NEJMoa2307563](https://doi.org/10.1056/NEJMoa2307563)

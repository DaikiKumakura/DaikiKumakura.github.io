A PK/PD model connects the concentration over time to a pharmacological response ([FDA. Exposure–Response Relationships: Study Design, Data Analysis, and Regulatory Applications. 2003.](https://www.fda.gov/regulatory-information/search-fda-guidance-documents/exposure-response-relationships-study-design-data-analysis-and-regulatory-applications)).

A direct Emax model assigns the same effect to the same concentration. If concentration peaks at hour 1 but a biomarker peaks at hour 6, serial measurements can help distinguish a delay in drug equilibration from slow biomarker turnover. Both can produce a delay, so its presence alone does not identify the mechanism.

## Types of PK/PD model

| Model | What it describes | Typical use |
| --- | --- | --- |
| [Emax and Hill models](emax-hill-model.html) | Effect follows the concentration at the same time, up to a maximum | Receptor-mediated effects without delay |
| [Effect compartment](effect-compartment.html) | Delay from drug distribution to the site of action | Effects that lag behind plasma concentration |
| [Indirect response](indirect-response-model.html) | Drug changes the production or loss of a response | Biomarkers with their own turnover |
| [Target-mediated drug disposition](target-mediated-drug-disposition.html) | Binding to the target changes the drug's own kinetics | Antibodies with saturable clearance |
| [Tumor growth inhibition](tumor-growth-inhibition.html) | Tumor growth and its reduction by treatment | Linking dose to tumor size over time |
| [Quantitative systems pharmacology](qsp.html) | Interacting biological processes | Questions about mechanisms and combinations |

## How to choose

Plot the effect against concentration in time order. If rising and falling concentrations give the same effect, a direct model may be enough. A loop (hysteresis) indicates a delay; the mechanism and data from several dose levels then decide between an effect compartment and an indirect response. Use the simplest model that answers the question, and check its [identifiability](practical-identifiability.html) before interpreting the parameters.

## Related topics

- [Emax and Hill models](emax-hill-model.html)
- [Indirect response models](indirect-response-model.html)
- [Effect compartment models](effect-compartment.html)

## References

- [FDA. Exposure–Response Relationships: Study Design, Data Analysis, and Regulatory Applications. 2003.](https://www.fda.gov/regulatory-information/search-fda-guidance-documents/exposure-response-relationships-study-design-data-analysis-and-regulatory-applications)

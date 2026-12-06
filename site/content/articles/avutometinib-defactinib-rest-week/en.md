The 28-day avutometinib and defactinib combination cycle gives both drugs in the first three weeks and pauses both in week four. Avutometinib is given twice weekly, while defactinib is given twice daily. The May 2025 U.S. label reports estimated elimination half-lives of 51 and 9 hours, respectively ([1](#ref-1)). I translated the shared calendar into elapsed time since each drug’s last dose.

## Time since the last dose differs at the start of the break

I placed avutometinib on the mornings of days 1 and 4 of each treatment week and assumed a 12-hour morning-to-evening interval for defactinib. On the morning of day 22, the last avutometinib dose was 96 hours earlier, on the morning of day 18. The last defactinib dose was 12 hours earlier, on the evening of day 21.

For a single exponential, I divided time from the last dose by the half-life and raised two to the negative of that value. Table 1 expresses the fraction relative to each drug’s elimination curve extrapolated back to the last dose. It does not use measured peak concentrations or put the drugs on a common concentration scale.

**Table 1. Time since last dose and model-based fractions during the rest week.**

| Time in the rest week | Hours since last avutometinib dose | Hours since last defactinib dose | Avutometinib fraction | Defactinib fraction |
| --- | ---: | ---: | ---: | ---: |
| Start | 96 | 12 | 27.1% | 39.7% |
| 24 hours after start | 120 | 36 | 19.6% | 6.25% |
| 72 hours after start | 168 | 84 | 10.2% | 0.155% |
| Just before the next cycle | 264 | 180 | 2.77% | <0.001% |

At the start of the break, less time has elapsed since the last dose of defactinib, the drug with the shorter half-life, so it has the higher fraction relative to its own reference. In this model, the fractions cross at 25% of their respective references six hours into the break. Samples collected at different points within the rest week can therefore represent different conditions for each drug.

## Concentration decline cannot establish overlap in pharmacological activity

The calculation uses published half-lives to illustrate timing. It omits absorption, multiple distribution phases, metabolites including active metabolites, and between-patient variation. The label gives a coefficient of variation of 171% for the defactinib half-life, so the small fractions in Table 1 cannot describe an individual patient. The label also says that the time course of pharmacodynamic response for both drugs remains incompletely characterized ([1](#ref-1)). Assessing overlap in activity would require concentration measurements and corresponding pharmacodynamic observations for both drugs.

## Reproduction materials

[Code and aggregate results](shared/avutometinib-defactinib-rest-week/avutometinib-defactinib-rest-week.zip).

## References

1. <a id="ref-1"></a>U.S. Food and Drug Administration. (2025). *AVMAPKI FAKZYNJA CO-PACK* [Package insert]. [https://www.accessdata.fda.gov/drugsatfda_docs/label/2025/219616s000lbl.pdf#page=2](https://www.accessdata.fda.gov/drugsatfda_docs/label/2025/219616s000lbl.pdf#page=2) [Avutometinib schedule; [Defactinib schedule](https://www.accessdata.fda.gov/drugsatfda_docs/label/2025/219616s000lbl.pdf#page=3); [Clinical pharmacology](https://www.accessdata.fda.gov/drugsatfda_docs/label/2025/219616s000lbl.pdf#page=18).]

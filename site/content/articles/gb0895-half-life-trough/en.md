The phase 3 SOLAIRIA-1 and SOLAIRIA-2 trials are evaluating a 300 mg subcutaneous dose of GB-0895, an antibody against thymic stromal lymphopoietin (TSLP), every 26 weeks. The sponsor’s filing reports a mean terminal half-life of about 98 days at 300 mg in phase 1 ([1](#ref-1)). An earlier conference report from the same study gives about 89 days ([2](#ref-2)). I used both values to estimate the fraction of concentration remaining at the end of the dosing interval.

## Calculating the fraction remaining from the interval and half-life

I assumed that each dose immediately adds the same increment to concentration, doses add linearly, and that concentration then declines as a single exponential. The interval in days divided by the half-life gives the number of halvings. Twenty-six weeks is 182 days, or 1.86 half-lives with a 98-day half-life. The predicted concentration just before the next dose is therefore \(2^{-182/98}\), about 27.6% of the preceding peak.

With repeated equal doses, some of the previous doses remain. If the fraction remaining after one interval is \(r\), the steady-state peak is \(1/(1-r)\) times the first peak, and the steady-state trough is \(r/(1-r)\) times the first peak. Table 1 shows the results for 26 weeks.

**Table 1. Model-based concentration ratios for repeated dosing every 26 weeks.**

| Half-life | Steady-state trough / peak | Steady-state peak / first peak | Steady-state trough / first peak |
| ---: | ---: | ---: | ---: |
| 89 days | 24.2% | 1.32 | 0.32 |
| 98 days | 27.6% | 1.38 | 0.38 |

## Concentration and duration of effect

The 27.6% in Table 1 uses the steady-state peak as the denominator. Using the first peak gives about 38%. Absorption takes time after a subcutaneous injection, and terminal half-life alone cannot determine the peak or absolute trough concentration. The 89-day and 98-day values come from separate reports. The difference between the rows does not represent a confidence interval for the estimated half-life.

The sponsor reports sustained suppression of inflammatory biomarkers after a single 300 mg dose ([1](#ref-1)). The concentration ratios cannot establish a threshold for pharmacological activity. Evaluating whether the 26-week regimen reduces asthma exacerbations requires clinical outcomes from randomized trials in severe asthma.

## Reproduction materials

[Code and aggregate results](shared/gb0895-half-life-trough/gb0895-half-life-trough.zip) also include hypothetical intervals of 13 and 39 weeks.

## References

1. <a id="ref-1"></a>Generate Biomedicines, Inc. (2026). *Form 424B4* [Prospectus]. U.S. Securities and Exchange Commission. [https://www.sec.gov/Archives/edgar/data/2100782/000119312526083190/generate_bio_424b4.htm](https://www.sec.gov/Archives/edgar/data/2100782/000119312526083190/generate_bio_424b4.htm) [ERS 2026 phase 1 poster: [https://generatebiomedicines.com/wp-content/uploads/2026/09/GB-0895-Asthma-Phase-1-study-ERS-Barcelona-2026-Final.pdf#page=1](https://generatebiomedicines.com/wp-content/uploads/2026/09/GB-0895-Asthma-Phase-1-study-ERS-Barcelona-2026-Final.pdf#page=1).]
2. <a id="ref-2"></a>Singh, D., et al. (2025). Late breaking abstract: GB-0895, a high-affinity anti-TSLP mAb, demonstrates prolonged half-life and sustained pharmacological activity supporting every 6-month dosing in asthma. *European Respiratory Journal*, *66*(Suppl 69), OA2332. [https://publications.ersnet.org/highwire_display/entity_view/node/713218/full](https://publications.ersnet.org/highwire_display/entity_view/node/713218/full) [Abstract. [Sponsor presentation, slide 7](https://cdn.generatebiomedicines.com/assets/ERS-2025-Late-Breaker-Presentation.pdf#page=7).]

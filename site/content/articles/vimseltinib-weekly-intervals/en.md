The U.S. vimseltinib label specifies twice-weekly dosing with at least 72 hours between doses. The reported elimination half-life is approximately six days ([1](#ref-1)). I held the weekly total constant and calculated how the spacing between doses changes the concentration fluctuation.

## Dividing the same weekly total three ways

In a one-compartment model, each dose immediately increases concentration by an amount proportional to the dose. Concentration then declines exponentially with a six-day half-life. I added the contribution from each dose and compared one week at steady state. I used two equal doses with alternating three- and four-day gaps as the reference and compared them with equal 3.5-day gaps and a hypothetical once-weekly schedule with the same weekly total. The weekly mean concentration is equal because the weekly total and clearance are fixed in this linear model.

**Table 1. Weekly peak and trough at steady state with a six-day half-life.**

| Gaps between doses | Peak / weekly mean | Trough / weekly mean |
| --- | ---: | ---: |
| 3 and 4 days | 1.245 | 0.784 |
| 3.5 and 3.5 days | 1.216 | 0.811 |
| 7 days | 1.458 | 0.650 |

In Table 1, the highest peak with alternating intervals follows the dose after the three-day gap. The lowest trough comes at the end of the four-day gap. In the hypothetical once-weekly scenario, the peak was roughly 17% higher and the trough roughly 17% lower than with the alternating three- and four-day gaps.

## What the trial compared

The phase 3 MOTION trial compared twice-weekly vimseltinib with placebo for symptomatic tenosynovial giant cell tumor ([2](#ref-2)). The trial allowed a minimum interval of 24 hours, whereas the current U.S. label specifies 72 hours. The once-weekly scenario in Table 1 was hypothetical and was absent from MOTION. It does not account for absorption time or between-patient variation, and it cannot determine which concentrations drive benefit or adverse events.

## Reproduction materials

[Code and aggregate results](shared/vimseltinib-weekly-intervals/vimseltinib-weekly-intervals.zip) also include sensitivity to half-lives of four and eight days.

## References

1. <a id="ref-1"></a>U.S. Food and Drug Administration. (2026, June). *ROMVIMZA prescribing information* [Package insert]. [https://www.accessdata.fda.gov/drugsatfda_docs/label/2026/219304s002lbl.pdf#page=2](https://www.accessdata.fda.gov/drugsatfda_docs/label/2026/219304s002lbl.pdf#page=2) [Dosage; [Pharmacokinetics](https://www.accessdata.fda.gov/drugsatfda_docs/label/2026/219304s002lbl.pdf#page=10).]
2. <a id="ref-2"></a>Gelderblom, H., Bhadri, V., Stacchiotti, S., Bauer, S., Wagner, A. J., van de Sande, M., Bernthal, N. M., López Pousa, A., Razak, A. A., Italiano, A., Ahmed, M., Le Cesne, A., Tinoco, G., Boye, K., Martín-Broto, J., Palmerini, E., Tafuto, S., Pratap, S., Powers, B. C., . . . Ravi, V. (2024). Vimseltinib versus placebo for tenosynovial giant cell tumour (MOTION): A multicentre, randomised, double-blind, placebo-controlled, phase 3 trial. *The Lancet*, *403*(10445), 2709–2719. [https://doi.org/10.1016/S0140-6736%2824%2900885-7](https://doi.org/10.1016/S0140-6736%2824%2900885-7)

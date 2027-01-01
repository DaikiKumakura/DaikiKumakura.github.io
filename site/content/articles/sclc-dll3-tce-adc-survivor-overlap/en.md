Suppose 60% and 50% of cells from the same starting population survive the TCE alone and the ADC alone, respectively. The fraction that would survive under each of the two treatments can be anywhere from 10% to 50%. Multiplying the survival rates to get 30% assumes independence between the two survival outcomes for a randomly selected cell.

## What the single-agent rates bound

Consider 100 hypothetical cells. For every cell, ask whether it would be alive at a fixed time under a T-cell engager (TCE) alone and under an antibody-drug conjugate (ADC) alone. This is a hypothetical pairing of outcomes. Aggregate survival rates from separate arms do not reveal the pairing.

Let A be the set that survives the TCE and B the set that survives the ADC. The overlap cannot exceed the size of the smaller set, 50. Because their union cannot exceed 100, at least \(60 + 50 - 100 = 10\) cells must be in both sets. All three examples reproduce the same single-agent rates.

| Scenario | Both | TCE only | ADC only | Neither |
| --- | ---: | ---: | ---: | ---: |
| Minimum overlap | 10 | 50 | 40 | 0 |
| Independent survival | 30 | 30 | 20 | 20 |
| Maximum overlap | 50 | 10 | 0 | 40 |

The hypothetical count of cells surviving both single agents varies fivefold between the endpoints. This range describes compatible pairings even if the aggregate rates are known exactly. Interpreting the overlap as survival under joint treatment would further assume that jointly treated cells survive if and only if they survive each single agent.

## What the public evidence measures

In small-cell lung cancer (SCLC), Mishra and colleagues reported heterogeneous DLL3 expression using single-cell RNA and circulating tumor cell analyses. [Figure 6F](https://pmc.ncbi.nlm.nih.gov/articles/PMC13067943/#F6) shows target co-expression counts. These describe target status but do not pair the survival outcomes that the same cell would have under both single-agent conditions ([1](#ref-1)).

Example 1 of published patent application WO2026193244A1 compares single-agent and sequential exposure conditions for the DLL3-directed TCE tarlatamab and the B7-H3-directed ADC YL201. Example 2 compares tumor burden. These examples describe aggregate outcomes by condition. Those examples do not provide matched data that would support a comparison of target-specific survivor composition between the single agents and joint treatment ([2](#ref-2)).

## Reproducing the calculation and scope

[Download the calculation code](shared/sclc-dll3-tce-adc-survivor-overlap/companion.zip). It uses only the Python standard library to enumerate the feasible partitions of 100 cells and check the bounds and independence value. The 60% and 50% rates are hypothetical. No drug-specific or patient-level estimate is derived. Testing survivor composition requires composition data measured under the conditions being compared in the same system.

## References

1. <a id="ref-1"></a> Mishra, A., Meador, C. B., Kikkeri, K., Cunneely, Q., Lin, M., Carmona-LaSalle, T. J., Huang, S.-B., Bell, R., Putaturo, V., Xia, W., Liang, J. H., Fang, J., San Vicente, S., Zielinski, C. E., Digumarthy, S. R., Hung, Y. P., Yeap, B. Y., Edd, J. F., Lawrence, M. S., . . . Haber, D. A. (2026). Circulating tumor cells predict response to the DLL3-targeting bispecific antibody tarlatamab. *Cancer Discovery*, *16*(5), 911–930. [https://doi.org/10.1158/2159-8290.CD-25-1483](https://doi.org/10.1158/2159-8290.CD-25-1483)
2. <a id="ref-2"></a> *Combination therapy for small cell lung cancer* (Patent application WO2026193244A1). (n.d.). Google Patents. [https://patents.google.com/patent/WO2026193244A1/en](https://patents.google.com/patent/WO2026193244A1/en) [Examples 1–2.]

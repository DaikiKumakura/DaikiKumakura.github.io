Counting kinase inhibitor development outcomes by target requires a unit of observation. This example restricts the comparison to US approvals for RET fusion-positive non-small-cell lung cancer (NSCLC). Cabozantinib was evaluated in a phase 2 trial in RET-rearranged lung cancer ([1](#ref-1)). Selpercatinib and pralsetinib have US approval records for this indication in 2020 ([2](#ref-2), [3](#ref-3)).

## Following drug–indication pairs

The observation is a drug–indication pair. The event is a recorded US approval for adults with metastatic RET fusion-positive NSCLC. No matching cabozantinib approval was identified within the observation period. An approval in another cancer would not be an event for this pair. The candidate set stays fixed while the calendar cutoff moves from the end of August to the end of December.

**Table 1.** Indication-specific records for three selected examples.

| Candidate | Event by 2020-08-31 | Event by 2020-12-31 |
| --- | --- | --- |
| Cabozantinib | No matching event | No matching event |
| Selpercatinib | 2020-05-08 | 2020-05-08 |
| Pralsetinib | No matching event | 2020-09-04 |
| Count in the example | 1/3 | 2/3 |

Even with three candidates in the denominator, the count changes from 1/3 to 2/3. “No matching event” records that an approval for this indication was not identified by that date. The label leaves the subsequent development status open.

## What a comparison across targets requires

These cases were selected to illustrate the accounting. They do not estimate the probability of approval for all RET development programs. Comparing targets requires a shared entry stage, distinct drug–indication pairs, and a common follow-up cutoff. Starting from approvals alone would omit development programs that had not reached approval.

## Data and code availability

The [reproducibility ZIP](shared/ret-nsclc-approval-denominator/companion.zip) contains the table inputs and Python code.

## References

1. <a id="ref-1"></a> Drilon, A., Rekhtman, N., Arcila, M., Wang, L., Ni, A., Albano, M., et al. (2016). Cabozantinib in patients with advanced RET-rearranged non-small-cell lung cancer: An open-label, single-centre, phase 2, single-arm trial. *The Lancet Oncology*, *17*(12), 1653–1660. [https://pmc.ncbi.nlm.nih.gov/articles/PMC5143197/](https://pmc.ncbi.nlm.nih.gov/articles/PMC5143197/)
2. <a id="ref-2"></a> U.S. Food and Drug Administration. (n.d.). *FDA approval summary: Selpercatinib for the treatment of lung and thyroid cancers with RET gene mutations or fusions*. PubMed. [https://pubmed.ncbi.nlm.nih.gov/33239432/](https://pubmed.ncbi.nlm.nih.gov/33239432/)
3. <a id="ref-3"></a> U.S. Food and Drug Administration. (n.d.). *Pralsetinib orphan drug designation and approval record*. [https://www.accessdata.fda.gov/scripts/opdlisting/oopd/detailedIndex.cfm?cfgridkey=634318](https://www.accessdata.fda.gov/scripts/opdlisting/oopd/detailedIndex.cfm?cfgridkey=634318) [Labeled indication and approval date.]

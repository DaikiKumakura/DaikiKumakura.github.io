## Equal counts, different lengths

Consider a library containing just two transcripts. In this simplified calculation, divide each count by its effective length in kilobases. Divide the resulting rates by their sum and multiply by one million.

| Transcript | Fragments | Effective length | Fragments per kb | TPM |
|---|---:|---:|---:|---:|
| A | 120 | 1 kb | 120 | 600,000 |
| B | 120 | 1.5 kb | 80 | 400,000 |

The longer transcript offers more positions for a fragment to come from. Equal fragment totals therefore imply different estimated abundances in this example.

## What changes between samples?

If A stays at 120 fragments and B rises to 360, A falls to 333,333 TPM (rounded). Its share fell even though its count did not. Neither value alone establishes a change in molecules per cell.

Keep the original quantification and effective lengths. A count model may require estimated counts and offsets. Feeding it rounded TPM discards the library scale. See [rsemverse](../software/rsemverse.html) for importing RSEM output.

## References

- [Wagner, Kin & Lynch (2012). Measurement of mRNA abundance using RNA-seq data.](https://pubmed.ncbi.nlm.nih.gov/22872506/)
- [Li & Dewey (2011). RSEM.](https://pubmed.ncbi.nlm.nih.gov/21816040/)

## A paired example

Four donors each contribute 250 cells of one type before treatment and 250 after treatment. Summing each gene within donor and condition yields eight columns, paired into **four contrasts**. Pooling all donors into just two columns loses the between-donor variation.

## What does the sum miss?

A small increase in most cells and a large increase in a few cells can produce the same total. A donor-level contrast answers a question about aggregate expression. A question about the fraction of responding cells needs information about the distribution within each donor.

Use the original counts with library-size adjustment for a count-based analysis. Taking an average of already log-transformed values estimates a different quantity. See [TPM and counts](tpm-vs-counts.html).

## References

- [Squair et al. (2021). Confronting false discoveries in single-cell differential expression.](https://pubmed.ncbi.nlm.nih.gov/34584091/)

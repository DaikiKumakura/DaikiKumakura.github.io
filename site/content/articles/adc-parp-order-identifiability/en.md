A preclinical study evaluated the B7-H4 antibody–drug conjugate AZD8205 together with the PARP1 inhibitor AZD5305 ([1](#ref-1)). The question here is whether comparisons of control, each monotherapy, and one combination condition determine the difference between two treatment orders.

## A combination contrast and an order contrast

For illustration, suppose the viable fractions at one time are 1 for control, 0.70 for drug A, 0.80 for drug B, and 0.40 for concurrent treatment. The multiplicative reference under independent reductions is 0.56. Concurrent treatment falls 0.16 below that reference.

Keeping these values fixed, the viable fractions for A then B and B then A could be 0.30 and 0.60, respectively, or the reverse. Both cases have identical observations for the four shared conditions in the example and order contrasts of minus 0.30 and plus 0.30. The numbers are hypothetical.

## What the comparison supports

Fixing the reference and observation time for concurrent treatment leaves the order contrast dependent on measurements of the two sequences. If the sequences also differ in spacing or observation time, differences associated with those factors must be distinguished from order.

## Data and code availability

Run `python analysis.py` from the [reproducibility ZIP](shared/adc-parp-order-identifiability/companion.zip) to obtain the values in the text.

## References

1. <a id="ref-1"></a> Kinneer K, Wortmann P, Cooper ZA, Dickinson NJ, Masterson L, Cailleau T, et al. Design and preclinical evaluation of a novel B7-H4-directed antibody-drug conjugate, AZD8205, alone and in combination with the PARP1-selective inhibitor AZD5305. Clin Cancer Res. 2023;29(6):1086. [Original source](https://doi.org/10.1158/1078-0432.CCR-22-2630).

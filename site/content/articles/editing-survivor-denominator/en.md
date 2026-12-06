Haapaniemi et al. reported a p53-mediated DNA damage response and cell-cycle arrest following CRISPR–Cas9 editing in immortalized human retinal pigment epithelial cells (RPE1) ([1](#ref-1)). How much does the edited fraction among cells measured at follow-up tell us about the fraction edited at the baseline time?

## Two ways to obtain the same follow-up fraction

Let $p$ be the fraction edited at baseline, after which we assume no new editing or changes in classification and $r$ the ratio of the net cell-count multipliers for edited and unedited cells over follow-up (edited divided by unedited). The unedited group’s multiplier is positive. In a hypothetical example without transitions between groups or measurement error, the edited fraction at follow-up is $pr/(pr+1-p)$.

An initial fraction of 40% with $r=1$ gives a follow-up fraction of 40%. An initial fraction of 25% with $r=2$ also gives 40%. Two populations can have the same observed fraction at follow-up despite different initial fractions. These values are illustrative.

## Defining the time and denominator

The follow-up fraction reflects both editing and which cells remain in the measured denominator. Comparing initial fractions requires the measurement time, the denominator definition, and evidence on changes in the two cell counts. The multiplier ratio is an illustrative assumption. The paper did not provide its value for this example, and the calculation does not estimate the contribution of p53.

## Data and code availability

Run `python analysis.py` from the [reproducibility ZIP](shared/editing-survivor-denominator/companion.zip) to check the illustrative calculation.

## References

1. <a id="ref-1"></a> Haapaniemi, E., Botla, S., Persson, J., Schmierer, B., & Taipale, J. (2018). CRISPR–Cas9 genome editing induces a p53-mediated DNA damage response. *Nature Medicine*, *24*(7), 927–930. [https://doi.org/10.1038/s41591-018-0049-z](https://doi.org/10.1038/s41591-018-0049-z)

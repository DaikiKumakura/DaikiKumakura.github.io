Fiore et al. reported about 20-fold and 16-fold expansion from baseline for engineered and control natural killer (NK) cells in [Fig. 3](https://www.nature.com/articles/s41392-026-02827-w#Fig3) and measured target-cell loss in separate experiments ([1](#ref-1)). The expansion ratio is 1.25. Carrying it into a separate killing experiment cannot establish the target’s cumulative exposure to NK cells.

## Two calculations produce the same target loss

For illustration, correct for target growth using a control and express the corrected surviving fraction as \(\exp(-kA)\). A is the time integral of the viable NK-cell count during the observation window. \(k\) is the killing coefficient per unit of that exposure. Let \(A = 1\) and \(k = 0.4\) in a reference case. The surviving fraction is 67.0%. Doubling either A alone or k alone gives a surviving fraction of 44.9%.

These numbers are illustrative. Under the model, target loss determines only the product kA. Identical final cell counts can still give different values of A if their earlier trajectories differ. Separating the two contributions requires viable NK-cell counts over time and target measurements matched by donor, target and observation window.

## Data and code availability

Run `python analysis.py` from the [reproducibility ZIP](shared/nk-cell-exposure-killing/companion.zip) to reproduce the calculations.

## References

1. <a id="ref-1"></a> Fiore, P. F., Forcelloni, S., Moretta, L., Assenza, M. R., Orecchia, P., Bilotta, M. T., Machwirth, M., Shpati, T., Sanvi, L. W., Haas, D., Vitozzi, S., Giansanti, M., Nazio, F., Tumino, N., Caruana, I., & Vacca, P. (2026). Multifunctional-engineered NK cells overcome tumor immunosuppression by combining PD-L1 and HLA-E targeting and endogenous IL15 production. *Signal Transduction and Targeted Therapy*, *11*(1), Article 269. [https://doi.org/10.1038/s41392-026-02827-w](https://doi.org/10.1038/s41392-026-02827-w)

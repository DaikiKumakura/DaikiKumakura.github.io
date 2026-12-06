If two cultures with different nutrient histories return to the same concentration, do their growth rates immediately converge? Nguyen et al. measured bacterial growth responses under fluctuating nutrient concentrations ([1](#ref-1)). This hypothetical example compares observation windows after a return to a common concentration to see when growth still records the earlier environment.

## Comparing two groups at the same concentration

All logarithms are natural. Let $X$ be positive biomass and $u=d\log X/dt$ its specific growth rate. In a static model, only the current nutrient concentration determines $u$. If the concentration stays the same in both groups, their increments in $\log X$ over windows of equal length are identical regardless of their initial biomass.

In a model with history, set $t=0$ when the concentrations become equal. Assume each group's $u$ relaxes toward the same equilibrium $u_*$ with time constant $\tau$, following $du/dt=(u_*-u)/\tau$. The difference in rates is the initial gap $\Delta u_0$ multiplied by $e^{-t/\tau}$. The difference $D$ in log growth over a window starting at $a$ and lasting $W$ is the integral of that rate gap.

$$
D(a,W)=\Delta u_0\,\tau e^{-a/\tau}(1-e^{-W/\tau}).
$$

## Delayed measurement reduces the gap

For illustration, set $\Delta u_0=0.4\ \mathrm{h}^{-1}$, $\tau=2\ \mathrm{h}$, and $W=1\ \mathrm{h}$. In Table 1, the last column is $e^D$, the ratio of the two groups' fold changes, each computed relative to its biomass at the start of that window.

**Table 1.** Comparison of hypothetical one-hour observation windows. The difference in log growth between groups is dimensionless.

| Window start (h) | Static model gap | History model gap | Ratio of biomass fold changes |
| ---: | ---: | ---: | ---: |
| 0 | 0 | 0.315 | 1.370 |
| 2 | 0 | 0.116 | 1.123 |
| 4 | 0 | 0.043 | 1.044 |

If the minimum distinguishable gap is set to 0.10 log units for illustration, the windows starting immediately and after two hours exceed it. The window starting after four hours falls below it. The threshold illustrates the calculation and does not estimate experimental power. For equal-length windows with different start times, a late-to-early gap ratio between 0 and 1 identifies $\tau$ under this model. The estimate becomes unstable when the gaps are of the same order as measurement error.

A gap after the return that exceeds what measurement error or within-group variation can explain contradicts a model in which current nutrient concentration alone determines growth. Other conditions that influence growth, such as pH and cell density, must be matched or measured. In this example a window that begins soon after the switch is more informative about the earlier environment.

## Data and code availability

The [reproducibility ZIP](shared/nutrient-return-growth-memory/companion.zip) contains the hypothetical inputs. Run `python analysis.py` with the Python 3 standard library to regenerate Table 1 and check it against numerical integration.

## References

1. <a id="ref-1"></a> Nguyen, J., Fernandez, V., Pontrelli, S., Sauer, U., Ackermann, M., & Stocker, R. (2021). A distinct growth physiology enhances bacterial growth under rapid nutrient fluctuations. *Nature Communications*, *12*(1), Article 3662. [https://doi.org/10.1038/s41467-021-23439-8](https://doi.org/10.1038/s41467-021-23439-8) · [Full text](https://pmc.ncbi.nlm.nih.gov/articles/PMC8209047/).

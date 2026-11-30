Metabolite concentration may rise while the substrate is falling. With a dissertation on microbial growth models as background ([1](#ref-1)), this note isolates the number of peaks under a declining production rate.

## Declining production and proportional removal

Write $M'=P(t)-kM$ for dimensionless concentration $M$ and time $t$. Let $k>0$ be constant and $P$ be positive, differentiable and strictly decreasing. The boundary between increase and decrease is $P/k$. With $D=M-P/k$, we have $D'=-kD-P'/k$. The integrating factor shows that $e^{kt}D$ is strictly increasing, so any crossing of zero is unique and from negative to positive. Since $M'=-kD$, any interior extremum is a peak, and there can be at most one. This argument does not establish that a peak exists.

## Which initial concentrations give a peak?

For illustration, set $k=1$ and $P(t)=e^{-t}$. Then $M(t)=(M(0)+t)e^{-t}$ and the derivative has the sign of $1-M(0)-t$. The interior peak occurs at $1-M(0)$ if $M(0)<1$. Otherwise the maximum occurs at the start.

**Table 1.** Hypothetical dimensionless example. The closed form was checked on a grid from 0 to 10 in increments of 0.001.

| Initial metabolite | Internal maximum time | Peak including time zero |
| ---: | ---: | ---: |
| 0.0 | 1.0 | 0.368 |
| 0.5 | 0.5 | 0.607 |
| 1.0 | None | 1.000 |
| 1.5 | None | 1.500 |

The conclusion depends on declining production and a constant removal coefficient. A measured trajectory with multiple peaks cannot be explained by imposing both assumptions. This example does not estimate biomass or residual substrate.

## Data and code availability

Run `python analysis.py` from the [reproducibility ZIP](shared/batch-metabolite-peak/companion.zip) to regenerate Table 1.

## References

1. <a id="ref-1"></a> Kumakura D. Functional specialization and phenotypic plasticity: a mathematical modeling approach to microbial growth dynamics [dissertation]. Hokkaido University; 2025. [DOI](https://doi.org/10.14943/doctoral.k16276).

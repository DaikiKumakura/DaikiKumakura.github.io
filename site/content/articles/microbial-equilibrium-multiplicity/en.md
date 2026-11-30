A model in which accumulated metabolites suppress growth can admit multiple equilibria under one set of external conditions. Starting from the model studied in the dissertation ([1](#ref-1)), this note counts positive roots when the metabolite-to-substrate concentration ratio is fixed at equilibrium.

## Expressing equilibrium as a single curve

Let $R$ be substrate concentration and $q>0$ the equilibrium metabolite-to-substrate concentration ratio. Let $R_c$ be the lower bound on substrate concentration for positive equilibria and set $z=s(R-R_c)>0$, where $s>0$ is the inverse concentration scale of inhibition. The reduced equilibrium condition is $G(z)=L$ with $G(z)=z(K_0+B\exp(-z))$. Here $K_0>0$ is the coefficient remaining in the limit of strong inhibition, $B>0$ is the additional contribution at $R_c$, and $L>0$ is proportional to supply.

The derivative is $G'(z)=K_0+B\exp(-z)(1-z)$. The factor $(z-1)\exp(-z)$ attains its maximum $\exp(-2)$ at $z=2$. Thus $G$ is strictly increasing when $B\leq e^2K_0$, giving one positive root. When $B>e^2K_0$, the curve has one local maximum and one local minimum. Three distinct positive roots exist exactly when $L$ lies strictly between those two values. At either endpoint a pair of roots coincides, leaving two distinct roots.

## Numerical example

For the rescaled example, use $q=(0.1+\sqrt{0.41})/2$, $R_c=0.2(1+q)$, $s=q$, $K_0=1$, $B=19\exp(-qR_c)$ and $L=17.1q$. Bisection on each monotonic interval gives the values in the table. This counts candidate positive equilibria. Determining where trajectories converge requires stability analysis of the original dynamics.

| Quantity | Value |
| --- | ---: |
| Local maximum | 7.405 |
| Supply level | 6.330 |
| Local minimum | 5.255 |
| Positive roots (dimensionless z) | 0.616, 2.243, 6.094 |

## Data and code availability

Run `python analysis.py` from the [reproducibility ZIP](shared/microbial-equilibrium-multiplicity/companion.zip) to reproduce the numerical example.

## References

1. <a id="ref-1"></a> Kumakura D. Functional specialization and phenotypic plasticity: a mathematical modeling approach to microbial growth dynamics [dissertation]. Hokkaido University; 2025. [DOI](https://doi.org/10.14943/doctoral.k16276).

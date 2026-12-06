A microbial growth model with environment-dependent allocation motivates the question ([1](#ref-1)). This illustrative linear system follows deviations from equilibrium while varying the allocation response time.

## Instantaneous and finite response

In dimensionless time, let $x$ be the state deviation, $y$ its smoothed response, and $p$ the allocation deviation. Consider the feedback system $x'=-x-kp$, $y'=x-y$, and $\tau p'=y-p$. Here $k>0$ sets feedback strength and $\tau>0$ is the allocation response time. The origin remains an equilibrium for every $\tau$. Instantaneous response at $\tau=0$ imposes $p=y$, giving stable eigenvalues $-1\pm i\sqrt{k}$.

For finite response the characteristic polynomial is $(s+1)^2(\tau s+1)+k$. All coefficients are positive, so the remaining Routh–Hurwitz criterion is $(2\tau+1)(\tau+2)>\tau(1+k)$. With $k=9$, the difference between the two sides is $2\tau^2-5\tau+2=2(\tau-0.5)(\tau-2)$. The equilibrium is unstable between response times 0.5 and 2.

**Table 1.** Stability for $k=9$. Time and coefficients are dimensionless.

| Response time | Stability determinant | Local behavior |
| ---: | ---: | --- |
| 0.25 | 0.875 | Stable |
| 0.50 | 0.000 | Imaginary pair |
| 1.00 | -1.000 | Unstable |
| 2.00 | 0.000 | Imaginary pair |
| 3.00 | 5.000 | Stable |

At either boundary one eigenvalue pair is imaginary and the remaining root is negative. In this system stability is lost as the response slows and recovered as it slows further. The coefficients are illustrative. The original growth model and any nonlinear periodic orbits require separate analysis.

## Data and code availability

Run `python analysis.py` from the [reproducibility ZIP](shared/microbial-switch-lag-stability/companion.zip) to check Table 1 and the boundary conditions.

## References

1. <a id="ref-1"></a> Kumakura, D. (2025). *Functional specialization and phenotypic plasticity: A mathematical modeling approach to microbial growth dynamics* [Doctoral dissertation, Hokkaido University]. [https://eprints.lib.hokudai.ac.jp/repo/huscap/all/95430/Daiki_Kumakura.pdf#page=21](https://eprints.lib.hokudai.ac.jp/repo/huscap/all/95430/Daiki_Kumakura.pdf#page=21) [Model equations.]

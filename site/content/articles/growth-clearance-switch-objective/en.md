In a hypothetical system that cannot grow and clear a metabolite at the same time, how long should growth take priority? A dissertation on microbial functional specialization provides the background ([1](#ref-1)). The example here uses a dimensionless model with one permitted switch.

## One switch with a fixed evaluation time

Set the evaluation time to $T=2$. Growth proceeds until $t$, and clearance occurs afterward. The growth component starts at 1, grows at rate 1, and then remains constant. The metabolite stays at 1 until the switch and then falls at rate 2. At the endpoint the growth component is $e^t$ and the metabolite is $e^{-2(T-t)}$. The objective subtracts the metabolite multiplied by a positive weight $w$ from the growth component.

The derivative with respect to $t$ is $e^t(1-2w e^{t-2T})$. The factor in parentheses decreases strictly, so any sign change is from positive to negative and occurs once. The maximizing time is $2T-\log(2w)$ clipped to $[0,T]$, using the natural logarithm.

## The maximizing time moves with the weight

**Table 1.** Hypothetical dimensionless model. The closed-form result was checked on a time grid of 0 through 2 in steps of 0.0001.

| Weight | Best switch time | Terminal objective |
| ---: | ---: | ---: |
| 2 | 2.000 | 5.389 |
| 10 | 1.004 | 1.365 |
| 30 | 0.000 | 0.451 |

A weight of 2 favors growth until the endpoint. A weight of 10 gives an interior switch, and a weight of 30 gives an immediate switch. In this example the weight determines the policy. The model omits buildup before the switch and switching costs. The comparison applies to the specified horizon and a single switch.

## Data and code availability

Run `python analysis.py` in the [reproducibility ZIP](shared/growth-clearance-switch-objective/companion.zip) to check Table 1.

## References

1. <a id="ref-1"></a> Kumakura D. Functional specialization and phenotypic plasticity: a mathematical modeling approach to microbial growth dynamics [dissertation]. Hokkaido University; 2025. [DOI](https://doi.org/10.14943/doctoral.k16276).

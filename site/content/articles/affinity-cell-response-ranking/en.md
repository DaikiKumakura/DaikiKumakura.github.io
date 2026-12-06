Boltz-2 predicts binding affinity between small molecules and proteins ([1](#ref-1)). Even with a correct affinity ranking, would the same ranking hold for intracellular target occupancy? A technical report describes an attempt to connect predictions to cellular assays ([2](#ref-2)). This note uses two hypothetical candidates to identify the quantity missing from an affinity-only comparison.

## Occupancy can reverse even with exact affinities

Assume one-to-one equilibrium binding and let $C$ be the free intracellular concentration and $K_d$ the dissociation constant, both in nM. Occupancy is $C/(C+K_d)$, so the ranking follows $C/K_d$.

**Table 1.** Occupancy for two hypothetical candidates.

| Candidate | Dissociation constant (nM) | Free intracellular concentration (nM) | Occupancy |
| --- | ---: | ---: | ---: |
| A | 10 | 1 | 9.1% |
| B | 50 | 50 | 50.0% |

Candidate A has one-fifth the dissociation constant of B. At equal free intracellular concentrations A would have higher occupancy. Here A has one-fiftieth the concentration, enough to reverse the ranking. The occupancy formula depends on equilibrium and the stated free concentration.

## What a cellular benchmark would require

This example does not estimate the mapping from occupancy to cellular response. Even if a shared monotonic mapping were assumed, affinity alone would leave the response ranking undetermined. Evaluating ranking on unseen scaffolds requires compound-level links between predictions and measured responses at the same target and under comparable cellular conditions. All values here are hypothetical.

## Data and code availability

Run `python analysis.py` in the [reproducibility ZIP](shared/affinity-cell-response-ranking/companion.zip) to regenerate Table 1.

## References

1. <a id="ref-1"></a> Passaro, S., Corso, G., Wohlwend, J., Reveiz, M., Thaler, S., Somnath, V. R., Getz, N., Portnoi, T., Roy, J., Stark, H., Kwabi-Addo, D., Beaini, D., Jaakkola, T., & Barzilay, R. (2025, June 18). *Boltz-2: Towards accurate and efficient binding affinity prediction* [Preprint]. openRxiv. [https://doi.org/10.1101/2025.06.14.659707](https://doi.org/10.1101/2025.06.14.659707)
2. <a id="ref-2"></a> Beaini, D. (2026). *I ran Boltz-2 100 million times to check if it can simulate cell biology* [Technical report]. Valence Labs. [https://valencelabs.substack.com/p/i-ran-boltz-2-100-million-times-to](https://valencelabs.substack.com/p/i-ran-boltz-2-100-million-times-to)

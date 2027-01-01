Even a potent inhibitor of salt-inducible kinase 2 (SIK2) can inhibit SIK1 or SIK3 at higher concentrations. I used the publicly reported human-enzyme ADP-Glo measurements for NTX-147 and NTX-856 to illustrate how desired and tolerated inhibition levels constrain concentration ([1](#ref-1)).

## Can 90% and 10% be met at the same time?

Let free concentration be $C$, with inhibition for each isoform modeled as $C^h/(C^h+K^h)$. Here $K$ is the modeled half-maximal concentration and $h$ is a common Hill slope. This illustrative calculation substitutes the rounded apparent inhibition constants $K_{i,app}$ in poster Table 1 for $K$.

The lower bound for at least 90% SIK2 inhibition is $9^{1/h}K_2$. The upper bound for no more than 10% inhibition of both SIK1 and SIK3 is $\min(K_1,K_3)/9^{1/h}$. The bounds coincide when the limiting off-target to SIK2 potency-parameter ratio equals $9^{2/h}$. At $h=1$, a ratio of at least 81 is required.

| Compound | SIK2 potency parameter (nM) | Limiting off-target parameter (nM) | Model interval at \(h = 1\) (nM) | Critical h |
|---|---:|---:|---:|---:|
| NTX-147 | 2 | 240 (SIK3) | 18.0–26.7 | 0.918 |
| NTX-856 | 3 | 320 (SIK1) | 27.0–35.6 | 0.941 |

**Table 1.** Illustrative calculations using rounded constants measured in the same assay format. The bounds coincide at the critical slope.

## Potency rankings and concentration intervals convey different information

SIK3 determines the upper bound for NTX-147 and SIK1 for NTX-856. At an assumed Hill slope of 0.8, the lower bound exceeds the upper bound for both compounds. At 1.2, the model intervals widen to 12.5–38.5 nM and 18.7–51.3 nM, respectively. The inputs do not estimate the actual slopes. Ratios recalculated from the rounded constants need not match the fold selectivity reported on the poster.

These intervals are conditional on the model and the biochemical inputs. Enzyme-assay constants, intracellular free concentration and human tissue exposure require separate evidence. This calculation does not estimate dose or clinical selectivity.

## Data and code availability

The [reproducibility ZIP](shared/sik2-selectivity-window/companion.zip) contains the rounded inputs and calculation. Extract the ZIP and run `python analysis.py`.

## References

1. <a id="ref-1"></a> Zhang, Y., Collis, L., Kumar, S., et al. (2026). *Selective SIK2 inhibition suppresses intestinal inflammation and promotes mucosal healing in models of colitis* [Poster P0115]. ECCO 2026. [https://www.nimbustx.com/wp-content/uploads/Zhang_SIK2-Pharmacology_ECCO-2026_Final.pdf#page=1](https://www.nimbustx.com/wp-content/uploads/Zhang_SIK2-Pharmacology_ECCO-2026_Final.pdf#page=1) [Poster, Table 1.]

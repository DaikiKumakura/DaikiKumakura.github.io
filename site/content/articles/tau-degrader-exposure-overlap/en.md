The SELFTAC development concept has two small molecules reversibly assemble in the brain. The developer identifies pathological tau as its first target ([1](#ref-1)). Its description provides no measured unbound brain exposure or association constants. This note uses a model to ask when a timing difference reduces assembly opportunity at unchanged component exposure.

## The same combined AUC can give different overlap

In a common brain compartment, let unbound A follow $a e^{-kt}$ from time zero, and B follow $b e^{-k(t-\Delta)}$ from delay $\Delta$, with zero B before then. Here $a,b$ are the respective concentrations at arrival, and $k$ is their common elimination rate constant. When assembly does not appreciably deplete either component, assembly rate is proportional to their concentration product.

Integrating the product over all time gives $ab e^{-k\Delta}/(2k)$. With linear dissociation and loss of the assembled complex, and complex concentration zero initially and at infinite time, its AUC is proportional to that integral. Fixing the sum of the precursor AUCs fixes $a+b$, so $ab$ is maximal at $a=b$. For concentration ratio $r=a/b$ and delay $d$ in half-lives of A, overlap relative to equal allocation and simultaneous arrival is $4r/(1+r)^2 \cdot 2^{-d}$.

| Delay (half-lives of A) | Relative overlap at \(A{:}B = 1{:}1\) | Relative overlap at \(A{:}B = 3{:}1\) |
|---|---:|---:|
| 0 | 100.0% | 75.0% |
| 0.5 | 70.7% | 53.0% |
| 1 | 50.0% | 37.5% |
| 2 | 25.0% | 18.8% |

**Table 1.** Integrated unbound concentration product relative to the maximal overlap in this example.

A delay of one half-life and a 3:1 ratio give 37.5% of that overlap at the same combined AUC. The result does not quantify the fraction of tau degraded. Converting complex AUC to tau reduction requires information about target binding, saturation of induced degradation, baseline degradation, and replenishment. The formula does not directly apply with substantial precursor depletion, different half-lives, or poor colocalization in the brain.

## Data and code availability

Run `python analysis.py` from the [reproducibility ZIP](shared/tau-degrader-exposure-overlap/companion.zip) to reproduce Table 1. An independent numerical integral checks the equal-allocation case.

## References

1. <a id="ref-1"></a> Oyster Therapeutics. (n.d.). *SELFTAC platform and tau program*. [https://oyster-tx.com/#solve](https://oyster-tx.com/#solve) [Platform description.]

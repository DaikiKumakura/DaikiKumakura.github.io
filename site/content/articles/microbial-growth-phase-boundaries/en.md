A six-phase description of a culture curve uses extrema in the growth rate and acceleration of cell density $N$ as landmarks. In Figure 2 of the dissertation, the transition from positive to negative $N'$ separates the positive and negative stationary phases ([1](#ref-1)). I use the same model to find a condition under which lowering initial substrate removes this boundary.

## When cell density decreases from the start

Let $R$ be substrate amount, $p$ the fraction allocated to growth, and $K(M)$ the positive carrying capacity at metabolite amount $M$. The model gives $N'/N=\mu a_1 R p(1-N/K(M))-d$, where $d$ is the death rate. Without substrate inflow, consumption implies $R(t)\leq R(0)$. For $0\leq p\leq1$ and $N\geq0$, positive $N$ satisfies

$$
N'/N\leq\mu a_1 R(0)-d.
$$

If the right-hand side is negative, $N$ strictly decreases at all times. The rate crossing at the end of the positive stationary phase in Figure 2 cannot occur. This is a sufficient condition. A positive right-hand side leaves the outcome dependent on allocation and density.

## Changing only initial substrate in the Figure 3 setting

I used the zero-inflow coefficients of Figure 3. Values are on the model's scale, with time in minutes. With $\mu=1$, $a_1=0.00025$, and $d=0.01$, the boundary in the inequality is $R(0)=40$. I compared $R(0)=100$ from Figure 3 with $R(0)=20$. Initial cell density was 0.1 and initial metabolite amount was zero. I integrated the three model equations to 2,000 min with fourth-order Runge–Kutta and evaluated $N'$ from the model at each grid point.

**Table 1.** Results at a 0.25 min step. The boundary time is the later grid point at which the sign change was detected.

| Initial substrate | Max. cell density | First positive-to-nonpositive boundary (min) | Cell density at 2,000 min |
| ---: | ---: | ---: | ---: |
| 100 | 1.24264 | 356.75 | 0.16270 |
| 20 | 0.10000 | None | 0.00000354 |

At a 0.5 min step, the boundary for the first trajectory was detected at 357.0 min. For $R(0)=20$, the analytic lower bound on the decay rate is 0.005 per minute, giving an upper bound of $0.1e^{-10}$, or about 0.00000454, at 2,000 min. The numerical result is within that bound. Extending observation does not recover this phase boundary when no growth occurs. The result concerns the model and does not estimate a culture's observed survival time or establish a universal phase classification.

## Data and code availability

Run `python analysis.py` from the [reproducibility ZIP](shared/microbial-growth-phase-boundaries/companion.zip) to regenerate Table 1 and the step-size comparison.

## References

1. <a id="ref-1"></a> Kumakura, D. (2025). *Functional specialization and phenotypic plasticity: A mathematical modeling approach to microbial growth dynamics* [Doctoral dissertation, Hokkaido University]. [https://eprints.lib.hokudai.ac.jp/repo/huscap/all/95430/Daiki_Kumakura.pdf#page=19](https://eprints.lib.hokudai.ac.jp/repo/huscap/all/95430/Daiki_Kumakura.pdf#page=19) [Model; Fig. 2: [https://eprints.lib.hokudai.ac.jp/repo/huscap/all/95430/Daiki_Kumakura.pdf#page=33](https://eprints.lib.hokudai.ac.jp/repo/huscap/all/95430/Daiki_Kumakura.pdf#page=33); Fig. 3: [https://eprints.lib.hokudai.ac.jp/repo/huscap/all/95430/Daiki_Kumakura.pdf#page=34](https://eprints.lib.hokudai.ac.jp/repo/huscap/all/95430/Daiki_Kumakura.pdf#page=34).]

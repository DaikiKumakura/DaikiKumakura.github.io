The CellCompass preprint presents a framework for deciding whether to reuse a cell dynamics model or extend it to account for additional measurements ([1](#ref-1)). Its public abstract describes a simulated benchmark and applications to real data. Here, a dimensionless example separates adding a measurement time from observing the breakdown by state.

## Two transition rates indistinguishable in the total

Normalize the population across two states to one and consider a one-way transition from state 1 to state 2. Start at $(x_1,x_2)=(1,0)$ and let $k$ be the constant transition rate. At time $t$, $x_1=e^{-kt}$ and $x_2=1-e^{-kt}$. Compare $k=0.2$ and $k=1.0$.

The total $x_1+x_2$ is one at every time, so adding any number of time points cannot distinguish the models. Measuring state 1 separately at time one gives predictions of 0.8187 and 0.3679, a gap of 0.4509 before rounding the individual values. With the same initial state, no loss, and a constant one-way transition, an exact measurement of positive $x_1$ at $t>0$ determines the rate as $k=-\log(x_1)/t$.

## A different measurement and a different model

Adding a state-specific measurement to the total separates the predictions here. With noisy observations, the gap needs to be assessed relative to measurement error. Reverse transitions or different growth rates by state change the model, and the rate formula no longer applies. Specify which candidates the observation distinguishes and assess identifiability again when the structure changes.

The numbers come from the synthetic example. The discussion of CellCompass draws on the public abstract. Its benchmark and real-data results were not recomputed.

## Data and code availability

Extract the [reproduction ZIP](shared/cellcompass-measurement-identifiability/companion.zip) and run `python analysis.py` using the Python standard library.

## References

1. <a id="ref-1"></a> Zhang, Z., Wang, Z., Tian, Q., Zhou, B., Zhou, T., Nie, Q., & Zhou, P. (2026, October 27). *Building virtual cell dynamics that evolve with biological measurements* [Preprint]. openRxiv. [https://doi.org/10.64898/2026.10.23.761350v1](https://doi.org/10.64898/2026.10.23.761350v1)

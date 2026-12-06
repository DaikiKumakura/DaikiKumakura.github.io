Yeung et al. examined how gene arrangement and orientation relate to expression in synthetic gene networks ([1](#ref-1)). When two signals cross the same cutoff at different inputs, does that establish a difference in the underlying state transition?

## A shift due only to readout scaling

Let $x$ be a dimensionless input, with $x\ge 0$, and let $s=x/(1+x)$ represent state. Two hypothetical systems share this state curve, with measured signals $y=as$ and scale factors $a=1$ and $a=2$. The inputs that give a signal of 0.5 are 1 and 1/3, respectively. Yet the state reaches its halfway point at input 1 in both systems.

Dividing each signal by its own saturation value $a$ makes both normalized halfway points occur at 1. This works in the example because the measurement differs by a constant multiplier. The example assigns one state to each input and varies continuously. The equation includes neither bistability nor history-dependent switching. Input-dependent backgrounds or nonlinear readouts need additional calibration.

## Interpreting signal and state

The calculation is an illustration rather than a reanalysis of the effects of gene arrangement. It distinguishes a threshold defined on the measured signal from one defined on the underlying state. Evaluating history-dependent switching requires comparing responses to increasing and decreasing input under comparable measurement conditions and checking how the signal represents state.

## Data and code availability

Run `python analysis.py` from the [reproducibility ZIP](shared/toggle-readout-threshold/companion.zip) to check the illustrative calculation.

## References

1. <a id="ref-1"></a> Yeung, E., Dy, A. J., Martin, K. B., Ng, A. H., Del Vecchio, D., Beck, J. L., Collins, J. J., & Murray, R. M. (2017). Biophysical constraints arising from compositional context in synthetic gene networks. *Cell Systems*, *5*(1), 11–24.e12. [https://doi.org/10.1016/j.cels.2017.06.001](https://doi.org/10.1016/j.cels.2017.06.001)

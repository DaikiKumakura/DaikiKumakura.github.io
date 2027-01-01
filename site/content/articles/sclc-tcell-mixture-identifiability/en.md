Even at a fixed T-cell count, the aggregate response can change with the mixture if the subsets contribute differently. One measurement at a 50:50 mixture cannot distinguish which subset contributes more. In the hypothetical example below, two models agree on 40% at an equal split but predict 52% and 28% when γδ cells make up 80% of the mixture.

## What an equal mixture tells us

A preclinical study in small-cell lung cancer (SCLC) reported that γδ T cells can contribute to tumor cell killing redirected by tarlatamab, a DLL3-directed T-cell engager. Predicting the whole-population response as the mixture changes requires separate evidence about the contributions of the two subsets. The public abstract did not provide numerical outcomes across the mixture fractions needed for that comparison ([1](#ref-1)).

Assume that an aggregate outcome in a fixed setting is a weighted average of subset-specific values. If \(p\) is the γδ fraction and a and g are the αβ and γδ values, the aggregate outcome is (\(1 - p\))a + pg. Observing 40% at \(p = 0.5\) gives \(a + g = 80\%\). At \(p = 0.8\), the prediction is \(0.2a + 0.8g = 0.16 + 0.6g\), so it depends on \(g\).

| Scenario | αβ value | γδ value | γδ fraction 50% | γδ fraction 80% |
| --- | ---: | ---: | ---: | ---: |
| A | 20% | 60% | 40% | 52% |
| B | 60% | 20% | 40% | 28% |

The two predictions differ by 24 percentage points. If both subset values are constrained to 0–100%, then \(g\) can be anywhere from 0% to 80%. Under the weighted-average assumption, the range of predictions at an 80% γδ fraction is therefore 16–64%, given only the 40% outcome at the equal mixture.

## What two measured mixtures add

Under the weighted-average assumption, with two distinct known mixtures and all other conditions held fixed, the slope of this model is the difference in aggregate outcomes divided by the difference in γδ fractions. For example, if outcomes of 40% and 52% were observed at fractions of 50% and 80%, the slope would be \(0.12 \div 0.30 = 0.40\), yielding \(a = 20\%\) and \(g = 60\%\). Assessing the fitted model requires a measurement at a mixture fraction held out from that calculation. The closer the two fractions, the more measurement error in the outcome difference affects the slope.

## Reproducing the calculation and scope

[Download the calculation code](shared/sclc-tcell-mixture-identifiability/companion.zip). The script reproduces the table, bounds, and two-point calculation using exact fractions in Python. All the values are hypothetical. Actual killing can depend on interactions between subsets or on time, so the weighted-average assumption itself requires empirical validation.

## References

1. <a id="ref-1"></a> Ng, J., You, Y., Zhang, T. Z., Hess, J. B., Best, S. A., Caneborg, A., Schmiel, M., Diepstraten, S. T., Spelman, T., Gray, J. I., Godfrey, D. I., Wu, Y., Tothill, R. W., Anttila, C. J., Baldwin, T. M., Naik, S. H., Amann-Zalcenstein, D., Kersbergen, A. J., Leong, T. L., . . . Sutherland, K. D. (2026). γδ T cells modulate anti-tumor immunity in small cell lung cancer. *Cancer Cell*, *44*(10), 1963–1980.e9. [https://doi.org/10.1016/j.ccell.2026.08.015](https://doi.org/10.1016/j.ccell.2026.08.015)

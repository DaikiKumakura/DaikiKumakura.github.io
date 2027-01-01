## Definition

**Ctrough** (trough concentration) is the drug concentration immediately before the next dose. **Cmin** is the lowest concentration anywhere in the dosing interval. At steady state they are written **Ctrough,ss** and **Cmin,ss**.

They coincide when the concentration falls steadily until the next dose, as after an IV bolus. They can differ when absorption is delayed: the concentration keeps falling after the dose until the drug starts to be absorbed, so the minimum comes shortly after dosing.

Sampling matters too. A pre-dose sample taken early may not represent the end of the interval, and with sparse samples the smallest observed value can exceed the true minimum.

## How it differs from other exposure measures

- **Cmax:** the highest concentration in the interval (the peak).
- **Cavg:** AUC over the interval divided by the interval length. For linear PK at steady state, it equals the average systemic input rate divided by clearance.
- **Cmin:** the minimum within the interval. The observed minimum depends on the sampling times.
- **AUC:** the area under the concentration–time curve over the interval.

## Why the dosing interval matters

With repeated IV boluses in a linear one-compartment model at steady state, lengthening the interval at the same average exposure raises the peak and lowers the trough. In the [simulation of anti-PD-1 regimens](../writing/fixed-vs-weight-dosing-en.html), 400 mg every 6 weeks of pembrolizumab had nearly the same average concentration as 200 mg every 3 weeks, but a lower trough. Whether the trough or the average concentration is the right criterion depends on the exposure–response relationship, which that analysis does not settle. The [tarlatamab analysis](../writing/tcell-engager-regimen-design-en.html) shows the same direction for an interval change at constant dose intensity.

## Related terms

[Dosing interval notation (Q2W, Q3W, Q4W)](dosing-interval-notation.html) and [fixed versus weight-based dosing](fixed-vs-weight-based-dosing.html).

## References

- [FDA. Exposure–Response Relationships: Study Design, Data Analysis, and Regulatory Applications. 2003.](https://www.fda.gov/regulatory-information/search-fda-guidance-documents/exposure-response-relationships-study-design-data-analysis-and-regulatory-applications)
- [FDA. Bioavailability Studies Submitted in NDAs or INDs, PDF p. 30 (2022).](https://www.fda.gov/media/121311/download#page=30)

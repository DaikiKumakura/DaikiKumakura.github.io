## Definition

At steady state, **Ctrough,ss** is the end-of-interval value. A pre-dose sample taken early may not represent that time. **Cmin,ss** depends on the entire profile. With sparse samples, the smallest observed value can exceed the true minimum.

## How it differs from other exposure measures

- **Cmax:** the highest concentration in the interval (the peak).
- **Cavg:** AUC over the interval divided by the interval length. For linear PK at steady state, it equals the average systemic input rate divided by clearance.
- **Cmin:** the minimum within the interval. The observed minimum depends on the sampling times.
- **AUC:** the area under the concentration–time curve over the interval.

## Why the dosing interval matters

In the linear IV bolus example above, if the interval is lengthened while the average exposure is kept the same, the peak rises and the trough falls. In the [simulation of anti-PD-1 regimens](../writing/fixed-vs-weight-dosing-en.html), 400 mg every 6 weeks of pembrolizumab had nearly the same average concentration as 200 mg every 3 weeks, but a lower trough. Whether the trough or the average concentration is the right criterion depends on the exposure–response relationship, which that analysis does not settle. The [tarlatamab analysis](../writing/tcell-engager-regimen-design-en.html) shows the same direction for an interval change at constant dose intensity.

## Related terms

[Dosing interval notation (Q2W, Q3W, Q4W)](dosing-interval-notation.html) and [fixed versus weight-based dosing](fixed-vs-weight-based-dosing.html).

## References

- [FDA. Exposure–Response Relationships: Study Design, Data Analysis, and Regulatory Applications. 2003.](https://www.fda.gov/regulatory-information/search-fda-guidance-documents/exposure-response-relationships-study-design-data-analysis-and-regulatory-applications)
- [FDA. Bioavailability Studies Submitted in NDAs or INDs, PDF p. 30 (2022).](https://www.fda.gov/media/121311/download#page=30)

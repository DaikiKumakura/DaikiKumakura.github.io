Maps of Levent Alpöge's published Lean formalization of the Riemann Hypothesis serve different purposes. Naskręcki's atlas helps readers navigate the argument. Lžičař's map uses references in compiled types and proof bodies ([1](#ref-1), [2](#ref-2), [3](#ref-3)). The distance between points depends on the layout. Each map defines what its edges represent.

## A reference and a node on every path

Direct arrows from the referencing declaration to the one it references. In a fictional graph, T references A and B, and both A and B reference C. There are two reference paths from T to C. One goes through A, and the other goes through B. A declaration dominates C when every path from T to C passes through it. Neither A nor B dominates C. Semantic proximity based on similar names or shared topics establishes neither a reference nor dominance.

Lean's kernel checks a declared statement and proof term in a specified environment. A dependency map helps readers locate references. Checking the scope of a proof also requires inspecting the target statement and its assumptions. This article does not independently check the actual formalization.

## What changes for claims supported by observations?

A biological paper's conclusion can also be traced to measurements, analyses, and study design. For example, formalizing a formula for a difference in group means can verify the calculation. Interpreting that difference causally also requires evidence about group assignment and the handling of missing data. Whether a calculation meets its specification and whether study conditions support a conclusion are separate checks. In an evidence diagram, ask whether an edge represents a formula reference, an assumption, or observational support.

## Data and code availability

Extract the [reproduction ZIP](shared/proof-map-evidence-dependencies/companion.zip) and run `python analysis.py` with the Python standard library to enumerate the paths in the fictional graph.

## References

1. <a id="ref-1"></a> Lean community. (n.d.). *Riemann Hypothesis formalization repository* [Computer software]. GitHub. [https://github.com/leanprover-community/riemann-hypothesis](https://github.com/leanprover-community/riemann-hypothesis) [Source and revision history.]
2. <a id="ref-2"></a> Naskręcki, B. (n.d.). *Riemann proof atlas*. [https://nasqret.github.io/riemann-proof-atlas/daily.html](https://nasqret.github.io/riemann-proof-atlas/daily.html) [Atlas history.]
3. <a id="ref-3"></a> Lžičař, M. (n.d.). *Riemann proof map* [Computer software]. GitHub. [https://github.com/mireklzicar/riemann-proof-map](https://github.com/mireklzicar/riemann-proof-map) [Graph construction and viewer.]

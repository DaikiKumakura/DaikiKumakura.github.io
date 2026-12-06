A preprint compared scores on the 23-task Practical Molecular Optimization benchmark with a budget of 50 scoring calls per task. The reported aggregate sums top-1 AUC, the area under the running-best score curve, across the 23 tasks. This comparison uses the single seed-0 run in Table 5. An LLM given task names, descriptions, and reference compounds scored 14.44 in aggregate, and a deterministic reference-access baseline without an LLM scored 12.16 ([1](#ref-1)). The baseline reaches about 84% of the full score. That ratio leaves open how the scores differ across tasks.

## Counting task-level differences

I used the two per-task score columns in the source [Table 5](https://arxiv.org/html/2611.08522v1#A4.T5) and subtracted the baseline from the LLM condition. At the published precision, the LLM condition scored higher on 10 of 23 tasks, tied on 10, and scored lower on three. Ties are equality at the displayed precision.

The rounded inputs give a net gap of 2.276 points across 23 tasks. The three largest positive gaps were QED (0.882), perindopril MPO (0.633), and ranolazine MPO (0.392), which sum to 1.907 points. The remaining 20 differences sum to 0.369 points. Removing the three largest differences is a descriptive calculation chosen after observing the scores. It does not measure how the gap would reproduce on another benchmark.

## What the conditions compare

In the same report, an LLM condition without task names or reference compounds scored 4.85. A condition that described the form of the scoring function and the direction of optimization while withholding identifying information scored 5.39 ([1](#ref-1)). These comparisons alter different information from the comparison with the reference-access baseline. The gap between 14.44 and 12.16 compares two published search procedures and cannot isolate the effect of LLM reasoning.

The original three-seed check covered eight tasks and a different pair of conditions. The retrieval comparison was outside its scope. I recalculated the rounded scores in the public table. I did not rerun the models or evaluate additional compounds. Task-level differences show where the aggregate score comes from.

## Reproduction materials

[Aggregation code and results](shared/pmo-retrieval-score-gaps/pmo-retrieval-score-gaps.zip).

## References

1. <a id="ref-1"></a>Qin J, Luo Z, Chen C, Xu Z. What Are LLM Agents Actually Learning on Low-Budget Molecular Optimization Benchmarks? arXiv. 2026. [Preprint, version 1](https://arxiv.org/abs/2611.08522v1). [Per-task results, Table 5](https://arxiv.org/html/2611.08522v1#A4.T5).

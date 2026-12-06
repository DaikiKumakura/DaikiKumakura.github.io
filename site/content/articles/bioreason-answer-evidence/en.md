On the Kyoto Encyclopedia of Genes and Genomes (KEGG)-derived task in the BioReason paper, accuracy for the Evo2 and Qwen3-4B combination rose from 95.17% without additional reinforcement learning to 98.28% with it. The test set contained 290 items. The results table and the training reward specify what that difference measures ([1](#ref-1)).

## What the table can count across 290 items

We checked the numbers in [Table 1](https://openreview.net/pdf/b440ce6c896fafc49a94e23b3af12c4501c8b7b4.pdf#page=8) against integer correct-answer counts divided by 290 and rounded to two decimal places. The counts compatible with 95.17% and 98.28% are 276 and 285. The difference is nine items, or about 3.10 percentage points. This calculation does not use individual prediction logs. Even assuming both configurations answered the same 290 items, between 9 and 14 items may have changed from incorrect to correct, and between 0 and 5 may have changed in the other direction. The totals do not identify which items changed ([1](#ref-1)).

The 3.10-point change comes from 9 divided by 290. Subtracting the two separately rounded percentages gives 3.11 points.

## Treat final answers and explanations as separate observations

[Appendix A.3](https://openreview.net/pdf/b440ce6c896fafc49a94e23b3af12c4501c8b7b4.pdf#page=18) describes a Group Relative Policy Optimization (GRPO) reward based on the final answer's string match, concision, and output format. The reward description alone does not quantify the fraction of individual statements in an explanation that agree with their sources. If 90 of 100 final answers were correct and 30 explanations were traceable to supporting sources, between 20 and 30 items could meet both criteria. This is a hypothetical example of counting two criteria separately and does not measure BioReason explanation quality ([1](#ref-1)).

An explanation assessment needs criteria for determining which statements agree with the cited evidence. The results can then be tabulated jointly with final-answer correctness. The paper's accuracy figures compare answer performance on the specified test set. Evidential support for explanations requires separately scored observations.

## Data and code availability

Extract the [reproduction ZIP](shared/bioreason-answer-evidence/companion.zip) and run `python analysis.py` to recompute integer counts compatible with the rounded percentages and the bounds implied by the totals. The model and its explanations were not evaluated here.

## References

1. <a id="ref-1"></a> Fallahpour, A., Magnuson, A., Gupta, P., et al. (n.d.). *BioReason: Incentivizing multimodal biological reasoning within a DNA-LLM model* [Manuscript]. OpenReview. [https://openreview.net/pdf/b440ce6c896fafc49a94e23b3af12c4501c8b7b4.pdf#page=8](https://openreview.net/pdf/b440ce6c896fafc49a94e23b3af12c4501c8b7b4.pdf#page=8) [Table 1; Appendix A.3: [https://openreview.net/pdf/b440ce6c896fafc49a94e23b3af12c4501c8b7b4.pdf#page=18](https://openreview.net/pdf/b440ce6c896fafc49a94e23b3af12c4501c8b7b4.pdf#page=18).]

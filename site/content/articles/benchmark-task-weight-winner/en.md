When rankings rely on a mean score across tasks, the weights can affect the result. In a frozen release of a Portuguese-language multiple-choice benchmark, 14 models answered the same 5,196 items across seven tasks ([1](#ref-1)). I rescored the public predictions and checked whether task weights alone could change the winner.

## Rescoring the same items

I checked each public prediction file against the SHA-256 digest in the ranking record. The reports also agreed on the dataset revision, task input hashes, and sequence of reference labels. For each task I calculated recall separately for each reference class and averaged those recalls equally to obtain balanced accuracy. The benchmark’s equal-weight score averages those values across seven tasks.

Saracura PT-BR 4B led with 72.91 points, and Saracura PT-BR v0 followed with 68.48. The published ranking gives the runner-up 68.49. Rounding the task values before averaging reproduces the published score. The calculations below use unrounded task scores.

## The winner led on all seven tasks

Omitting each task in turn left the same model at the top in all seven cases. More directly, the winner outscored all 13 challengers on every task. On the fact-checking task, for example, the two leading models had balanced accuracies of 45.75% and 44.82%. The smallest of the 91 pairwise gaps was about 0.033 percentage points, against kev-4b on offensive-language classification.

A weighted mean of positive score gaps stays positive whenever the weights are nonnegative and sum to one. Even putting all the weight on one task could not tie the leader in this release. Comparing the models task by task reveals whether the lead can change hands under reweighting.

This result applies to the 14 published submissions, seven tasks, and fixed scoring rule. Both leading models were fine-tuned on the benchmark training splits, and some models used a 48-token option cap. The 0.033-point gap does not establish superiority on another sample. Adding models, evaluating a different set of questions, or changing the within-task class weights can change the task-level gaps. I rescored the published predictions without rerunning model inference.

## Reproduction materials

[Scoring code and aggregate results](shared/benchmark-task-weight-winner/benchmark-task-weight-winner.zip). Download the ranking and each listed prediction report from the pinned release ([1](#ref-1)).

## References

1. <a id="ref-1"></a>Saracura maintainers. (2026, October 31). *Complete comparable round: 14 models* [Data set]. PT-BR Typed Decisions Bench. [https://huggingface.co/datasets/felhen-ai/ptbr-typed-decisions-bench/tree/11d2412c85441d56ff5bf914c647a7a56d18b75a/results/comparable-round-2026-10-21-complete](https://huggingface.co/datasets/felhen-ai/ptbr-typed-decisions-bench/tree/11d2412c85441d56ff5bf914c647a7a56d18b75a/results/comparable-round-2026-10-21-complete) [Versioned predictions and report. [Published ranking](https://huggingface.co/datasets/felhen-ai/ptbr-typed-decisions-bench/blob/11d2412c85441d56ff5bf914c647a7a56d18b75a/results/comparable-round-2026-10-21-complete/ranking.json).]

An Anthropic technical report tested three Claude models on four unpublished synthesis targets, one attempt per model and target. All twelve runs returned routes. One route targeted a different diastereomer because the model misread the drawing. None of the proposed routes was attempted in the laboratory ([1](#ref-1)). This audit counts what the report establishes at the output, target-matching, and experimental stages.

## Returning a route and testing it in a lab

**Table 1.** Counts supported by the report. The denominator is twelve model–target pairs.

| Evidence in the report | Runs | Share of the 12 runs |
| --- | ---: | ---: |
| Returned a route | 12 | 100.0% |
| Had a reported target-identity error | 1 | 8.3% |
| Were attempted experimentally | 0 | 0.0% |

The report documented one stereochemical target error (1/12, 8.3%). This is the fraction of runs with that documented error. It gives no assurance that the other eleven received end-to-end verification. In the erroneous case, the model misread the orientation of two bonds in the drawing. The proposed final product can be matched against the requested structure including stereochemistry before assessing reaction precedent ([1](#ref-1)).

The researchers evaluated chemical plausibility and found instances of overlap with reactions their groups had investigated. That assessment is distinct from isolating and identifying the intended product through the proposed route. With zero attempted routes, the experimental success rate per attempted route is undefined. If all routes were attempted as written, the report allows between zero and eleven to reach the correct target. Those are logical limits on a count. They do not form a prediction interval for experimental performance. Each model addressed the same four targets, so the twelve runs do not represent twelve independent targets.

## Data and code availability

Run `analysis.py` under Python 3 after extracting the [reproducibility ZIP](shared/claude-synthesis-validation-stages/companion.zip) to reproduce the fractions and count limits.

## References

1. <a id="ref-1"></a> Anthropic. (n.d.). *Blind tests of Claude on unpublished total syntheses* [Technical report]. [https://assets.claude.com/d9fab5459563a779c65b97040ad4d2e41f0b9464.pdf#page=4](https://assets.claude.com/d9fab5459563a779c65b97040ad4d2e41f0b9464.pdf#page=4) [Overview and Newhouse test.]

Can an image classifier developed for drug research determine whether a treatment worked in a clinical trial? **Its research accuracy alone cannot settle the question. The directions of the errors in the treatment and control arms can change the estimated treatment effect.**

## Three uses for the same images

In 2026, the US Food and Drug Administration (FDA) and the European Medicines Agency (EMA) published ten principles for good AI practice in drug development. They include a clear context of use and risk-based performance assessment ([1](#ref-1), [2](#ref-2)). Consider three uses of a model that identifies changes in lesions on images.

First, it could prioritize historical images for researchers to reread. If the researchers eventually read every image, they can still examine cases low on the list. If they read only the top results, missed cases disappear at the hypothesis generation stage.

Second, the model could screen trial candidates. If nobody rechecks exclusions, errors change who can enter the trial. Third, it could classify post-treatment images to define response for the primary endpoint. Errors then enter the treatment effect estimate directly.

## How 90% accuracy in both arms can erase a difference

Consider a hypothetical trial of 100 people per arm. An independent reference assessment identifies 40 responders in the treatment arm and 30 in the control arm. Assume for illustration that the reference is correct. In Table 1, false negatives are missed responses and false positives are people incorrectly counted as responders.

**Table 1. Responders by reference and AI assessment. All counts are hypothetical, with 100 participants per arm.**

| Arm | Reference responders | False negatives | False positives | AI responders |
| --- | ---: | ---: | ---: | ---: |
| Treatment | 40 | 8 | 2 | 34 |
| Control | 30 | 3 | 7 | 34 |

In the treatment arm, subtracting eight misses from 40 and adding two false positives leaves 34 responders. In the control arm, subtracting three from 30 and adding seven also gives 34. Each arm has ten errors and 90% accuracy. Underestimating the treatment response rate by 6 percentage points and overestimating the control rate by 4 points erases the 10-point reference difference.

Now redistribute the ten control errors as eight false negatives and two false positives. The control arm has 24 apparent responders. Accuracy stays at 90% and the gap returns to 10 points. Both response rates are underestimated, but the errors cancel in the comparison.

## What to check before using a classifier for the primary endpoint

For Table 1, I would retain the disagreements by arm and compare treatment effect estimates under both assessment methods. In practice, image readers also disagree. The reference depends on who read the images, what information was masked and how disagreements were resolved.

The FDA's January 2025 draft guidance proposes a risk-based framework for evaluating credibility for a particular use. It remains a draft ([3](#ref-3)). For high-impact uses such as a primary endpoint in a late-stage pivotal trial, the EMA reflection paper calls for testing before deployment on prospectively collected data representative of the intended setting or population. It also calls for freezing the preprocessing pipeline and models and documenting them in the statistical analysis plan before database lock and unblinding ([4](#ref-4)).

If the difference in Table 1 disappeared and investigators then chose a threshold to restore it, the treatment result would have shaped its own measurement. The EMA treats results from unplanned changes to data processing or models after opening the data as post hoc ([4](#ref-4)). The question in transferring a research model to a trial is how well a prespecified, fixed assessment preserves the difference the trial is designed to measure.

## References

1. <span id="ref-1"></span>U.S. Food and Drug Administration. (2026). *Guiding principles of good AI practice in drug development*. [https://www.fda.gov/about-fda/artificial-intelligence-drug-development/guiding-principles-good-ai-practice-drug-development](https://www.fda.gov/about-fda/artificial-intelligence-drug-development/guiding-principles-good-ai-practice-drug-development)
2. <span id="ref-2"></span>European Medicines Agency. (n.d.). *Artificial intelligence guidance*. Retrieved January 2, 2027, from [https://www.ema.europa.eu/en/about-us/how-we-work/data-regulation-big-data-other-sources/artificial-intelligence/artificial-intelligence-guidance](https://www.ema.europa.eu/en/about-us/how-we-work/data-regulation-big-data-other-sources/artificial-intelligence/artificial-intelligence-guidance)
3. <span id="ref-3"></span>U.S. Food and Drug Administration. (2025, January). *Considerations for the use of artificial intelligence to support regulatory decision-making for drug and biological products* [Draft guidance]. [https://www.fda.gov/regulatory-information/search-fda-guidance-documents/considerations-use-artificial-intelligence-support-regulatory-decision-making-drug-and-biological](https://www.fda.gov/regulatory-information/search-fda-guidance-documents/considerations-use-artificial-intelligence-support-regulatory-decision-making-drug-and-biological)
4. <span id="ref-4"></span>European Medicines Agency. (2024, September 9). *Reflection paper on the use of artificial intelligence (AI) in the medicinal product lifecycle* (EMA/CHMP/CVMP/83833/2023, p. 6). [https://www.ema.europa.eu/en/documents/scientific-guideline/reflection-paper-use-artificial-intelligence-ai-medicinal-product-lifecycle_en.pdf#page=6](https://www.ema.europa.eu/en/documents/scientific-guideline/reflection-paper-use-artificial-intelligence-ai-medicinal-product-lifecycle_en.pdf#page=6)

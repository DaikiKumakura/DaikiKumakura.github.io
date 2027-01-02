The blinded set of 27 drugs behind the frequently quoted pairing of 87% sensitivity and 100% specificity for a human Liver-Chip contains 22 hepatotoxic drugs and five non-toxic ones ([1](#ref-1)). The analysis that produced the 87% used three of those five, and its threshold was chosen so that no non-toxic drug would be called toxic. Specificity decides how often a safe compound is wrongly stopped, which on my reading is what has to hold when an in silico or organ-chip result stands in for an animal study. I recomputed both operating characteristics from the published counts, with exact intervals for each.

## Scope and sources

In April 2025 the FDA published a roadmap for reducing animal testing in preclinical safety studies, beginning with monoclonal antibodies ([2](#ref-2)). Its one-year report states that the agency qualified the first artificial-intelligence-based drug development tool and issued draft guidance expanding weight-of-evidence use of new approach methodologies ([3](#ref-3)). In September 2026 the agency published a direct final rule substituting the term nonclinical tests for animal tests in its regulations, which adds no new requirements and focuses on the evidence of safety rather than the methodology used to generate it. That rule takes effect on 4 February 2027, and the agency said it would withdraw it if significant adverse comments arrived by 7 December 2026 ([4](#ref-4)). An [earlier article](ai-drug-discovery-bottlenecks.html) on this site covers the terminology change itself.

Two decisions mark what has actually been accepted. On 8 December 2025 the FDA qualified AIM-NASH, which scores liver biopsy images in clinical trials for metabolic dysfunction-associated steatohepatitis; pathologists remain fully responsible for the final interpretation and accept or reject the generated scores ([5](#ref-5)). An FDA announcement dated 3 June 2026 states that the Center for Drug Evaluation and Research accepted the first letter of intent for an in silico drug development tool, an AI-driven digital liver model that predicts drug-induced liver injury (DILI) under the Innovative Science and Technology Approaches for New Drugs (ISTAND) pathway by comparing the structures of new candidates with reference drugs of known risk. The announcement describes this as the first of three steps and positions the predictions within a weight-of-evidence approach ([6](#ref-6)). The page gives no separate date for the acceptance itself.

The performance evidence most often cited for an animal-test alternative in this area comes from 870 Liver-Chips run against a blinded set of 27 drugs recommended by the IQ consortium ([1](#ref-1)). The chips are the measurement replicates; the denominator of every classification rate below is drugs, not chips. I used the counts in the corrected version of that paper's [Table 5](https://doi.org/10.1038/s43856-022-00209-1#Tab5) and [Table 6](https://doi.org/10.1038/s43856-022-00209-1#Tab6) and calculated Clopper–Pearson intervals for sensitivity and specificity, the probability of observing no false positive under various true specificities, the number of correctly classified non-toxic drugs a given lower bound requires, and positive and negative predictive values. No chip measurement was reanalysed.

## What the threshold is applied to

The study reduces each drug to a margin-of-safety-like figure: the ratio of the minimum toxic concentration observed in the model to the clinical maximum plasma concentration. The figure is dimensionless, and a drug is called non-toxic when it exceeds the threshold. Table 5 of the paper applies a threshold of 50, the value used in earlier work on hepatic spheroids ([7](#ref-7)). Table 6 repeats the analysis using unbound concentrations, with a threshold of 375 for chips and 2250 for spheroids. The 87% headline is the both-donor row of Table 6.

**Table 1.** Sensitivity and specificity with exact 95% intervals, recalculated from the published counts

| Analysis | Threshold | Detected / hepatotoxic | Sensitivity (95% CI) | Correct / non-toxic | Specificity (95% CI) |
| --- | ---: | ---: | ---: | ---: | ---: |
| Chip, donor 1 | 50 | 16/22 | 72.7% (49.8–89.3%) | 5/5 | 100% (47.8–100%) |
| Chip, donor 2 | 50 | 9/15 | 60.0% (32.3–83.7%) | 3/3 | 100% (29.2–100%) |
| Chip, both donors | 50 | 12/15 | 80.0% (51.9–95.7%) | 3/3 | 100% (29.2–100%) |
| Spheroid | 50 | 8/19 | 42.1% (20.3–66.5%) | 2/3 | 66.7% (9.4–99.2%) |
| Chip, donor 1 | 375 | 17/22 | 77.3% (54.6–92.2%) | 5/5 | 100% (47.8–100%) |
| Chip, donor 2 | 375 | 11/15 | 73.3% (44.9–92.2%) | 3/3 | 100% (29.2–100%) |
| Chip, both donors | 375 | 13/15 | 86.7% (59.5–98.3%) | 3/3 | 100% (29.2–100%) |
| Spheroid | 2250 | 9/19 | 47.4% (24.4–71.1%) | 3/3 | 100% (29.2–100%) |

Counts are from [Table 5](https://doi.org/10.1038/s43856-022-00209-1#Tab5) and [Table 6](https://doi.org/10.1038/s43856-022-00209-1#Tab6) of the original study; the spheroid rows are its summary of previously published spheroid data ([7](#ref-7)), not a parallel arm of the same experiment. The proportions to one decimal place and all intervals are calculated here; the paper reports whole percentages. The specificity of 66.7% in the fourth row is the value set by a published author correction, which replaced 100 with 67 in that cell ([8](#ref-8)). The paper reports intervals for sensitivity only in these two tables; for the both-donor row at threshold 375 it gives 61.5–96.0%, close to the 59.5–98.3% above. It does not state which method produced its intervals, and the published values agree with Wilson score intervals to within 0.6 percentage points in all eight rows, which is my inference rather than the authors' statement.

The thresholds in the second analysis were not set independently of these counts. The authors state that they selected 375 to maximise sensitivity while avoiding false positives, and selected the spheroid threshold in the same way to maintain 100% specificity. The zero in the false-positive column of that analysis is therefore a property of the chosen operating point on these same few drugs, not an out-of-sample result. The one false positive anywhere in the two tables is the spheroid at the threshold carried over from earlier work.

Two further features of the table matter. The largest denominator for specificity anywhere in the study is five. And the 87% and the 100% do not come from the same set of drugs: the both-donor rows cover the 18 drugs tested in both donors, 15 hepatotoxic and three non-toxic, whereas donor 1 alone covers all 22 hepatotoxic drugs at a sensitivity of 77.3%. Those two sensitivities are measured on different drug sets, so the gap between them is not a donor effect. The chip and spheroid rows do not share their non-toxic drugs either. Of the five non-toxic drugs, two were not tested in spheroids at all, so the three behind the chip result and the three behind the spheroid result have one drug in common.

## What three non-toxic drugs can bound

With no false positive among \(n\) non-toxic drugs, the lower end of the two-sided 95% interval for specificity is \(0.025^{1/n}\), which gives 29.2% at \(n = 3\) and 47.8% at \(n = 5\). Read the other way, a model whose true specificity is 50% still classifies three non-toxic drugs correctly 12.5% of the time; at 60% it happens 21.6% of the time, and at 70% 34.3%. A reported true-negative rate of 100% on three drugs is therefore consistent with a model that misclassifies a large share of safe compounds.

Reaching a lower bound of 90% takes 36 non-toxic drugs classified correctly, and 95% takes 72. Those counts are for the two-sided interval used in Table 1; for a one-sided 95% bound the exact counts are 29 and 59, while the rule-of-three approximation \(3/n\) gives 30 and 60. The drugs do not have to be tested in sequence. What the bound requires is a set of that size with no false positive in it.

The five non-toxic drugs are not an easy set. The IQ consortium list pairs each with a structurally similar hepatotoxic drug, so a model that flags on structure alone should fail on them. That design makes each correct call informative. It does not make three of them equal to thirty.

## What a positive result implies

For a screen, the decision-relevant quantity is the probability that a flagged compound really would cause liver injury:

\[ \mathrm{PPV} = \frac{\mathrm{sensitivity} \times \pi}{\mathrm{sensitivity} \times \pi + (1 - \mathrm{specificity})(1 - \pi)} \]

where \(\pi\) is the share of truly hepatotoxic compounds among those screened. At a specificity of exactly 100% the predictive value is 100% at any \(\pi\), which is why the rest of the interval matters.

**Table 2.** Positive predictive value at a sensitivity of 86.7%, by specificity and prevalence

| Specificity | PPV at prevalence 20% | PPV at prevalence 40% |
| ---: | ---: | ---: |
| 100% | 100% | 100% |
| 95% | 81.2% | 92.0% |
| 90% | 68.4% | 85.2% |
| 80% | 52.0% | 74.3% |
| 47.8% | 29.3% | 52.5% |
| 29.2% | 23.4% | 44.9% |

Arithmetic from the formula above. The bottom two rows are the interval bounds from Table 1 and the three rows above them are reference points inside the interval; none of the six is an estimate of performance. The prevalence values are illustrative. No established base rate exists for the proportion of candidates entering a given screen that would cause human liver injury. The 13% that the authors attribute to DILI, citing a conference abstract, is a share of safety-related trial failures rather than a share of screened candidates, so it does not supply one.

Negative predictive value moves far less. Holding sensitivity at the point estimate of 86.7% and prevalence at 20%, it falls only from 96.8% to 89.8% across the whole specificity range in the table. Holding sensitivity instead at its own lower bound of 59.5% moves it more, from 90.8% down to 74.3% across the same range, which shows that the stability is a property of the point estimate rather than of the evidence.

## Which operating characteristic the benchmark constrains

The two intervals in the both-donor row at threshold 375 are not of comparable width. Sensitivity spans 38.8 percentage points, from 59.5% to 98.3%. Specificity spans 70.8 points, from 29.2% to 100%. For donor 1, with its larger denominators, the spans are 37.5 and 52.2 points. The published benchmark constrains how many hepatotoxic compounds the chip catches roughly twice as tightly as it constrains how many safe compounds it would wrongly stop.

This is a different statement from Table 2, which shows that the positive predictive value is sensitive to specificity while the negative predictive value is not. One concerns what the data establish; the other concerns what follows from a given pair of rates. Both point the same way for the decision at hand: replacing an animal study shifts weight onto the quantity the benchmark pins down least.

## Where the denominator gets fixed

Both FDA decisions tie a method to a stated context of use rather than to a general claim of accuracy: assessing disease activity in trials of one disease with a pathologist reviewing every output, and assessing DILI risk in small-molecule candidates as one input among others ([5](#ref-5), [6](#ref-6)). That structure determines which denominator applies. The Liver-Chip benchmark set was built from the IQ consortium's structurally matched pairs, plus eight drugs that caused liver toxicity in the clinic despite having gone through standard preclinical packages involving animal models ([1](#ref-1)). A model that performs well on compounds selected that way has been measured on a population that differs from the one entering an early discovery screen, where most candidates never reach a clinical dose at all.

## Limitations

The intervals treat each drug as an independent observation with a common error probability within a model. Benchmark drugs are selected for mechanism coverage and structural matching, so their errors are not exchangeable in that sense, and the intervals are reference values rather than estimates of what a new screen would show. The rows of Table 1 are not independent of one another either: the four chip rows draw on the same five drugs, and the two analyses differ in both the threshold and the correction for protein binding, so their rows cannot be read as successive measurements of one quantity. Across the two analyses every rate rose or held, so they show no sensitivity-specificity trade-off, which is expected given how the second threshold was selected and is not evidence against one. The predictive values in Table 2 use a single pair of rates and ignore the threshold that produced them. I did not evaluate whether the digital liver model now in that pathway shares any of these properties, because I found no public performance data for it. Nothing here speaks to how well an organ chip or a model built on chemical structure reproduces the biology of liver injury, only to what the published counts can support.

## Conclusion

The answer is five non-toxic drugs in the full blinded set, and three in the analysis that produced the quoted 87%. Sensitivity in these studies rests on denominators of 15 to 22 and is reported with intervals. Specificity rests on three to five, is reported without intervals, and in the headline analysis comes from a threshold selected so that no false positive would occur. As the FDA moves from qualifying a tool that keeps a pathologist in the loop to accepting a letter of intent for predicting liver injury in silico, the quantity that decides whether a safe compound survives is the one the public benchmark constrains least.

## Data and code availability

The [reproduction code](shared/animal-test-alternative-specificity/companion.zip) uses the Python 3 standard library and was run with Python 3.12.4. Extract the archive and run `python analysis.py` to recalculate both tables in this article, the intervals, the required counts and the predictive values from the published two-by-two data. The archive includes `expected_output.txt` to compare against.

## References
1. <a id="ref-1"></a> Ewart, L., Apostolou, A., Briggs, S. A., Carman, C. V., Chaff, J. T., Heng, A. R., Jadalannagari, S., Janardhanan, J., Jang, K.-J., Joshipura, S. R., Kadam, M. M., Kanellias, M., Kujala, V. J., Kulkarni, G., Le, C. Y., Lucchesi, C., Manatakis, D. V., Maniar, K. K., Quinn, M. E., . . . Levner, D. (2022). Performance assessment and economic analysis of a human Liver-Chip for predictive toxicology. *Communications Medicine*, *2*, Article 154. [https://doi.org/10.1038/s43856-022-00209-1](https://doi.org/10.1038/s43856-022-00209-1) [Tables 1, 4, 5 and 6 and the accompanying results, as corrected.]
2. <a id="ref-2"></a> U.S. Food and Drug Administration. (2025, April). *Roadmap to reducing animal testing in preclinical safety studies*. [https://www.fda.gov/media/186092/download](https://www.fda.gov/media/186092/download) [Title page undated; the FDA announced the roadmap in April 2025. Executive summary and the section on the monoclonal antibody starting point.]
3. <a id="ref-3"></a> U.S. Food and Drug Administration. (2026, April 20). *FDA achieves year 1 goals in reducing animal testing in drug development* [Press release]. [https://www.fda.gov/news-events/press-announcements/fda-achieves-year-1-goals-reducing-animal-testing-drug-development](https://www.fda.gov/news-events/press-announcements/fda-achieves-year-1-goals-reducing-animal-testing-drug-development) [Retrieved January 2, 2027.]
4. <a id="ref-4"></a> Food and Drug Administration. (2026, September 22). Nonclinical testing terminology. *Federal Register*, *91*, 59988. [https://www.federalregister.gov/documents/2026/09/22/2026-19350/nonclinical-testing-terminology](https://www.federalregister.gov/documents/2026/09/22/2026-19350/nonclinical-testing-terminology) [Direct final rule 2026-19350; summary, dates and preamble.]
5. <a id="ref-5"></a> U.S. Food and Drug Administration. (2025, December 8). *FDA qualifies first AI drug development tool, will be used in 'MASH' clinical trials* [News release]. [https://www.fda.gov/drugs/drug-safety-and-availability/fda-qualifies-first-ai-drug-development-tool-will-be-used-mash-clinical-trials](https://www.fda.gov/drugs/drug-safety-and-availability/fda-qualifies-first-ai-drug-development-tool-will-be-used-mash-clinical-trials) [Retrieved January 2, 2027.]
6. <a id="ref-6"></a> U.S. Food and Drug Administration. (2026, June 3). *FDA accepts first in silico drug development tool under ISTAND program to help predict drug-induced liver injury* [News release]. [https://www.fda.gov/drugs/drug-alerts-and-statements/fda-accepts-first-silico-drug-development-tool-under-istand-program-help-predict-drug-induced-liver](https://www.fda.gov/drugs/drug-alerts-and-statements/fda-accepts-first-silico-drug-development-tool-under-istand-program-help-predict-drug-induced-liver) [Retrieved January 2, 2027; page dated June 3, 2026.]
7. <a id="ref-7"></a> Proctor, W. R., Foster, A. J., Vogt, J., Summers, C., Middleton, B., Pilling, M. A., Shienson, D., Kijanska, M., Ströbel, S., Kelm, J. M., Morgan, P., Messner, S., & Williams, D. (2017). Utility of spherical human liver microtissues for prediction of clinical drug-induced liver injury. *Archives of Toxicology*, *91*(8), 2849–2863. [https://doi.org/10.1007/s00204-017-2002-1](https://doi.org/10.1007/s00204-017-2002-1) [Source of the spheroid results summarised in the tables above.]
8. <a id="ref-8"></a> Ewart, L., Apostolou, A., Briggs, S. A., Carman, C. V., Chaff, J. T., Heng, A. R., Jadalannagari, S., Janardhanan, J., Jang, K.-J., Joshipura, S. R., Kadam, M. M., Kanellias, M., Kujala, V. J., Kulkarni, G., Le, C. Y., Lucchesi, C., Manatakis, D. V., Maniar, K. K., Quinn, M. E., . . . Levner, D. (2023). Author correction: Performance assessment and economic analysis of a human Liver-Chip for predictive toxicology. *Communications Medicine*, *3*, Article 7. [https://doi.org/10.1038/s43856-023-00235-7](https://doi.org/10.1038/s43856-023-00235-7) [Corrects the spheroid specificity in Table 5. A second correction, Article 16, concerns Table 3, which this article does not use.]

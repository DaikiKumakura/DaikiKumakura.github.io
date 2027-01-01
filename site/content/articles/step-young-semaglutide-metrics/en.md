## Introduction

Once-weekly subcutaneous semaglutide is approved for the treatment of obesity in adults and adolescents, but data for children younger than 12 years were lacking ([1](#ref-1)). In November 2026, Jastreboff et al. reported the phase 3 STEP Young trial in children aged 6 to under 12 years with obesity in the *New England Journal of Medicine* ([1](#ref-1)).

The results were presented as a 13.5% fall in BMI at week 68 in the paper's abstract and as "40% achieved a BMI below the obesity threshold" in the sponsor's announcement ([1](#ref-1), [2](#ref-2)). In growing children, height increases, so body weight, BMI and the position of BMI relative to age- and sex-specific references measure different quantities. Even within one trial, the apparent size of the effect depends on the measure, the time point and the way it is summarized. Using only the numbers in the abstract and the sponsor's announcement, I checked how the size of the effect changes with the measure, observation window and analysis.

## Scope and sources

I read two sources. One is the abstract of the NEJM paper (the version indexed in PubMed) ([1](#ref-1)); I could not read the full text, tables or supplementary material. The other is the sponsor's topline announcement ([2](#ref-2)).

According to the abstract, the trial was double-blind, randomized and placebo-controlled; 167 children were assigned 2:1 to semaglutide (112) or placebo (55) for 104 weeks, followed by a 7-week washout. Both groups received lifestyle counselling. The primary endpoint was the percent change in body-mass index (BMI) from baseline to week 68, and the confirmatory secondary endpoint was a reduction in BMI category at week 68 ([1](#ref-1)).

The abstract gives results for percent change in BMI and BMI category but no figures for percent change in body weight, BMI standard deviation score (BMI SDS) or change in height. I therefore could not compare effect sizes for BMI SDS, weight and BMI using values from the original tables, and limited the analysis to comparisons between measures available in the abstract and a conversion under assumed height growth.

My calculations were as follows (`stats.py`).

- I expressed percent change in BMI at weeks 68 and 104 as both a between-group difference and a ratio, and split the change from week 68 to 104 by group.
- I checked whether the BMI category percentages can be produced from integer counts divided by the randomized numbers (112 and 55), and compared a crude odds ratio from the percentages with the abstract's odds ratio.
- From \(\mathrm{BMI} = \text{weight}/\text{height}^2\), I calculated what percent change in weight corresponds to the percent change in BMI when height growth is assumed to be 0–10%. Height growth is not given in the abstract, and this calculation is an illustrative assumption.

## Differences by observation window

At week 68, the mean percent change in BMI was −13.5% with semaglutide and +2.7% with placebo, a between-group difference of −16.2 percentage points (95% CI −19.4 to −12.9). At week 104, the values were −9.4% and +8.4%, a difference of −17.8 percentage points (−22.2 to −13.3) ([1](#ref-1)) (Figure 1A).

Looking only at the between-group difference, the effect at week 104 is larger than at week 68. Split by group, however, from week 68 to 104 BMI in the semaglutide group came back by 4.1 percentage points, and BMI in the placebo group rose by 5.7 percentage points. The difference widened by 1.6 percentage points not because improvement in the semaglutide group continued, but because the rise in the placebo group exceeded the rebound in the semaglutide group. Depending on which time point's difference is called "the effect", the effect can look maintained and growing, or declining from a peak.

Expressed as a ratio instead of a difference (the ratio of BMI at week 68 or 104 to baseline in the semaglutide group, divided by the same ratio in the placebo group, minus 1), the effect is −15.8% at week 68 and −16.4% at week 104, smaller than the differences of −16.2 and −17.8 percentage points. A simple difference between percent changes does not coincide with the effect on the ratio scale. The ratio, however, is approximated from group-mean percent changes and is estimated differently from the abstract's between-group difference (a model estimate).

![Left: percent change in BMI at weeks 68 and 104 by group. Right: percent change in weight under assumed height growth.](shared/step-young-semaglutide-metrics/figures/figure1.png)

Figure 1. A: mean percent change in BMI reported in the abstract (semaglutide 112, placebo 55) and between-group differences (95% CI). Lines only connect the reported time points and do not represent the course in between. B: illustrative calculation. Assuming height growth from baseline of 0–10%, the percent change in weight corresponding to each group's mean percent change in BMI was obtained from \(\mathrm{BMI} = \text{weight}/\text{height}^2\). This converts means and does not equal the mean of individual changes.

## Percent change in BMI and percent change in weight

In growing children, weight increases with height even at constant BMI. The percent change in weight is \((1 + \text{percent change in BMI}) \times (1 + \text{height growth})^2 - 1\). Assuming 5% height growth by week 68, the semaglutide group's BMI change of −13.5% corresponds to a weight change of −4.6%, and the placebo group's +2.7% to +13.2%. If height grew by 8% by week 104, the semaglutide group's BMI change of −9.4% corresponds to a weight change of +5.7% (Figure 1B).

This conversion shows that height growth strongly affects the interpretation of percent change in BMI. Children aged 6 to 12 followed for 68 or 104 weeks would be expected to grow considerably, but the actual growth is not in the abstract, so my numbers depend on the assumption. A large fall in BMI does not necessarily mean weight loss. Conversely, the rise in BMI in the placebo group may include both progression of obesity and BMI changes that accompany growth. BMI SDS and BMI as a percentage of the 95th percentile are used in children to standardize the natural change in BMI with age and sex. The abstract does not give these values.

## BMI category proportions and denominators

At week 68, a reduction in BMI category occurred in 79% with semaglutide and 23% with placebo (odds ratio 7.8, 95% CI 3.5 to 17.6), and BMI fell below the obesity threshold (the 95th percentile for age and sex) in 38% and 2% ([1](#ref-1)).

The semaglutide figure of 79% can be produced from 88 or 89 of 112 children, but the placebo figure of 23% cannot be produced by an integer count with a denominator of 55 (12/55 is 21.8%, 13/55 is 23.6%). Also, the crude odds ratio calculated from 79% and 23% is 12.6, far from the abstract's 7.8. Both are consistent with the abstract's proportions and odds ratio being model estimates involving imputation of missing data or covariate adjustment rather than simple proportions of observed children. The abstract does not describe the estimation method. As differences in proportions, category reduction differs by 56 percentage points and falling below the threshold by 36 percentage points; the same result can be expressed as an odds ratio of 7.8 or a difference of 56 percentage points.

In its topline announcement, the sponsor stated that among 165 children, 40.4% in the semaglutide group were no longer classified as having obesity and none in the placebo group, noting that this was based on the trial product estimand, the "treatment effect if all children adhered to treatment" ([2](#ref-2)). In the NEJM abstract, the same measure is 38% and 2% among 167 randomized children ([1](#ref-1)). The abstract does not state the estimand, but the differences in values and numbers suggest that the two are likely based on different estimands or analysis populations. If so, 38% and 40.4% do not contradict each other but answer different questions.

## Discussion

Even within the abstract, the effect of STEP Young is expressed in several forms: the difference in percent change in BMI (−16.2 percentage points at week 68, −17.8 at week 104), the ratio (−15.8% and −16.4%), the odds ratio for category reduction (7.8), the difference in proportions (56 percentage points), and the proportion falling below the obesity threshold (38% or 40.4%). These are results from the same trial, but the scale, time point and estimand differ.

Two points need particular care. First, the widening of the between-group difference at week 104 came from the rise in BMI in the placebo group, while BMI in the semaglutide group came back from week 68. Second, in growing children, the relationship between percent change in BMI and percent change in weight depends on height growth. Under my assumptions (height growth of 0–10%), a BMI change of −13.5% at week 68 corresponds to anything from a 13.5% weight loss to a 4.7% weight gain, and to a 4.6% loss if height grows by 5%. Checking actual weight and BMI SDS values requires the tables of the full paper.

## Limitations

I used only the numbers in the abstract and the sponsor's announcement, and did not review the full text, tables, supplementary material or statistical analysis plan. I did not use measured percent change in weight, BMI SDS or change in height. The conversion to weight is a calculation between means under assumed height growth and does not equal the mean of individual children's changes. I inferred that the abstract's proportions are model estimates because they cannot be produced from counts, but I did not confirm the estimation method. The abstract does not define BMI categories, so I did not check how many steps a category reduction may include.

## Conclusion

The size of the effect shown in the STEP Young abstract changes with the measure and the time point. The difference in percent change in BMI was −16.2 percentage points at week 68 and −17.8 at week 104, and the latter's widening came from the rise in the placebo group. The BMI category proportions and odds ratio appear to be model estimates and do not match crude calculations. The proportion falling below the obesity threshold, 38% in the paper and 40.4% in the sponsor's announcement, appears to reflect different estimands or analysis populations. In growing children, percent change in BMI cannot be equated with change in weight, and the abstract gives no weight or BMI SDS values.

## Data and code availability

Inputs are numbers from the abstract and the sponsor's announcement, written in the code. `stats.py` calculates differences and ratios by time point, checks category proportions against counts, and performs the conversion to weight, writing `stats.json`; `figures.py` produces Figure 1. I used Python 3.12.4, numpy 2.2.6 and matplotlib 3.9.1. No random numbers are used. The code, results and run instructions are in the [companion archive](shared/step-young-semaglutide-metrics/step-young-semaglutide-metrics-companion.zip).

## References

1. <a id="ref-1"></a>Jastreboff, A. M., Harder-Lauridsen, N. M., Van Name, M., Körner, A., Kelly, A. S., Weghuber, D., Holm, J.-C., Frithioff-Bøjsøe, C., Middolu, S., Buch, T., Wabitsch, M., & STEP Young Investigators. (2026). Semaglutide for the treatment of obesity in children 6 to <12 years of age. *New England Journal of Medicine*. Advance online publication. https://doi.org/10.1056/NEJMoa2604058
2. <a id="ref-2"></a>Novo Nordisk A/S. (n.d.). *Novo Nordisk STEP Young phase 3 data: 40 percent of children living with obesity achieved a BMI below the obesity threshold with semaglutide and lifestyle modification* [Press release]. Retrieved December 8, 2026, from https://www.novonordisk.com/news-and-media/news-and-ir-materials/40-percent-of-children-achieved-BMI-below-obesity-threshold-with-semaglutide.html

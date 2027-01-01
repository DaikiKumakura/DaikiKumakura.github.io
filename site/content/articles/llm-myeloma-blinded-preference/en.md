## Introduction

A growing number of studies place large language model (LLM) answers to clinical questions side by side with specialist answers and compare them blind. At the 2026 American Society of Hematology (ASH) Annual Meeting, Main et al. reported a study in which a myeloma specialist and GPT-5.2 each answered 64 real multiple myeloma consultations submitted by oncologists, and three myeloma experts compared the pairs blind ([1](#ref-1)). In the 37 inquiries read by at least two reviewers (all of which reached a unanimous or majority judgment), the specialist's answer was preferred in 27 (73.0%).

The weak point of a blinded comparison is that reviewers may recognise who wrote each answer. The abstract reports that reviewers correctly identified the LLM in 91 of 123 reviews (74.0%). When the 114 votes that chose one answer are split by the reviewer's guess, the specialist was preferred in 69 of 84 votes (82.1%) when the LLM was identified and in 6 of 30 votes (20.0%) when the reviewer misidentified the author ([1](#ref-1)). The authors themselves conclude that, because preference was higher when reviewers recognised the LLM, "a style-driven component cannot be excluded."

This article uses these stratified counts to derive upper and lower bounds on how often the specialist would have been preferred had blinding held. It also reproduces the confidence intervals and p values printed in the abstract and estimates the design effect arising from votes clustered within inquiries.

## Scope and sources

The source is the text of ASH 2026 Abstract 4612, read in the ASH online program on December 6, 2026 ([1](#ref-1)). The design as stated in the abstract is as follows. Of 64 consultations, the 37 read by two or more reviewers formed the primary cohort (19 unanimous, 18 majority), and all 64 formed a supportive analysis. There were 123 reviews in total; 9 (7.3%) rated the pair equivalent, and the remaining 114 were votes for one answer. Vote-level analyses used generalized estimating equations (GEE) clustered on inquiry. The abstract does not state which reviewer rated which inquiries, the vote breakdown per inquiry, when the authorship guess was elicited, or the confidence interval method.

The 73.0% is an inquiry-level consensus proportion, whereas the stratification by authorship guess is reported at the vote level. The abstract also gives stratified proportions for the 37 primary-cohort inquiries (82.8% vs 26.1%) but without denominators, so the calculations here use the 114-vote stratification.

Four calculations were made.

- Clopper–Pearson exact 95% confidence intervals for the printed proportions, and two-sided exact binomial \(p\) values against 50%.
- Upper and lower bounds on the preference under blinding, under two assumptions: that the authorship guess influences the choice, or that the choice influences the guess.
- Intervals from a parametric bootstrap treating each stratum's votes as independent binomials (200,000 replicates, random seed 20261206).
- A design effect from the ratio of the GEE test statistic to the statistic that treats votes as independent.

## Reproducing the printed intervals

Every confidence interval in the abstract was reproduced to one decimal place by the Clopper–Pearson method (Table 1). The inquiry-level \(p\) values also matched: the two-sided exact binomial \(p\) values (0.0076 for 27/37, 0.0081 for 43/64) round to the printed 0.008. For the 65.8% of 114 votes, the exact binomial \(p\) value treating votes as independent is 0.00096, about five times smaller than the abstract's GEE value of 0.005.

Table 1. Proportions in the abstract and recalculated intervals

| Quantity | Count | Proportion | Printed 95% CI | Clopper–Pearson 95% CI | Exact binomial \(p\) (vs 50%) |
| --- | --- | --- | --- | --- | --- |
| Primary cohort, inquiries | 27/37 | 73.0% | 55.9–86.2 | 55.9–86.2 | 0.0076 |
| All inquiries | 43/64 | 67.2% | 54.3–78.4 | 54.3–78.4 | 0.0081 |
| Discriminating votes | 75/114 | 65.8% | 56.3–74.4 | 56.3–74.4 | 0.00096 |
| LLM identified | 69/84 | 82.1% | 72.3–89.6 | 72.3–89.6 | — |
| LLM misidentified | 6/30 | 20.0% | 7.7–38.6 | 7.7–38.6 | — |

Note: discriminating votes are votes for one answer (ties excluded). The printed \(p\) values are 0.008 for the two inquiry-level rows and 0.005 by GEE for the vote level. — indicates not calculated.

## Reading the stratification by authorship guess

In the 30 misidentified votes, the reviewer took the specialist's answer for the LLM's and the LLM's answer for the specialist's. The specialist was chosen in 6 of them, so the reviewer chose the answer believed to be human in 24. Together with the 84 identified votes, reviewers chose the answer they believed was human in 93 of 114 votes (81.6%). The two strata in Table 1 are nearly mirror images.

This symmetry has two explanations. One is that reviewers guessed the author and the guess drove the choice. The other runs the opposite way: reviewers guessed that the answer they judged better was written by a human. The abstract's counts cannot distinguish them. I therefore derived the specialist preference under maintained blinding at both extremes.

The upper bound applies if the guess is merely a consequence of the choice. The guess then adds nothing to the preference, and the observed 65.8% (95% CI 56.3–74.4%) is the preference under blinding.

The lower bound applies if the guess drove the choice and whether the guess was right was unrelated to answer quality. Suppose each vote picks the answer believed to be human with probability $\theta$, and otherwise, with probability $1-\theta$, follows a preference unrelated to the guess that chooses the specialist with probability $p$. The probabilities that the specialist is chosen in the identified and misidentified strata are then

$$
\pi_{\mathrm{I}} = \theta + (1-\theta)p, \qquad \pi_{\mathrm{M}} = (1-\theta)p \tag{1}
$$

Solving Equation (1) gives $\theta = \pi_{\mathrm{I}} - \pi_{\mathrm{M}} = 62.1\%$ and $p = \pi_{\mathrm{M}}/(1-\theta) = 52.8\%$. If blinding were complete and reviewers' guesses split evenly, the preference would be $(\pi_{\mathrm{I}} + \pi_{\mathrm{M}})/2 = 51.1\%$. Bootstrap 95% intervals were 45.0–77.9% for $\theta$, 25.9–71.3% for $p$ and 43.1–59.5% for the evenly standardized preference; $p$ was at or below 50% in 40.4% of bootstrap samples.

In short, the point estimates of the specialist preference under blinding are 52.8% at the lower end (51.1% if standardized to an even split of guesses) and 65.8% at the upper end, and the lower end cannot be distinguished from 50% (no difference) (Figure 1). This range sets point estimates under two extreme assumptions side by side; it is not an identification region or a confidence interval. Which end is closer depends on whether the guess drove the choice or the choice drove the guess, and the 114-vote stratification cannot decide this.

![Left: proportion of votes preferring the specialist by stratum of the 114 votes with 95% confidence intervals. Right: three estimates of the preference under maintained blinding with 95% intervals. Dashed line at 50%.](shared/llm-myeloma-blinded-preference/figures/figure1.png)

Figure 1. Proportion of votes in which the specialist's answer was preferred. Left: 84 votes in which the LLM was identified, 30 votes in which the author was misidentified, and all 114 discriminating votes (Clopper–Pearson 95% confidence intervals). Right: the preference standardized to an even split of guesses, the guess-independent preference $p$ of Equation (1), and the observed value as the upper bound. The first two intervals on the right are from a parametric bootstrap (200,000 replicates) treating votes as independent; the upper bound uses the Clopper–Pearson method.

The lower-bound assumption has its own gap. If better answers look more human, whether the guess is right is no longer unrelated to quality, and the reverse explanation is mixed in. The abstract's GEE odds ratio of 13.0 (95% CI 5.2–32.6) differs from the crude odds ratio of 18.4 computed from the stratum counts. The abstract does not say that it was adjusted for covariates; the difference could also arise from the GEE correlation structure or weighting, but the model details are not given in the abstract.

## Design effect from clustering within inquiries

When several reviewers vote on the same inquiry, the votes are not independent. For the 65.8% of 114 votes, the logit-scale Wald statistic treating votes as independent is 3.31 (two-sided \(p = 0.00093\)). The statistic corresponding to the abstract's GEE \(p\) value of 0.005 is 2.81, so the squared ratio gives a design effect of 1.39. Allowing for rounding of the printed \(p\) value (0.0045–0.0055) gives 1.36–1.42, and a Wald statistic on the probability scale gives 1.60. This calculation assumes that the GEE \(p\) value comes from a logit-scale Wald test with robust variance. The abstract does not say whether the GEE variance was computed under the null or at the estimate, or whether the model included reviewer effects, so this value is approximate.

A design effect of 1.39 means the 114 votes are worth about 82 independent votes. A Clopper–Pearson interval with this effective count is 54.6–76.0%, slightly wider than the abstract's 56.3–74.4%. The abstract's vote-level confidence interval matches a calculation that ignores clustering. Taking the mean of 1.78 votes per inquiry (114/64) as equal across inquiries gives an intraclass correlation of about 0.50, but actual vote counts differ by inquiry, and some inquiries outside the primary cohort presumably have a single vote, so this value is only indicative. The bootstrap intervals in the previous section also treat votes as independent, and their width would be expected to grow by roughly $\sqrt{1.39} = 1.18$.

## Discussion

The vote-level preference for the specialist of 65.8% rests on votes in which reviewers recognised the author. The inquiry-level 73% may have the same structure, but this cannot be checked without stratified denominators. In votes where the author was misidentified, reviewers chose the LLM's answer by four to one. In about 80% of votes, reviewers chose the answer they believed was human, and the strength of this link between choice and guess is what makes the blinded comparison's conclusion unstable. If the guess drove the choice, the preference under blinding is around 50%, and no specialist advantage is shown. If the choice drove the guess, the advantage remains at 65.8%.

Distinguishing these requires a record of whether the authorship guess was elicited before or after the preference, and the vote breakdown by inquiry and reviewer. Asking for the guess before the preference would let the path from guess to choice be measured. Preprocessing that equalises style (for example, equalising the presence of citations) shrinks the identification problem itself by lowering the recognition rate. The abstract's statement that specialists cited literature in 57% of primary-cohort responses versus 5% for the LLM ([1](#ref-1)) suggests that style may have served as an authorship cue, but the abstract does not show whether citations moved the preference.

These calculations show neither that the specialist answers were worse nor that the LLM was equivalent. The abstract states that specialists were preferred for therapeutic decision-making and not for guideline-recall questions ([1](#ref-1)), but gives no counts. What can be said is that reading the preference proportion, including votes in which the author was recognised, as the preference under blinding requires the assumption that the choice drove the guess.

## Limitations

This article uses only the abstract's summary values and has not examined vote-level data or the GEE model. The lower bound depends on the assumption that whether the guess was right is unrelated to answer quality, and the upper bound on the assumptions that the guess does not influence the preference and that the preference would not change if the identification rate (74%) fell. Values between them depend on how the two paths mix. The 9 votes rating the pair equivalent are excluded. The bootstrap intervals ignore clustering within inquiries, and the design effect is back-calculated from a rounded \(p\) value. The same decomposition could not be applied to the inquiry-level primary result of 73.0% because the stratified denominators are missing.

## Conclusion

The confidence intervals and p values in Abstract 4612 were reproduced by the Clopper–Pearson method and exact binomial tests. In 81.6% of the 114 discriminating votes, reviewers chose the answer they believed was human. If the guess is merely a consequence of the choice, the specialist preference under blinding is 65.8%; if the guess drove the choice, it is 52.8% (51.1% with an even split of guesses) and cannot be distinguished from 50%. These are point estimates under two extreme assumptions, not an identification region. The design effect from clustering within inquiries is about 1.4, which the vote-level confidence interval does not reflect. The abstract's counts do not establish that the specialist's answers were preferred under blinding.

## Data and code availability

The inputs are the abstract's values, written into the code. `stats.py` computes the interval reproduction, partial identification, bootstrap and design effect and writes `stats.json`; `figures.py` draws Figure 1. Python 3.12, numpy, scipy and matplotlib were used. The random seed is 20261206. Code, results and run instructions are in the [companion archive](shared/llm-myeloma-blinded-preference/llm-myeloma-blinded-preference-companion.zip).

## References

1. <a id="ref-1"></a>Main, O., Norman, R., Muscarella, V., Richter, J., Banerjee, R., Hashmi, H., & Braunstein, M. J. (2026, December 13). *Multiple myeloma subspecialist versus large language model artificial intelligence responses to real-world consultations: A consensus-filtered blinded comparison* [Abstract 4612]. 2026 ASH Annual Meeting & Exposition, New Orleans, LA, United States. https://onlineprogram.hematology.org/paper-details.aspx?pid=689323

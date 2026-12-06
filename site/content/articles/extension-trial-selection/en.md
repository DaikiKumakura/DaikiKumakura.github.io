In the phase 2 CELIA trial in early Alzheimer's disease, Biogen reported that slowing of decline on the Clinical Dementia Rating–Sum of Boxes (CDR-SB) in the low-dose group rose from 26% at week 76 to 38% at week 96. The reported difference at week 96 was 1.09 points. Group composition and treatment histories differed between these time points, so the comparisons need to be read in that context ([1](#ref-1)).

## How the comparison changed between weeks 76 and 96

CELIA randomized 416 participants to three diranersen groups or placebo. The prespecified primary assessment in the 76-week placebo-controlled period was dose response for change from baseline in CDR-SB. The sponsor reported that this primary endpoint was not met. The reported 26% refers to the low-dose comparison, a different assessment from the trial's primary endpoint ([1](#ref-1), [2](#ref-2)).

The [week 96 release table](https://investors.biogen.com/node/31166/pdf#page=1) labels the low-dose group as 60 participants and the original placebo group as 115. The extension analysis is described as including people who continued the same dose in the former group and people who entered the extension in the latter. By week 96, participants who entered from placebo had received either no doses or one dose of diranersen. The header counts do not give the number with observed data at week 96. Even with initial randomization, restricting a comparison to people who continued treatment or entered the extension introduces additional conditions ([1](#ref-1)).

## A hypothetical example where selection alone widens the difference

Suppose each group starts with 100 people. If everyone could be followed, each group would include 50 people worsening by 3 points and 50 worsening by 1 point. With a treatment effect of zero, the mean worsening in each group is 2 points. Suppose group A's extension entrants include 25 people worsening by 3 points and 50 worsening by 1 point, while group B's entrants include all 50 of each.

| Population | Group A mean worsening | Group B mean worsening |
| --- | ---: | ---: |
| Full starting cohort | 2.00 | 2.00 |
| Extension participants | 1.67 | 2.00 |

Comparing extension participants alone yields a difference of about 0.33 points despite a treatment effect of zero by construction. The example does not estimate whether or by how much selection affected CELIA. Evaluating the change from 26% to 38% as a change in treatment effect over time requires examining observation counts and missing data at each visit, treatment switching, analyses based on original assignment, and associated uncertainty.

## Data and code availability

Extract the [reproduction ZIP](shared/extension-trial-selection/companion.zip) and run `python analysis.py` to recompute the hypothetical means and difference. The calculation uses no participant-level CELIA data.

## References

1. <a id="ref-1"></a> Biogen. (2026, November 17). *Diranersen two-year results from Phase 2 CELIA* [Press release]. [https://investors.biogen.com/node/31166/pdf#page=1](https://investors.biogen.com/node/31166/pdf#page=1) [Week 76 and Week 96 results.]
2. <a id="ref-2"></a> Biogen. (2026, May 14). *Topline results from Phase 2 CELIA study of diranersen* [Press release]. [https://investors.biogen.com/news-releases/news-release-details/topline-results-phase-2-celia-study-diranersen-biib080-first](https://investors.biogen.com/news-releases/news-release-details/topline-results-phase-2-celia-study-diranersen-biib080-first) [Trial design and primary endpoint.]

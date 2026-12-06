In a Mendelian randomization analysis by Burgess and colleagues, a 10 mg/dL lower genetically predicted lipoprotein(a) [Lp(a)] concentration was associated with an odds ratio of 0.942 for coronary heart disease (95% confidence interval 0.933–0.951) ([1](#ref-1)). The OCEAN(a)-Outcomes registry describes a randomized comparison of olpasiran and placebo in participants with atherosclerotic cardiovascular disease and elevated Lp(a). It evaluates a composite of coronary heart disease death, myocardial infarction, and urgent coronary revascularization ([2](#ref-2)).

## The same odds ratio can yield different absolute changes

Given an odds ratio $r$ and an assumed baseline risk $p$, the comparison risk is $rp/(1-p+rp)$. The table uses $r=0.942$ as an illustrative input.

| Hypothetical baseline risk | Risk at odds ratio 0.942 | Absolute change |
| ---: | ---: | ---: |
| 10.00% | 9.47% | −0.53 pp |
| 30.00% | 28.76% | −1.24 pp |

The calculation illustrates how odds ratios relate to absolute risk differences. Translating a genetically predicted exposure difference into an effect of treatment requires aligning duration of exposure, the population, the outcome, and the assumptions for the genetic proxy. A registration describes the treatment and outcome comparison that the trial addresses. The example does not estimate the effect of that trial.

## Data and code availability

Run `python analysis.py` from the [reproduction ZIP](shared/lpa-genetic-trial-estimands/companion.zip). The script uses only the Python standard library.

## References

1. <a id="ref-1"></a> Burgess, S., Ference, B. A., Staley, J. R., et al. (2018). Association of LPA variants with risk of coronary disease and the implications for lipoprotein(a)-lowering therapies. *JAMA Cardiology*, *3*(7), 619–627. [https://jamanetwork.com/journals/jamacardiology/fullarticle/2685216](https://jamanetwork.com/journals/jamacardiology/fullarticle/2685216)
2. <a id="ref-2"></a> ClinicalTrials.gov. (n.d.). *OCEAN(a)-Outcomes* (NCT05581303). [https://clinicaltrials.gov/study/NCT05581303#study-plan](https://clinicaltrials.gov/study/NCT05581303#study-plan) [Trial design and outcomes.]

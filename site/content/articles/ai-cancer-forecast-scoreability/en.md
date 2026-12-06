In his 2024 essay, Dario Amodei envisages rapid biomedical progress over five to ten years after powerful AI is developed. He discusses eliminating most cancer and the possibility of reducing incidence and mortality by 95% or more within that scenario. His September 2026 essay says that AI could cure most major diseases in the next five to ten years. The latter reads as a window starting at publication and covers diseases beyond cancer without giving a numerical projection specific to cancer. Neither essay specifies a cancer-specific resolution rule or numerical probability ([1](#ref-1)) ([2](#ref-2)).

## The deadline moves with the starting point

The 2024 essay says powerful AI could arrive as early as 2026 and could also take much longer. The table adds five and ten years to assumed arrival years. The 2030 row illustrates sensitivity to the starting date.

| Assumed trigger year | Year + 5 | Year + 10 |
|---:|---:|---:|
| 2026 | 2031 | 2036 |
| 2030 | 2035 | 2040 |

Taking September 2026 as the starting point makes the five- and ten-year dates September 2031 and September 2036. The starting year changes which diagnosis cohorts and follow-up periods can inform a verdict.

## Specify the scoring rule in advance

Consider a separate question about adults diagnosed with distant-stage lung cancer in U.S. SEER registry areas. Does five-year relative survival for the 2030 diagnosis cohort exceed that for the 2020 cohort by at least 10 percentage points? Specify cancer coding, the definition of distant stage, coverage, age standardization, a common estimation method and the data release cutoff in advance. Also specify when to leave the outcome unresolved if data are missing or publication is delayed. A five-year observation window for cases diagnosed through the end of 2030 extends through the end of 2035. Data release takes additional time. Relative survival divides observed survival in a patient group by expected survival in a comparable general population. It answers a different question from individual cure or the causal effect of AI ([3](#ref-3)) ([4](#ref-4)).

If a probability of 0.70 were registered for this illustrative event, the Brier score would be $(0.70 - 1)^2=0.09$ if it occurred and $(0.70 - 0)^2=0.49$ otherwise. Assigning this rule or probability to the original statements would require evidence the essays do not supply. Even after the follow-up window closes, the original statements remain unscorable by Brier loss.

[Calculation code](shared/ai-cancer-forecast-scoreability/companion.zip)

## References

<a id="ref-1"></a>
1. Amodei, D. (2024, October). *Machines of loving grace*. [https://darioamodei.com/essay/machines-of-loving-grace](https://darioamodei.com/essay/machines-of-loving-grace) [§§ Basic assumptions and framework, Biology and health.]

<a id="ref-2"></a>
2. Amodei, D. (2026, September). *We must pace the frontier*. [https://wemustpacethefrontier.com/](https://wemustpacethefrontier.com/) [Introduction.]

<a id="ref-3"></a>
3. National Cancer Institute. (n.d.). *Cancer prognosis*. [https://www.cancer.gov/about-cancer/diagnosis-staging/prognosis](https://www.cancer.gov/about-cancer/diagnosis-staging/prognosis)

<a id="ref-4"></a>
4. SEER Surveillance Research Program. (n.d.). *Measures of cancer survival*. [https://surveillance.cancer.gov/survival/measures.html](https://surveillance.cancer.gov/survival/measures.html)

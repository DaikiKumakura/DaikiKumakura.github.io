## Introduction

On 29 January 2026, ICH M15, "General principles for model-informed drug development", was adopted at Step 4 ([2](#ref-2)). Model-informed drug development (MIDD) uses modelling and simulation to inform drug development and regulatory decisions. After the adoption, a post on X argued that M15 allows simulation data from mathematical models to be used as clinical evidence in Japanese patients, so that a US Food and Drug Administration (FDA) submission package could be extrapolated to a Japanese application without clinical trials in Japanese participants ([1](#ref-1)). The post linked this to resolving "drug loss", in which new medicines are unavailable or approved late in Japan.

I checked this claim in two parts. The first is what the text of M15 says about extrapolating to Japanese patients or waiving clinical studies. The second is what the documents that actually decide whether Japanese data are needed require, and how many Japanese participants that takes. For the second part, I calculate how precisely the ratio of exposure between Japanese and non-Japanese participants can be estimated.

## Scope and sources

I read the full final version of ICH M15 (adopted 29 January 2026) ([2](#ref-2)). For ethnic factors, I read ICH E5(R1) (1998) ([3](#ref-3)). For the need for a Japanese phase 1 study, I read the provisional English translation of the Ministry of Health, Labour and Welfare (MHLW) notification of 25 December 2023 (PSB/PED Notification No. 1225-2) ([4](#ref-4)). I obtained the Japanese original but limited the check to the relevant passages of the English translation. I did not check the official M15 training materials, regional implementation documents such as the FDA's, or the date of M15 implementation in Japan.

## What M15 specifies

M15 is a framework for assessing whether model outcomes can be used in regulatory decisions ([2](#ref-2), Section 2). Its key elements are as follows.

- **Question of interest:** the question that MIDD is intended to answer.
- **Context of use:** the role and scope of the model in answering that question.
- **Model influence:** the weight of model outcomes in the decision. M15 states that "when model outcomes are the sole source to support the decision, model influence should be considered as high" ([2](#ref-2), Section 2.1.3).
- **Consequence of wrong decision:** the potential negative effect on patient safety or efficacy of a wrong decision.
- **Model risk:** the combination of model influence and consequence of wrong decision. The level of model evaluation should be commensurate with this risk ([2](#ref-2), Section 2.1.5).
- **Model impact:** how far the proposed MIDD strategy departs from current regulatory standards ([2](#ref-2), Section 2.1.6).

Model evaluation consists of verification (whether code and calculations are correct) and validation and applicability assessment ([2](#ref-2), Section 3). External validation with independent data is encouraged, but the guideline says that, depending on the question, context of use and model risk, it "can be essential" ([2](#ref-2), Section 3).

Searching the text of M15, I found no statement on ethnic or regional differences, extrapolation or waiving clinical studies. The only link to ethnic factors is a sentence in the scope section asking that M15 be used together with topic-specific guidelines such as E5 and E17 ([2](#ref-2), Section 1.3). M15 does not newly define conditions under which extrapolation without Japanese data is acceptable.

## Documents that decide whether Japanese data are needed

The conditions for extrapolating foreign clinical data to a new region are set out in E5(R1) ([3](#ref-3)). E5 calls a study in the new region that provides efficacy, safety or dosing data allowing extrapolation a bridging study ([3](#ref-3), Section 3.2.1). It then states that extrapolation without a bridging study may be feasible when the medicine is ethnically insensitive and extrinsic factors such as medical practice and trial conduct are similar in the two regions. Even for an ethnically sensitive medicine, extrapolation may be feasible when the two regions are ethnically similar and there is sufficient clinical experience with pharmacologically related compounds ([3](#ref-3), Section 3.2.3). On the other hand, it lists clearance by an enzyme with genetic polymorphism and a steep dose–response curve as characteristics that make ethnic differences more likely ([3](#ref-3), Section 3.1). Whether extrapolation is acceptable depends on the properties of the drug and the conditions in the regions.

The 2023 notification deals with whether a phase 1 study in Japanese participants is needed before a multiregional clinical trial (MRCT) ([4](#ref-4)). Its main points are as follows.

- A phase 1 study in each race or region is not mandatory before an MRCT. In principle, an additional Japanese phase 1 study is not needed if the available data can explain the safety of the MRCT dose in Japanese participants and that safety is clinically acceptable ([4](#ref-4), Appendix 2, Section 2).
- Drugs with high unmet need, such as those for rare diseases, serious refractory diseases or children, can join MRCTs without a Japanese phase 1 study with appropriate informed consent. Other drugs can also join without one if the safety of Japanese participants can be judged from nonclinical data, preceding trials in multiple races, knowledge of similar drugs, or modelling and simulation ([4](#ref-4), Appendix 2, Section 3).
- For drugs such as anticancer drugs that frequently cause serious adverse events and have a narrow safety margin, with limited safety data such as no experience of administration in Japanese, the decision should be made more carefully ([4](#ref-4), Appendix 2, Section 3).
- Whether or not a Japanese phase 1 study is conducted, it is important to assess differences in pharmacokinetics (PK) and pharmacodynamics (PD) between Japanese and non-Japanese by collecting Japanese data in MRCTs before the marketing application ([4](#ref-4), Appendix 2, Section 4).

Modelling and simulation were already listed as one basis for the decision in the 2023 notification, before M15 was adopted. The same notification asks for Japanese PK/PD data to be collected in MRCTs. If the post's "extrapolation without Japanese clinical trials" ([1](#ref-1)) means that a Japanese phase 1 study can sometimes be skipped, the existing notification already allows that. If it means applying with no Japanese data at all, none of these documents allows it.

## How many Japanese PK profiles are needed to see a difference

When Japanese exposure is assessed within an MRCT, I calculated how many participants are needed to judge a difference between Japanese and non-Japanese participants.

### Methods

Exposure (such as the area under the concentration–time curve, AUC) was assumed to be log-normally distributed with the same log-scale standard deviation in Japanese and non-Japanese participants. Non-Japanese participants numbered 200; Japanese participants numbered 6, 12, 20, 30, 50 or 100; and the between-subject coefficient of variation (CV) was 30%, 50% or 70%. Using the t distribution for the difference of two means on the log scale, I calculated the 90% confidence interval of the Japanese/non-Japanese geometric mean ratio (GMR). I then calculated three probabilities.

- When the true GMR is 1.3 (Japanese exposure 30% higher), the probability that the lower limit of the 90% confidence interval exceeds 1.
- When the true GMR is 1.3, the probability that the point estimate falls within 0.80–1.25. The range 0.80–1.25 is conventional in bioequivalence and is used here as a guide to "appearing to show no difference".
- When the true GMR is 1.0, the probability that the whole 90% confidence interval falls within 0.80–1.25.

Probabilities were calculated analytically; the third uses a normal approximation with the standard deviation treated as known. All were checked against 20,000 random simulations (seed 20261209, with the standard deviation estimated in each run). The largest difference was 0.008.

### Results

Table 1. Precision of the Japanese/non-Japanese geometric mean ratio and probabilities of each judgement (200 non-Japanese participants)

| Japanese n | 90% CI factor, CV 30% | 90% CI factor, CV 50% | 90% CI factor, CV 70% | P(CI excludes 1 \| GMR 1.3), CV 50% | P(estimate in 0.80–1.25 \| GMR 1.3), CV 50% | P(CI within 0.80–1.25 \| GMR 1.0), CV 50% |
| --- | --- | --- | --- | --- | --- | --- |
| 6 | 1.22 | 1.38 | 1.54 | 0.38 | 0.41 | 0.00 |
| 12 | 1.16 | 1.26 | 1.36 | 0.59 | 0.39 | 0.00 |
| 20 | 1.12 | 1.20 | 1.28 | 0.76 | 0.36 | 0.28 |
| 30 | 1.10 | 1.17 | 1.23 | 0.88 | 0.34 | 0.55 |
| 50 | 1.08 | 1.13 | 1.18 | 0.97 | 0.30 | 0.82 |
| 100 | 1.06 | 1.10 | 1.14 | 1.00 | 0.25 | 0.97 |

Note: the CI factor is the factor such that the 90% confidence interval runs from the point estimate divided by the factor to the point estimate multiplied by the factor. CV, between-subject coefficient of variation; GMR, geometric mean ratio.

At a CV of 50%, the 90% confidence interval with 12 Japanese participants extends from 1/1.26 to 1.26 times the point estimate (Table 1, Figure 1A). Even if Japanese exposure is truly 30% higher, the probability that the confidence interval excludes 1 was 59% with 12 participants and 88% with 30 (Figure 1B). Meanwhile, the probability that the point estimate falls within 0.80–1.25 and appears to show no difference was 39% with 12 participants and still 25% with 100. When there is truly no difference, the probability that the whole confidence interval lies within 0.80–1.25 was only 82% even with 50 participants at a CV of 50%.

At a CV of 30%, the detection probability reaches 91% with 12 participants, but at a CV of 70% it was 68% even with 30. The more variable the drug, the faster the number of participants needed to judge a Japanese difference rises.

![A: factor of the 90% confidence interval of the geometric mean ratio against the number of Japanese participants, for coefficients of variation of 30%, 50% and 70%. B: when the true ratio is 1.3, the probability that the confidence interval excludes 1 (black filled markers) and that the point estimate falls within 0.80–1.25 (red open markers).](shared/ich-m15-japanese-extrapolation/figures/figure1.png)

Figure 1. Precision of the Japanese/non-Japanese geometric mean ratio estimated from Japanese PK in an MRCT (200 non-Japanese participants, analytical calculation). A: factor of the 90% confidence interval; the grey line marks 1.25. B: probabilities of each judgement when the true ratio is 1.3. Line types show the coefficient of variation (solid 30%, dashed 50%, dotted 70%). The horizontal axis is logarithmic.

## Applying the M15 framework

I applied the M15 assessment elements to three questions about Japanese data. The ratings are the author's illustration and were not given by M15 or any regulator.

Table 2. Illustrative application of the M15 assessment elements to questions about Japanese data

| Question of interest | Other evidence | Model influence | Consequence of wrong decision (narrow-margin oncology drug) | Model risk |
| --- | --- | --- | --- | --- |
| Can Japan join the MRCT without a Japanese phase 1 study? | Nonclinical data, multiracial foreign trials, class knowledge | Medium | High | Medium to high |
| Does exposure differ between Japanese and non-Japanese at approval? | Japanese PK collected in the MRCT | Medium | Medium | Medium |
| Can the foreign dose be justified for Japanese with no Japanese data? | None | High | High | High |

Note: MRCT, multiregional clinical trial. Ratings are the author's illustration.

For the third question, the model outcome is the sole source, so model influence is high, as M15 states ([2](#ref-2), Section 2.1.3). For a drug with a narrow safety margin, the consequence of a wrong decision is also high, and model risk is high. The level of evaluation required is then the highest, and external validation can be essential ([2](#ref-2), Section 3). External validation in Japanese patients, however, requires Japanese data. Using a model in order to avoid collecting Japanese data removes the material needed to show that the model is valid. Departing from the notification's expectation that Japanese PK/PD be collected ([4](#ref-4)) also raises model impact ([2](#ref-2), Section 2.1.6).

For the first and second questions, the model is used together with other evidence. This is where the M15 framework helps: decisions such as skipping a Japanese phase 1 study, or estimating an exposure difference from limited Japanese data, can be explained according to the weight of the evidence and the risk. As Table 1 shows, for drugs with a CV of 50% or more, PK from 12–30 Japanese participants alone makes it hard either to detect or to exclude a difference. A population PK model that explains covariates such as body weight and estimates the Japanese effect together with foreign data could improve the precision of the estimate. The more an analysis relies on that gain, the higher the model influence, and the more it falls under M15 assessment.

## Discussion

The significance of M15 is that it creates a common language for setting the level of evaluation for each question from the weight of the evidence and the consequence of error, instead of deciding uniformly whether models may be used. For Japanese data, it makes it easier to explain, in the form of an assessment table, what the existing notification already allowed: using modelling and simulation as one basis for the decision. It does not grant a new authority to skip studies in Japanese participants.

This distinction also changes how M15 bears on drug loss. If a Japanese phase 1 study can be skipped and Japan joins MRCTs earlier, the delay in introducing drugs to Japan shrinks. That decision is already possible under the 2023 notification, and M15 standardizes how it is explained. Applying in Japan with only a foreign submission package and a model, without Japan taking part in an MRCT, is not a route that M15 opened.

## Limitations

I read only the English final version of M15 and did not read the official training materials or regional implementation documents. An M15 notification in Japan, or operational guidance that the Pharmaceuticals and Medical Devices Agency (PMDA) issues later, could change the ratings in Table 2. I read the 2023 notification in its provisional English translation. The calculations in Table 1 assume log-normal exposure, equal variances in the two groups, and a simple two-group comparison that does not adjust for factors other than being Japanese. In practice, covariates such as body weight and population PK models change the precision. The range 0.80–1.25 is borrowed from bioequivalence as a guide and is not an established criterion for assessing ethnic differences.

## Conclusion

ICH M15 is a framework for assessing model outcomes used in regulatory decisions and does not define conditions under which foreign clinical data may be extrapolated without Japanese data. Ethnic factors are handled under ICH E5 and the 2023 notification, which allows a Japanese phase 1 study to be skipped in some cases but asks for Japanese PK/PD to be collected in MRCTs before the marketing application. For exposure with a CV of 50%, the probability of detecting a 30% difference with 12 Japanese participants is only 59%, so limited Japanese data alone make it hard to judge whether a difference exists. M15 helps in explaining the weight and risk of decisions that fill this gap with a model, not in making Japanese data unnecessary.

## Data and code availability

All inputs are assumed values written in the code. `pk_precision.py` calculates the confidence intervals of the geometric mean ratio and the three probabilities and writes `pk_precision.json`; `mc_check.py` checks them by random simulation and writes `pk_precision_mc.json`; `figures.py` produces Figure 1. I used Python 3.12 with numpy, scipy and matplotlib. The random seed is 20261209. The code, results and run instructions are in the [companion archive](shared/ich-m15-japanese-extrapolation/ich-m15-japanese-extrapolation-companion.zip).

## References

1. <a id="ref-1"></a>Miyoshi, S. [@Dr_So_Miyoshi]. (2026, December 6). *ICH M15 MIDDのおかげで、これから数理モデルからのシミュレーションデータが日本人の臨床エビデンスとして使えます* [Thanks to ICH M15 MIDD, simulation data from mathematical models can now be used as clinical evidence in Japanese patients] [Post]. X. https://x.com/Dr_So_Miyoshi/status/2129468453115580595
2. <a id="ref-2"></a>International Council for Harmonisation of Technical Requirements for Pharmaceuticals for Human Use. (2026). *General principles for model-informed drug development M15* (Final version, adopted 29 January 2026). https://www.pmda.go.jp/files/000279201.pdf
3. <a id="ref-3"></a>International Conference on Harmonisation of Technical Requirements for Registration of Pharmaceuticals for Human Use. (1998). *Ethnic factors in the acceptability of foreign clinical data E5(R1)*. https://database.ich.org/sites/default/files/E5_R1__Guideline.pdf
4. <a id="ref-4"></a>Ministry of Health, Labour and Welfare. (2023, December 25). *海外で臨床開発が先行した医薬品の国際共同治験開始前の日本人での第Ⅰ相試験の実施に関する基本的考え方について* [Basic principles for conducting phase 1 studies in Japanese prior to initiating multi-regional clinical trials including Japan for drugs in which early clinical development is preceding outside Japan] (PSB/PED Notification No. 1225-2; provisional English translation). https://www.pmda.go.jp/files/000266727.pdf Japanese original: https://www.pmda.go.jp/files/000266148.pdf

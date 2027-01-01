## Introduction

New oncology drugs are moving away from taking the maximum tolerated dose straight into phase 2 and towards choosing among several doses compared by randomisation. The US Food and Drug Administration (FDA) final guidance of August 2024 recommends trials that compare multiple dosages and names a randomised, parallel dose–response trial as a recommended design ([1](#ref-1)). The guidance states that such a trial does not need to be powered to show statistical superiority or non-inferiority, but should be sized to allow sufficient assessment of safety and antitumour activity for each dosage ([1](#ref-1)). How many patients per arm do registered trials actually plan for this comparison, and with that number, how likely are they to pick the dose with the higher objective response rate (ORR)?

I retrieved every randomised phase 1–2 oncology trial first posted on ClinicalTrials.gov between 1 June and 5 December 2026, identified dose-comparison trials with explicit rules, and set the distribution of patients per arm against the probability of picking the better of two doses when the true ORR difference is 10, 15 or 20 percentage points.

## Methods

### Data retrieval

I queried the ClinicalTrials.gov API v2 ([2](#ref-2)) with the conditions below and retrieved all records at 2026-12-07 21:36 UTC (2026-12-08 06:36 JST). The query, retrieval time and SHA256 of each page are recorded in a manifest. The raw registry data are not redistributed.

- Condition terms (`query.cond`): any of cancer, neoplasm, tumor, carcinoma, lymphoma, leukemia, myeloma, sarcoma, glioma, melanoma
- First posted (StudyFirstPostDate): 2026-06-01 to 2026-12-05
- Allocation RANDOMIZED; phase PHASE1 or PHASE2 (including phase 1/2 and 2/3)

The query returned 438 studies. The condition search is broad and also returned non-cancer studies such as myasthenia gravis.

### Classifying dose-comparison trials

Classification had two stages. The first, a machine screen, flagged studies with two or more experimental arms sharing an intervention name, or with dose-selection wording (dose optimization, RP2D and similar) in the title or arm text (165 studies). A further sweep added remaining studies whose text mentioned dose, mg/kg, schedule and similar terms (260 in total). In the second stage I read the arm labels, arm descriptions and summaries of every flagged study and applied the rules in Table 1. For the 178 unflagged studies I read the arm labels to confirm that no arms gave the same agent at different doses. The code and reason for all 438 studies are in `classification.csv`.

Table 1. Classification rules

| Code | Rule | Studies |
| --- | --- | --- |
| DOSE | Same antitumour agent in ≥2 arms differing only in dose or dosing frequency; randomisation among them stated, or parallel arms (not escalation cohorts) in a randomised study | 50 |
| ESC | Dose levels only as escalation cohorts, or phase 1 cohorts without randomisation or optimisation wording | 15 |
| SINGLE | Optimisation part registered as one arm at a selected dose | 4 |
| NOSTATE | Arms of the same agent, dose difference not stated | 5 |
| MULTI | Dose differs together with sequence, timing or other drugs | 5 |
| DUR | Treatment duration or number of cycles differs | 4 |
| FORM | Formulation, route, food effect, bioequivalence, interaction or organ-impairment study | 10 |
| RT | Radiotherapy dose or fractionation | 9 |
| NONAT | Dose comparison of supportive-care or non-antitumour intervention | 16 |
| NONONC | Not a cancer condition | 4 |
| NOTDOSE | Arms differ in agents, combinations, sequence, population or timing | 150 |
| SCREEN_NEG | No screen flag; no same-agent dose arms in labels | 166 |

Of the 50 studies classified as dose comparisons (DOSE), randomisation among the dose arms was stated in the arm descriptions or summary for 23 and inferred from the parallel-arm structure for 27. The first machine stage caught 46; the other 4 (including reduced or de-escalated doses of approved drugs) were found by the keyword sweep. Conversely, most of the 165 first-stage candidates were not dose comparisons. A machine call from arm text alone was not usable without reading the records.

### Patients per arm

Patients per arm was taken, in order of preference, as the planned per-arm number stated in the record (2 studies), the stated total of the randomised part divided by the number of registered arms (1 study), or otherwise the planned enrollment divided by the number of registered arms. For 5 studies whose dose arms were not registered as separate arms, it could not be computed.

Planned enrollment often includes other parts such as dose escalation, expansion or phase 3. I therefore report separately the studies in which all registered arms belong to one randomised stage (single-stage, 24 studies) and those that include other parts (21 studies). In single-stage studies, enrollment divided by arms estimates patients per arm directly; in the others it can differ from the real size of the dose arms.

### Probability of correct selection

With \(n\) patients in each of two arms, true ORRs \(p\) and \(p + \Delta\), and the arm with more responders chosen (ties split evenly), I computed the probability of choosing the better arm exactly from binomial distributions. The base ORR was 30%, with 20% and 40% as sensitivity cases. No random numbers were used except for the vertical jitter of points in the figure (seed 20261206).

## Results

### A median of 43 patients per arm in single-stage trials

The main estimate comes from the 24 single-stage studies, in which enrollment divided by arms estimates patients per arm directly. Their median was 43 patients per arm (interquartile range 30–59, range 12–114) (Figure 1A). In the 21 studies with other parts the median was 37, and across all 45 it was 40 (interquartile range 24–59). Of the 24 single-stage studies, 8 (33%) planned 30 or fewer per arm and 12 (50%) 40 or fewer. Industry led 46 of the 50 studies; 24 were phase 2, 16 phase 1/2, 6 phase 1 and 4 phase 2/3. Forty-four compared two doses and one compared three.

Two studies needed judgement. NCT07774520 has three arms (lazertinib 240 mg without magnesium, 240 mg with magnesium, and 160 mg with magnesium); only the last two differ solely in dose. Its primary aim is prevention of peripheral neuropathy. It lists a planned enrollment of 1173, whereas its summary states 177 patients; I divided 177 by the three registered arms (59 per arm). NCT07895355 has six arms: two pairs of RC148 doses, each pair with a fixed combination regimen and differing only in RC148 dose, plus two comparators. Because each pair differs only in dose, I classified it as DOSE, with \(412/6 = 69\) per arm. The combination drugs and their doses differ between the pairs.

As sensitivity analyses, restricting to studies with randomisation explicitly stated gave a median of 37 per arm across the 19 computable studies (interquartile range 21–60) and 30 in the 9 single-stage ones (interquartile range 20–59). Removing NCT07895355 from the single-stage set gave a median of 40 across 23 studies. None exceeded the main estimate of 43.

### Patients per arm and probability of correct selection

Table 2 gives the probabilities at the single-stage quartiles (rounded to 30, 43 and 59 patients for the calculation) with a base ORR of 30%.

Table 2. Probability of choosing the better dose (base ORR 30%)

| True ORR difference | \(n = 30\) per arm | \(n = 43\) | \(n = 59\) | \(n\) for 80% | \(n\) for 90% | Single-stage trials reaching 90% |
| --- | --- | --- | --- | --- | --- | --- |
| 10 points | 79.1% | 83.5% | 87.3% | 33 | 75 | 3/24 |
| 15 points | 88.5% | 92.5% | 95.5% | 15 | 35 | 16/24 |
| 20 points | 94.4% | 97.2% | 98.7% | 9 | 20 | 21/24 |

Note: \(n\) is patients per arm. Ties in responder counts were split evenly.

With a true difference of 20 points, nearly all registered sizes pick the better dose with probability above 90%. With 10 points, the median of 43 gives 83.5%, so the worse dose is picked about one time in six. Reaching 90% needs 75 per arm, which only 3 of the 24 single-stage studies plan (Figure 1B). With a base ORR of 20%, 90% needs 62 per arm; with 40%, 82.

![The upper panel shows patients per arm in 45 dose-comparison trials, split into single-stage trials (filled circles) and trials including other parts (open squares). The lower panel shows, against patients per arm, the probability of choosing the better of two arms with true ORRs of 30% versus 40%, 45% or 50%. The grey band is the interquartile range of single-stage trials and the vertical line is their median.](shared/oncology-dose-trial-registry-census/figures/figure1.png)

Figure 1. A: Planned patients per arm in randomised oncology dose-comparison trials first posted from 1 June to 5 December 2026. Values above 150 are drawn at 150. B: Probability that choosing the arm with the higher observed ORR picks the truly better arm (base ORR 30%; solid, 10-point difference; dashed, 15 points; dotted, 20 points). Horizontal lines mark 80% and 90%. The grey band is the interquartile range of patients per arm in single-stage trials, and the vertical line in B is their median.

## Discussion

Most registered dose comparisons compare two doses with 30–60 patients per arm. That size finds the better dose with high probability when the ORR difference is 15–20 points, but leaves a 10–20% chance of error when it is 10 points or less. This article did not examine how large the true ORR difference between the compared doses is. If both doses lie near the plateau of the dose–response and the difference is 10 points or less, ORR alone barely decides between them, and the decision rests on other information such as safety, pharmacokinetics and exposure–response. The FDA guidance likewise does not ask for power to show statistical superiority, and expects safety and tolerability to be compared alongside activity when selecting a dosage ([1](#ref-1)).

The probability here uses a lenient criterion: pick the higher observed ORR. Real trials often check that the lower dose is not materially worse in efficacy and then prefer the better-tolerated one. The question then becomes whether "not worse" can be concluded when the true difference is zero or small, which needs a different sample-size calculation. Table 2 shows only the ranking accuracy on which such decisions rest.

Enrollment divided by arms in studies with other parts can over- or underestimate the size of the dose arms. Restricting to single-stage studies, the median was 43; restricting to studies with randomisation explicitly stated, it was smaller (37, or 30 in single-stage studies), and the conclusion did not change.

## Limitations

The classification depends on registry text. For 27 studies randomisation among dose arms was inferred from the arm structure, and poorly described studies (such as the 5 NOSTATE studies) were excluded. The DOSE set includes studies for which selecting a dose by ORR does not apply, such as prevention of an adverse event (NCT07774520) or a diagnostic imaging agent (NCT07812805), so the probabilities in Table 2 do not describe dose selection in those studies as such. The FDA guidance does not address the starting dose for first-in-human trials and does not specifically provide recommendations for dosage optimisation of radiopharmaceuticals, cellular and gene therapy products, oncolytic viruses, microbiota or cancer vaccines ([1](#ref-1)); this census includes such products without distinction. Records can be updated later, so the results reflect the retrieval date. A condition-term search can miss oncology trials that use none of the terms. The probability of correct selection assumes two arms, a binary ORR and independent binomial outcomes, and does not cover interim analyses, three or more arms, stratification or safety-based selection rules.

## Conclusion

The 50 randomised oncology dose-comparison trials first posted in the second half of 2026 almost all compare two doses, with a median of 43 planned patients per arm in single-stage trials (interquartile range 30–59). With a base ORR of 30%, a true difference of 15–20 points is found with probability around 90% or more, but a 10-point difference gives only 79–87%, and only 3 of 24 trials reach the 75 per arm needed for 90%. Choosing between doses whose ORRs differ little is hard to settle from these trials' ORR alone.

## Data and code availability

`fetch.py` retrieves the raw data from the API and writes a manifest (retrieval time, query, SHA256); `extract.py` extracts the needed fields; `classify.py` writes the code and reason for all 438 studies to `classification.csv`; `stats.py` writes the per-arm summaries, sensitivity analyses and probabilities to `stats.json`; and `figures.py` produces Figure 1. I used Python 3.12.4 with numpy 2.2.6, scipy 1.14.0 and matplotlib 3.9.1. The raw registry data (which include study titles and sponsor names) are not redistributed; `fetch.py` retrieves them again, and the result can be checked against the SHA256 in the manifest. Because the registry is updated, a new retrieval may not return identical data. The distributed `classification.csv` omits the study title column. Use of registry data follows the ClinicalTrials.gov terms and conditions. The code, classification, results and run instructions are in the [companion archive](shared/oncology-dose-trial-registry-census/oncology-dose-trial-registry-census-companion.zip).

## References

1. <a id="ref-1"></a>U.S. Food and Drug Administration. (2024, August). *Optimizing the dosage of human prescription drugs and biological products for the treatment of oncologic diseases: Guidance for industry* (Docket No. FDA-2022-D-2827). https://www.fda.gov/regulatory-information/search-fda-guidance-documents/optimizing-dosage-human-prescription-drugs-and-biological-products-treatment-oncologic-diseases
2. <a id="ref-2"></a>National Library of Medicine. (n.d.). *ClinicalTrials.gov API* [Data set]. https://clinicaltrials.gov/data-api/api (version 2 endpoint https://clinicaltrials.gov/api/v2/studies, retrieved 2026-12-07 21:36 UTC)

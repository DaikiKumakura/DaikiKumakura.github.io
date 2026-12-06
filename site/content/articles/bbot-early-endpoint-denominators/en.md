BridgeBio Oncology Therapeutics (BBOT) reported two phase 1 updates on November 30, 2026. The reported objective response rate (ORR) for BBO-11818 monotherapy was 24%, and the disease control rate (DCR) for BBO-10203 monotherapy was 56%. The counts and assessment rules in the SEC exhibits show what each number measures ([1](#ref-1), [2](#ref-2)).

## Reconstructing numerators and denominators

The data cutoffs were November 6, 2026 for KONQUER-101 and October 23, 2026 for BREAKER-101 ([1](#ref-1)).

| Trial and monotherapy | Outcome counted | Result |
| --- | --- | --- |
| KONQUER-101 · BBO-11818 | Confirmed plus unconfirmed partial responses | 4/17 (23.5%) |
| KONQUER-101 · BBO-11818 | Confirmed partial responses only | 3/17 (17.6%) |
| BREAKER-101 · BBO-10203 | Disease control | 9/16 (56.3%) |
| BREAKER-101 · BBO-10203 | Any reported tumor shrinkage | 6/16 (37.5%) |

The KONQUER-101 denominator was 17 efficacy-evaluable patients with KRAS G12D-mutant pancreatic ductal adenocarcinoma who received fasted dosing at 600–800 mg twice daily. Of four partial responses, one was unconfirmed. Counting confirmed cases alone keeps the denominator fixed and lowers the rate by 5.9 percentage points. That change reflects a different counting rule at the reported cutoff. It says nothing about whether the remaining response was later confirmed ([1](#ref-1), [2](#ref-2)).

The BREAKER-101 denominator was 16 efficacy-evaluable patients with KRAS-mutant colorectal cancer who received BBO-10203 alone. They had a median of three prior lines of treatment. Six patients had reported tumor shrinkage, a broader observation than a partial response under the Response Evaluation Criteria in Solid Tumors (RECIST). Disease control commonly counts stable disease alongside objective responses. The public exhibits did not specify a minimum duration for counting stable disease in this cohort. For both cohorts, the presentation ties efficacy evaluability to post-treatment imaging, so the table denominators cannot be treated as all patients dosed ([1](#ref-1), [2](#ref-2)).

## What can be compared?

The two contrasts answer different questions. Comparing 4/17 with 3/17 isolates the response confirmation rule within one cohort. Comparing 4/17 with 9/16 changes both the outcome and the patient population. These monotherapy cohorts do not establish a difference in treatment effects.

## Data and code availability

The [calculation code](shared/bbot-early-endpoint-denominators/companion.zip) reproduces the proportions and the change due to the confirmation rule. It uses published aggregate counts and contains no patient-level data.

Extract the ZIP and run `python analysis.py` with the Python standard library.

## References

<span id="ref-1"></span>1. BridgeBio Oncology Therapeutics. (2026, November 30). *Early clinical activity for BBO-11818 and BBO-10203* (Form 8-K, Exhibit 99.1). U.S. Securities and Exchange Commission. [https://www.sec.gov/Archives/edgar/data/1869105/000119312526482019/d135292dex991.htm](https://www.sec.gov/Archives/edgar/data/1869105/000119312526482019/d135292dex991.htm)

<span id="ref-2"></span>2. BridgeBio Oncology Therapeutics. (2026, November). *Corporate presentation, November 2026* (Form 8-K, Exhibit 99.2). U.S. Securities and Exchange Commission. [https://www.sec.gov/Archives/edgar/data/1869105/000119312526482019/g135292ex99_2p14g1.jpg](https://www.sec.gov/Archives/edgar/data/1869105/000119312526482019/g135292ex99_2p14g1.jpg) [BBO-11818, slide 14; BBO-10203, slide 19: [https://www.sec.gov/Archives/edgar/data/1869105/000119312526482019/g135292ex99_2p19g1.jpg](https://www.sec.gov/Archives/edgar/data/1869105/000119312526482019/g135292ex99_2p19g1.jpg).]

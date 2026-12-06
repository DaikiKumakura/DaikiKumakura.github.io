The 2026 Virtual Cell Challenge asked teams to predict gene expression after perturbation in three test cell lines using unperturbed control cells from those lines. The winning team, BioInsight AI Lab, scored 0.4399 overall. The organizer's report gives the reference points and the averages behind that number ([1](#ref-1)).

## The anchors are a cell-line mean and splits of measured data

Each metric was scaled within each cell line. Predicting the average response across perturbations was the anchor at 0. The anchor at 1 was the mean of five comparisons between random halves of the measured cells. This is a reference from splitting measured data, rather than a score measured in a newly conducted independent experiment. The mean squared error (MSE) score is clipped to 0–1. Other metrics can fall below the baseline at 0 or exceed the reference at 1. The overall score averages six metrics and three lines with equal weights ([1](#ref-1)).

## The scores behind the average

Each entry in the table is an average across the three cell lines.

| Metric | Score |
| --- | ---: |
| Perturbation discrimination (PDS) | 0.8313 |
| Mean squared error (MSE) | 0.6842 |
| Normalized mean absolute error (NMAE) | 0.4399 |
| FIDELITY | 0.1908 |
| REACH | 0.4288 |
| JACCARD | 0.0642 |

Averaging the winning team's published metric scores reproduces 0.4399 to four decimal places. PDS, which asks whether a prediction distinguishes its own perturbation response from others, exceeds JACCARD, which measures overlap between sets of significantly changing genes, by 0.7671. Each metric is scaled to its own reference points, so this is a difference in scaled scores. The overall score supports leaderboard comparisons. Usefulness for a specific prediction task depends on the corresponding metric and cell line ([1](#ref-1)).

## Data and code availability

Extract the [reproduction code](shared/vcc-replicate-score/companion.zip) and run `python analysis.py`. The script averages the organizer's published rounded scores and calculates their difference. It does not score the raw cell data.

## References

1. <a id="ref-1"></a> Arc Institute. (2026, November 19). *Virtual Cell Challenge 2026: Winners and wrap-up*. [https://arcinstitute.org/news/virtual-cell-challenge-2026-wrap-up#results](https://arcinstitute.org/news/virtual-cell-challenge-2026-wrap-up#results) [Scoring and results.]

Would you count baricitinib in a list of AI-discovered drugs that reached clinical trials? Leave it out if the list covers new molecules designed with generative AI. Include it if the list also covers machine learning used to find new uses for existing medicines. The drug and the trial results stay the same. The meaning of discovery changes.

## Where did researchers use AI in drug discovery?

Two cases here have reports of human trials. Researchers used generative AI to design rentosertib and machine learning to help repurpose baricitinib. The Mithril Medicine announcement described results in mice (Table 1). A trial can tell us how a drug performed in patients while leaving open how much AI helped researchers find it.

**Table 1. The role of AI and the evidence reported in each case**

| Case | What AI helped with | Evidence reported |
| --- | --- | --- |
| Rentosertib | AI target selection and generative molecule design | Phase 2a safety data |
| Baricitinib | Machine learning to build a knowledge graph for repurposing | 28-day mortality in hospitalised patients |
| Mithril Medicine | Claude for laboratory coordination | Results in mice |

AI stands for artificial intelligence. Each row describes a particular report and may not reflect the current stage of development. Sources in row order are ([1](#ref-1)), ([2](#ref-2), [3](#ref-3)) and ([4](#ref-4)).

## What did the rentosertib phase 2a trial compare?

The team developing rentosertib for idiopathic pulmonary fibrosis used AI to select a target and generative AI to design a molecule that inhibits the target protein, TNIK. That design step earns rentosertib a place on a list of new compounds designed with generative AI ([1](#ref-1)).

Investigators randomly assigned 71 patients to placebo or one of three dosing regimens. The primary endpoint was the proportion of patients who experienced at least one adverse event that began or worsened after treatment started. The change over 12 weeks in forced vital capacity, a measure of lung function, was a secondary endpoint ([1](#ref-1)).

Even a perfectly precise estimate of the difference in lung function would leave us guessing which molecule a team working on the same target without generative AI would have chosen. Investigators randomised patients to treatments. They did not randomise research teams to discovery methods. [The impact of missing lung function measurements](rentosertib-ph2a-en.html) is a separate question.

## What changes when baricitinib counts as an AI discovery?

In 2020, Richardson and colleagues used a knowledge graph linking entities such as drugs and diseases to propose baricitinib as a potential treatment for COVID-19. Machine learning helped build the graph. Clinicians already used baricitinib for rheumatoid arthritis. The novelty lay in pairing the drug with a different disease ([2](#ref-2)).

The UK RECOVERY trial subsequently compared adding baricitinib to usual care with usual care alone in hospitalised patients. For the primary outcome, death within 28 days, investigators recorded 514 deaths among 4,148 patients assigned to baricitinib and 546 among 4,008 assigned to usual care alone. They reported an age-adjusted mortality rate ratio of \(0.87\) (95% confidence interval \(0.77\) to \(0.99\)) ([3](#ref-3)).

That estimate concerns the effect of adding the drug in the trial population. It cannot tell us whether a team using a knowledge graph is more likely to find an effective treatment than a team reading the literature. Nor do we know whether the trial would have gone ahead without the 2020 proposal.

## What do 18 months of drug discovery cover?

According to Anthropic, the founder of Mithril Medicine used Claude to coordinate contracts, logistics and experiments with 11 external laboratories. For one form of muscular dystrophy, less than 18 months elapsed between the idea for a treatment and results in mice ([4](#ref-4)).

Ren and colleagues also reported a period of 18 months during the development of rentosertib. Their clock ran from target discovery to the selection of the compound coded INS018_055 as a preclinical candidate ([5](#ref-5)).

An idea for a treatment and the discovery of a target need not coincide. A mouse result can also precede the formal decision to advance a compound. Similar numbers give us no basis for ranking these projects by speed. Both accounts report elapsed time. Neither measures time saved by AI. The announcement discussed in [my analysis of the Mithril acquisition](mithril-anthropic-acquisition-en.html) also leaves open whether Claude contributed to molecular design.

## How could we tell whether AI sped up drug discovery?

Consider teams looking for an existing medicine to repurpose for the same disease. Give them equal budgets and access to literature up to the same date. Randomly assign access to a knowledge graph at the team level. At 30, 60 and 90 days, compare the proportion of teams in each group that have found at least one candidate meeting a prespecified experimental criterion. Keep every team in its original group’s denominator, including those that find no candidate by the deadline. Excluding those teams could make a method look fast on the strength of a few early successes.

This is a proposed comparison. Neither clinical trial used this design. Even if teams reached the experimental milestone sooner, we would still need longer follow-up to find out whether patients received an effective treatment sooner.

If we require a reported human trial, one case qualifies for generative design of a new molecule and two qualify when we include repurposing. Adding research coordination still leaves two. We reach three examples of AI use only when we also include a report of results in mice. These examples were chosen to illustrate the distinction and cannot yield an industry success rate. One revealing question to ask of any tally of AI-discovered drugs is whether it counts an existing medicine like baricitinib.

## References

1. <span id="ref-1"></span>Xu, Z., Ren, F., Wang, P., Cao, J., Tan, C., Ma, D., Zhao, L., Dai, J., Ding, Y., Fang, H., Li, H., Liu, H., Luo, F., Meng, Y., Pan, P., Xiang, P., Xiao, Z., Rao, S., Satler, C., . . . Zhavoronkov, A. (2025). A generative AI-discovered TNIK inhibitor for idiopathic pulmonary fibrosis: A randomized phase 2a trial. *Nature Medicine*, *31*(8), 2602–2610. [https://doi.org/10.1038/s41591-025-03743-2](https://doi.org/10.1038/s41591-025-03743-2)
2. <span id="ref-2"></span>Richardson, P., Griffin, I., Tucker, C., Smith, D., Oechsle, O., Phelan, A., Rawling, M., Savory, E., & Stebbing, J. (2020). Baricitinib as potential treatment for 2019-nCoV acute respiratory disease. *The Lancet*, *395*(10223), e30–e31. [https://doi.org/10.1016/S0140-6736(20)30304-4](https://doi.org/10.1016/S0140-6736(20)30304-4)
3. <span id="ref-3"></span>RECOVERY Collaborative Group. (2022). Baricitinib in patients admitted to hospital with COVID-19 (RECOVERY): A randomised, controlled, open-label, platform trial and updated meta-analysis. *The Lancet*, *400*(10349), 359–368. [https://doi.org/10.1016/S0140-6736(22)01109-6](https://doi.org/10.1016/S0140-6736(22)01109-6)
4. <span id="ref-4"></span>Anthropic. (2026, October 27). *Early progress on accelerating drug development with Claude*. [https://www.anthropic.com/research/early-progress-drug-development](https://www.anthropic.com/research/early-progress-drug-development)
5. <span id="ref-5"></span>Ren, F., Aliper, A., Chen, J., Zhao, H., Rao, S., Kuppe, C., Ozerov, I. V., Zhang, M., Witte, K., Kruse, C., Aladinskiy, V., Ivanenkov, Y., Polykovskiy, D., Fu, Y., Babin, E., Qiao, J., Liang, X., Mou, Z., Wang, H., . . . Zhavoronkov, A. (2025). A small-molecule TNIK inhibitor targets fibrosis in preclinical and clinical models. *Nature Biotechnology*, *43*(1), 63–75. [https://doi.org/10.1038/s41587-024-02143-0](https://doi.org/10.1038/s41587-024-02143-0)

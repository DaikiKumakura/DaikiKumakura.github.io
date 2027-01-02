Suppose a larger fraction of a protein carries a phosphate group at a particular site in cancer cells than in healthy cells. Which enzyme put it there? **AlphaFold Kinome ranks the enzymes that could phosphorylate a given site on a protein.** In drug discovery, that ranking gives researchers a shortlist of enzymes to investigate as they trace a disease signal back to its source ([1](#ref-1), [2](#ref-2)).

## How does AlphaFold Kinome differ from AlphaFold 3?

Adding a phosphate group to a protein is called phosphorylation. The enzymes that do it are protein kinases, and the full set of kinases in an organism is its kinome. Mass spectrometry can locate the phosphate group, but it leaves no record of which enzyme put it there. According to EMBL-EBI, the responsible kinase remains unknown for over 95% of observed serine and threonine phosphorylation sites in humans and model organisms ([2](#ref-2)).

To predict a complex with AlphaFold 3, you specify the molecules to model together. AlphaFold Kinome uses that structural framework to compare candidate kinases for the same site and score how well each pairing fits the reaction. Researchers can revisit an old dataset of phosphorylation sites and attach a list of candidate enzymes to each one ([1](#ref-1), [3](#ref-3)).

The roughly 154.7 million predictions released in the AlphaFold Database in December 2026 count **kinase–site pairs** across humans and five model organisms. The atlas covers 548,045 sites. Changing the candidate enzyme at one site adds another pair. This release covers phosphorylation of two amino acids, serine and threonine. It excludes tyrosine ([Figure 4a in the preprint](https://storage.googleapis.com/deepmind-media/DeepMind.com/Blog/alphafold-kinome-mapping-the-internal-wiring-of-the-cell/Structure-based%20prediction%20of%20kinase%20signalling%20across%20evolution.pdf#page=9)) ([3](#ref-3)).

## What does 47% in the top ten mean?

The team ranked 372 kinases for each of 617 human sites held out of training. Experiments had identified 935 kinase–site pairs. The number of pairs exceeds the number of sites because several kinases can be known to act on the same site ([3](#ref-3)).

If two known kinases rank third and 81st for one site, does the prediction count as a hit? Consider the three hypothetical sites in Table 1, scored according to the study's definition.

**Table 1. Counting the same predictions by site and by pair. All ranks are hypothetical.**

| Site | Known kinase ranks | Best rank | Top 10 hit |
| --- | --- | --- | --- |
| A | 3, 81 | 3 | Yes |
| B | 11 | 11 | No |
| C | 2, 7 | 2 | Yes |

At site A, the kinase in third place is enough for a hit. Site C counts once even though two known kinases made the top ten. So two of the three sites have at least one known kinase in the top ten. Count the known pairs individually and three of five made the cut. The second calculation reflects the missed kinase at rank 81 for site A.

The team reported the first measure. **At 290 of 617 sites (47.00%), at least one known kinase ranked in the top ten.** Taking the best rank among known kinases at each site gave a median rank of 12 ([Table 1](https://storage.googleapis.com/deepmind-media/DeepMind.com/Blog/alphafold-kinome-mapping-the-internal-wiring-of-the-cell/Structure-based%20prediction%20of%20kinase%20signalling%20across%20evolution.pdf#page=12) and [Figure 2e](https://storage.googleapis.com/deepmind-media/DeepMind.com/Blog/alphafold-kinome-mapping-the-internal-wiring-of-the-cell/Structure-based%20prediction%20of%20kinase%20signalling%20across%20evolution.pdf#page=5) in the preprint) ([3](#ref-3)). The 47% does not tell us how many of the ten candidates at each site are correct. Some pairs that lack an annotation may well be biologically real.

The ranking rules also differ. For the benchmark, the team combined several scores from the model to rank candidates. The public atlas ranks pairs by estimated probabilities that also account for uncertainty in the predictions. The 47% figure need not carry over to previously uncharacterized sites in the database ([3](#ref-3)).

## Should a drug inhibit the top-ranked kinase?

Suppose a kinase ranks first for the site in the cancer cells. Look up the same site on the same protein in healthy cells and the database returns the same ranking. That lookup alone cannot explain why phosphorylation differs between the two cell types.

If the cancer cells lack the top-ranked enzyme, a lower-ranked kinase present in those cells becomes a more plausible candidate. The team illustrated how context can change a ranking using serine 701 of β-adducin, a protein found at synapses in the brain. When they moved candidates unlikely to act at those synapses down the list, the known kinase CDK5 rose from third to first ([Appendix Figure 1a](https://storage.googleapis.com/deepmind-media/DeepMind.com/Blog/alphafold-kinome-mapping-the-internal-wiring-of-the-cell/Structure-based%20prediction%20of%20kinase%20signalling%20across%20evolution.pdf#page=13)) ([3](#ref-3)).

Back in the cancer cells, even if we identify the enzyme, the extra phosphorylation could promote cancer cell growth or form part of a response that restrains it. The two explanations predict opposite effects of inhibition through this particular site. The same enzyme may also act on other proteins.

The first question to ask of an AlphaFold Kinome shortlist is which of those enzymes are active in the cells of interest. Choosing a drug target requires a further piece of evidence. Does inhibiting that enzyme speed up or slow down cancer cell growth?

## References

1. <span id="ref-1"></span>AlphaFold Kinome team. (2026, December 10). *AlphaFold Kinome: Mapping the internal wiring of the cell*. Google DeepMind. [https://deepmind.google/blog/alphafold-kinome-mapping-the-internal-wiring-of-the-cell/](https://deepmind.google/blog/alphafold-kinome-mapping-the-internal-wiring-of-the-cell/)
2. <span id="ref-2"></span>Allueva y Alava, B. (2026, December 10). *AlphaFold Database to integrate kinase data*. EMBL-EBI. [https://www.ebi.ac.uk/about/news/technology-and-innovation/alphafold-database-to-integrate-kinase-data/](https://www.ebi.ac.uk/about/news/technology-and-innovation/alphafold-database-to-integrate-kinase-data/)
3. <span id="ref-3"></span>Basu, S., Zielinski, M., Assael, Y., Curran, J., Mottram, A., Latysheva, N., Abramson, J., Taylor, C., Cowie, A., Žemgulytė, A., Willmore, L., Leung, N., Tsangalidou, Z., Nowozin, S., Jumper, J., Hassabis, D., Nurse, P., & Kohli, P. (2026). *Structure-based prediction of kinase signalling across evolution* [Preprint]. bioRxiv. [https://doi.org/10.64898/2026.12.10.772706](https://doi.org/10.64898/2026.12.10.772706) [Google DeepMind PDF](https://storage.googleapis.com/deepmind-media/DeepMind.com/Blog/alphafold-kinome-mapping-the-internal-wiring-of-the-cell/Structure-based%20prediction%20of%20kinase%20signalling%20across%20evolution.pdf)

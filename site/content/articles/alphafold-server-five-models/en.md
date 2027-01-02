AlphaFold Server displays the top-ranked structure of a protein complex. Its download contains four more. **Start with model 0 for an overview. To find where two particular chains meet, compare that interface across all five models** ([1](#ref-1)).

## How model 0 earns first place

In the ZIP file for an AlphaFold 3 prediction, each structure filename ends in its rank from 0 to 4. Match the number to the `summary_confidences` file for summary scores and the `full_data` file for position-specific values. Pairing model 2 coordinates with model 0 errors would evaluate a different arrangement ([1](#ref-1)).

The `ranking_score` incorporates confidence in the entire structure through the predicted template modeling score (pTM) and in relative chain positions through the interface predicted template modeling score (ipTM). It also accounts for atomic clashes and disorder. The resulting number cannot be read as the probability that the complex forms ([1](#ref-1), [2](#ref-2)).

## Well-defined chains can still have uncertain positions

Chains A and B may each have a well-defined fold while the orientation of B relative to A remains uncertain. Two measures help separate these questions. The predicted local distance difference test (pLDDT) assesses the local environment. Predicted aligned error (PAE) addresses relative placement ([2](#ref-2)).

AlphaFold 3 reports pLDDT per atom on a scale from 0 to 100. A higher value indicates greater confidence in the local geometry. PAE estimates in angstroms (Å) how far one part of the structure might be misplaced after alignment on another. Small errors within each chain alongside large errors between chains suggest more uncertainty about the arrangement than about the individual folds ([1](#ref-1), [2](#ref-2)).

## When only two of three chains matter

Suppose A and B in a complex of A, B and C are known to interact. Which face of A does B occupy? In the summary file, take the off-diagonal entry for A and B in `chain_pair_iptm`. The diagonal entries give pTM for the individual chains ([1](#ref-1), [2](#ref-2)).

Table 1 illustrates a disagreement between the overall ranking and this pairwise score. The two faces describe hypothetical positions of B after aligning on A.

**Table 1. Five hypothetical models for one input. The scores and contact faces are illustrative, with no prediction run behind them.**

| Rank | A–B pair ipTM | Face of A |
| ---: | ---: | --- |
| 0 | 0.64 | I |
| 1 | 0.61 | I |
| 2 | 0.87 | II |
| 3 | 0.84 | II |
| 4 | 0.56 | I |

Model 2 scores highest for A and B and puts B on a different face from model 0. If models 2 and 3 show the same arrangement, I would check whether their regions of low interchain PAE overlap. To assess B relative to A, read the block in the downloaded `pae` array where rows belonging to A meet columns belonging to B ([1](#ref-1)). The minimum alone cannot distinguish a single low-error pair from low errors spanning a contact surface.

The other three models favor the other face. A three-to-two split does not imply a 60% probability. EMBL-EBI describes the current server as generating five diffusion samples from one random seed ([1](#ref-1)). The frequency of a pose in those samples does not give its binding frequency in nature. Table 1 supports reporting that the top model overall and the top model for the interface disagree, leaving two arrangements to consider. The ranking settles neither the actual binding face nor the strength of binding.

## References

1. <span id="ref-1"></span>EMBL-EBI. (n.d.). *Interpreting results from AlphaFold Server*. Retrieved January 2, 2027, from [https://www.ebi.ac.uk/training/online/courses/alphafold/alphafold-3-and-alphafold-server/alphafold-server-your-gateway-to-alphafold-3/interpreting-results-from-alphafold-server/](https://www.ebi.ac.uk/training/online/courses/alphafold/alphafold-3-and-alphafold-server/alphafold-server-your-gateway-to-alphafold-3/interpreting-results-from-alphafold-server/)
2. <span id="ref-2"></span>Google DeepMind. (n.d.). *AlphaFold 3 output* [Software documentation]. GitHub. Retrieved January 2, 2027, from [https://github.com/google-deepmind/alphafold3/blob/main/docs/output.md](https://github.com/google-deepmind/alphafold3/blob/main/docs/output.md)

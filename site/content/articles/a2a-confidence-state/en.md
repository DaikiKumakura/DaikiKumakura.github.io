When choosing a starting structure, which part of a receptor should be compared with experimental references? This example compares two structures of the human A2A adenosine receptor. 3EML contains the antagonist ZM241385. 5G53 contains an agonist and the engineered G protein mini-Gs. Residue numbering follows the PDB DBREF mapping to UniProt P29274 ([1](#ref-1)).

## Measuring the core and intracellular geometry separately

I fitted a rigid-body alignment to eight Cα positions from each of the first five transmembrane helices (20–27, 52–59, 89–96, 121–128, and 174–181). I applied the same transformation to seven shared residues (224–230) at the intracellular end of transmembrane helix 6 (TM6). Each RMSD is the root mean square deviation between corresponding coordinates. I used PDB author numbering and excluded fusion protein positions and residues without coordinates.

| Comparison | Core Cα RMSD (Å) | TM6 Cα RMSD after core fit (Å) |
|---|---:|---:|
| 3EML A vs 5G53 A | 1.09 | 11.05 |
| 3EML A vs 5G53 B | 1.10 | 10.76 |
| 5G53 A vs 5G53 B | 0.03 | 0.38 |

Across experimental states, the core RMSD was about 1.1 Å and the TM6 RMSD was about 11 Å. Between the two chains of 5G53, those values were 0.03 Å and 0.38 Å. The chains come from the same crystal, so the comparison does not measure independent experimental reproducibility. The structures differ in ligand, mini-Gs, construct and crystallization conditions. The 11 Å RMSD does not isolate the effect of activation with those factors held fixed.

## Checking state separately from confidence

AlphaFold's predicted local distance difference test score (pLDDT) expresses the model's confidence in local coordinates ([2](#ref-2)). These reference structures show how closely aligned cores can coexist with substantially different intracellular helix placement. For a state-dependent application, the result motivates a separate check of TM6 against an experimental structure in the target state. The calculation compares two experimental structures. I could not retrieve the AlphaFold DB predicted coordinates and did not measure which state the prediction more closely resembles.

## Data and code availability

Run `python analysis.py` with NumPy to regenerate the table from PDB-format coordinates retrieved from RCSB.

[ZIP](shared/a2a-confidence-state/companion.zip)

## References

1. <a id="ref-1"></a> RCSB PDB. (n.d.). *3EML and 5G53: Experimental structures of human A2A adenosine receptor* [Data set]. [https://www.rcsb.org/structure/3EML](https://www.rcsb.org/structure/3EML) [Also: [5G53](https://www.rcsb.org/structure/5G53).]
2. <a id="ref-2"></a> EMBL-EBI. (n.d.). *AlphaFold Protein Structure Database FAQ*. [https://www.alphafold.ebi.ac.uk/faq](https://www.alphafold.ebi.ac.uk/faq) [Local confidence and predicted aligned error.]

Lash is a genome-sketching tool that includes HyperMinHash, a compressed form of MinHash ([1](#ref-1), [2](#ref-2)). This note uses invented token sets to calculate ranking errors for ordinary MinHash.

## Compare both candidates with the same permutation

Let the query be {0, 1, 2}, candidate A be {0, 1, 2, 3}, and candidate B be {0, 1, 4}. Their Jaccard similarities to the query, intersection size divided by union size, are 3/4 and 2/4. Each draw uses a uniform ordering of the five tokens, shared by all sets. Count draws in which the first token of each candidate matches the first token of the query. Each candidate's match probability is its Jaccard similarity, but their matches share a permutation and are dependent.

Enumerating 120 orderings gives 42 matches for A alone, 12 for B alone, 48 for both, and 18 for neither. For increasing numbers of independent permutation draws, the four outcomes determine the distribution of the difference in match counts. A strict reversal means A has fewer matches than B. Equal match counts give a tie.

| Permutations | Strict reversal | Tie |
| ---: | ---: | ---: |
| 1 | 10.000% | 55.000% |
| 4 | 11.150% | 22.591% |
| 16 | 3.604% | 4.421% |
| 64 | 0.052% | 0.050% |

Moving from one to four draws reduces ties but increases strict reversals in this example. The probability of either a reversal or a tie falls from 65.000% to 33.741%. Reporting both outcomes makes the ranking behavior clearer. The permutation count specifies sketch width in components. It does not measure an implementation's memory use. The calculation does not test Lash or HyperMinHash accuracy.

## Data and code availability

Run `python analysis.py` from the [reproduction ZIP](shared/minhash-neighbor-order/companion.zip) to enumerate the permutations and recompute the score-gap distribution. The inputs are invented integer sets and the script uses the Python standard library.

## References

1. <a id="ref-1"></a> Lash contributors. (n.d.). *Lash source repository* [Computer software]. GitHub. [https://github.com/jianshu93/lash](https://github.com/jianshu93/lash)
2. <a id="ref-2"></a> Yu, Y. W., & Weber, G. M. (n.d.). HyperMinHash: MinHash in LogLog space. *IEEE Transactions on Knowledge and Data Engineering*. [https://pmc.ncbi.nlm.nih.gov/articles/PMC10824537/](https://pmc.ncbi.nlm.nih.gov/articles/PMC10824537/) [Full text.]

The CSV has been corrected, but the number in the publication HTML has not changed. I used a small experiment with the R pipeline manager `targets` and Quarto to find where recomputation and document execution stop.

## Tracing one CSV change through both tools

I put 1 and 2 in a one-column CSV, used `targets` to calculate their sum, and wrote it to `result.txt`. A Quarto document read and displayed that file. I replaced 2 with 5 and compared the pipeline result with the rendered HTML. The SHA-256 digest confirmed that the input had changed.

The first pipeline used `read.csv("input.csv")` without declaring the file as a dependency. I then created a target with `format = "file"` and made the sum depend on it. That is how `targets` tracks changes to an external input file ([1](#ref-1)). I set Quarto to `freeze: auto`. In a project-wide render, this mode reuses execution results for unchanged source documents. Rendering a single specified file behaves differently ([2](#ref-2)).

## Checking the pipeline and HTML outputs separately

**Table 1. Updates after changing the same input CSV.**

| Run | Input sum | Pipeline result | HTML result |
| --- | ---: | ---: | ---: |
| Initial project render | 3 | 3 | 3 |
| Changed input, untracked file, project render | 6 | 3 | 3 |
| Tracked file, project render | 6 | 6 | 3 |
| Tracked file, single-document render | 6 | 6 | 6 |
| Fresh project and targets store | 6 | 6 | 6 |
| Tracked file changed without changing configuration | 9 | 9 | 6 |

In the second row, the pipeline stayed at 3 after the CSV changed. In the third row, I changed the dependency declaration and the pipeline produced 6, but the project-wide render kept 3 in the HTML because the document source was unchanged. Rendering the specified document produced 6. A fresh project with no frozen Quarto results and no targets store produced 6 as well. In that fresh project, changing only the CSV from 5 to 8 updated the pipeline result to 9 while the HTML stayed at 6.

These results show why pipeline freshness and the freshness of displayed execution results need separate checks. The minimal example used R 4.5.3, targets 1.12.1, and Quarto 1.11.9 on Windows. It does not cover configurations with multiple external files or other execution engines.

## Reproduction materials

[Experiment script and CSV output](shared/targets-quarto-stale-values/targets-quarto-stale-values.zip). Python 3 invokes Rscript and Quarto and creates the input files and configuration in temporary directories.

## References

1. <a id="ref-1"></a>Landau, W. M. (n.d.). *The targets R package user manual*. [https://books.ropensci.org/targets/data.html#external-files](https://books.ropensci.org/targets/data.html#external-files) [External input files.]
2. <a id="ref-2"></a>Quarto. (n.d.). *Managing execution*. [https://quarto.org/docs/projects/code-execution.html#freeze](https://quarto.org/docs/projects/code-execution.html#freeze) [Freeze.]

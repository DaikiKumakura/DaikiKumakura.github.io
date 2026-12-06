Running a program before and after a port on the same inputs makes their outputs directly comparable. How much of the original behavior does that check establish? The Rust Anything documentation lists exit status, standard output, standard error, and written files among the observations it records for command-line programs. Its incremental workflow compares recorded behavior while routing work that has yet to be ported to the original implementation ([1](#ref-1)).

## Recorded and additional inputs

The example uses two small command-line programs written in Python.

I compared the same four observations for a small command-line program. The reference accepts a nonnegative integer and writes twice its value to standard output and a receipt file. It rejects nonintegers and negative numbers with an explanation on standard error and exit code 2. The candidate deliberately differs in two ways. It skips the file for zero and accepts negative numbers. Each run starts in an empty working directory. The comparison captures the exit code and all three outputs, including whether the file is absent.

| Input set | Inputs | All four observations match | Differences |
| --- | --- | --- | --- |
| Recorded | 1, 3, x | 3/3 | None |
| Held out | 0, −1 | 0/2 | File only for 0. All four for −1 |

For zero, both implementations print `total=0` to standard output and exit with code 0. Capturing the file exposes the difference. For the negative input, the reference rejects the value and the candidate writes a result to standard output and the file.

## Define the scope of a passing result

A 3/3 match across four observations supports replay for the recorded inputs. Adding two previously unrecorded inputs changes the scope of the match in this example. A command-line migration can make its input set and observations explicit up front, including boundaries, errors, and externally visible changes. During an incremental migration, matches obtained by falling back to the original and matches produced directly by the port can be counted separately.

## Data and code availability

Both implementations are small Python command-line programs written to isolate the replay comparison. The analysis covers neither a Rust or Rust Anything run nor the success rate of AI-assisted porting. Run `python analysis.py` from the [reproducibility ZIP](shared/rust-port-behavior-coverage/companion.zip) to check all five inputs. The script uses only the Python standard library and was checked with Python 3.12.4.

## References

1. <a id="ref-1"></a> Yaman, E. (n.d.). *Rust Anything: How it works* [Software documentation]. GitHub. [https://github.com/erkamyaman/rust-anything/blob/63d9199d0571f87016c71a14c0ed9003193594fe/README.md#how-it-works](https://github.com/erkamyaman/rust-anything/blob/63d9199d0571f87016c71a14c0ed9003193594fe/README.md#how-it-works) [Project README; accessed 2026-12-01.]

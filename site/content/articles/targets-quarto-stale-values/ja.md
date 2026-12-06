解析が参照するCSVを直したのに、公開用HTMLの数値が変わらない。Rのパイプライン管理ツール`targets`とQuartoを使い、上流の再計算と原稿の再実行がどの段階で止まるかを小さな実験で確かめた。

## CSVの変更を二つの実行系で追う

一列のCSVに1と2を置き、`targets`で合計を計算して`result.txt`に書き出した。Quarto原稿はそのファイルを読み、表示する。入力の2を5に書き換えたとき、解析の値とHTMLの表示値を比較した。入力が本当に変わったことはSHA-256で確かめた。

最初のパイプラインは`read.csv("input.csv")`を使い、ファイルを依存先として宣言しなかった。次に、`format = "file"`のターゲットを置き、集計ターゲットがその値を受け取るように変更した。これは`targets`が外部ファイルの内容を追跡する方法である ([1](#ref-1))。Quartoには`freeze: auto`を設定した。このモードでプロジェクト全体をレンダーすると、原稿のソースに変更がない場合は以前の実行結果が再利用される。単一ファイルを指定してレンダーしたときの扱いは異なる ([2](#ref-2))。

## 解析とHTMLの値を別々に確認する

**表1. 同じCSVの変更に対する数値の更新。**

| Run | Input sum | Pipeline result | HTML result |
| --- | ---: | ---: | ---: |
| Initial project render | 3 | 3 | 3 |
| Changed input, untracked file, project render | 6 | 3 | 3 |
| Tracked file, project render | 6 | 6 | 3 |
| Tracked file, single-document render | 6 | 6 | 6 |
| Fresh project and targets store | 6 | 6 | 6 |
| Tracked file changed without changing configuration | 9 | 9 | 6 |

表1の2行目では、CSVの内容が変わっても解析結果が3に留まった。3行目では依存宣言も変更し、解析が6へ更新されたが、原稿ソースを変えていないためプロジェクト全体のレンダーではHTMLに3が残った。原稿を指定してレンダーすると6になり、Quartoの凍結結果とtargetsのストアがない新規フォルダでも6になった。その新規フォルダで設定を固定し、CSVの5を8に変えると、解析は9に更新され、HTMLは6のままだった。

この結果は、パイプラインの最新状態と、原稿に表示する実行結果の鮮度を独立に確かめる必要性を示す。ここで使ったのはWindows上のR 4.5.3、targets 1.12.1、Quarto 1.11.9の最小構成である。追跡対象の外部ファイルが複数ある構成や、ほかの実行エンジンでの挙動は含めていない。

## 再現用資料

[実験コードと集計CSV](shared/targets-quarto-stale-values/targets-quarto-stale-values.zip)。Python 3からRscriptとQuartoを呼び、一時フォルダに入力と設定を生成する。

## 参照

1. <a id="ref-1"></a>Landau, W. M. (n.d.). *The targets R package user manual*. [https://books.ropensci.org/targets/data.html#external-files](https://books.ropensci.org/targets/data.html#external-files) [External input files.]
2. <a id="ref-2"></a>Quarto. (n.d.). *Managing execution*. [https://quarto.org/docs/projects/code-execution.html#freeze](https://quarto.org/docs/projects/code-execution.html#freeze) [Freeze.]

DESeq2は外れ値置換が適用された遺伝子について、置換後のカウントで再適合し、元のカウントも保持する。開発元のIssue #136では、`lfcShrink(type="normal")` が元のカウントを使うため、置換後の再適合で得た最尤推定値（MLE）と縮小後の対数2倍数変化（LFC）が逆符号になり得ると報告された。保守担当者は挙動を維持して文書化した ([1](#ref-1), [2](#ref-2))。

## 合成データで入力の違いを切り分ける

Issueの例に沿って、乱数シード7で2,000遺伝子、8対8試料の合成データを作り、60行からカウント行列の要素を各1つ選んで5,000に置き換えた。R 4.5.3とDESeq2 1.50.2で既定の外れ値処理を含む `DESeq()` を実行し、置換フラグが付いた行を取り出した。元のオブジェクトに対するnormal縮小と、コピー上で `replaceCounts` の行列をカウントに割り当てた計算を比較した。どちらも同じ再適合のMLEと比較し、符号の積が負になる場合を逆符号と数えた ([1](#ref-1))。

| Compared with refitted MLE | Opposite signs among flagged genes |
| --- | ---: |
| Normal shrinkage with original counts | 36/66 |
| Normal shrinkage with replacement-count diagnostic | 0/66 |

置換フラグは2,000行中66行だった。元のカウントを使った36/66は54.5%で、この合成例の置換対象内の割合である。コピーで入力だけを切り替えるとこの例では逆符号が消えた。これは入力の由来を調べる診断であり、実データの適切な処理や符号反転の頻度を決める結果ではない。検定結果の解釈では、検定統計量と縮小効果量をそれぞれどの入力から算出したかを確認する。本稿ではapeglmやashrを実行していない。

## データとコードの公開状況

[再計算用ZIP](shared/deseq2-shrinkage-sign-check/companion.zip)内の `Rscript reproduce.R` で合成データから検証を再実行できる。`python analysis.py` は実行ログの集計を検算する。既定の分散トレンドの適合はこの実行で局所回帰に自動切り替えされた。

## 参照

1. <a id="ref-1"></a> The Love Lab. (2026). *DESeq2 issue #136*. GitHub. [https://github.com/thelovelab/DESeq2/issues/136](https://github.com/thelovelab/DESeq2/issues/136) [Issue and maintainer decision.]
2. <a id="ref-2"></a> Love, M. I., et al. (n.d.). *Analyzing RNA-seq data with DESeq2* [Bioconductor package vignette]. Bioconductor. [https://www.bioconductor.org/packages/release/bioc/vignettes/DESeq2/inst/doc/DESeq2.html#count-outlier-detection](https://www.bioconductor.org/packages/release/bioc/vignettes/DESeq2/inst/doc/DESeq2.html#count-outlier-detection) [Outlier handling.]

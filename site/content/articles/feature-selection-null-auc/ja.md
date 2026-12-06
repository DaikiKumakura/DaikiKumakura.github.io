遺伝子数が検体数より多い発現データでは、候補を十分に探すと、偶然に分類ラベルとよく対応する特徴が見つかる。Transformer Encoder Network（TEN）の原著は、遺伝子発現の5データセットにおいて、支持ベクトルマシンで0.9746〜1.0000のROC曲線下面積（AUC）を報告した ([1](#ref-1))。この結果とは別に、特徴選択に使ったラベルと評価に使うラベルを分ける理由を、信号が存在しない模擬例で確かめた。

## 信号を入れずに選択と評価を試す

各反復で、40検体に対して160列の標準正規乱数を独立に生成した。ラベルは0と1を交互に置いた。最初の20検体を訓練用、後半の20検体を評価用とした。各列をそのまま予測スコアに使い、陽性と陰性の組で陽性のスコアが高い割合をAUCとした。同点は半分と数えた。

選択時に全40検体のAUCが最大になる列を取る場合と、訓練用の20検体のみでAUCが最大になる列を取る場合を比べた。どちらも同じ後半20検体で評価し、各反復では同一の乱数データを使った。100反復の平均は、全検体で選んだ場合が0.728、訓練検体のみで選んだ場合が0.495だった。

## 評価用のラベルを残しておく

全検体から列を選ぶと、評価用のラベルに偶然合う列にも選ばれる機会が生じる。訓練検体だけで列を選ぶ場合には、その列の評価用スコアはラベルと無関係なので、評価AUCの期待値は0.5である。発現データで特徴選択も評価分割の内側で繰り返すと、特徴を選ぶ段階を含む予測手順全体を評価できる ([2](#ref-2))。この模擬計算からTENの実装や報告値に漏洩があったかは判断できない。

## データとコードの公開状況

[再計算用コード](shared/feature-selection-null-auc/companion.zip)を展開し、Python標準ライブラリで動く `python analysis.py` を実行する。乱数の種をコード内に固定している。

## 参照

1. <a id="ref-1"></a> Wu, H., Liu, Z., Xiao, X., Liu, X., Lin, W. Z., & Qiu, W.-R. (2026). An attention-based transformer feature selection method for high-dimensional, low-sample gene expression data. *BMC Bioinformatics*. [https://doi.org/10.1186/s12859-026-06747-y#Abs1](https://doi.org/10.1186/s12859-026-06747-y#Abs1)
2. <a id="ref-2"></a> Ambroise, C., & McLachlan, G. J. (2002). Selection bias in gene extraction on the basis of microarray gene-expression data. *Proceedings of the National Academy of Sciences of the United States of America*, *99*(10), 6562–6566. [https://pmc.ncbi.nlm.nih.gov/articles/PMC124442/](https://pmc.ncbi.nlm.nih.gov/articles/PMC124442/)

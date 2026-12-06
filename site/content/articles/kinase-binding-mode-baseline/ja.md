結晶構造から付けた結合様式ラベルを、化合物の構造だけで予測できるか。原著のデータにはType Iが1,424件、Type I½が394件、Type IIが190件ある ([1](#ref-1))。原著は、複数の結合様式を取ることが分かっていた化合物をこの集合から除外した。この内訳を使い、全体の正解率だけではType II候補の選別能力を判断できない理由を計算する。

## いつもType Iと答えた場合

すべてをType Iと判定すると正解率は1,424/2,008で70.9%になる。Type IIの190件は一件も拾わない。三つのクラスの再現率を等しく平均すると33.3%になるため、評価の重みで基準値も動く。

Type IIの候補を実験に回す場合は適合率も必要になる。同じ内訳で、仮にType IIの80%を拾い、Type II以外の10%も拾う判定器なら、期待件数は真陽性152件、偽陽性181.8件で、候補の約45.5%がType IIになる。この値は仮定からの計算で、原著のモデルの実測性能ではない。

## 比較の単位

原著はリガンドの指紋と、既知複合体から得られる相互作用の指紋を検討した。新規候補の化学構造だけで使える評価では、入力をリガンドに限り、未知骨格や未知の標的でどこまで成立するかを分けて調べる必要がある。ここでの計算はその評価で報告すべき指標を示す。

## データとコードの公開状況

[再計算用ZIP](shared/kinase-binding-mode-baseline/companion.zip)で `python analysis.py` を実行すると本文の数値が得られる。

## 参照

1. <a id="ref-1"></a> Rodríguez-Pérez, R., Miljković, F., & Bajorath, J. (2020). Assessing the information content of structural and protein–ligand interaction representations for the classification of kinase inhibitor binding modes via machine learning and active learning. *Journal of Cheminformatics*, *12*(1), Article 36. [https://doi.org/10.1186/s13321-020-00434-7](https://doi.org/10.1186/s13321-020-00434-7)

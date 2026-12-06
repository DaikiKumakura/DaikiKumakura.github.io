AlphaGenome 2は細胞の種類や状態を条件として変異効果を予測する。開発元のTenK10K評価では、旧版を単一細胞データで微調整したモデルや専用ツールとの比較が報告されている。原因候補変異の検出は30%対16%、遺伝子発現の効果方向の検出は43%対23%だった。公表済みの丸め値の差は14、20パーセントポイントである。これらの指標から、同一座位・遺伝子について未知の状態を正しい順に並べられるかは分からない ([1](#ref-1))。

## 順位の定義で答えが変わる

ある効果アレルがどの状態で最も強く発現を変えるかを問うなら、効果の絶対値で並べる。最も強く発現を増やす状態を問うなら、符号付きの値で並べる。次の上段は模擬eQTL効果、下段は模擬予測で、同一の効果アレルを仮定する。

| A | B | C |
|---:|---:|---:|
| 0.20 | 0.12 | −0.30 |
| 0.18 | 0.10 | −0.24 |

絶対値の順位は両方でC→A→B、符号付きの順位は両方でA→B→Cになる。A・Bの観測側の標準誤差を各0.05、推定値の相関を0.5と置くと、符号付き差0.08の標準誤差は0.05で、正規近似の95%区間は−0.018〜0.178となる。点推定の順序が合っていても、観測側で両者の順序を十分に区別できない場合がある。計算に使った値はすべて模擬値である。

## 独立評価に必要な情報

NathanらはメモリーT細胞の連続的な状態に応じて、発現量的形質座位（eQTL）の効果が変わることを示した。外部評価に使うには、学習、モデル選択、公開済み評価に使ったドナー、試料、データセットと照合する必要がある。この候補データの独立性は確認できていない ([1](#ref-1)) ([2](#ref-2))。

独立性を確認できたら、連続状態座標とモデルの状態ラベルの対応、ゲノムビルド、効果アレルをそろえ、状態を区別しない予測や基礎発現量に基づく順位を比較に使う。効果の順位が識別できない組を記録し、近接変異の依存を考慮して連鎖不平衡ブロックを単位に不確実性を見積もる。eQTL順位の一致は、観測した発現関連の順序をモデルが再現した証拠になる。疾患の原因となる細胞状態の検証にはゲノムワイド関連解析（GWAS）のシグナルとの共局在や独立した機能的証拠も要る。

[計算コード](shared/alphagenome-cell-state-ranking/companion.zip)

## 参照

<a id="ref-1"></a>
1. Google DeepMind. (n.d.). *AlphaGenome 2*. [https://deepmind.google/blog/alphagenome-2-deciphering-how-cells-read-dna-to-better-understand-disease/](https://deepmind.google/blog/alphagenome-2-deciphering-how-cells-read-dna-to-better-understand-disease/)

<a id="ref-2"></a>
2. Nathan, A., et al. (2022). Single-cell eQTL models reveal dynamic T cell state dependence of disease loci. *Nature*, *606*, 120–128. [https://pmc.ncbi.nlm.nih.gov/articles/PMC9842455/](https://pmc.ncbi.nlm.nih.gov/articles/PMC9842455/)

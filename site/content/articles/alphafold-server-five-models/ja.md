AlphaFold Serverでタンパク質複合体の構造を予測すると、結果画面には最上位の構造が一つ表示される。ダウンロードしたファイルには、ほかに四つの構造が入っている。**全体像は順位0のモデルから読み始める。特定の2本の鎖がどこで接するかが問題なら、同じ界面を5モデルで比べる** ([1](#ref-1))。

## モデル0が1位になる仕組み

AlphaFold 3の結果をまとめたZIPファイルでは、構造ファイルの末尾の番号が0から4までの順位を示す。同じ番号の `summary_confidences` に信頼度の要約、`full_data` に位置ごとの詳しい数値が入る。たとえばモデル2の構造とモデル0の誤差を対応させると、別の配置に対する評価を読んでしまう ([1](#ref-1))。

順位を決める `ranking_score` には、構造全体の予測信頼度（predicted template modeling score、pTM）と、鎖どうしの相対配置の予測信頼度（interface predicted template modeling score、ipTM）が入る。原子の衝突や、構造が定まりにくい領域も考慮する。この値をそのまま「この複合体ができる確率」と読むことはできない ([1](#ref-1), [2](#ref-2))。

## 鎖の形が確かでも相手の位置が定まらないことがある

鎖Aと鎖Bがそれぞれよく折り畳まれていても、Aに対してBがどちらを向くかは不確かな場合がある。この二つの問いを切り分けるのが、局所的な距離の整合性を予測するpLDDT（predicted local distance difference test）と、位置合わせ後の予測誤差PAE（predicted aligned error）だ ([2](#ref-2))。

AlphaFold 3のpLDDTは原子ごとに0から100で示され、高いほど周囲との位置関係に自信がある。PAEは、構造のある部分を基準に重ねたとき、別の部分の位置がどの程度ずれそうかをオングストローム（Å）で表す。鎖内の予測誤差が小さく、鎖をまたぐ部分で大きければ、各鎖の形よりも両者の配置に不確かさが残る ([1](#ref-1), [2](#ref-2))。

## 3本の鎖のうちAとBだけに注目する例

A、B、Cからなる複合体でAとBが相互作用することはすでに分かっているとする。知りたいのはAのどの面にBが来るかだ。要約ファイルの `chain_pair_iptm` でAとBに対応する対角線外の値を取る。対角線上の値は各鎖のpTMなので、ここでは使わない ([1](#ref-1), [2](#ref-2))。

表1は、全体の順位とこの値の順位が食い違うように作った例だ。接触面は、鎖Aを重ねたときのBの位置を仮に二つの面に分けた。

**表1. 同じ入力から得たと仮定した5モデル。界面の信頼度と接触面は説明用の架空の値で、実行結果ではない。**

| Rank | A–B pair ipTM | Face of A |
| ---: | ---: | --- |
| 0 | 0.64 | I |
| 1 | 0.61 | I |
| 2 | 0.87 | II |
| 3 | 0.84 | II |
| 4 | 0.56 | I |

AとBの値が最も高いのはモデル2で、モデル0とは別の面にBを置いている。モデル2と3で同じ配置が見えたら、AとBの間のPAEが小さい範囲も両者で重なるかを確かめたい。Aを基準にBの位置を見るなら、ダウンロードした `pae` 配列のAに属する行とBに属する列が交わる範囲を読む ([1](#ref-1))。最小値だけでは、1組の位置だけ誤差が小さい場合と、接触面に沿って広く小さい場合を区別できない。

残りの3モデルがもう一方の面を示しても、3対2を60%の確率に読み替える根拠はない。EMBL-EBIの解説によると、現行のサーバーでは一つの乱数シードから拡散モデルで5通りの候補を生成する ([1](#ref-1))。同じ予測系での出現回数を実際の結合頻度に換算する規則はない。表1から報告できるのは、全体の1位と注目した界面の1位が異なり、二つの配置が残ることだ。どちらの面に実際に結合するか、どれだけ強く結合するかは、この順位からは決まらない。

## 参照

1. <span id="ref-1"></span>EMBL-EBI. (n.d.). *Interpreting results from AlphaFold Server*. Retrieved January 2, 2027, from [https://www.ebi.ac.uk/training/online/courses/alphafold/alphafold-3-and-alphafold-server/alphafold-server-your-gateway-to-alphafold-3/interpreting-results-from-alphafold-server/](https://www.ebi.ac.uk/training/online/courses/alphafold/alphafold-3-and-alphafold-server/alphafold-server-your-gateway-to-alphafold-3/interpreting-results-from-alphafold-server/)
2. <span id="ref-2"></span>Google DeepMind. (n.d.). *AlphaFold 3 output* [Software documentation]. GitHub. Retrieved January 2, 2027, from [https://github.com/google-deepmind/alphafold3/blob/main/docs/output.md](https://github.com/google-deepmind/alphafold3/blob/main/docs/output.md)

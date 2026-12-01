xGATEは共発現グラフの構造を要約し、ランダム部分グラフを比較に使う経路スコア法である ([1](#ref-1))。ここでは、各特徴量の分布が同じでも同時変動が変わる例を作り、平均と相関が何を区別できるかを確かめる。

## 各特徴量の平均が同じ二つのデータ

4観測で $x=(-1,-1,1,1)$、$y=(-1,1,-1,1)$ と置く。データAの4列は $(x,x,y,y)$、データBは $(x,y,x,y)$。例の経路は最初の2列とする。全列の平均は0で、どの列も−1と1が2回ずつ出る。経路内の発現値を平均してから観測間で平均するとどちらも0になる。観測ごとの経路平均はAで $x$、Bで $(x+y)/2$ と異なる。経路内の2列のPearson相関はAで1、Bで0になる。

## 相関の強さを何と比べるか

4列から選べる2列の組は6通り。Aで経路の相関1以上になる組は2/6、Bで経路の相関0以上になる組は6/6だった。この割合は経路ラベルを等確率に選ぶ仮想比較での値であり、実測した経路のp値ではない。

発現の全体平均と同時変動の比較は異なる問いに答える。共発現の強さを解釈するには、比較対象の経路サイズや組成、観測数、共通要因を確認する必要がある。この例の単一の相関係数と全列対の列挙は、xGATEの埋め込みや評価結果の再現ではない。

## データとコードの公開状況

[再計算用ZIP](shared/pathway-coexpression-null/companion.zip)の `python analysis.py` で合成行列の相関と比較割合を再計算できる。

## 参照

1. <a id="ref-1"></a> Xie Y, Ferrer O, Xie J. Using gene co-expression graph topological fingerprints to enhance pathway activity scoring via xGATE. Genome Biol. 2026. [Publisher's accepted article](https://link.springer.com/article/10.1186/s13059-026-04341-2).

予測構造を初期構造に使うとき、受容体のどの部分を実験構造と照合すべきだろうか。ヒトA2Aアデノシン受容体について、拮抗薬ZM241385結合型の3EMLと、作動薬および改変Gタンパク質であるmini-Gsと結合した5G53を比較した。残基番号はPDBのDBREFでUniProt P29274に対応する範囲を用いた ([1](#ref-1))。

## 受容体のコアと細胞内側の形を別に測る

膜貫通ヘリックス1〜5から8残基ずつ（20–27、52–59、89–96、121–128、174–181）のCαを用いて剛体重ね合わせを行い、同じ変換で膜貫通ヘリックス6（TM6）の細胞内側にある共通の7残基（224–230）を評価した。表のRMSDは対応する座標の二乗平均平方根偏差である。番号はPDBの著者番号で、融合タンパク質の番号や座標が欠損した残基は含めなかった。

| Comparison | Core Cα RMSD (Å) | TM6 Cα RMSD after core fit (Å) |
|---|---:|---:|
| 3EML A vs 5G53 A | 1.09 | 11.05 |
| 3EML A vs 5G53 B | 1.10 | 10.76 |
| 5G53 A vs 5G53 B | 0.03 | 0.38 |

実験状態の異なる構造の比較では、コアのRMSDは約1.1 Åだったが、TM6の評価区間では約11 Åだった。同じ5G53内の二つの鎖では、それぞれ0.03 Åと0.38 Åだった。同じ結晶にある鎖の比較は、独立な実験再現性の評価とは区別する。また、拮抗薬と作動薬、mini-Gs、コンストラクト、結晶条件が構造間で異なる。11 Åは、それらを固定して活性化だけの影響を測った値ではない。

## 信頼度とは別に状態を照合する

AlphaFoldの予測局所距離差テスト（pLDDT）は、局所座標についてモデルが見積もった信頼度を表す ([2](#ref-2))。この例のようにコアの一致が良くても、細胞内側のヘリックスの配置は大きく異なりうる。活性状態が重要な用途では、コアを重ねてから、対象状態の実験構造に対するTM6の配置を個別に確認する理由がある。ここでは二つの実験構造を比べた。AlphaFold DBの予測座標は取得できず、この受容体の予測がどちらの状態に近いかは測定していない。

## データとコードの公開状況

`python analysis.py` はNumPyを用い、RCSBから取得したPDB形式の座標で表を再計算する。

[ZIP](shared/a2a-confidence-state/companion.zip)

## 参照

1. <a id="ref-1"></a> RCSB PDB. (n.d.). *3EML and 5G53: Experimental structures of human A2A adenosine receptor* [Data set]. [https://www.rcsb.org/structure/3EML](https://www.rcsb.org/structure/3EML) [Also: [5G53](https://www.rcsb.org/structure/5G53).]
2. <a id="ref-2"></a> EMBL-EBI. (n.d.). *AlphaFold Protein Structure Database FAQ*. [https://www.alphafold.ebi.ac.uk/faq](https://www.alphafold.ebi.ac.uk/faq) [Local confidence and predicted aligned error.]

分子指標が低下した患者のうち、画像でも奏効した患者は何人か。ダラキソンラシブの2025年の学会ポスターには、160〜300 mgを投与された二次治療以降のRAS変異陽性転移性膵がんで分子評価が可能だった73人のうち66人で、血中循環腫瘍DNA（ctDNA）中のRAS変異アレル頻度が50%を超えて低下したとある ([1](#ref-1))。この73人に限定した、分子指標と画像奏効の患者別対応表は掲載されていない。

## 同じ集団の奏効数まで分かった場合

情報の不足を数量化するため、この73人のうち仮に20人に画像奏効があったと置く。分子指標が低下しなかった7人がすべて画像奏効した場合、両方に該当するのは13人。画像奏効20人がすべて低下群にいれば20人である。四つのセルの人数がすべて非負になる整数を列挙して、両端が可能だと確認した。

低下群の画像奏効率は13/66から20/66、すなわち19.7%〜30.3%。低下しなかった群は0/7から7/7であり、どちらの群の画像奏効率が高いかも決まらない。この範囲は仮に同じ集団の周辺集計が分かった場合に、対応表だけを欠くことによる制約である。20人は説明用の仮定であり、観測値や推定値ではない。

## ポスターの結果で判断できる範囲

ポスターの画像結果と分子結果は、表示された対象集団と用量条件を確認して読む必要がある。画像の周辺集計を分子評価73人の値とみなして結合すると、対象の違いまで関連に混ざる。66/73は分子評価が可能だった患者の分子指標低下の頻度である。これを個々の患者の画像奏効の予測に使えるかは、同じ患者を同じ観察窓で対応付けた結果が必要になる。

## データとコードの公開状況

[再現用ZIP](shared/daraxonrasib-ctdna-response-bounds/companion.zip)の `python analysis.py` で仮想例の上下限を再計算できる。

## 参照

1. <a id="ref-1"></a> Revolution Medicines. (2025). *Daraxonrasib in patients with previously treated pancreatic ductal adenocarcinoma* [Poster presentation]. ASCO Gastrointestinal Cancers Symposium. [https://www.revmed.com/wp-content/uploads/2025/01/ASCO-GI-RMC-6236-poster-16Jan2025-FINAL-for-uploading.pdf](https://www.revmed.com/wp-content/uploads/2025/01/ASCO-GI-RMC-6236-poster-16Jan2025-FINAL-for-uploading.pdf) [Sponsor poster.]

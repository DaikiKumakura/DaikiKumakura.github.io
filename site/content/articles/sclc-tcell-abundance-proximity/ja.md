小細胞肺がんの空間解析では、細胞型の数と組織内の配置を両方測れる ([1](#ref-1))。腫瘍細胞の周囲にT細胞がどれだけあるかを知りたいとき、標本中のT細胞割合だけで答えが決まるだろうか。

## 細胞数を固定した例

仮想の一次元座標上で腫瘍細胞4個を0、10、20、30に置く。T細胞2個を1と11に置くと、距離2以内にT細胞がある腫瘍細胞は2/4。T細胞を4と14に移すと0/4になる。二つの配置でT細胞割合は2/6のままである。座標と距離は説明用の単位を使った。

## 実データで必要になる情報

公開データの座標と細胞型は、同じ標本内の細胞どうしを正しく対応できたときに距離へ変換できる。さらに、距離の単位と視野境界を確かめ、観測されていない領域に近い腫瘍細胞の扱いを決める必要がある。この仮想例は臨床検体での近接割合を推定していない。細胞割合と近接割合は、配置を失うと一方から他方を復元できないことを示している。

## データとコードの公開状況

[再計算用ZIP](shared/sclc-tcell-abundance-proximity/companion.zip)で `python analysis.py` を実行すると本文の数値が得られる。

## 参照

1. <a id="ref-1"></a> Zhang, Z., Wu, D., Chen, R., Zhai, M., Yang, F., Wang, J., et al. (2026). Single-cell spatial transcriptomics reveals tumor microenvironment heterogeneity in primary and lymph node-metastatic small cell lung cancer. *Cell Reports Medicine*, 102713. [https://pmc.ncbi.nlm.nih.gov/articles/PMC13130650/](https://pmc.ncbi.nlm.nih.gov/articles/PMC13130650/)

Zhangらは大腸がんのクローン解析から、PD-1阻害後に幹細胞様CD4 T細胞がTH1様細胞へ分化したと報告した ([1](#ref-1))。腫瘍のバルクRNAを比較するとき、TH1様のシグナルが増えた理由を同じように特定できるだろうか。ここでは実測発現を使わず、混合の反例で確認する。

## 二つの変化が同じ値を作る

サンプルの全RNAに占めるCD4由来RNAの割合を $p$、CD4由来RNAのうちTH1様細胞由来RNAが占める割合を $q$ とする。TH1様のRNAだけで発現する仮想マーカーの発現量を、その状態内で一定の10と置く。混合サンプルでのスコアは $10pq$ である。初期値が $p=0.10$、$q=0.20$ なら0.20となる。$p$ だけを0.20へ上げた場合も、$q$ だけを0.40へ上げた場合も、スコアは0.40になる。割合の分母はRNA量であり、細胞数に置き換えるには細胞あたりのRNA量に関する仮定が必要である。

第二の理想的なマーカーがCD4由来のすべてのRNAで状態によらず一定の信号を持つなら、混合中のその信号から $p$ を推定し、$q$ を求められる。しかし、CD4内部の構成比が分かっても、個々の細胞の分化経路を特定するには、クローンの対応など時間をまたいだ証拠が要る。この反例は識別に必要な情報を示す。原著の患者データは再解析していない。

## データとコードの公開状況

[再現用ZIP](shared/crc-cd4-bulk-state-identifiability/companion.zip)の `python analysis.py` で本文の仮想例を再現できる。

## 参照

1. <a id="ref-1"></a> Zhang, Y., Nie, H., Dai, Z., Zhao, L., Wan, Y., Wang, Y., et al. (2026). Differentiation of stem-like CD4+ T cells modulates early effector responses in colorectal cancer. *Science*, *394*, eady7788. [https://pubmed.ncbi.nlm.nih.gov/43019438/](https://pubmed.ncbi.nlm.nih.gov/43019438/) [PubMed.]

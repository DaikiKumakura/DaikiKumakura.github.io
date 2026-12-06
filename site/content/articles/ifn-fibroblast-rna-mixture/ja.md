腫瘍全体でインターフェロン（IFN）応答に関連するRNAが増えても、個々の細胞の応答が強くなったのか、応答遺伝子を多く発現する細胞の寄与が増えたのかは、集計値だけでは区別しにくい。膵管腺がんの手術検体1例に由来するがん関連線維芽細胞の公開カウントで、この問題を小さな混合例にした ([1](#ref-1), [2](#ref-2))。

## 培養で測った値と混合で仮定した値

対照とIFN-γ刺激の各3培養について、遺伝子カウントをライブラリ総カウントで割り、100万倍したCPMを計算した。説明用にSTAT1、IRF1、CXCL9、CXCL10、GBP1、ISG15の6遺伝子のCPMを等重みで平均した。培養平均は対照79.64、刺激786.70だった。公開ファイルにはLPS条件もある。本記事の混合例は対照とIFN-γに絞った。3培養は患者3人を意味しない。

腫瘍の実測データを混ぜる代わりに、線維芽細胞以外のRNAのスコアを対照線維芽細胞の4分の1と仮定した。線維芽細胞のRNA比率を $w$、そのスコアを $F$、残りのRNAのスコアを $B$ とすると、混合スコアは $(1-w)B+wF$ となる。これは線形なCPM尺度上の計算である。細胞あたりのRNA量が違えば、RNA比率と細胞割合は一致しない。

| Fibroblast condition | Fibroblast RNA share | Mixture score (mean CPM) |
|---|---:|---:|
| Control | 10% | 25.88 |
| Control | 30% | 37.83 |
| IFN-γ stimulated | 10% | 96.59 |
| IFN-γ stimulated | 2.337% | 37.83 |

この仮定のもとでは、未刺激のまま線維芽細胞のRNA比率が10%から30%に増えるだけで、スコアは25.88から37.83に上がる。未刺激30%と刺激済み約2.34%は、同じ37.83を与える。この比率は観測した腫瘍の推定値ではない。混合相手の発現が線維芽細胞より高ければ、比率上昇によるスコア変化の向きも逆になる。刺激と組成を区別するには、混合スコアに加え、細胞型やRNA寄与を測る情報が必要になる。

## データとコードの公開状況

公開ファイルを取得して `python analysis.py` でCPMと混合値を再計算できる。

[ZIP](shared/ifn-fibroblast-rna-mixture/companion.zip)

## 参照

1. <a id="ref-1"></a> Januszyk, M., Lu, J. M., Korah, M., Jing, S. L., Xie, P. Y., Fallah, M., Pham, B., Guo, J. L., Berry, C. E., Wang, H. H., Talbott, H. E., Nee, K., Le, T., Garcia, C. A., Gonçalves, A., Nosrati, F., Bauer-Rowe, K. E., Guo, C., Agolia, J. P., . . . Longaker, M. T. (2026). Conservation of the tumour microenvironment across organs and species. *Nature*. [https://doi.org/10.1038/s41586-026-11270-4](https://doi.org/10.1038/s41586-026-11270-4) Nature (2026), Fig. 4c,d.
2. <a id="ref-2"></a> NCBI GEO. (n.d.). *GSE348821* [Data set]. [https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE348821](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE348821) [Fibroblast stimulation experiment and counts.]

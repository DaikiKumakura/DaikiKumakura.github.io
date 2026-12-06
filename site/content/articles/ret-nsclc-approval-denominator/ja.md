キナーゼ阻害薬を標的別に数える前に、開発の観測単位を決める必要がある。ここでは米国のRET融合陽性非小細胞肺がん（NSCLC）に限定し、三つの薬剤の小規模な例で比較する。カボザンチニブはRET再構成肺がんの第2相試験で評価された ([1](#ref-1))。セルペルカチニブとプラルセチニブには、この適応に対応する2020年の米国承認記録がある ([2](#ref-2), [3](#ref-3))。

## 薬剤と適応の組を追う

単位は薬剤と対象適応の組である。イベントは、米国で成人の転移性RET融合陽性NSCLCを対象とする承認が記録されることとした。カボザンチニブはこのイベントに対応する承認を観察期内に確認できなかった。別のがん種の承認があってもこの組のイベントに数えない。8月末と12月末で候補集合を固定して締切だけを動かした。

**表1.** 事例として選んだ3薬の適応別承認記録。

| Candidate | Event by 2020-08-31 | Event by 2020-12-31 |
| --- | --- | --- |
| Cabozantinib | No matching event | No matching event |
| Selpercatinib | 2020-05-08 | 2020-05-08 |
| Pralsetinib | No matching event | 2020-09-04 |
| Count in the example | 1/3 | 2/3 |

分母を同じ3薬に保っても、締切によって1/3から2/3に変わる。表の「対応するイベントなし」は、その期日までにこの適応の承認を確認できなかったことを表す。永久的な開発失敗を意味しない。

## 標的間の比較に必要なこと

この三つは論点を示すために選んだ事例で、RETを標的とする全開発の承認確率は推定していない。標的間で比較するなら、どの段階から候補を登録するかを揃え、同一薬の別適応を識別し、共通の追跡期限を定義する。承認から逆に候補を集めると分母から未承認の開発が落ちる。

## データとコードの公開状況

[再計算用ZIP](shared/ret-nsclc-approval-denominator/companion.zip)に表の入力とPythonコードを収録した。

## 参照

1. <a id="ref-1"></a> Drilon, A., Rekhtman, N., Arcila, M., Wang, L., Ni, A., Albano, M., et al. (2016). Cabozantinib in patients with advanced RET-rearranged non-small-cell lung cancer: An open-label, single-centre, phase 2, single-arm trial. *The Lancet Oncology*, *17*(12), 1653–1660. [https://pmc.ncbi.nlm.nih.gov/articles/PMC5143197/](https://pmc.ncbi.nlm.nih.gov/articles/PMC5143197/)
2. <a id="ref-2"></a> U.S. Food and Drug Administration. (n.d.). *FDA approval summary: Selpercatinib for the treatment of lung and thyroid cancers with RET gene mutations or fusions*. PubMed. [https://pubmed.ncbi.nlm.nih.gov/33239432/](https://pubmed.ncbi.nlm.nih.gov/33239432/)
3. <a id="ref-3"></a> U.S. Food and Drug Administration. (n.d.). *Pralsetinib orphan drug designation and approval record*. [https://www.accessdata.fda.gov/scripts/opdlisting/oopd/detailedIndex.cfm?cfgridkey=634318](https://www.accessdata.fda.gov/scripts/opdlisting/oopd/detailedIndex.cfm?cfgridkey=634318) [Labeled indication and approval date.]

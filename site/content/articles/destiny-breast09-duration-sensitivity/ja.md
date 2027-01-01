DESTINY-Breast09の2025年2月26日中間解析では、HER2陽性の進行・転移乳がんの一次治療として、トラスツズマブ デルクステカン（T-DXd）とペルツズマブを割り付けた383人と、タキサン・トラスツズマブ・ペルツズマブ（THP）を割り付けた387人を比較した。無増悪生存期間（PFS）の中央値は40.7か月と26.9か月で、増悪または死亡のハザード比は0.56（95%信頼区間0.44〜0.71）だった ([1](#ref-1), [2](#ref-2))。

この比較には、治療薬と試験で定めた管理方法の両方が含まれる。添付文書の投与間隔は3週で、増悪または許容できない毒性まで続ける設計だった。T-DXdの毒性中止後はトラスツズマブに切り替えて試験治療を続けられた。THPではタキサンの中止があり、所定の条件で内分泌療法も追加できた。公開されたKaplan–Meier曲線は、T-DXdを8サイクルで計画的に中止する群を含まない ([2](#ref-2))。

## 中止後の仮定で予測はどれだけ動くか

中止方針を比較する例として、8サイクルの終了を168日（約5.52か月）とし、それまでのハザードは一定で、中止後にだけ倍率を掛ける。元の一定ハザードは、T-DXd併用群の報告中央値40.7か月に一致するよう \(\ln(2)/40.7\) と置いた。これは中央値だけを使った仮想モデルで、試験の曲線全体に適合させたモデルではない。中止までの累積ハザードと中止後の累積ハザードを加え、指数変換して24か月PFSを求めた。

**表1.** 中止後ハザードの仮定を変えた場合のPFS。いずれもモデル上の値。

| Post-stop hazard multiplier | Scenario median PFS (months) | Scenario 24-month PFS |
| ---: | ---: | ---: |
| 1.0 | 40.7 | 66.4% |
| 1.5 | 29.0 | 56.8% |
| 2.0 | 23.1 | 48.5% |

終了後のハザードを1.5倍と置くだけで、中央値は40.7か月から29.0か月に動く。この倍率には試験で推定された値を使っていない。試験の集計曲線で観察できるのは割付方針の比較であり、治療中止の効果を切り分けるには、中止と継続を比較する設計、または中止時点の病勢や毒性を追った患者単位のデータと追加の仮定が要る。

## データとコードの公開状況

[再現用ZIP](shared/destiny-breast09-duration-sensitivity/companion.zip)の `analysis.py` をPython 3で実行すると表1を再計算できる。

## 参照

1. <a id="ref-1"></a> Tolaney, S. M., Jiang, Z., Zhang, Q., Barroso-Sousa, R., Park, Y. H., Rimawi, M. F., Saura, C., Schneeweiss, A., Toi, M., Chae, Y. S., Kemal, Y., Chaudhari, M., Şendur, M. A., Yamashita, T., Casalnuovo, M., Danso, M. A., Liu, J., Shetty, J., Herbolsheimer, P., & Loibl, S. (2026). Trastuzumab deruxtecan plus pertuzumab for HER2-positive metastatic breast cancer. *New England Journal of Medicine*, *394*(6), 551–562. [https://doi.org/10.1056/NEJMoa2508668](https://doi.org/10.1056/NEJMoa2508668)
2. <a id="ref-2"></a> U.S. Food and Drug Administration. (2026). *Enhertu prescribing information* [Package insert]. [https://www.accessdata.fda.gov/drugsatfda_docs/label/2026/761139s041s043lbl.pdf#page=48](https://www.accessdata.fda.gov/drugsatfda_docs/label/2026/761139s041s043lbl.pdf#page=48) [Section 14, DESTINY-Breast09, Table 28 and Figure 2.]

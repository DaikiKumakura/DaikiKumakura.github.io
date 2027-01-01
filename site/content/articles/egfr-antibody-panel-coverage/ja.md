大腸がんで報告されたEGFR変異に対し、研究チームは、野生型と6種類の単一変異すべてに結合した抗体が試験した60候補のうち5候補だったと報告した ([1](#ref-1), [2](#ref-2))。この集計は実際に測ったパネルの完全被覆率8.3%を与える。候補ごとに平均で何種類へ結合したか、あるいは最も弱い変異への親和性までは示さない。

## 完全被覆の集計で分かる範囲

野生型1種類と単一変異6種類を等しく数え、結合ありを1、なしを0とする。5候補は各7種類に結合する。残る55候補は各0〜6種類のどこかにある。したがって記述された完全被覆数だけから求められる60候補の平均結合数は、\(35/60 = 0.58\)種類から\(365/60 = 6.08\)種類までである。両端は残る55候補にそれぞれ0または6を割り当てれば実現する。これは報告にある一つの集計だけを使った論理的な範囲で、信頼区間や追加測定値ではない。

全種類をカバーする候補の割合と、平均して何種類に結合するかは用途が異なる。測定対象を減らす判断に平均値を使う場合も、完全被覆が要件なら候補ごとに全条件を照合する必要がある。連続的な親和性で順位を比べるには候補と変異が対応する測定値が必要であり、ここでは結合からシグナル阻害や治療効果を推定していない。

## データとコードの公開状況

[再計算用ZIP](shared/egfr-antibody-panel-coverage/companion.zip)で `python analysis.py` を実行すると本文の値を再現できる。

## 参照

1. <a id="ref-1"></a> Park, S., Widatalla, T., Driscoll, C. L., Mille-Fragoso, L. S., Specht, I., Gao, X., & Hie, B. L. (2026, November 13). *Antibody design across observed and forecasted antigenic evolution* [Preprint]. openRxiv. [https://doi.org/10.64898/2026.11.10.765734](https://doi.org/10.64898/2026.11.10.765734)
2. <a id="ref-2"></a> Hie, B., Specht, I., Park, S., & Widatalla, T. (2026, November 17). *antiGen and Germinal Multi*. Arc Institute. [https://arcinstitute.org/news/antigen-and-germinal-multi](https://arcinstitute.org/news/antigen-and-germinal-multi) [Researchers’ report, EGFR example.]

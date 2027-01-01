## 要旨 {#article-abstract}

PRISM 19Q4から事前選択した3薬・肺由来6細胞株を、制約付きHill曲線、条件付き残差プロファイル、再測定データ（technical redo）で再解析した。予定30組のうち1組は全欠測で、残る29曲線の12曲線は\(\mathrm{EC}_{50}\)のプロファイルが探索境界まで閉じなかった。最適化の収束は識別性を保証せず、閉じた範囲も独立した生物学的再現性を意味しない。この対象からPRISM全体の信頼性は推定できない。

## 背景と目的 {#article-introduction}

公開スクリーニングの\(\mathrm{EC}_{50}\)は、薬剤と細胞株を絞る入口になる。しかし、数値が表にあることと、その値の近くを追試すればよいことは別である。濃度反応の中点が測定範囲にあるか、反復が残っているか、別のスクリーニングでも同様の濃度反応が見られるかを確認する必要がある。

本記事ではPRISMの公式19Q4データから、事前に選んだ3薬・肺由来6細胞株を再解析した。30組のうち1組は全欠測、残る29曲線では12曲線の\(\mathrm{EC}_{50}\)のプロファイルが探索範囲の端まで閉じなかった。**この12曲線では、点推定を精密な感受性の順位や追加濃度の根拠として扱えない。** 一方、erlotinib–HCC827のように再測定でも遷移が保たれる例もあった。目的はPRISM全体の良し悪しを判定することではなく、追加測定の濃度を絞れるかを曲線ごとに評価することである。

## 方法 {#article-methods}

### 問いと使用範囲 {#_1}

QOIは「公開\(\mathrm{EC}_{50}\)を次の濃度・再実験の選択に使えるか、その判断を変えるのは何か」とする。COUは非臨床の追試設計に限る。患者のPKを推定した解析ではなく、細胞株の結果から臨床用量や治療選択は決めない。誤った\(\mathrm{EC}_{50}\)の採用は、不適切な濃度に追試を集中させる危険がある。

### データと前処理 {#_2}

PRISMは細胞株を混合し、バーコードで薬剤処理後の相対的な細胞生存率を測るスクリーニングである ([1](#ref-1))。 公式19Q4 version 4を利用した。Figshare上のライセンスはCC BY 4.0であり、出典を明示する ([2](#ref-2))。

読込前に、肺由来・STR確認済みの細胞株をDepMap ID昇順で6株選び、erlotinib、palbociclib、doxorubicinを固定した。薬剤反応や遺伝子変異で選んでいない。ただし、この小さな便宜的対象はPRISM全体を代表しない。

**表1　選択対象と観測値**

| Item | Data used |
| --- | --- |
| Cell lines | HCC827, NCIH1581, NCIH1693, PC14, NCIH1650, RERFLCMS |
| Concentrations | Approximately 0.00061–10 µM; eight concentrations with approximately fourfold dilution |
| Potential measurements | 720 |
| Finite observations | 528; 192 missing |
| Evaluable curves | 29 of 30 planned combinations |
| Same-drug, same-line screen comparisons | 11 pairs |

入力は技術反復ごとの\(\log_2\) fold changeであるが、すでにQC・対照正規化・ComBat補正を受けている ([2](#ref-2), [3](#ref-3))。 生の蛍光測定値ではない。検出プレートによって残る測定が異なり、最大3プレートが残る曲線と1プレートしかない曲線を同列の独立反復数として数えない。

erlotinibとpalbociclibにはHTS002とMTS010の両方がある。READMEはMTS010をtechnical redoと記載し、利用可能なら優先するよう勧めている ([2](#ref-2))。 したがって、両スクリーニングの比較を独立した生物学的追試や外部検証とは呼ばない。

### 曲線推定と条件付きプロファイル {#ec50}

相対生存率を $v=2^{\mathrm{log2FC}}$ とし、クリッピングせずに次を推定した。

$$
v(c)=L+\frac{U-L}{1+(c/EC_{50})^h}+b_{plate}
$$

$L,U$ は高濃度・低濃度側の漸近値、$h$ はHill曲線の傾きである。$b_{plate}$ は同じスクリーニング内の平均が0になるプレート別のオフセットとした。少数のプレートから集団分散を推定する混合効果モデルではない。$0\le L\le U\le2.5$、$L\le1.5$、$0.1\le h\le5$とし、\(\mathrm{EC}_{50}\)の探索を測定範囲の両側3桁まで延ばした。複数の開始点で残差平方和を最小化した。

**\(\mathrm{EC}_{50}\)は上下の漸近値の中点であり、相対生存率が0.5になる\(\mathrm{IC}_{50}\)とは異なる。** $L>0.5$なら、\(\mathrm{EC}_{50}\)が有限でも絶対50%阻害濃度はこのモデル上存在しない。

次に\(\mathrm{EC}_{50}\)を固定し、残りのパラメータを再推定するプロファイルを計算した。全域101点に推定値近傍81点を追加し、各点を4つの初期値で最適化した。残差増加をF分布に基づく95%相当の基準と比べた。この基準は独立・等分散で近似的に正規な残差を想定し、制約付き非線形推定では近似となる。これは補正済み技術反復、独立残差、指定曲線を条件とした**近似的な許容範囲**であり、独立した実験の95%信頼区間ではない。境界制約や補正後の相関もあるため、信頼区間としての被覆率を保証しない。

## 結果 {#_3}

### 遷移を観測している曲線と数値だけが出る曲線 {#_4}

![反復未集約の観測値と再推定曲線。点は技術測定、線はプレート別のオフセットを除いた共通曲線。](shared/prism-potency-reliability/figures/fig1_observed_curves.png)

**図1。** 左のerlotinib–HCC827は両スクリーニングで濃度依存的な低下が見える。中央のNCIH1581では反応がばらつき、曲線の遷移を決めにくい。右のpalbociclib–HCC827では、HTS002の遷移に対してMTS010の点が大きく散らばる。凡例のnは有限な技術測定値の数であり、独立実験数ではない。

**表2　代表的な\(\mathrm{EC}_{50}\)推定値と条件付きプロファイル範囲**

| Curve | \(\mathrm{EC}_{50}\) estimate (µM) | Conditional profile range (µM) | Interpretation |
| --- | ---: | --- | --- |
| Erlotinib–HCC827, HTS002 | 0.0148 | 0.00768–0.0241 | Supports follow-up near the observed transition |
| Erlotinib–HCC827, MTS010 | 0.0164 | 0.00879–0.0362 | Similar transition in technical redo |
| Erlotinib–NCIH1581, HTS002 | 0.00237 | Open at search boundary | Do not choose concentrations from this point estimate |
| Erlotinib–NCIH1581, MTS010 | 11.4 | Open at search boundary | Does not identify a definite out-of-range \(\mathrm{EC}_{50}\) |
| Palbociclib–HCC827, HTS002 | 0.449 | 0.297–0.656 | Estimate conditional on this screen |
| Palbociclib–HCC827, MTS010 | 15.8 | Open at search boundary | Does not transfer the original-screen value as precise |

29曲線で最適化は収束したが、12曲線のプロファイルが探索境界まで開放し、7曲線の点推定は測定範囲外だった。17曲線では漸近値または傾きが設定した境界に接し、7曲線は1プレートしか残っていない。**収束したことだけでは、\(\mathrm{EC}_{50}\)がデータから識別されるとは言えない。** また、閉じたプロファイルでも1プレートだけから推定されたものがあり、狭い許容範囲を独立再現性の証拠とはしない。

### 点推定の変化と推定できないことを分ける {#_5}

![EC50を固定した残差プロファイル。緑は測定濃度範囲、破線1は条件付き残差の許容基準。](shared/prism-potency-reliability/figures/fig2_ec50_profiles.png)

**図2。** HCC827のerlotinibでは許容される\(\mathrm{EC}_{50}\)が限定される。一方、中央の平坦なプロファイルでは、非常に異なる\(\mathrm{EC}_{50}\)でも同程度に観測値を説明できる。グラフの縦軸は表示を0〜2に限定しているが、判定は保存した全プロファイル値で行った。

同じ薬・株を比較できた11組のうち10組では、スクリーニング間の\(\mathrm{EC}_{50}\)点推定が4倍を超えて動いた。ただし、未識別の\(\mathrm{EC}_{50}\)も含むため「感受性が4倍変わった」とは解釈しない。閉じたプロファイルが両スクリーニングにあるのは3組に限られ、その範囲でも条件付き推定の違いと技術的再現性の問題は残る。

公式処理済みパラメータと結合できた27曲線も比較した。今回の制約、プレート別のオフセット、最適化によって点推定は変わるため、公式\(\mathrm{EC}_{50}\)をそのまま再現した解析ではない。同じ観測源からの再処理比較であり、独立検証ではない。両表を比較できるよう、点推定・プロファイル・反復構造を一緒に保存する。

## 考察 {#article-discussion}

### 局所感度と追加濃度 {#_6}

![推定曲線のlog10 EC50に対する局所感度。上下漸近値とHill曲線の傾きを固定した条件付き計算。](shared/prism-potency-reliability/figures/fig3_conditional_sensitivity.png)

**図3。** 上下漸近値とHill曲線の傾きが既知なら、\(\mathrm{EC}_{50}\)付近の濃度はその変化に敏感になる。これらも不確かな曲線では、局所感度の最大点だけで最適な追加濃度は決まらない。

erlotinib–HCC827の約0.01〜0.03 µMには、両スクリーニングで遷移が見える。一方、プロファイルが開く曲線や1プレートしか残らない曲線では、点推定の近くへ濃度を追加する根拠が弱い。図の感度は、対照や漸近値、別実験での再現性が不明という問題を解消しない。

### 限界 {#_7}

対象は3薬・6株であり、PRISM全体の未識別率を推定する標本ではない。補正前のMFIからQC・ComBatを再実装しておらず、前処理による不確実性は、プレート別のオフセットを入れても評価できない。残差の独立性・等分散性、Hill曲線の妥当性も十分ではなく、プロファイルの範囲を独立した実験に基づく信頼区間として扱うことはできない。培地中の遊離濃度、曝露時間差、患者PKへの変換も扱っていない。

## 結論 {#article-conclusion}

公開\(\mathrm{EC}_{50}\)を追試設計へ使うには、**その曲線でどの濃度範囲が観測され、どの反復が残り、\(\mathrm{EC}_{50}\)がどこまで識別されるか**を確認する必要がある。安定した遷移の周辺へ濃度を増やす場合と、元の範囲から再測定する場合を分けられたことが、今回の実測データ解析の結論である。

## データとコードの公開状況 {#article-availability}

数値は`analysis/02_analyze.py`の`curve_fits.csv`、`profiles.csv`、`audit.json`、`screen_comparison.csv`から取得した。図は`analysis/03_figures.py`で作成し、再実行手順とNotebookを解析作業フォルダに保存した。

### 配布関数 {#_9}

[解析関数と単体検査のZIP](shared/prism-potency-reliability/prism-potency-reliability-functions.zip)を配布する。原データや解析全体の再実行資料は含まない。検査に使う構成例を、臨床データの検証とは扱わない。

## 参照 {#_8}

1. <span id="ref-1"></span>Corsello, S. M., Nagari, R. T., Spangler, R. D., Rossen, J., Kocak, M., Bryan, J. G., Humeidi, R., Peck, D., Wu, X., Tang, A. A., Wang, V. M., Bender, S. A., Lemire, E., Narayan, R., Montgomery, P., Ben-David, U., Garvie, C. W., Chen, Y., Rees, M. G., . . . Golub, T. R. (2020). Discovering the anticancer potential of non-oncology drugs by systematic viability profiling. *Nature Cancer*, *1*(2), 235–248. [https://doi.org/10.1038/s43018-019-0018-6](https://doi.org/10.1038/s43018-019-0018-6) [PRISM project](https://depmap.org/repurposing/).
2. <span id="ref-2"></span>Broad DepMap. (n.d.). *PRISM Repurposing 19Q4 dataset* (Version 4) [Data set]. figshare. [https://figshare.com/articles/dataset/9393293/4](https://figshare.com/articles/dataset/9393293/4) [README, annotations, uncollapsed log2 fold changes and processed curve parameters; CC BY 4.0.]
3. <span id="ref-3"></span>Broad Institute. (n.d.). *PRISM secondary screen processing script* [Computer software]. GitHub. [https://github.com/broadinstitute/repurposing/blob/master/secondary_processing_script.R](https://github.com/broadinstitute/repurposing/blob/master/secondary_processing_script.R)

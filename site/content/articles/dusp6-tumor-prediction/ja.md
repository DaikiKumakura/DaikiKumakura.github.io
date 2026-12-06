ダラキソンラシブ（RMC-6236）の前臨床研究では、腫瘍内のDUSP6 mRNAをRAS経路の抑制を読む薬力学（PD）指標として使った。原著の[図6](https://pmc.ncbi.nlm.nih.gov/articles/PMC11149917/#F6)には腫瘍体積、薬物濃度、DUSP6の結果が並ぶ ([1](#ref-1))。この並びから二つの問いを分けて検証した。血中と腫瘍内のどちらの濃度からDUSP6をよく予測できるか。DUSP6を加えると別の用量の腫瘍体積をより正確に予測できるか。

## 血中濃度と腫瘍内濃度でDUSP6の予測誤差を比べる

[補足表S9](https://doi.org/10.1158/2159-8290.25970237.v1)から、NCI-H441異種移植モデルの単回投与後に、血中濃度・腫瘍内濃度・DUSP6発現率が同じ時点にそろう行を抽出した ([2](#ref-2))。原著は少数の動物から得た観測を時点ごとに平均してからモデル化している ([1](#ref-1))。ここでの単位も動物数ではなく群・時点の行である。表の開発用study8（25、40 mg/kg 各4行）で係数を求め、別試験の検証用study6（10、25、50 mg/kg の順に3、3、4行）を一括で保持した。行の欠測は補完せず、二つのモデルに共通の行だけで比較した。

DUSP6の発現率（対照比の百分率）を、時点の濃度を半応答濃度で割り、1を足した値で100を割って予測した。傾きは1、濃度ゼロの予測は100%に固定し、半応答濃度だけを開発用データの二乗誤差が最小になるように選んだ。0.1〜1,000,000 nMの範囲を対数等間隔の2,001点で探索した。各行を等しく重み付けし、二乗平均平方根誤差（RMSE）をパーセントポイント（pp）で報告する。

**表1.** 測定済みの濃度を使ったNCI-H441のDUSP6発現率予測。モデル開発8行、保持10行。

| Measured concentration | Fitted half-response (nM) | Development RMSE (pp) | Held-out RMSE (pp) |
| --- | ---: | ---: | ---: |
| Whole blood | 0.56 | 26.28 | 22.03 |
| Tumor | 298.88 | 16.80 | 13.37 |

保持した試験で腫瘍内濃度を使うと、RMSEは22.03から13.37 ppに下がった。10、25、50 mg/kgのいずれでも方向は同じだったが、腫瘍内濃度を使っても10 mg/kgでは21.46 ppの誤差が残った。血中モデルの半応答濃度0.56 nMは、開発データで観測した最小血中濃度7.71 nMを下回る。観測域外の当てはめ値であり、薬理学的な効力の実測値としては扱えない。この結果は、測定済みの腫瘍内濃度を入力に使った場合の誤差である。各試験の1腫瘍モデルから得た群・時点の集計値なので、モデル差の標本不確実性は推定していない。原著の間接反応モデルには時間遅れがあり、ここで当てはめた瞬時応答式の半応答濃度は、そのモデルの薬理パラメータとは定義が異なる ([1](#ref-1))。

## 反復投与の腫瘍体積とどう対応するか

NCI-H441の腫瘍体積は、[補足表S9](https://doi.org/10.1158/2159-8290.25970237.v1)の5、10、25 mg/kg群で672 h（28日）の値がそろう。0 hの値に対する変化はそれぞれ+141.5%、−31.8%、−87.5%だった。対照群と1 mg/kg群の最後の観測は576 hだったため、そこから先を補って比較することは避けた ([2](#ref-2))。

血中・腫瘍内濃度とDUSP6が同じ行にそろう反復投与群は25、40 mg/kgだけで、測定時点は217、218、224、240 hだった。28日間の腫瘍体積系列と反復投与PDの双方にある名目用量は25 mg/kgの一つで、表には体積とDUSP6を動物単位で結ぶ識別子がない。単回投与の10 mg/kgのPDを28日連投の10 mg/kg群に賦与すると、反復投与中も同じPDが得られるという仮定が入る ([2](#ref-2))。したがって、表1の誤差差から、腫瘍体積予測へのDUSP6の追加価値までは推定できない。

## 結論

この前臨床データでは、別試験のDUSP6を予測するうえで、血中濃度より測定済みの腫瘍内濃度を使う方が誤差は小さかった。腫瘍体積予測への追加価値を測るには、少なくとも複数の反復投与群でPDの測定時点を記録し、体積を追跡した群との対応を固定したうえで、一部の用量群をモデル構築から外して比較する必要がある。

## データとコードの公開状況

[再現用ZIP](shared/dusp6-tumor-prediction/companion.zip)を展開し、Python 3の標準ライブラリで `python analysis.py` を実行すると、派生CSVから表1と体積比を再計算できる。原表を別途取得して `python analysis.py s9.xlsx` と実行するとCSVも再生成する。

## 参照

1. <a id="ref-1"></a> Jiang, J., Jiang, L., Maldonato, B. J., Wang, Y., Holderfield, M., Aronchik, I., Winters, I. P., Salman, Z., Blaj, C., Menard, M., Brodbeck, J., Chen, Z., Wei, X., Rosen, M. J., Gindin, Y., Lee, B. J., Evans, J. W., Chang, S., Wang, Z., . . . Singh, M. (2024). Translational and therapeutic evaluation of RAS-GTP inhibition by RMC-6236 in RAS-driven cancers. *Cancer Discovery*, *14*(6), 994–1017. [https://doi.org/10.1158/2159-8290.CD-24-0027](https://doi.org/10.1158/2159-8290.CD-24-0027)
2. <a id="ref-2"></a> Jiang, J., Jiang, L., Maldonato, B. J., Wang, Y., Holderfield, M., Aronchik, I., Winters, I. P., Salman, Z., Blaj, C., Menard, M., Brodbeck, J., Chen, Z., Wei, X., Rosen, M. J., Gindin, Y., Lee, B. J., Evans, J. W., Chang, S., Wang, Z., . . . Singh, M. (2024, June 4). *Supplementary table S9 from translational and therapeutic evaluation of RAS-GTP inhibition by RMC-6236 in RAS-driven cancers* [Preprint]. American Association for Cancer Research (AACR). [https://doi.org/10.1158/2159-8290.25970237.v1](https://doi.org/10.1158/2159-8290.25970237.v1)

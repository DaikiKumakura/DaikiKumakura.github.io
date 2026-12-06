がん試験のKaplan–Meier（KM）曲線を少数の係数で近似できたとき、その係数を別の試験へ移しても生存曲線を描けるだろうか。公開データベースKMDATAには、論文のKM曲線から再構成したイベント・打切り時刻が収録されている ([1](#ref-1))。その全生存期間（OS）曲線で、曲線自身を使う近似と、試験単位でデータを外す予測を比較した。

## 試験ごと除いてから予測する

固定版のワークブックから、時間単位が月のOS曲線を選び、再構成記録が18か月以上に達した各群の6・12・18か月のKM生存率を求めた ([2](#ref-2))。ワークブックの試験名・登録ID・PubMed IDを共有する記録を連結し、試験IDなどでまとめた78グループ、176曲線を得た。同じ試験群に属する曲線は常にまとめて外した。

各曲線の3時点の生存率から、対数累積ハザードと対数時間との直線関係を使い、Weibull曲線の係数を2つ求めた。変換前に生存率を0.001〜0.999に制限した。予測する試験の係数には、その試験を除いた集団から、がん種と介入分類の一致項目が最も多い試験群を選んで係数を平均した。比較対象は全訓練グループのKM平均と、係数移植と同じ特徴量で選んだ曲線のKM平均とした。係数と観測生存率は試験群内で平均し、該当する試験群を等重みにした。試験結果、報告ハザード比、評価する曲線の時点値は予測の説明変数から除いた。

## 3時点への適合が良くても予測誤差は残る

表1に近似の誤差と未見試験を予測した3通りの誤差を示す。

**表1. 6・12・18か月の平均絶対誤差。**

| Evaluation | Mean absolute error |
|---|---:|
| Weibull approximation fitted to the same three points | 0.96 percentage points |
| Held-out prediction using the training-trial KM mean | 17.02 percentage points |
| Held-out prediction using the feature-matched KM mean | 16.01 percentage points |
| Held-out prediction using Weibull coefficients matched on cancer type and intervention class | 15.91 percentage points |

試験ごとに曲線と3時点を平均してから試験群間で平均した。176曲線中160曲線で訓練データに両分類が一致する例があった。係数を移す方法の誤差は平均KMより1.11パーセントポイント小さく、78試験群中46群で誤差が小さかった。同じ特徴量で選んだKM平均の誤差は16.01パーセントポイントで、係数移植との差は丸め前の値で0.09ポイントだった。0.96パーセントポイントは同じ3点を使った近似の誤差であり、残りの三つは未見試験での誤差である。

ここで移した係数はがん種と介入分類だけを使う。同じ図の治療群と対照群には同じ値を予測する。治療ライン、対照治療、患者構成の違いはモデルに入っていない。18か月以上の記録が残る曲線を対象とした比較であり、参照値は公開図からの再構成に依存する。今回の検証が答える範囲は、このデータベース内の試験群における3時点の予測である。基準時点を超えた外挿や臨床判断に使える精度は評価していない。

## 再現用資料

[解析コードと集計結果](shared/km-trial-transfer/km-trial-transfer.zip)。元データは固定版 ([2](#ref-2)) から取得できる。

## 参照

1. <a id="ref-1"></a>Fell, G., Redd, R. A., Vanderbeek, A. M., Rahman, R., Louv, B., McDunn, J., Arfè, A., Alexander, B. M., Ventz, S., & Trippa, L. (2021). KMDATA: A curated database of reconstructed individual patient-level data from 153 oncology clinical trials. *Database*, *2021*, Article baab037. [https://doi.org/10.1093/database/baab037](https://doi.org/10.1093/database/baab037)
2. <a id="ref-2"></a>Fell, G., Redd, R., Ventz, S., Trippa, L., & Rifaquat Rahman. (2021). *Phase 3 clinical trial data* [Data set]. figshare. [https://doi.org/10.6084/m9.figshare.14642247.v1](https://doi.org/10.6084/m9.figshare.14642247.v1)

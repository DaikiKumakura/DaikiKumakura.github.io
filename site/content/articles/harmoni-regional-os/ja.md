HARMONiは、上皮成長因子受容体（EGFR）変異陽性で第三世代EGFR阻害薬の投与後に増悪した局所進行または転移性の非扁平上皮非小細胞肺がんで、化学療法にイボネシマブを加える群とプラセボを加える群を比較した試験である。公表資料には北米・欧州とアジアの全生存期間（OS）のハザード比（HR）がある。更新解析では北米・欧州だけの追跡が延びたため、地域間の比較と、北米・欧州の追跡延長に伴う推定精度の変化を分けて計算した ([1](#ref-1), [2](#ref-2))。

## 同じデータカットで地域を比較する

北米・欧州165人とアジア273人は重複しない登録地域である。表1のアジアの推定値は、2025年9月資料のサブグループ図から採った。アジアのデータは2025年4月の主解析で固定されていたため、北米・欧州の同年4月の推定値と比較した。共通のデータカットでも、登録時期に差があり、両地域の追跡期間は異なる ([1](#ref-1), [2](#ref-2))。

**表1.** 登録地域別のOS HR。CIは原資料の95%信頼区間。SEは公表区間の対数幅を3.92で割った近似標準誤差。

| Region | Data cutoff | Median follow-up (months) | OS HR (95% CI) | Approx. SE of \(\log \mathrm{HR}\) |
| --- | --- | ---: | ---: | ---: |
| North America and Europe | April 2025 | 9.2 | 0.98 (0.55–1.73) | 0.292 |
| Asia | April 2025 | 32.7 | 0.76 (0.58–0.99) | 0.136 |
| North America and Europe | September 2025 | 13.7 | 0.84 (0.53–1.32) | 0.233 |
| North America and Europe | June 2026 | 23.2 | 0.76 (0.52–1.10) | 0.191 |

4月のHRの比（北米・欧州 ÷ アジア）は1.29だった。地域別の対数HRを独立と近似し、差の標準誤差を両地域の分散の和の平方根として求めると、HRの比の近似95%区間は0.69〜2.43となった。比が1を下回る場合も上回る場合も範囲に入る。公表値は丸められている。ハザード比が時間とともに変わる場合、追跡期間の違い自体が地域別の推定値に影響しうる。これは集計値からの記述的な比較で、個票を用いて同じ追跡期間で評価した交互作用検定ではない。

## 追跡を延ばした地域で分かったこと

北米・欧州では、4月から翌年6月にかけて追跡期間中央値が9.2か月から23.2か月になり、対数HRの近似標準誤差は約35%小さくなった。6月の北米・欧州のHRは0.76で、固定されたアジアの0.76と丸め後の点推定は一致する。更新時点の北米・欧州と4月固定のアジアの結果を並べると、データカットが異なる。共通カットで計算した区間は広く、地域差の大きさは公開集計からは絞り切れない。

## データとコードの公開状況

[再現用ZIP](shared/harmoni-regional-os/companion.zip)を展開し、Python 3の標準ライブラリで `python analysis.py` を実行すると、近似標準誤差、4月のHR比と区間、標準誤差の縮小率を再計算できる。

## 参照

1. <a id="ref-1"></a> Summit Therapeutics Inc. (2026, September 15). *Updated HARMONi data presented at WCLC 2026* [Form 8-K, Exhibit 99.1]. U.S. Securities and Exchange Commission. [https://www.sec.gov/Archives/edgar/data/1599298/000159929826000081/a2026_prx0915xharmoniltf.htm](https://www.sec.gov/Archives/edgar/data/1599298/000159929826000081/a2026_prx0915xharmoniltf.htm)
2. <a id="ref-2"></a> Summit Therapeutics Inc. (2025, September 5). *HARMONi longer-term follow-up and overall survival subgroup analysis* [Conference presentation]. [https://www.sec.gov/Archives/edgar/data/1599298/000159929825000137/a20250905wclcupdatecallp014.jpg](https://www.sec.gov/Archives/edgar/data/1599298/000159929825000137/a20250905wclcupdatecallp014.jpg) [Presentation and original subgroup forest plot.]

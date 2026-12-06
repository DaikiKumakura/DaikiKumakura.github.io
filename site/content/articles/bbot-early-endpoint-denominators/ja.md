BridgeBio Oncology Therapeutics（BBOT）が2026年11月30日に公表した二つの第I相試験では、BBO-11818単剤の客観的奏効率（ORR）が24%、BBO-10203単剤の病勢制御率（DCR）が56%だった。二つの数字が答える問いを確かめるため、SEC提出資料の人数と評価条件を照合した ([1](#ref-1), [2](#ref-2))。

## 分子と分母を復元する

データカットはKONQUER-101が2026年11月6日、BREAKER-101が同年10月23日だった ([1](#ref-1))。

| Trial and monotherapy | Outcome counted | Result |
| --- | --- | --- |
| KONQUER-101 · BBO-11818 | Confirmed plus unconfirmed partial responses | 4/17 (23.5%) |
| KONQUER-101 · BBO-11818 | Confirmed partial responses only | 3/17 (17.6%) |
| BREAKER-101 · BBO-10203 | Disease control | 9/16 (56.3%) |
| BREAKER-101 · BBO-10203 | Any reported tumor shrinkage | 6/16 (37.5%) |

KONQUER-101の分母は、空腹時に600–800 mgを1日2回投与されたKRAS G12D変異膵管腺がんの有効性評価対象17例。4件の部分奏効のうち1件は未確定だった。確定例に限ると分母は同じで、割合は5.9パーセントポイント下がる。これは公表時点の集計規則を変えた差であり、後日の奏効確認結果を予測するものではない ([1](#ref-1), [2](#ref-2))。

BREAKER-101の分母は、BBO-10203単剤を受けたKRAS変異大腸がんの有効性評価対象16例。前治療は中央値で3ラインだった。6例の腫瘍縮小は報告上の縮小全般であり、固形がんの治療効果判定基準（RECIST）における部分奏効と同じ数には置き換えられない。一般にDCRの分子には奏効に加えて安定例を含み得る。この試験の公表資料からは安定と数える最低維持期間を確認できなかった。両試験のスライドは有効性評価対象の説明に投与後の画像評価を挙げているため、表の分母を全投与例としても扱えない ([1](#ref-1), [2](#ref-2))。

## 比較できる範囲

集計の違いは二段階にある。4/17と3/17では同じ患者集団で奏効確認の扱いが違う。4/17と9/16では、指標も患者集団も違う。後者の差を治療効果の差と解釈する根拠は、この単剤コホートにはない。

## データとコードの公開状況

[再計算用コード](shared/bbot-early-endpoint-denominators/companion.zip)は表の割合と奏効確認による差を再現する。入力は公表された集計人数で、患者別データを含まない。

ZIPを展開し、Python標準ライブラリで動く `python analysis.py` を実行する。

## 参照

<span id="ref-1"></span>1. BridgeBio Oncology Therapeutics. (2026, November 30). *Early clinical activity for BBO-11818 and BBO-10203* (Form 8-K, Exhibit 99.1). U.S. Securities and Exchange Commission. [https://www.sec.gov/Archives/edgar/data/1869105/000119312526482019/d135292dex991.htm](https://www.sec.gov/Archives/edgar/data/1869105/000119312526482019/d135292dex991.htm)

<span id="ref-2"></span>2. BridgeBio Oncology Therapeutics. (2026, November). *Corporate presentation, November 2026* (Form 8-K, Exhibit 99.2). U.S. Securities and Exchange Commission. [https://www.sec.gov/Archives/edgar/data/1869105/000119312526482019/g135292ex99_2p14g1.jpg](https://www.sec.gov/Archives/edgar/data/1869105/000119312526482019/g135292ex99_2p14g1.jpg) [BBO-11818, slide 14; BBO-10203, slide 19: [https://www.sec.gov/Archives/edgar/data/1869105/000119312526482019/g135292ex99_2p19g1.jpg](https://www.sec.gov/Archives/edgar/data/1869105/000119312526482019/g135292ex99_2p19g1.jpg).]

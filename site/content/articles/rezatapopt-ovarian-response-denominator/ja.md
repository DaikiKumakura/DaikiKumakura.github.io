2026年11月のENA発表で、TP53 Y220C変異を有する進行固形がんを対象としたPYNNACLE第II相試験のRezatapopt単剤データが更新された。プラチナ抵抗性または不応性の卵巣がんにおける確定奏効率は48%、奏効期間（DoR）中央値は10.4か月。集団の選び方と二つの指標の起点をスライドで確認した ([1](#ref-1), [2](#ref-2))。

## 安全性解析の180例から主要解析の65例まで

2026年9月4日のデータカット時点で少なくとも1回投与を受けた安全性集団の180例から、治療継続中で初回の治療後画像評価がなかった12例を除くと、有効性評価対象は168例だった。早期中止例は同集団に含まれる。卵巣がんの有効性評価対象は101例。主要解析集団は、プラチナ抵抗性または不応性で標準治療歴のある有効性評価可能な最初の65例だった ([1](#ref-1))。

| Efficacy population | Reported responses | Unconfirmed partial responses included | Rate |
| --- | --- | --- | --- |
| All cohorts | 61/168 | 4 | 36.3% |
| Ovarian cancer | 45/101 | 4 | 44.6% |
| Ovarian cancer primary analysis | 31/65 | 0 | 47.7% |

主要解析では、担当医が固形がんの治療効果判定基準（RECIST）v1.1で評価した完全奏効1例と部分奏効30例が分子を構成する。発表資料の95%信頼区間は35.1–60.5%。31/65の二項分布に基づくClopper–Pearsonの正確信頼区間を計算すると、小数第1位まで一致した。この区間は集計人数の二項モデル上の不確かさを表す。評価対象の選び方や対照群がないことによる制約は残る ([1](#ref-1))。

## 10.4か月を数え始める時点

10.4か月は主要解析の奏効者について、奏効が記録されてからの持続を表す中央値である。65例全員を治療開始から追った無増悪生存期間とは対象も起点も違う。発表表では未確定部分奏効も奏効に数える。全コホートの36.3%には未確定部分奏効4例が入る一方、主要解析の47.7%には未確定例がなく、すべて確定奏効だった。二つの割合は集団構成も異なる。両集団には重複もあり、この差から卵巣がんへの選択的な治療効果は推定できない ([1](#ref-1), [2](#ref-2), [3](#ref-3))。

## データとコードの公開状況

[再計算用コード](shared/rezatapopt-ovarian-response-denominator/companion.zip)は公表された人数から割合と主要解析の信頼区間を求める。DoRは発表値であり、このコードでは再推定していない。

ZIPを展開し、Python標準ライブラリで動く `python analysis.py` を実行する。

## 参照

<span id="ref-1"></span>1. Schram, A. M., et al. (2026). *Efficacy, molecular activity and safety from the pivotal PYNNACLE Phase 2 trial assessing rezatapopt in TP53 Y220C-positive advanced solid tumors* [Conference presentation]. ENA 2026. [https://pmvpharma.gcs-web.com/static-files/ffda1577-14e6-4844-8fbc-febb4094369e#page=5](https://pmvpharma.gcs-web.com/static-files/ffda1577-14e6-4844-8fbc-febb4094369e#page=5) [Analysis populations; [response table](https://pmvpharma.gcs-web.com/static-files/ffda1577-14e6-4844-8fbc-febb4094369e#page=8); [duration of response](https://pmvpharma.gcs-web.com/static-files/ffda1577-14e6-4844-8fbc-febb4094369e#page=10).]

<span id="ref-2"></span>2. PMV Pharmaceuticals. (2026, November 20). *Updated data from the PYNNACLE Phase 2 pivotal trial of rezatapopt monotherapy* [Press release]. [https://pmvpharma.gcs-web.com/news-releases/news-release-details/pmv-pharmaceuticals-announces-promising-updated-data-pynnacle](https://pmvpharma.gcs-web.com/news-releases/news-release-details/pmv-pharmaceuticals-announces-promising-updated-data-pynnacle)

<span id="ref-3"></span>3. Eisenhauer, E., Therasse, P., Bogaerts, J., Schwartz, L., Sargent, D., Ford, R., Dancey, J., Arbuck, S., Gwyther, S., Mooney, M., Rubinstein, L., Shankar, L., Dodd, L., Kaplan, R., Lacombe, D., & Verweij, J. (2009). New response evaluation criteria in solid tumours: Revised RECIST guideline (version 1.1). *European Journal of Cancer*, *45*(2), 228–247. [https://doi.org/10.1016/j.ejca.2008.10.026](https://doi.org/10.1016/j.ejca.2008.10.026)

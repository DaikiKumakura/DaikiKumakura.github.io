アブトメチニブとデファクチニブの併用では、28日周期の最初の3週に両剤を投与し、4週目は休薬する。ただしアブトメチニブは週2回、デファクチニブは1日2回で、2025年5月版の米国添付文書の推定消失半減期もそれぞれ51時間と9時間である ([1](#ref-1))。同じ休薬週というカレンダー表記を、各薬剤の最終投与からの時間に置き換えた。

## 休薬開始時に経っている時間は薬剤で違う

各週の1日目と4日目の朝にアブトメチニブを置き、デファクチニブは投与期間中に朝夕12時間間隔と仮定した。4週目の開始を第22日の朝とすると、アブトメチニブの最終投与は第18日の朝で96時間前、デファクチニブは第21日の夕方で12時間前になる。

単一指数の消失を例に、最終投与からの時間を半減期で割り、2の負のべき乗を計算した。表1は投与時刻へ外挿した各薬剤の消失曲線を100%とする比であり、観測した最高濃度や両剤を共通単位に正規化した値ではない。

**表1. 休薬週の時点ごとの経過時間と単純モデルでの残存比。**

| Time in the rest week | Hours since last avutometinib dose | Hours since last defactinib dose | Avutometinib fraction | Defactinib fraction |
| --- | ---: | ---: | ---: | ---: |
| Start | 96 | 12 | 27.1% | 39.7% |
| 24 hours after start | 120 | 36 | 19.6% | 6.25% |
| 72 hours after start | 168 | 84 | 10.2% | 0.155% |
| Just before the next cycle | 264 | 180 | 2.77% | <0.001% |

休薬開始時は半減期の短いデファクチニブの方が最終投与からの経過時間が短いため、その薬剤自身の基準に対する比は高い。このモデルでは休薬開始6時間後に、各剤の基準に対する比が25%で交差する。どの時点の試料を「休薬中」として扱うかで、両剤で揃う測定条件は変わる。

## 濃度の減衰から作用の重なりは決まらない

これらは公表半減期を使った時刻の計算である。吸収、複数の分布相、活性代謝物を含む代謝物、患者間変動は含めていない。添付文書ではデファクチニブの半減期の変動係数は171%と報告されており、表1の小さい値を個別患者の値として解釈できない。添付文書では両剤の薬力学的反応の時間経過も十分には特定されていない ([1](#ref-1))。薬理作用の重なりを評価するには、両剤の濃度と対応する薬力学的測定が必要になる。

## 再現用資料

[時刻の計算コードと集計結果](shared/avutometinib-defactinib-rest-week/avutometinib-defactinib-rest-week.zip)。

## 参照

1. <a id="ref-1"></a>U.S. Food and Drug Administration. (2025). *AVMAPKI FAKZYNJA CO-PACK* [Package insert]. [https://www.accessdata.fda.gov/drugsatfda_docs/label/2025/219616s000lbl.pdf#page=2](https://www.accessdata.fda.gov/drugsatfda_docs/label/2025/219616s000lbl.pdf#page=2) [Avutometinib schedule; [Defactinib schedule](https://www.accessdata.fda.gov/drugsatfda_docs/label/2025/219616s000lbl.pdf#page=3); [Clinical pharmacology](https://www.accessdata.fda.gov/drugsatfda_docs/label/2025/219616s000lbl.pdf#page=18).]

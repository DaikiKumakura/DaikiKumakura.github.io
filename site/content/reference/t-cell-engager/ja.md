## 定義

**T細胞誘導二重特異性抗体（T-cell engager）**は、2つの結合の腕を持つ。1つは腫瘍細胞の抗原に、もう1つはT細胞の**CD3**に結合する。両者を近づけることで、T細胞自身の抗原特異性を要さずに、T細胞を腫瘍細胞に対して活性化する。

## 例

- **mosunetuzumab：** CD20 × CD3。B細胞リンパ腫に使う。
- **tarlatamab：** DLL3 × CD3。小細胞肺がんに使う。
- **teclistamab・elranatamab・linvoseltamab：** BCMA × CD3。多発性骨髄腫に使う。talquetamabはGPRC5D × CD3。

## 投与の課題

T細胞の強い活性化は[サイトカイン放出症候群](cytokine-release-syndrome-ja.html)を起こしうる。最初の数回の投与の後に最も多いので、通常は[ステップアップ投与](step-up-dosing-ja.html)で投与する。投与間隔も、[トラフ](ctrough-trough-concentration-ja.html)とピークの曝露を考えて選ぶ。

## 米国添付文書のステップアップ投与

米国で承認されたCD3二重特異性抗体のステップアップ投与を、DailyMedの米国添付文書の記載どおりにまとめた（2027-01-01に確認）。比較のための要約で、投与の指示ではない。前投薬、モニタリング、投与を延期する条件は各添付文書にある。

| 薬剤（標的） | ステップアップ用量 | 最初の目標用量 | 添付文書の入院の記載 |
|---|---|---|---|
| blinatumomab（CD19）、再発ALL | 9 µg/日、第1サイクル1〜7日目（持続点滴） | 8日目から28 µg/日 | 第1サイクルの最初の9日間 |
| mosunetuzumab（CD20）、静注 | 1 mg C1D1、2 mg C1D8 | 60 mg C1D15 | 通常は不要 |
| glofitamab（CD20） | obinutuzumab C1D1、2.5 mg C1D8、10 mg C1D15 | 30 mg C2D1 | 2.5 mg投与後24時間 |
| epcoritamab（CD20）、DLBCL | 0.16 mg C1D1、0.8 mg C1D8 | 48 mg C1D15 | 最初の48 mg投与後に要否を判断 |
| epcoritamab（CD20）、FL | 0.16 mg、0.8 mg、3 mg（C1D1、D8、D15） | 48 mg C1D22 | 最初の48 mg投与後に要否を判断 |
| teclistamab（BCMA） | 0.06 mg/kg 1日目、0.3 mg/kg 3日目（初回の2〜4日後に投与可） | 1.5 mg/kg 7日目 | 各ステップアップ後48時間 |
| elranatamab（BCMA） | 12 mg 1日目、32 mg 4日目 | 76 mg 8日目 | 1回目後48時間、2回目後24時間 |
| linvoseltamab（BCMA） | 5 mg 1日目、25 mg 8日目 | 200 mg 15日目 | 各ステップアップ後24時間 |
| talquetamab（GPRC5D）、毎週 | 0.01 mg/kg 1日目、0.06 mg/kg 4日目 | 0.4 mg/kg 7日目 | 各ステップアップ後48時間 |
| tarlatamab（DLL3） | 1 mg C1D1 | 10 mg C1D8・C1D15、以後2週ごと | なし。6〜8時間の観察と、48時間は医療機関の近くにとどまる |

初回用量から目標用量までの比は、約3倍（blinatumomab）から300倍（epcoritamab）まで、段階の数は1〜3である。各スケジュールが、最初から目標用量で始める場合と比べてサイトカイン放出症候群をどれだけ減らすかは、添付文書には書かれていない。その比較には、下の記事で扱う試験データが要る。

## このサイトの記事

**ステップアップ投与の設計とCRS**

- [ステップアップ投与は何を最適化しているか](../writing/stepup-design-reading.html)：エラナタマブとエプコリタマブの曝露反応の資料を読む。
- [エラナタマブの初回用量とCRSを公開モデルで比較する](../writing/elranatamab-stepup.html)
- [モスネツズマブの公開PopPKモデルを再実装する](../writing/mosunetuzumab-public-pk.html)：段階的増量の曝露とCRSへの外挿の限界。

**投与間隔と曝露**

- [平均曝露だけでタルラタマブの投与間隔を決められるか](../writing/tcell-engager-regimen-design.html)
- [タルラタマブの公開PKデータによる投与間隔変更の評価](../writing/tarlatamab-summary-pk.html)
- [初回投与のPKからmRNA型TCEの反復投与を予測できるか](../writing/mrna-tce-repeat-pk.html)
- [早期PETからTCEの翌日の病変内残留を予測できるか](../writing/tce-pet-lesion-retention.html)

**薬効と治療域**

- [CD3親和性を下げると薬効とサイトカインはどこまで分かれるか](../writing/tce-affinity-cytokine-window.html)
- [抗原量とE:T比からTCEの薬効を予測できるか](../writing/tce-antigen-effector-prediction.html)
- [T細胞の機能低下はTCEの増量で補えるか](../writing/tce-exhaustion-dose-ceiling.html)
- [可溶性MSLNはTCEの必要濃度をどこまで変えるか](../writing/tce-soluble-msln.html)
- [24時間と48時間の測定から72時間後のTCE薬効を予測できるか](../writing/tce-early-late-prediction.html)

**全体の枠組み**

- [公開データで考えるT-cell engagerの投与設計と限界](../writing/tcell-engager-decision-framework-ja.html)

出典：DailyMedの米国添付文書（Blincyto、Lunsumio、Columvi、Epkinly、Tecvayli、Elrexfio、Lynozyfic、Talvey、Imdelltra）。

## 参考文献

- [FDA. Lunsumio, US prescribing information, sections 2 and 12 (2026).](https://www.accessdata.fda.gov/drugsatfda_docs/label/2026/761263s010lbl.pdf)
- [FDA. Tecvayli, US prescribing information (2026).](https://www.accessdata.fda.gov/drugsatfda_docs/label/2026/761291s019lbl.pdf)
- [DailyMed. US prescribing information by product.](https://dailymed.nlm.nih.gov/dailymed/)

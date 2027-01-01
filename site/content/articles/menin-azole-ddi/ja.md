## 要旨 {#article-abstract}

アゾール系薬併用時の曝露倍率を別のメニン阻害薬にも適用できるか、米国の添付文書、FDA審査資料、ziftomenibのPBPK原著を照合した。数値には添付文書の集計値、モデルの校正に使った群間比、条件付き予測が混在した。公表7条件のうちAUCと\(C_{\max}\)が0.80–1.25を同時に満たすものはなかったが、許容幅を広げると結果は変わった。既存薬の2倍という値を使うと、AUCは過小に、\(C_{\max}\)は過大に見積もられた、縮約式ではAUCだけから吸収・残存活性・代謝寄与を分離できなかった。クラス共通倍率や独立した臨床予測の検証を支持する結果ではない。

## 背景と目的 {#article-introduction}

メニン阻害薬のrevumenibとziftomenibは、どちらもCYP3Aによる代謝を受ける。では、新しいメニン阻害薬の開発で、既存薬のアゾール系薬併用時の曝露倍率をそのまま使えるだろうか。

公開資料を読むだけでも、注意すべき点がある。revumenibのラベルにはCYP3Aを強く阻害するアゾール系薬との併用でAUCと\(C_{\max}\)が約2倍になると書かれている。一方、ziftomenibでは強阻害剤によるAUCの増加は「最大3倍」、\(C_{\max}\)は「最大2倍」という推定表現である。臨床データに基づくラベル記述と推定上限を、同じ種類の数値として比べることはできない。[REVUFORJ prescribing information §12.3](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=6eb3cdbc-0e74-477d-82d6-3bb172d3f63f&version=5) ([1](#ref-1))、[KOMZIFTI prescribing information §12.3](https://www.accessdata.fda.gov/drugsatfda_docs/label/2025/220305s000lbl.pdf) ([2](#ref-2))

本解析の結論は、**今回の公開資料だけでは、メニン阻害薬に共通の曝露倍率をアゾール系薬の併用時に適用できる根拠はない**、というものになった。理由は単に数字が違うことではない。ラベルのPK表にはモデル由来の値が含まれ、原著の「検証済み」という評価とFDAの用途別評価も同じではなかった。どの情報が独立した検証に使えるのか、AUCへの適合が\(C_{\max}\)まで説明するのかを分けて調べた。

## 対象と確認方法 {#_1}

QOIは「既存薬のアゾール系薬との併用データを別薬に移すと、薬剤固有の公開情報との整合性がどこで失われるか」である。COUは公開資料に基づく情報の整合性と不足の検討とした。患者の用量変更や臨床試験の用量決定には使わない。

この解析は個体濃度時系列からのNLME推定でも、Simcypの全身PBPKモデルの再実装でもない。公表された集約PK・PBPK結果を入力とする、情報の監査と縮約モデルの解析である。入手していない患者背景を仮想患者で補って、実測データの検証と呼ぶことはしなかった。

## 資料の比較と計算 {#article-results}

### 公表数値の来歴と用途 {#_2}

FDA/NIHラベル、両薬のFDA審査資料、2026年のziftomenib PBPK論文を確認した。資料の版、投与条件、初回か定常状態か、観測値かモデル由来かを入力CSVに残した。

**表1　公表情報の来歴と比較上の制限**

| Information | Type of quantity | Comparison limitation |
| --- | --- | --- |
| Revumenib, approximately twofold with azoles | Label Clinical Studies summary | Not a universal constant for every azole and condition |
| Revumenib label PK table | Aggregate 160 mg BID with inhibitor and 270 mg BID without | Doses and patient groups differ |
| Ziftomenib label PK table | PopPK-derived summaries at 600 mg QD, C2D1 | Not independent observational validation |
| FDA ziftomenib Table 66 | Predictions under conservative fm assumptions | Not a patient-validated true value |
| [Original Tables 2 and 3](https://doi.org/10.1002/psp4.70327) ([3](#ref-3)) | Sensitivity to calibration-group ratios and conditional PBPK predictions | Separate first dose from Day 29 and calibration from prediction |

例えばrevumenibのラベル行の用量で補正していないAUC比は1.74だが、用量を補正すると2.94になる。ziftomenibの添付文書の該当する行から求めたAUC比は2.39である。いずれも今回の計算結果だが、同一患者・同じ投与条件でアゾール系薬の併用の有無だけを変えたDDI比ではない。用量補正は群間の患者背景や投与履歴の違いを消さない。[REVUFORJ Table9](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=6eb3cdbc-0e74-477d-82d6-3bb172d3f63f&version=5) ([1](#ref-1))、[FDA ziftomenib review p133](https://www.accessdata.fda.gov/drugsatfda_docs/nda/2025/220305Orig1s000MultidisciplineR.pdf) ([4](#ref-4))

### AUCと\(C_{\max}\)が同時に整合するか {#auccmax}

Ziftomenibの公表PBPK感度解析には、CYP3A代謝寄与率 $f_m$ を20–80%へ変えた7条件がある。その計算結果と、校正に使った臨床群比との比（S/O）を調べた。本解析では0.80–1.25を整合性スクリーニングとした。これは臨床的許容域や承認基準ではない。

![ZiftomenibのAUCとCmaxの整合性](shared/menin-azole-ddi/figures/joint-endpoint-consistency.png)

**図1。** 公表7条件を線形補間した結果。灰色は今回のスクリーニング範囲。独立検証ではなく、校正に使った群比への整合性である。

AUCでは範囲内へ入る $f_m$ があった。しかし\(C_{\max}\)のS/Oは最大でも0.776で、調べられた範囲に**両方が通過する条件はなかった**。これは全範囲の $f_m$ や別のモデル構造が不可能という意味ではない。少なくとも、この一つのパラメータを動かしてAUCに合わせる操作だけでは、初期のピーク濃度まで説明できていない。[原著Table 2](https://doi.org/10.1002/psp4.70327) ([3](#ref-3))

S/Oと予測倍率から元の参照群比を逆算すると、AUCは約2.25–2.27、\(C_{\max}\)は約2.00–2.02となった。この幅は印刷丸めによる整合範囲であり、臨床的な信頼区間ではない。未取得の患者値を復元したわけでもない。

ただし、許容幅を広げれば結果は変わる。最初の解析後に追加した感度計算では、公表7条件のうち、AUCと\(C_{\max}\)がともに許容幅に入る条件数は次のようになった。

**表2　許容幅を変えたときに両指標が整合する条件**

| Simulated/reference tolerance | Published conditions passing both AUC and \(C_{\max}\) |
| --- | ---: |
| 0.80–1.25 | 0/7 |
| 1/1.5–1.5 | 3/7 |
| 0.50–2.00 | 7/7 |

原著もモデル性能の文脈で2倍誤差に言及している。「通過なし」は厳しい基準での結果であり、モデルがあらゆる用途で不十分という証明ではない。一方、広い許容幅を通過したことも、別の阻害条件や新薬への外挿を検証したことにはならない。**用途に必要な精度と、独立した検証データを先に定める必要がある。**

### 倍率借用による指標別の不一致 {#2}

次に、revumenibでのアゾール系薬併用時に報告された約2倍という値を、ziftomenibとイトラコナゾールの併用条件に当てはめた。主参照はFDA Table66、感度参照は[原著Table 3](https://doi.org/10.1002/psp4.70327) ([3](#ref-3))とした。以下はFDAが用いた保守的 $f_m=0.7$ の条件との比較である。

**表3　借用倍率とziftomenibの条件付きベンチマーク**

| Endpoint | Borrowed value | Conditional ziftomenib benchmark | Discrepancy |
| --- | ---: | ---: | ---: |
| AUC ratio | 2.0 | 2.6 | −23.1% |
| \(C_{\max}\) ratio | 2.0 | 1.7 | +17.6% |

計算は $100(R_{borrowed}/R_{benchmark}-1)$。Ziftomenib 600 mg QD、itraconazole 200 mg QDの推定条件に対する不一致であり、患者での予測誤差ではない。[FDA ziftomenib Table66 / printed p. 312](https://www.accessdata.fda.gov/drugsatfda_docs/nda/2025/220305Orig1s000MultidisciplineR.pdf) ([4](#ref-4))

![薬剤間で倍率を借りたときの不一致](shared/menin-azole-ddi/figures/transfer-benchmark-discrepancy.png)

**図2。** $f_m=0.6/0.7$、FDAと原著の別々の条件付きベンチマーク。塗りつぶしはFDA、白抜きは原著。灰色は今回のスクリーニング範囲で、薬剤間の同等性を示さない。

$f_m=0.6$ の条件ではAUCの不一致は小さくなり、\(C_{\max}\)では大きくなった。単一倍率は「安全側」とも一括には言えない。AUCを小さく、\(C_{\max}\)を大きく見積もる場合があるからである。ここから安全性や有効性の順位を決めるには、さらに薬剤固有のE–R情報が必要になる。

### 縮約式における非識別性 {#auc}

次の縮約式を使った。

$$
R_{AUC}=\frac{B}{1-f_m+f_mr}
$$

$B$ は経口バイオアベイラビリティの比、$r$ は残存CYP3A活性、$f_m$ は阻害を受ける経路の寄与である。定常状態で線形PK、他の経路や用量が変わらないという限定したモデルである。肝血流、腸管代謝、輸送、自己阻害を含む全身PBPKの代用ではない。

同じAUC倍率でも、$B$ と $r$ の仮定を変えると適合する $f_m$ は変わる。例えば $R=2.6$、完全阻害 $r=0$ の下では、$B=1$ なら $f_m=0.615$、$B=1.5$ なら $f_m=0.423$ で同じ比を再現する。

![静的モデルで同じAUCを作る異なる機序](shared/menin-azole-ddi/figures/structural-nonidentifiability.png)

**図3。** 仮定した $B,r$ と同じAUC倍率を作る $f_m$。各線は確率分布でも推定の信頼区間でもない。縮約モデル内の非識別性を示す。

これは「PBPKを使っても機序を推定できない」という結論ではない。**AUCという一つの数字だけを見て、阻害の強さ・代謝寄与・吸収変化を一意に割り当てることはできない**という、今回のモデル内の結果である。絶対バイオアベイラビリティ、静脈内投与時のクリアランス、mass balance、吸収・輸送の情報があると、許される組合せを狭められる。

## 考察 {#_3}

Ziftomenibの2026年PBPK論文はモデルを検証済みと説明している。一方、FDA審査のPBPK評価では、疎な採血、小さい群、高い変動、併用薬などのため、患者PKによる $f_m$ の検証は不十分と評価されていた。FDAはin vitro、mass balance、絶対バイオアベイラビリティなども使い、保守的条件を検討している。ラベルの記載を支持したことを、すべてのモデル仮定が検証されたことと同一視しない。[原著](https://doi.org/10.1002/psp4.70327) ([3](#ref-3))、[FDA ziftomenib review pp304/311–313](https://www.accessdata.fda.gov/drugsatfda_docs/nda/2025/220305Orig1s000MultidisciplineR.pdf) ([4](#ref-4))

なお、FDA審査は2025年、原著は2026年の公表であり、FDAが後年の論文を否定したという意味ではない。資料ごとの時点と評価用途を区別して読む。

Revumenibにも、親薬の適合から代謝物M1の予測性能を導けない問題がある。M1はQTcに関係し、FDAはcobicistat以外の阻害条件でのモデル性能に懸念を示している。親薬AUCを合わせたからQTリスクまで再現できるとは言えない。[FDA revumenib review pp287–293](https://www.accessdata.fda.gov/drugsatfda_docs/nda/2024/218944Orig1s000MultidisciplineR.pdf) ([5](#ref-5))

### 限界 {#article-limitations}

患者の濃度時系列・共変量・アゾール系薬の濃度を同一患者で照合できるデータは未取得で、NLME/IIV/E–Rを再推定していない。原著補足の直接取得は403だった。モデル条件の差を解消する資料も不足しているため、公開結果の違いを薬剤差の因果推定や独立臨床検証に読み替えない。

ラベルの集約半減期から代表的な1コンパートメントモデルの濃度曲線を作れるかという補助診断はNotebookと補足メモに保存した。本文の主結論はその診断に依存しない。縮約式の非識別性も、既知のモデルの性質を確認する説明用計算であり、新しい薬理学的発見ではない。

## 結論 {#_4}

同じ標的の薬でも、代謝寄与や吸収、実際の併用条件は異なる。今回の資料からクラス共通のAUC倍率は支持できず、AUCへの適合も\(C_{\max}\)や未使用の阻害条件の再現を保証しなかった。

倍率を借りること自体が常に誤りなのではない。今回の縮約式では、同じ倍率を異なる機序が作れ、その機序が変わると外挿も変わる。この曖昧さを残したまま、既存薬の値を新薬の安全性予測へ使うことはできない。

## 検算とコードの公開状況 {#_5}

入力CSV、解析関数、図作成コード、実行済Notebookを制作フォルダに保存した。単位換算、式の逆算、数値積分によるピーク濃度の上限、丸め幅、境界値の10検査を通した。解析は決定的なグリッド計算で乱数を使わない。

### 配布関数 {#_7}

[解析関数と単体検査のZIP](shared/menin-azole-ddi/menin-azole-ddi-functions.zip)を配布する。原データや解析全体の再実行資料は含まない。検査に使う構成例を、臨床データの検証とは扱わない。

## 参照 {#_6}

1. <span id="ref-1"></span>*REVUFORJ (revumenib)* [Package insert]. (2026, February). DailyMed. [https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=6eb3cdbc-0e74-477d-82d6-3bb172d3f63f&version=5](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=6eb3cdbc-0e74-477d-82d6-3bb172d3f63f&version=5) [Version 5.]
2. <span id="ref-2"></span>US Food and Drug Administration. (2025, November). *KOMZIFTI (ziftomenib): US prescribing information* [Package insert]. [https://www.accessdata.fda.gov/drugsatfda_docs/label/2025/220305s000lbl.pdf](https://www.accessdata.fda.gov/drugsatfda_docs/label/2025/220305s000lbl.pdf)
3. <span id="ref-3"></span>Templeton, I. E., Litou, C., Jones, H. M., Ahsan, J. M., Tabachri, M., Leoni, M., & Mitra, A. (2026). A practical alternative to refine the estimate of fmCYP3A4 and evaluate drug–drug interaction potential for ziftomenib using PBPK modeling to inform labeling. *CPT: Pharmacometrics & Systems Pharmacology*, *15*(9), Article e70327. [https://doi.org/10.1002/psp4.70327](https://doi.org/10.1002/psp4.70327)
4. <span id="ref-4"></span>US Food and Drug Administration. (2025). *KOMZIFTI: NDA 220305 multidisciplinary review*. [https://www.accessdata.fda.gov/drugsatfda_docs/nda/2025/220305Orig1s000MultidisciplineR.pdf](https://www.accessdata.fda.gov/drugsatfda_docs/nda/2025/220305Orig1s000MultidisciplineR.pdf) [Assessment report.]
5. <span id="ref-5"></span>US Food and Drug Administration. (2024). *REVUFORJ: NDA 218944 multidisciplinary review*. [https://www.accessdata.fda.gov/drugsatfda_docs/nda/2024/218944Orig1s000MultidisciplineR.pdf](https://www.accessdata.fda.gov/drugsatfda_docs/nda/2024/218944Orig1s000MultidisciplineR.pdf) [Assessment report.]

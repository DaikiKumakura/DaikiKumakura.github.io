資料の確認日：2026年10月14日。FURVENTについて公表されているのは、企業のトップライン発表と試験登録情報だけであり、論文・学会発表の全データではない。報告値、報告値から近似計算した値、本記事の解釈を区別して書く。

2026年10月6日、EGFR exon 20挿入変異を持つ非小細胞肺がんの一次治療で、firmonertinibの第3相試験FURVENTが主要評価項目を達成しなかったと発表された ([1](#ref-1))。 この試験は、firmonertinib 240 mg、160 mg、化学療法の3群比較である。X上では、FDAの用量最適化の方針（Project Optimus）に沿って低用量群を加えたことで高用量群の例数が減り、検出力が足りなくなったのではないか、という指摘も見られた。

公開値から、イベント数と固定登録数の下での検出力の差を近似した。3群化による代償は数値化できるが、それが試験失敗の原因だったかを判定するための設計情報は公表されていない。

## 何が報告されたか {#1}

試験登録情報によれば、FURVENTは非盲検・無作為化の第3相試験で、約375例を1:1:1に割り付ける計画だった。試験は2023年6月に始まった。主要評価項目は、盲検下の中央判定（BICR）による無増悪生存期間（PFS）である ([2](#ref-2))。 企業発表では398例が登録された ([1](#ref-1))。

表1　FURVENTの企業トップライン発表値 ([1](#ref-1))。

| | 240 mg | 160 mg | Chemotherapy |
|---|---|---|---|
| Median PFS, BICR | 11.0 months | 8.4 months | 9.5 months |
| HR vs chemotherapy, BICR (95% CI) | 0.75 (0.55–1.02), \(p = 0.0654\) | 0.91 (0.67–1.25) | — |
| Median PFS, investigator assessment | 11.1 months | 8.3 months | 7.1 months |
| HR vs chemotherapy, investigator assessment | 0.61 (0.46–0.81) | 0.86 (0.65–1.14) | — |
| Confirmed response rate, BICR | 60% | 35% | 33% |
| Grade ≥3 adverse events, any causality | 52% | 53% | 55% |
| Grade ≥3 treatment-related adverse events | 26% | 22% | 40% |

出典は企業発表である ([1](#ref-1))。 全生存期間は未成熟とされ、数値は示されていない。どの比較にどれだけの\(\alpha\)を割り当てたか、事前に想定したハザード比、計画したイベント数は公表されていない。この点は、以下の計算すべてに効く限界である。なお、\(p = 0.0654\)は\(\alpha\)を2つの用量群に分けなくても0.05を超えている。

## 報告値から使われたイベント数を逆算する {#2}

ハザード比の95%信頼区間は、対数スケールで推定値 ± 1.96 × 標準誤差である。240 mg対化学療法の区間0.55–1.02から、対数ハザード比の標準誤差は約0.158となる。\(p\)値0.0654から逆算しても約0.156で、両者はほぼ一致する。

1:1の比較では、対数ハザード比の分散はおよそ \(4/D\)（\(D\) はイベント数）と近似できる（Schoenfeldの近似） ([3](#ref-3))。 ここから、240 mg対化学療法の比較に使われたイベント数は約161と推定される。信頼区間の上下限は小数2桁に丸められているので、その丸めだけで推定は約154〜169の幅を持つ。160 mg対化学療法も約158で、同程度だった。

この規模の比較で、両側有意水準0.05で治療群が優れるという結果になるのは、観測されたハザード比がおよそ0.734を下回るときである。観測値0.75は、そのわずかに外側だった。また、約161イベントで検出力80%を確保できる真のハザード比は約0.64、90%なら約0.60である。

これは企業が公表した数値だけからの近似である。実際の解析が層別ログランク検定とCox回帰で行われていれば、厳密なイベント数とは少しずれる。

## 2群だったら検出力はどれだけ違ったか {#3-2}

同じ398例を240 mgと化学療法の2群だけに割り付けていたとする。患者1人あたりのイベントの起こりやすさと追跡期間が同じなら、比較に使えるイベント数は3群のときの1.5倍、約242になる。

この比較は、**登録数を固定した**場合の話である。多くの第3相試験は、必要なイベント数を先に決め、そこに達するまで登録と追跡を続ける。その設計なら、第2の用量群の代償は検出力ではなく、追加で必要な患者数と時間として現れる。

![240 mg対化学療法の比較の検出力。実際の3群試験と、同じ登録数の仮想2群試験を比べる。](shared/furvent-dose-arm/figures/power.png)

**図1.** 真のハザード比を仮定したときの、240 mg対化学療法の比較の検出力（Schoenfeldの近似、両側検定）。青の実線は実際の3群試験（イベント約161、\(\alpha\) 0.05）、青の破線は\(\alpha\)を2つの用量群に分けた場合（各0.025）、橙は同じ登録数の仮想2群試験（イベント約242、\(\alpha\) 0.05）。点線は検出力80%。縦線はFURVENT（実線）で観測されたハザード比と、参考として別の薬剤の試験WU-KONG28（破線）で観測されたハザード比。試験の実際の多重性の扱いは公表されていない。

表2　固定登録数での近似検出力。実際の\(\alpha\)配分は非公開。

| True HR | Three arms (alpha 0.05) | Three arms (alpha 0.025) | Hypothetical two arms (alpha 0.05) |
|---|---|---|---|
| 0.75 | 45% | 34% | 61% |
| 0.65 | 78% | 69% | 92% |
| 0.60 | 90% | — | 98% |

（出力：`results/summary.json`、`results/power_curves.csv`）

真のハザード比が0.65〜0.75の範囲にあるなら、3群にしたことで検出力は約14〜17ポイント下がる。「第2の用量群が検出力を削った」という指摘は、登録数を固定して考える限り、方向としては正しい。

ただし、観測されたハザード比0.75は真の値ではない。観測値そのものでの検出力は、\(p\)値からほぼ機械的に決まる量であり、それだけでは何も教えない。「真の値が0.75なら2群で成功していた」とも言えない。2群試験でも観測値は真の値の周りでばらつき、成功するかどうかは確率的に決まる。上の表は、事前に検出力を見積もるときの比較として読むべきである。

## 同じ対象の第3相試験と並べる {#4-3}

2026年5月、同じ一次治療のEGFR exon 20挿入変異を対象に、sunvozertinibと化学療法を比べた2群の第3相試験WU-KONG28の結果が報告された ([4](#ref-4))。 324例を1:1に割り付け、BICRによるPFS中央値は10.3か月対7.5か月、ハザード比0.65（95%CI 0.50–0.85）、\(p = 0.0008\)（学会報告・報道の値。論文では\(P < 0.001\)）で、主要評価項目を達成した。

同じ近似で逆算すると、WU-KONG28の比較に使われたイベント数は約218〜242である（信頼区間と\(p\)値で値が少し異なる）。これは、FURVENTの仮想2群試験（約242）とほぼ同じ規模である。

注目したいのは、化学療法群の成績である。

表3　一次治療の試験別PFS中央値。試験間差の調整はしていない。

| Trial | Active-arm median PFS, BICR | Chemotherapy median PFS, BICR |
|---|---|---|
| PAPILLON, amivantamab plus chemotherapy ([5](#ref-5)) | 11.4 months | 6.7 months |
| WU-KONG28, sunvozertinib ([4](#ref-4)) | 10.3 months | 7.5 months |
| EXCLAIM-2, mobocertinib ([6](#ref-6)) | 9.6 months | 9.6 months |
| FURVENT, firmonertinib 240 mg ([1](#ref-1)) | 11.0 months | 9.5 months (7.1 months by investigators) |

FURVENTの240 mg群の中央値は、成功した2試験の実薬群と大きくは違わない。化学療法群のBICRによる中央値は、PAPILLON・WU-KONG28より2〜3か月長いが、EXCLAIM-2（9.6か月）とはほぼ同じである。同じ化学療法でも、試験によって中央値は6.7〜9.6か月と幅がある。EXCLAIM-2は中間解析で無益性の境界を越えて中止された試験であり、化学療法群が長いことだけで失敗が決まるわけではない。

試験の間の比較には限界がある。患者背景、化学療法のレジメン、画像評価の間隔、打ち切りの規則が違えば中央値は変わる。中央値は生存曲線の一点にすぎない。それでも、FURVENTのハザード比がはっきり1を下回らなかった理由の候補として、実薬の効果だけでなく、**中央判定による化学療法群のPFS中央値が比較的長かったこと**も並べて検討する必要がある。その化学療法群の値は、この領域の過去の試験の範囲の上端にある。「効果の想定が楽観的だった」と結論づけるのは、後知恵になりやすい。

## 第2の用量群は何をもたらしたか {#5-2}

用量群を加えることには目的がある。FDAが2024年8月に最終化したガイダンスは、承認申請の前に、最適化した用量を特定することを推奨している（法的拘束力のない推奨である） ([7](#ref-7))。 ただし、FURVENTは2023年6月に始まっており、160 mg群を加えたことがFDAの要請によるものかは、公開資料からは確認できなかった。以下では、動機を問わず、160 mg群が結果として何をもたらしたかを見る。

第1b相のFAVOUR試験では、一次治療で評価されたのは240 mgだけで、確定奏効率は78.6%（28例）だった。既治療例では160 mgと240 mgが評価され、奏効率は38.5%と46.2%（各26例）だった ([8](#ref-8))。 一次治療での160 mgの成績は、FURVENTで初めて無作為化比較の形で得られたことになる。

同じ化学療法群を共有しているので、240 mgと160 mgのハザード比の比は、2つの報告値の比として近似できる。BICRで\(0.75/0.91 \approx 0.82\)、95%CIは約0.60–1.12である（各群のイベントを均等と仮定した近似）。PFSでは、2つの用量の差ははっきりしない。

一方、BICRの確定奏効率は240 mgで60%、160 mgで35%だった。各群を均等（約133例）と仮定すると、差は25ポイント（95%CI 約13–37ポイント）になる。奏効では、240 mgの方が明らかに上回った。

安全性では、Grade 3以上の有害事象（因果関係を問わない）は52%、53%、55%と群間でほぼ同じだった。Grade 3以上で治療関連と判定された有害事象は、240 mg群で26%、160 mg群で22%、化学療法群で40%だったが、非盲検試験では治験医師による関連性の判定に偏りが入りうる。曝露期間も群ごとに違う可能性がある ([1](#ref-1))。 用量間の安全性の差は、このトップラインからは判断しにくい。

つまり、第2の用量群は「一次治療でも低い用量で足りるか」という問いに、「240 mgより奏効率が低い」という結果を返した。その答えの代償として、主要比較の検出力の一部を払った。この取引が見合っていたかは、同じ情報を第3相より前（第2相の無作為化用量比較）で得られたかどうかによる。本記事の資料からは判断できない。

## 中央判定と治験医師判定のずれ {#6}

240 mg対化学療法のハザード比は、BICRで0.75、治験医師判定で0.61だった。比（BICR/治験医師）は約1.23である。160 mgでは0.91と0.86で、比は約1.06だった。

Rocheが支援した49試験のメタ解析では、非盲検試験でのこの比の統合値は1.062（95%CI 1.016–1.110）だった ([9](#ref-9))。 治験医師の判定は平均してやや有利に出る。ただし、この信頼区間は平均の精度を表すもので、個々の試験のばらつきの範囲ではない。同じ論文では、55の比較のうち17で比が1.15を超えていた。1.23は平均より大きいが、個々の試験としては珍しい値ではない。

![報告されたPFSのハザード比と中央値を、中央判定と治験医師判定で比べる。](shared/furvent-dose-arm/figures/assessment.png)

**図2.** 企業発表の報告値。(a) PFSのハザード比と95%信頼区間（対数スケール）。(b) 群ごとのPFS中央値。

中央値を見ると、2つの判定で大きく違うのは化学療法群（9.5か月と7.1か月）だけで、240 mg群と160 mg群はほとんど変わらない（図2b）。しかし、「ずれは化学療法群に集中している」とは言えない。160 mg群も同じ化学療法群を対照にしているのに、160 mgのハザード比は判定によってほとんど変わらないからである。ハザード比は生存曲線全体から決まり、中央値の差だけでずれの大きさは読めない。

ずれの原因として、よく知られた仕組みが一つある。治験医師が増悪と判定すると、その患者は治療を変更し、画像評価が止まることが多い。BICRがその時点で増悪を確認しなければ、BICRの解析ではその患者が打ち切りとして扱われる。これは判定に依存した、情報を伴う打ち切り（informative censoring）であり、BICRの中央値を長く見せうる ([9](#ref-9))。 ほかにも、画像評価の時点の違いや、非盲検下での判定の偏りが考えられる。どれが当てはまるかは、症例ごとの判定の一致率と、打ち切りの理由が公表されるまで分からない。主要評価項目がBICRである以上、試験の結論は変わらない。

## 標準治療の文脈 {#7}

この領域の一次治療は、FURVENTが計画された時期から変わっている。米国では、PAPILLON試験（amivantamab＋化学療法、PFSのハザード比0.40）の結果に基づき、2024年3月にamivantamabと化学療法の併用が一次治療として承認された ([5](#ref-5))。 化学療法単独を対照とする試験の位置づけ自体も、議論の対象になりうる。経口単剤では、sunvozertinib（300 mg）がWU-KONG28で化学療法よりPFSが長かった ([4](#ref-4))。 ただし確認日時点で、sunvozertinibは一次治療としては未承認である（米国の承認は化学療法後の例への加速承認、用量200 mg）。 FURVENTの結果は、こうした治療選択の中で読む必要がある。

## 3群比較で得た情報と検出力の代償 {#8}

報告値から推定した約160イベントの比較では、同じ登録数の仮想2群試験に比べ、真のハザード比0.65〜0.75で検出力が約14〜17ポイント低かった。一方、160 mg群は一次治療での奏効の用量差を示した。主要比較だけに人数を集めた場合には得られない情報である。

160 mg群の追加理由、想定効果、\(\alpha\)配分、計画イベント数が分からない以上、Project Optimusが失敗を招いたとは断定できない。観測HRを真値として2群なら成功したとする反実仮想も成り立たない。化学療法群のBICR成績と判定差の原因も、トップラインだけでは特定できない。

用量最適化のための群を第3相に入れるかどうかは、得られる用量の情報と、主要比較の検出力（あるいは必要な例数と時間）の取引である。図1の計算では、想定した効果の大きさによって、その検出力の代償が変わった。

## データとコードの公開状況 {#_1}

[再実行資料ZIP](shared/furvent-dose-arm/furvent-dose-arm.zip)を展開し、展開先のフォルダで実行する。[計算コード](shared/furvent-dose-arm/furvent_power.py)は、報告値だけを入力として、`results/summary.json`、`results/power_curves.csv`、図1・2を生成する。確認したNumPy・SciPy・Matplotlibの版は`requirements.txt`に固定した。

```sh
python -m pip install -r requirements.txt
python furvent_power.py
```


- 入力は企業のトップライン発表などの公表値だけである。論文や学会で全データが出れば、数値が変わる可能性がある。
- イベント数はSchoenfeldの近似（1:1、比例ハザード）による逆算である。層別解析や中間解析の調整は反映していない。
- 仮想2群試験は、登録数と患者1人あたりのイベントの起こりやすさが同じと仮定した。イベント数を先に決める設計なら、代償は検出力ではなく例数と時間に現れる。
- 240 mgと160 mgの比較、奏効率の差は、各群の例数・イベント数を均等とした近似である。
- 試験の間の比較は、患者背景や評価方法の違いを調整していない。

## 参照 {#article-references}

1. <span id="ref-1"></span>ArriVent BioPharma. (2026, October 6). *ArriVent announces program update from the phase 3 FURVENT trial of firmonertinib in first-line EGFR exon 20 insertion mutant NSCLC* [Press release]. BioSpace. [https://www.biospace.com/press-releases/arrivent-announces-program-update-from-the-phase-3-furvent-trial-of-firmonertinib-in-first-line-egfr-exon-20-insertion-mutant-nsclc](https://www.biospace.com/press-releases/arrivent-announces-program-update-from-the-phase-3-furvent-trial-of-firmonertinib-in-first-line-egfr-exon-20-insertion-mutant-nsclc)
2. <span id="ref-2"></span>ClinicalTrials.gov. (n.d.). *NCT05607550: FURVENT* [Trial registration]. [https://clinicaltrials.gov/study/NCT05607550](https://clinicaltrials.gov/study/NCT05607550) [Accessed 2026 Oct 14.]
3. <span id="ref-3"></span>Schoenfeld, D. A. (1983). Sample-size formula for the proportional-hazards regression model. *Biometrics*, *39*(2), 499. [https://doi.org/10.2307/2531021](https://doi.org/10.2307/2531021)
4. <span id="ref-4"></span>Zhou, C., Greillier, L., Liu, G., John, T., Xing, L., Kowalski, D., Memmott, R. M., Yazici, O., Sun, M., Shu, C. A., Pons-Tostivint, E., Fan, Y., Fernandez-Hinojal, G., Shum, E., Wang, M., Bertolini, F., Camidge, D. R., Zhou, C., Doucet, L., . . . Heymach, J. V. (2026). First-line sunvozertinib in NSCLC with EGFR exon 20 insertion mutations. *New England Journal of Medicine*, *395*(8), 765–775. [https://doi.org/10.1056/NEJMoa2604461](https://doi.org/10.1056/NEJMoa2604461)
5. <span id="ref-5"></span>Zhou, C., Tang, K.-J., Cho, B. C., Liu, B., Paz-Ares, L., Cheng, S., Kitazono, S., Thiagarajan, M., Goldman, J. W., Sabari, J. K., Sanborn, R. E., Mansfield, A. S., Hung, J.-Y., Boyer, M., Popat, S., Mourão Dias, J., Felip, E., Majem, M., Gumus, M., . . . Girard, N. (2023). Amivantamab plus chemotherapy in NSCLC with EGFR exon 20 insertions. *New England Journal of Medicine*, *389*(22), 2039–2051. [https://doi.org/10.1056/NEJMoa2306441](https://doi.org/10.1056/NEJMoa2306441)
6. <span id="ref-6"></span>Jänne, P. A., Wang, B.-C., Cho, B. C., Zhao, J., Li, J., Hochmair, M., Peters, S., Besse, B., Pavlakis, N., Neal, J. W., Kato, T., Wu, Y.-L., Nguyen, D., Lin, J., Lin, J., Vranceanu, F., Szumski, A., Lin, H. M., Fram, R. J., & Mok, T. S. (2025). First-line mobocertinib versus platinum-based chemotherapy in patients with EGFR exon 20 insertion–positive metastatic non–small cell lung cancer in the phase III EXCLAIM-2 trial. *Journal of Clinical Oncology*, *43*(13), 1553–1563. [https://doi.org/10.1200/JCO-24-01269](https://doi.org/10.1200/JCO-24-01269)
7. <span id="ref-7"></span>US Food and Drug Administration. (2024, August). *Optimizing the dosage of human prescription drugs and biological products for the treatment of oncologic diseases* [Final guidance]. [https://www.fda.gov/regulatory-information/search-fda-guidance-documents/optimizing-dosage-human-prescription-drugs-and-biological-products-treatment-oncologic-diseases](https://www.fda.gov/regulatory-information/search-fda-guidance-documents/optimizing-dosage-human-prescription-drugs-and-biological-products-treatment-oncologic-diseases)
8. <span id="ref-8"></span>Allist Pharmaceuticals, & ArriVent BioPharma. (2023, September 10). *Interim results from the phase Ib FAVOUR trial presented at the 2023 World Conference on Lung Cancer* [Sponsor announcement]. [https://www.allist.com.cn/en/newsd/102/1052.html](https://www.allist.com.cn/en/newsd/102/1052.html)
9. <span id="ref-9"></span>Lian, Q., Fredrickson, J., Boudier, K., Rothkegel, C., Hilton, M., Hillebrecht, A., McDonald, A., & Xu, N. (2023). Meta-analysis of 49 roche oncology trials comparing blinded independent central review (BICR) and local evaluation to assess the value of BICR. *The Oncologist*, *29*(8), e1073–e1081. [https://doi.org/10.1093/oncolo/oyad012](https://doi.org/10.1093/oncolo/oyad012)

<span id="_2"></span>

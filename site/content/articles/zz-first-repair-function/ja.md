DNA修復の経路スコアが下がった。ならば、修復の弱点を狙う薬を追加すればよさそうだ。

解析結果を眺めていると、この流れにはつい乗りたくなる。ところが、修復に関わるRNAが減った理由は一つではない。修復する能力が落ちたのか。DNAを複製している細胞が減り、その仕事の需要が小さくなったのか。経路名の付いたスコアだけでは、この二つを区別しにくい。

2026年10月14日に公開されたZZ-FIRST試験は、この問題を患者の腫瘍で考える材料になる。アンドロゲン受容体（AR）経路を抑えたあとの転写変化に、機能マーカーと臨床試験の結果を重ねている ([1](#ref-1)。[Xでの議論](https://x.com/Adam_Weiner535/status/2110731166865363212))。

私はこの研究を、併用薬が効いたかという数字だけで読み終えたくない。薬を足す根拠になりそうな発現変化を、どこまで機能の変化として読めるか。そこを公開データでも確かめる。

## 生検はPARP阻害薬を追加する前に採っている {#parp}

ZZ-FIRSTは、高腫瘍量の転移性ホルモン未治療前立腺がんを対象とした、小規模なランダム化第II相試験である。去勢抵抗性前立腺がんの試験ではない。

54人がenzalutamideとアンドロゲン除去療法（ADT）を開始し、2サイクルの導入後、継続群17人とtalazoparib追加群37人に割り付けられた。治療中の生検は約4週で、talazoparibの投与前に行われている。したがって、この前後の発現差は、PARP阻害薬を加えた効果を見ているのではない。AR経路抑制とADTを受けた腫瘍の変化である。([Original paper, Methods](https://www.nature.com/articles/s41591-026-04671-5))

著者らは空間トランスクリプトームから腫瘍に富む領域を選び、検体ごとに発現を集計した。腫瘍の信号を取り出す工夫はされているが、すべての腫瘍細胞を同じ条件で直接測った値ではない。治療後に腫瘍が減れば、測れる領域や解析に使える検体も変わる。

原著ではAR関連プログラムと増殖関連プログラムが抑制され、相同組換え修復（HRR）の遺伝子集合にも低下が見られた。しかしHRRのスコアは、細胞周期のE2F関連スコアとよく連動していた。著者らは共有遺伝子や細胞周期に関係する成分も分けて調べ、HRR発現低下は主に増殖抑制を反映するという解釈を示している。([Original paper, Fig. 4 / Extended Data Fig. 7](https://www.nature.com/articles/s41591-026-04671-5))

## 経路の名前を細胞の能力に置き換えない {#_1}

相同組換えは、細胞周期のS期やG2期と深く結び付いている。治療で増殖中の細胞が減れば、その時期に使われる修復遺伝子の発現も下がりうる。

ここには、少なくとも三つの違う測定対象がある。

表1. 転写・増殖・修復機能の測定対象。

| Measurement | What it describes | What it does not establish alone |
| --- | --- | --- |
| HRR-related RNA | State of a repair-associated transcriptional program | Capacity to repair damage when required |
| Proliferation and cell-cycle markers | Changes in proliferating cells or their programs | Direct suppression of HRR |
| Functional markers such as RAD51 | Formation of repair responses in evaluable cells | Patient benefit from adding a PARP inhibitor |

「経路スコアが低い」は便利な要約だが、作用機序をひと言で確定するラベルではない。遺伝子集合が重なっていれば同じRNAを二度数えるし、集合を分けても、同じ細胞状態で一緒に動くことがある。共有遺伝子を除くだけで、この問題が全部消えるわけでもない。

## 公開発現データを患者内の変化として読む {#_2}

ここからは私の追加解析である。公開発現データ ([2](#ref-2))の内容と対応関係を確認し、治療前後のある患者を対象にした。原著のssGSEAやGSEAをそのまま再現する解析ではない。

公開行列は、著者が正規化とバッチ補正を行ったlogCPM値で、34検体を含んでいた。検体名の似た部分で前後を結ぶと患者を取り違えるため、対応はメタデータのSubject_IDで確認した。完全な前後ペアは12人、24検体だった。この部分集団が全54人を代表するとは限らない。

ここでは計算を追いやすい独自の小パネルを使う。修復関連としてRAD51、BRCA1、BRCA2、PALB2、RAD54L、RAD51AP1、細胞周期関連としてPCNA、MCM2、MCM4、CDC6、CCNB1、CDK1を計算前に選んだ。修復側は相同組換えに関わる因子、細胞周期側は複製や周期進行に関わる因子から選んだ、網羅性のない小パネルである。共有遺伝子はない。ただし機能的に独立な集合ではなく、修復側の遺伝子も細胞周期に応じて変わりうる。

各遺伝子のlogCPMを24検体全体の平均と標本標準偏差で標準化し、パネル内で平均した。

$$
z_{gi}=\frac{x_{gi}-\bar{x}_g}{s_g},\qquad
S_i=\frac{1}{6}\sum_{g\in\mathrm{panel}}z_{gi}
$$

全ペアで同じ基準を使い、各患者の治療後から治療前を引いた。単位は「遺伝子ごとに標準化した発現の平均」であって、スコア自身の標準偏差でも修復活性の単位でもない。この全24検体による標準化を、将来の患者での予測性能評価として扱うこともない。

![12人の修復関連・細胞周期関連小パネルの治療前後変化](shared/zz-first-repair-function/figures/paired-panel-trajectories.png)

*図1：公開logCPMから筆者が計算。線は同じ患者の検体を結ぶ。独自の記述スコアであり、原著のKEGG HR、E2F、ssGSEAや、臨床用HRD検査を再現したものではない。*

表2. 12人の対応ペアによる独自小パネルの記述集計。

| Summary | Repair-related panel | Cell-cycle-related panel |
| --- | ---: | ---: |
| Mean within-participant change | −0.548 | −0.807 |
| Participants with a decrease | 8/12 | 10/12 |
| Mean-change range leaving out 1 participant at a time | −0.621–−0.469 | −0.922–−0.679 |

両パネルの**患者内変化同士**の相関は\(r = 0.735\)だった。治療前と後をまとめた全検体の相関ではなく、「その患者でどれだけ動いたか」を比較している。全員で両パネルが下がったわけではない。

![患者内の二つのスコア変化の関係](shared/zz-first-repair-function/figures/paired-panel-changes.png)

*図2：筆者の追加解析。前後で生検部位が変わった1人を区別した。相関は因果の向きや修復機能を表すものではない。*

1人は前立腺からリンパ節へ生検部位が変わっていた。この1人を除くと、修復パネルの平均変化は−0.489、細胞周期パネルは−0.685、変化同士の\(r\)は0.689だった。患者を1人ずつ除くと\(r\)は0.653〜0.832、片方のパネルから遺伝子を一つずつ除くと0.609〜0.780の範囲で、平均変化は両パネルとも負のままだった。標準化の基準は最初の24検体から変えていない。これらの範囲は信頼区間ではない。

この小計算から言えるのは、重複しない独自パネルでも、修復関連と細胞周期関連の転写変化が連動して見える、というところまでだ。共有遺伝子を二度数えたことだけでは説明が終わらない。一方、変化の何割が増殖停止で説明されるかは推定していない。

原著も細胞周期との連動や共有遺伝子の感度分析を実施している。この追加解析は新しい機序の発見ではなく、別定義の小パネルと対応ペアで解釈に必要な関係を確かめたものだ。正規化・バッチ補正・腫瘍領域の選別は著者の処理結果を使い、その工程からやり直してはいない。

## RAD51を測れる細胞も治療で減る {#rad51}

原著はRNAだけで話を止めず、RAD51の核内フォーカスとDNA損傷マーカーγH2AXを免疫蛍光で調べている。RAD51の評価では、geminin陽性の腫瘍細胞を分母に使う。増殖していない細胞まで混ぜた全細胞平均とは、問いが違う。

評価にはgeminin陽性細胞が30個以上あり、さらにgeminin陽性腫瘍細胞のうちγH2AX陽性が25%を超えるなどの条件がある。修復応答を見るのに必要な細胞状態と損傷があるかを確認してから測る、という設計だ。([Original paper, functional-immunofluorescence Methods](https://www.nature.com/articles/s41591-026-04671-5))

ところが、AR経路を抑えると増殖細胞そのものが減る。ZZ-FIRSTでRAD51を評価できたのは治療前17検体、治療中4検体だった。これは21人の対応ペアではない。著者らは別のADT試験の検体でも検討し、明確なRAD51フォーカスの減少を検出しなかったと報告している。

私はこれを「修復機能が完全に保たれると証明された」とは読まない。治療後の評価可能検体が少なく、よく反応した腫瘍ほど解析から外れやすい可能性もある。それでも、RNAの低下から機能不全へ直結させず、増殖状態を考慮した別の測定で確かめた点は大事だ。

## 薬を足す判断には群間の利益が要る {#_3}

臨床結果も、比較する相手をそろえて読む必要がある。無作為化から12か月のPSAが0.2 ng/mL未満と確認された患者の割合は、talazoparib追加群27/37、対照群11/17だった。原著は主要評価を達成したと報告しているが、その主たる検定は追加群の反応率に対する事前設定の閾値検定であり、群間の優越性検定ではない。群間の探索的Fisher検定は\(p = 0.54\)だった。([Original paper, Results / Statistical analysis](https://www.nature.com/articles/s41591-026-04671-5))

表3. ZZ-FIRSTの主要反応と重度有害事象の群別集計。

| Outcome | Talazoparib addition | Control |
| --- | ---: | ---: |
| PSA response at 12 months | 27/37 (73.0%) | 11/17 (64.7%) |
| Grade 3 or higher treatment-emergent adverse events | 25/37 (67.6%) | 6/17 (35.3%) |

追加群ではGrade 3以上の貧血が15/37に生じ、減量や中断も多かった。画像上の無増悪生存期間の群間ハザード比は0.64、95%信頼区間は0.28–1.42と幅がある。併用群の長期経過では致死的AMLが2人に報告され、背景のゲノム素因が確認されている。ただし、この人数から一般的な発生率を推定することはできない。

小規模試験で明確な追加利益が示されなかったことは、両群が同等という証明でも、すべての患者で併用が無効という結論でもない。

転写スコアの低下と反応期間の関係が両群に見られるなら、AR経路抑制への反応を捉えている可能性がある。「この患者はよく反応しそうだ」という予後的な関連と、「この患者にはPARP阻害薬を足すと特に利益が増える」という治療選択の指標は、異なる評価対象であり、この試験で同じ意味には扱えない。

この試験の対象は、HRR遺伝子変異で選別していない集団である。分子選択した集団の他試験や別の病期へ、ここでの結果をそのまま広げることはできない。

## 修復の低下と増殖停止は独立とは限らない {#_4}

今回、修復関連スコアと細胞周期関連スコアは患者内で連動していた。ただし、細胞周期を回帰式で調整して信号が消えても、交絡だけだったとは判断できない。細胞周期自体が治療の下流にあり得るからだ。

増殖が止まって修復の需要が減った腫瘍と、増殖しているのに修復応答を作れない腫瘍は、生物学的に異なる。経路スコアの低下だけでは両者を分離できず、PARP阻害薬の追加利益も決まらない。経路名から薬の追加へ進む間に、この区別が残っている。

## データとコードの公開状況 {#_5}

[追加解析のコード・入力・結果・図をまとめたZIP](shared/zz-first-repair-function/zz-first-repair-function.zip)を用意した。原著の図や実装は同梱していない。対象データ、スコアの定義、除外、対応関係、限界は同梱のREPRODUCE.mdに記録している。

```sh
python -m pip install -r requirements.txt
python analysis.py
python -m unittest test_analysis.py
python plot.py
```

資料確認日は2026年10月18日。公開発現行列は原著に付随するZenodoのデータを用いた。

## 参照 {#references}

<span id="ref-1"></span>
1. Zacchi, F., Castro, E., Imbach, K., Rodriguez-Vida, A., Simonetti, S., Mellado, B., Mir Arnau, G., Aguilar, D., Castellano, D., Climent, M. A., Ramos, M. J., Borque-Fernando, A., Guerrero, J. A., Gonzalez-Alonso, P., Perez-Escuredo, J., Izquierdo, V., Saez, M. I., Domenech, H., Arce-Gallego, S., . . . Mateo, J. (2026). Talazoparib plus enzalutamide in high-volume metastatic hormone-naive prostate cancer: A randomized phase 2 trial. *Nature Medicine*, *32*(11), 4079–4090. [https://doi.org/10.1038/s41591-026-04671-5](https://doi.org/10.1038/s41591-026-04671-5)

<span id="ref-2"></span>
2. Zacchi, F., Imbach, K., Aguilar, D., Mir Arnau, G., & Mateo, J. (2026). *Talazoparib plus enzalutamide in high-volume metastatic hormone-naïve prostate cancer (ZZ-FIRST): A randomized phase 2 clinical trial* [Data set]. Zenodo. [https://doi.org/10.5281/zenodo.21218835](https://doi.org/10.5281/zenodo.21218835)

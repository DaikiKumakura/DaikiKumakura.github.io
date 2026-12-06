FDAが2026年11月に承認したneladalkibとcemdisiranでは、有効性の根拠が異なる。添付文書の適応、有効性集団、評価項目を照合すると、同じ「承認」でも臨床試験から答えられる問いが異なることが見える。

## Neladalkibは単群試験の腫瘍奏効が根拠

Neladalkibの米国適応は、切除不能な局所進行または転移の段階で、アレクチニブのみをALKチロシンキナーゼ阻害薬として投与されたか、同阻害薬を2剤以上かつ白金製剤を含む化学療法を受けた成人のALK陽性局所進行・転移性非小細胞肺がんである。迅速承認の根拠は、単群試験ALKOVE-1の腫瘍奏効率と奏効期間だった。盲検下独立中央判定による確定奏効率は前者の67人で49%（95%信頼区間37–62%）、後者の155人で32%（24–40%）だった ([1](#ref-1), [Table 5](https://www.accessdata.fda.gov/drugsatfda_docs/label/2026/220936s000lbl.pdf#page=12))。

表示値の差は17パーセントポイントになる。二つの集団は前治療歴で区分されており、無作為に割り付けられた群ではない。したがって17ポイントは群の記述差であり、前治療の因果効果を表さない。また、この単群試験に同時対照はない。FDAは臨床的利益の検証を目的とする、一次治療での確認試験を求めている。迅速承認を支えた集団と確認試験の集団は治療ラインが異なる ([2](#ref-2))。

## Cemdisiranは無作為化試験の群間差が根拠

Cemdisiranの米国適応は抗アセチルコリン受容体抗体陽性の全身型重症筋無力症の成人である。添付文書のStudy 1は無作為化二重盲検プラセボ対照試験で、試験全体で284人が無作為化され、主要有効性解析の123人は実薬64人とプラセボ59人だった。主要評価項目は24週時点の重症筋無力症日常生活動作尺度（MG-ADL、0–24点、高いほど障害が大きい）のベースラインからの変化の群間差だった。最小二乗平均の変化は実薬−4.5点、プラセボ−2.2点、添付文書の群間差は−2.3点（95%信頼区間−3.6〜−1.0点）だった。差は試験内の対照と比べた24週時点の効果に対応する ([3](#ref-3), [Table 2](https://www.accessdata.fda.gov/drugsatfda_docs/label/2026/221251Orig1s000lbl.pdf#page=13))。

49%と−2.3点を比較する前に、何を数えたかを読む。49%は定義された集団内で奏効した割合であり、−2.3点は無作為化試験の群間差である。この二つの数字だけでは、疾患をまたぐ治療の優劣や長期転帰は評価できない。

## データとコードの公開状況

[再計算用ZIP](shared/fda-approval-evidence-comparison/companion.zip)を展開し、`python analysis.py` を実行する。添付文書の表示値を使った差の計算であり、症例データを用いた再解析は行っていない。

## 参照

1. <a id="ref-1"></a> US Food and Drug Administration. (2026). *NELKARMI prescribing information* [Package insert]. [https://www.accessdata.fda.gov/drugsatfda_docs/label/2026/220936s000lbl.pdf#page=12](https://www.accessdata.fda.gov/drugsatfda_docs/label/2026/220936s000lbl.pdf#page=12) [Table 5.]
2. <a id="ref-2"></a> US Food and Drug Administration. (2026). *NELKARMI accelerated approval letter, NDA 220936*. [https://www.accessdata.fda.gov/drugsatfda_docs/appletter/2026/220936Orig1s000ltr.pdf](https://www.accessdata.fda.gov/drugsatfda_docs/appletter/2026/220936Orig1s000ltr.pdf)
3. <a id="ref-3"></a> US Food and Drug Administration. (2026). *LIVSAYIS prescribing information* [Package insert]. [https://www.accessdata.fda.gov/drugsatfda_docs/label/2026/221251Orig1s000lbl.pdf#page=13](https://www.accessdata.fda.gov/drugsatfda_docs/label/2026/221251Orig1s000lbl.pdf#page=13) [Table 2.]

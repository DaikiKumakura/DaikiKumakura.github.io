## 背景と目的 {#article-introduction}

文献・表示情報の確認日：2026年10月12日。

オラパリブはPARP阻害薬で、CYP3A阻害薬との併用によって曝露が増える。一時的な併用を考えると、「併用中に何mgへ減らすか」に加えて、「併用薬をやめた後、いつ元へ戻すか」という問題がある。

公開PBPK論文を調べ、開始・終了の過渡期を計算できるか確認した。しかし、確認できた資料だけでは原著と同じ実行モデルを再構築できず、中止後の経過を独立に検証することもできなかった。そこで本記事では、**併用時のAUC倍率という一つの値から、何を決められないのか**を小さな計算で確かめる。

以下の曲線はオラパリブ患者の予測ではない。公開値を大きさの基準に使った、識別可能性の数式例である。日別AUC、血中濃度、有効性、安全性、元の用量に戻す最適な時期は算出していない。

## 添付文書に記載された併用時の用量 {#_1}

米国の錠剤製品情報では、強い・中程度のCYP3A阻害薬との併用を避けることが基本である。避けられない場合は、強い阻害薬では100 mgを1日2回、中程度では150 mgを1日2回とし、阻害薬中止後に**阻害薬の消失半減期3～5回分**が経過してから、併用前の用量へ戻すと記載されている ([1](#ref-1))。これは本記事の解析による提案ではなく、製品情報の記述である。日本の治療上の判断は、国内の最新添付文書などによる。

イトラコナゾールの米国カプセル製品情報にある反復投与時の親薬物半減期34～42時間を使うと、単純な時間換算は次のようになる ([2](#ref-2))。

**表1．製品情報の親薬物半減期による単純な時間換算。**

| Number of parent-drug half-lives | Multiplication by 34–42 hours | Days |
| --- | --- | --- |
| 3 | 102–126 hours | 4.25–5.25 days |
| 5 | 170–210 hours | 7.08–8.75 days |

ここで使う半減期は併用薬のものだ。オラパリブ自身の半減期で換算してはいけない。また、表は親薬物の代表範囲を掛けた算数であり、個人の半減期の推定、阻害の消失確認、すべての製剤・投与期間・患者への日数指定ではない。

## 公開PBPK研究が扱ったことと今回の問い {#pbpk}

2019年の研究はSimcypを用い、錠剤・カプセルの製剤差、CYP3A阻害・誘導薬との相互作用などを検討している ([3](#ref-3))。[原論文のTable 2](https://doi.org/10.1002/cpt.1103)では、イトラコナゾール開始96時間後にオラパリブ錠100 mgを単回投与した条件について、観測AUC倍率2.70、観測\(C_{\max}\)倍率1.42、PBPK予測AUC倍率3.55が報告されている。観測値とモデル予測値は別の列である。

これは300 mgを1日2回投与した定常状態の実測倍率ではない。単回投与時の倍率を、反復投与中の任意の日や、中止後へそのまま移すことはできない。原著はオラパリブ自身による可逆的阻害、時間依存的阻害、誘導も扱っている。

2023年にはPK-Simを使う別の研究も公開されている ([4](#ref-4))。2026年のPBPK研究は製剤ブリッジングを扱っている ([5](#ref-5))。新しい論文があることと、阻害薬中止後の予測が検証済みであることは分けて考える必要がある。

**表2．公開資料の範囲と今回の問いへの制約。**

| Material examined | Available information | Missing for this question |
| --- | --- | --- |
| 2019 PBPK study | Input tables, known DDI conditions and results, supplementary material | Complete original executable model and independent post-withdrawal observations |
| 2023 PK-Sim study | Parameters in the text and supplementary PDF | No executable project found at the examined publication location |
| 2026 formulation study | Validation for another use involving formulation differences and variability | Not validation of inhibitor withdrawal |
| Product labels | Approved coadministration and dose-restoration instructions | Individual post-withdrawal profiles or comparisons of alternative restoration conditions |

公開情報が少ないから、単純なCL補正をPBPKと呼び替える、という進め方はしない。**原著PBPKを再現して元の用量に戻す条件を選ぶ解析は、今回の資料では保留**とした。以下は、別の狭い問いに答えるための縮約モデルである。

## 問いと使用範囲 {#qoicou}

**QOI：** 一つの併用時AUC倍率が同じでも、中止後の阻害消失を表す曲線は異なり得るか。元の用量に戻す時点を仮定して比較するとき、追加で何を知る必要があるか。

**COU：** 公開DDI情報を点検し、中止後のモデルを検証するための測定項目・観測期間を整理する研究用の計算。患者の投与変更、臨床試験の用量決定、添付文書の指示と異なる条件で元の用量に戻すことの推奨には使用しない。

患者データを再解析したものでも、新しいPBPKモデルを推定・検証したものでもない。

## 同じ倍率に一致する三つの小さなモデル {#_2}

酵素の回復や代謝物の影響を含めず、まず可逆的阻害だけをモデル化する。阻害がなければ消失能力を1とし、そのうち割合 \(f\) が阻害で低下し、残り \(1-f\) は変わらないとする。

阻害部位の遊離阻害薬濃度と阻害定数の比を \(x=I_u/K_i\) とすると、条件付きの消失能力比と、その逆数は

\[
g=1-f+\frac{f}{1+x},\qquad R=\frac{1}{g}
\]

で表せる。固定した吸収率・線形消失・一定の阻害という条件では、\(R\) は同用量AUC倍率に対応する。ただし時間とともに阻害が変わる場合、\(R(n)\) は**その時点の条件を固定したときの倍率**であり、実際の投与間隔AUCではない。

中止後に \(x\) が指数関数的に減ると仮定する。

\[
n=\frac{t}{H},\qquad x(n)=x_0 2^{-n}
\]

\(H\) はこの数式例で仮定した阻害部位の濃度の半減期である。イトラコナゾール親薬物の終末半減期や、酵素回復の半減期と同一とはしていない。したがって、以後の横軸 \(n\) を実患者の日数に換算しない。

公開観測値2.70を大きさの基準 \(R_0\) とし、三つの \(f\) に対して

\[
s=1-\frac{1}{R_0},\qquad x_0=\frac{s}{f-s}
\]

を選ぶ。これでどれも \(R(0)=2.70\) に一致する。\(f>s\) が必要であり、条件を満たさない組み合わせは作れない。

\(f=0.75,0.85,0.95\) は比較のために置いた値で、オラパリブのCYP3A寄与率を推定したものではない。\(x_0\) も実測濃度・実測Kiから求めた値ではない。**倍率への一致は式による校正であり、モデルの検証ではない。**

## 初期値だけでは中止後の曲線が決まらない {#_3}

**表3．同じ初期倍率に校正した数式例。**

| Assumed f | Calibrated \(x_{0}\) | \(R(0)\) | \(R(3)\) | \(R(5)\) | n until \(R = 1.10\) |
| --- | --- | --- | --- | --- | --- |
| 0.75 | 5.231 | 2.70 | 1.421 | 1.118 | 5.25 |
| 0.85 | 2.857 | 2.70 | 1.288 | 1.075 | 4.58 |
| 0.95 | 1.965 | 2.70 | 1.231 | 1.058 | 4.22 |

![同じ初期倍率に合わせた三つの条件付き曲線](shared/olaparib-ddi-transition/figures/01-matched-anchors.png)

**図1．** 横軸は仮定した半減期の回数、縦軸は条件をその時点で固定した倍率\(R\)。三つの初期倍率と\(x\)の仮定した減衰速度は同じだが、消失能力の分解が異なるため中止後の曲線は一致しない。破線\(R = 1.10\)は計算上の近さを調べる線であり、安全域ではない。図・表は`analysis/run_analysis.py`から生成。

三つとも初期値は一致している。それでも、阻害が薄くなった後の比は異なる。これは「真の寄与率がどれか分かった」という結果ではなく、**一つの倍率だけでは \(f\) と \(x_0\) を別々に決められない**ことを示す反例である。

さらに今回は \(H\) を共通にしている。実際の開始・終了の問題では、阻害薬の濃度推移、代謝物、肝臓と腸管、オラパリブの蓄積なども加わる。この小さな反例で既に一意に決まらない以上、一つの併用時倍率だけから、臨床の過渡期を一意に計算できるとは言えない。

## 元の用量に戻す時点を変えるとき倍率を掛けるだけで十分か {#_4}

次に、単純な式がどこまで言えるかを見る。減量側を100/300、元用量側を300/300と正規化し、仮想的な \(n=0,3,5\) で切り替える。

\[
B(n)=\frac{D(n)}{300}\,R(n)
\]

これは**用量比×倍率という代数的な指標**である。血中濃度でも日別AUCでもない。阻害が変わらない線形・定常条件なら用量比を掛ける考え方は使えるが、中止直後の体内残存量を扱うには吸収・分布・消失を時間積分する必要がある。

![仮想的な切り替え時点別の代数的指標](shared/olaparib-ddi-transition/figures/02-dose-index.png)

**図2．** 減量側から元用量側への切り替えを、仮定した半減期0・3・5回に置いた数式例。縦軸\(B = 1\)は単剤・元用量を正規化した基準で、治療域ではない。切り替え時の跳びは用量を掛け替えた計算上の不連続であり、濃度が瞬時に跳ぶ予測ではない。

初期の\(100/300 \times 2.70\)は0.90になる。しかし「0.90だから曝露はほぼ適切」とは判断できない。2.70は単回投与時の観測に基づく基準であり、今回の仮想条件への臨床的な移行は検証していない。図の上下を、過剰・不足曝露や毒性・薬効の判断へ置き換えることもできない。

早めに元の用量に戻すか、時間を置いてから戻すかを判断するには、中止後の実際の曝露とその臨床的な意味が必要だ。本記事は、この図から最適な切り替えを選ばない。

## 一致させる値と診断上の基準への依存 {#_5}

\(R = 1.10\)へ近づくまでの回数は、初期倍率にも \(f\) にも依存する。

![初期倍率と仮定した寄与割合による診断上の到達時点の違い](shared/olaparib-ddi-transition/figures/03-sensitivity.png)

**図3．** 青は[原論文のTable 2](https://doi.org/10.1002/cpt.1103)の観測値2.70と同表記載の幾何平均AUC倍率の95%信頼区間2.44–2.97を大きさの基準にした数式例。金は同表のPBPK予測3.55を別の基準にした例。曲線間を信頼区間や患者間分布として扱わない。\(R = 1.10\)も臨床で元の用量に戻すための判断基準ではない。

基準を\(R = 1.05\)・1.10・1.25として同じ計算を行い、252条件をCSVに保存した。条件の幅は、選んだ仮定への感度であり、真の回復時期の確率分布ではない。原著の予測値3.55を観測値2.70と混ぜて平均したり、両者の差を中止後の予測誤差として扱ったりもしていない。

この例では、判断基準と機序の両方を指定して初めて「何回分」という値が出る。製品情報の3～5消失半減期という扱いを、図3の計算上の基準線で再検証したことにはならない。

## 考察 {#_6}

今回の反例では、初期のAUC倍率と消失時間を揃えても、中止後の条件付き倍率が一致しなかった。倍率への校正と、過渡期を予測できることは異なる。

イトラコナゾールの機序的PBPK研究には親薬物とヒドロキシ代謝物の区別があるが、今回の\(x\)一つには含まれない ([6](#ref-6))。酵素の生成・分解やオラパリブ自体の蓄積も表しておらず、親薬物濃度の減衰だけで阻害の回復を説明するモデルではない。

半減期3・5回の数式例は、この非一意性を示すためのものだ。製品情報にある元の用量に戻す手順の変更や、臨床の採血日を支持する計算ではない。

## 計算の検証と限界 {#_7}

今回実行したのは、公開PBPK研究と製品情報の監査、および一つの併用時倍率に一致する複数モデルの計算である。指数減衰を独立のODE解と照合し、計算上の基準値に達する時点は独立の数値求根と比較した。初期値、極限、単調性、入力条件、用量比の切り替えを含む6件のテストは成功した。ただし、数値実装の検査は臨床的な検証を代替しない。

**併用時に何倍になるかと、中止後にいつ戻るかは、同じ情報では決まらない。** これは製品情報の元の用量に戻す手順を変更する根拠ではなく、それと異なる候補をモデルで比較する際に必要な情報を整理する結果である。

阻害薬・代謝物とオラパリブの中止後時系列は、この縮約例に含まれていない。元の用量に戻す具体的な条件の比較には、その経過を扱うモデルと独立した観測による検証が必要である。

## データとコードの公開 {#_8}

本文の数式例、図、CSV、コードは独自に作成した。原著の図・補足資料・患者データは配布物に含めていない。

[計算コード・数値表・再実行手順](shared/olaparib-ddi-transition/olaparib-counterexample.zip)

## 参照 {#article-references}

1. <span id="ref-1"></span> AstraZeneca Pharmaceuticals LP. (2025, July). *LYNPARZA (olaparib) tablets* [Package insert]. DailyMed. [https://dailymed.nlm.nih.gov/dailymed/fda/fdaDrugXsl.cfm?setid=741ff3e3-dc1a-45a6-84e5-2481b27131aa&type=display](https://dailymed.nlm.nih.gov/dailymed/fda/fdaDrugXsl.cfm?setid=741ff3e3-dc1a-45a6-84e5-2481b27131aa&type=display) [Section 2.4.]
2. <span id="ref-2"></span> Janssen Pharmaceuticals Inc. (2026, July 13). *SPORANOX (itraconazole) capsules* [Package insert]. DailyMed. [https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=a4d555fa-787c-40fb-bb7d-b0d4f7318fd0&version=31](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=a4d555fa-787c-40fb-bb7d-b0d4f7318fd0&version=31) [Version 31; Pharmacokinetics and Metabolism.]
3. <span id="ref-3"></span>Pilla Reddy, V., Bui, K., Scarfe, G., Zhou, D., & Learoyd, M. (2018). Physiologically based pharmacokinetic modeling for olaparib dosing recommendations: Bridging formulations, drug interactions, and patient populations. *Clinical Pharmacology & Therapeutics*, *105*(1), 229–241. [https://doi.org/10.1002/cpt.1103](https://doi.org/10.1002/cpt.1103)
4. <span id="ref-4"></span>Gao, D., Wang, G., Wu, H., & Ren, J. (2023). Physiologically-based pharmacokinetic modeling for optimal dosage prediction of olaparib when co-administered with CYP3A4 modulators and in patients with hepatic/renal impairment. *Scientific Reports*, *13*(1), Article 16027. [https://doi.org/10.1038/s41598-023-43258-9](https://doi.org/10.1038/s41598-023-43258-9)
5. <span id="ref-5"></span>Dong, J., Moir, A., Pepin, X., Lowe, E., Hopkins, S., Tang, W., & Zhou, D. (2026). Is a clinical trial with a Non‐Bioequivalent batch necessary? The critical role of intrasubject variability in olaparib formulation bridging by PBPK. *Clinical Pharmacology & Therapeutics*, *120*(1), 203–213. [https://doi.org/10.1002/cpt.70284](https://doi.org/10.1002/cpt.70284)
6. <span id="ref-6"></span>Chen, Y., Cabalu, T. D., Callegari, E., Einolf, H., Liu, L., Parrott, N., Peters, S. A., Schuck, E., Sharma, P., Tracey, H., Upreti, V. V., Zheng, M., Zhu, A. Z., & Hall, S. D. (2019). Recommendations for the design of clinical drug–drug interaction studies with itraconazole using a mechanistic Physiologically‐Based pharmacokinetic model. *CPT: Pharmacometrics & Systems Pharmacology*, *8*(9), 685–695. [https://doi.org/10.1002/psp4.12449](https://doi.org/10.1002/psp4.12449)

## 要旨 {#article-abstract}

公表臨床PopPKモデルの固定効果を用い、同じ投与量の30・60・100分点滴を比較した。血漿AUCは一致し、PBMC内dFdCTPのAUC差は点滴速度区分による生成クリアランスの切り替えを反映した。生成クリアランスを固定すると細胞内\(\mathrm{AUC}_{\infty}\)の差は消えた。点滴延長の利益を新しく実証した結果ではなく、PBMC曝露と腫瘍内でのゲムシタビンの活性化、臨床転帰は区別する必要がある。

文献確認日：2026年10月12日。

## 背景と目的 {#article-introduction}

ゲムシタビンは細胞内へ入り、リン酸化されて活性代謝物になる。血漿中の親薬物を多くすることと、細胞内のdFdCTPを多くすることは、同じ操作とは限らない。では、同じ投与量で点滴を延ばす候補を比較するとき、血中PKだけで十分だろうか。

薬理作用にはdFdCDPも関わるが ([1](#ref-1))、今回は公開された臨床モデルで扱えるdFdCTPに範囲を限る。

公開された臨床PopPKモデルの固定効果を使い、30・60・100分の単回点滴を比較した。血漿AUCは同じだった一方、選んだモデルではPBMC内dFdCTPのAUCが変わった。ただし、その差は点滴速度によって生成クリアランスを切り替える式から生じる。**計算された差を、点滴延長の有用性を新しく証明した結果としては扱わない。**

## 方法 {#article-methods}

### 問いと使用範囲 {#_1}

**QOI：** 同じ投与量の点滴条件を、血漿AUC、ピーク、PBMC内dFdCTPで区別できるか。細胞内曝露の差は濃度曲線の形から生じるのか、生成クリアランスの仮定から生じるのか。

**COU：** 点滴条件を研究上比較し、識別に関係する指標と、モデルで選べない点を整理する。患者の治療変更や臨床試験の用量決定には使用しない。

100分点滴は探索的な計算条件であり、推奨ではない。米国製品情報には、60分を超える点滴などによる毒性増加の警告がある ([2](#ref-2))。本解析はそのリスクを計算したり、警告を変更する根拠を示したりしていない。

### 対象とする生体区画 {#pbmc}

今回の実装元はKhatriらの臨床研究である。40人の固形腫瘍患者で血漿ゲムシタビン・dFdUとPBMC内dFdCTPを測定し、PopPKモデルを推定している ([3](#ref-3))。PBMCは末梢血単核細胞であり、腫瘍細胞ではない。

一方、2020年の多階層PBPK研究は膵癌細胞株の代謝情報と生理学的なスケーリングを組み合わせ、腫瘍内の代謝物を扱っている ([4](#ref-4))。これを今回は末梢血単核細胞を対象とするため、その腫瘍モデルは用いなかった。

**表1　計算する区画と解釈の範囲**

| Compartment | Calculated here | Not directly established |
|---|---|---|
| Plasma | Gemcitabine AUC and \(C_{\max}\) | Activation, tumor exposure or efficacy |
| PBMC | Relative dFdCTP exposure under published equations | Tumor dFdCTP or clinical benefit |
| Tumor | Not calculated | PBMC results cannot substitute for tumor values |

### 実装した部分モデル {#_2}

血漿の親薬物を2区画、PBMC内dFdCTPを3区画で記述する部分を独立に実装した。dFdUの枝はこの二つへ戻る項がないため、省いた。全身PBPKや原著NONMEMの全実行設定を再現したものではない。患者別データからの再推定もしていない。

典型条件は体表面積1.76 m²、70歳、原著の参照遺伝子型で固定した。NT5C2はマイナーアレルを持つCCまたはCT、SLC28A3は生成クリアランスへの1.77倍の効果を適用しない参照条件である。投与量は1000 mg/m²、総量1760 mg。各条件とも、投与前の薬物量を0とした単回点滴である。

**表2　代表条件に用いたパラメータ**

| Parameter | Value | Original source |
|---|---|---|
| Plasma total CL, central V, \(Q\), peripheral V | 425 L/h, 114 L, 10.1 L/h, 101 L | [Table 2](https://doi.org/10.1038/bjc.2013.738) |
| PBMC formation CL | 0.061 or 0.118 L/h | [Table 4](https://doi.org/10.1038/bjc.2013.738) |
| PBMC elimination CL, central V | 0.00131 L/h, 0.005 L | Table 4 |
| PBMC peripheral compartment 1 \(Q\), V | 0.206 L/h, 0.0288 L | Table 4 |
| PBMC peripheral compartment 2 \(Q\), V | 0.00126 L/h, 0.0877 L | Table 4 |

血漿中央・末梢の濃度を \(C_c,C_p\)、PBMC側の中央・末梢濃度を \(M_c,M_j\) とすると、薬物量の式は

\[
\frac{dA_c}{dt}=R_{in}-CL\,C_c-Q(C_c-C_p)
\]

\[
\frac{dA_p}{dt}=Q(C_c-C_p)
\]

\[
\frac{dB_c}{dt}=CL_f C_c-CL_e M_c-\sum_{j=1}^{2}Q_j(M_c-M_j)
\]

\[
\frac{dB_j}{dt}=Q_j(M_c-M_j)
\]

である。各濃度は対応する量をVで割る。生成クリアランスは原著の総CLに含まれるため、親薬物からの消失にもう一度加えない。

コード内部の量はゲムシタビン当量mgで揃えた。これは同じモル量を一律にスケールしたもので、dFdCTPそのものの化学的な質量ではない。細胞内の図・表は30分条件との比として示し、患者のPBMC濃度を測定したような絶対値の表示はしない。

## 結果 {#article-results}

### 血漿AUCとピーク {#auc}

**表3　固定効果による同量点滴の比較**

| Infusion duration | Rate mg/m²/min | Plasma \(\mathrm{AUC}_{\infty}\) mg·h/L | Plasma \(C_{\max}\) mg/L | PBMC \(\mathrm{AUC}_{\infty}\) ratio | PBMC \(\mathrm{AUC}_{0\text{–}72}\) ratio | PBMC \(C_{\max}\) ratio |
| --- | --- | --- | --- | --- | --- | --- |
| 30 min | 33.33 | 4.141 | 6.892 | 1.000 | 1.000 | 1.000 |
| 60 min | 16.67 | 4.141 | 3.961 | 1.934 | 1.933 | 1.920 |
| 100 min | 10.00 | 4.141 | 2.429 | 1.934 | 1.930 | 1.892 |

*いずれも今回の固定効果による計算値。細胞内の比は30分条件を1とする。\(\mathrm{AUC}_{\infty}\)は投与開始から完全な消失まで、\(\mathrm{AUC}_{0\text{–}72}\)は点滴開始から共通の72時間。原著の採血時間「点滴終了後72時間」とは同じ窓ではない。*

![同じ投与量で点滴時間を変えた血漿・PBMCの時間推移](shared/gemcitabine-infusion/figures/01-timecourse.png)

**図1。** 左は血漿ゲムシタビン、右はPBMC内dFdCTPを30分条件のピークで正規化した値。左右の時間軸は異なる。右は公表された点滴速度区分を使った結果で、腫瘍内曝露や薬効の予測ではない。

血漿のピークは点滴を長くすると下がる。血漿\(\mathrm{AUC}_{\infty}\)は全条件で同じになる。一定CLの線形モデルで全量が消失するなら、これは

\[
AUC_{plasma,\infty}=\frac{Dose}{CL}
\]

という構造から決まる。点滴時間の違いによるAUC不変を、臨床的な同等性の証明とはしない。今回、原著以外の点滴時間依存の分布変化などは組み込んでいない。

### 細胞内AUC差の発生源 {#auc2}

採用されたモデルではdFdCTP形成は線形であり、点滴速度 \(ROI\) に応じて \(CL_f\) を切り替える。

\[
CL_f=\begin{cases}
0.118 & ROI<25\ \mathrm{mg/m^2/min}\\
0.061 & ROI\geq25\ \mathrm{mg/m^2/min}
\end{cases}
\]

25ちょうどは高速度側に割り当てた。これは実装上の取り決めで、独立に検証された生物学的な境界ではない。原著では複数の区切りを試し、モデル適合の改善が大きい値を選んでいる。飽和形成の代替モデルより、最終的には線形形成モデルが選ばれた ([3](#ref-3))。

全量が消失した後まで式を積分すると、PBMC中央区画では

\[
AUC_{PBMC,\infty}=\frac{CL_f}{CL_e}AUC_{plasma,\infty}
\]

が成り立つ。末梢区画との移動は、全期間での正味の積分では相殺される。したがって、60・100分条件のAUC倍率は、計算前から \(0.118/0.061\) で決まる。

そこで、点滴時間にかかわらず生成クリアランスを0.061 L/hに固定する対照シナリオも計算した。

![生成クリアランスを変える場合と固定する場合のPBMC内AUC比較](shared/gemcitabine-infusion/figures/02-formation-comparison.png)

**図2。** 青は公表された速度区分、金は生成クリアランスを固定した対照。両者とも血漿AUCは同じ。対照は臨床的に検証された代替モデルではなく、差の発生源を確認するための仮定変更である。

生成クリアランスを固定すると、細胞内\(\mathrm{AUC}_{\infty}\)も同じになった。つまり、この実装から得られたAUCの増加は、輸送やリン酸化を連続的に計算して発見したものではなく、**点滴速度に関連づけられた生成クリアランスの差を反映したもの**である。観測研究の関連を、点滴時間だけの因果効果として扱えない。

また、このモデルでは60分から100分へ延ばしても同じ速度区分にあるため、\(\mathrm{AUC}_{\infty}\)は増えない。ピークや有限時間のAUCは多少異なるが、「さらに長くするほど活性化が進む」という結論にはならない。

### 点滴速度の区分境界と観測終了後の曝露 {#_3}

![点滴時間区分とPBMC曝露の外挿への依存](shared/gemcitabine-infusion/figures/03-boundary-and-tail.png)

**図3。** 左は点滴時間を変えたときのAUC倍率。1000 mg/m²では40分が25 mg/m²/minに当たり、モデルの区分が切り替わる。右は30分点滴でPBMC消失CLだけを公表ブートストラップの下限・点推定・上限へ変え、各条件の\(\mathrm{AUC}_{\infty}\)のうち時点までに含まれる割合を示したもの。信頼区間ではない。

40分の前後でAUCが跳ぶことを「最適時間の発見」と解釈してはいけない。その跳びは、与えた区分式の特徴である。境界をわずかにまたぐ前後で実際に形成が急変するかは、このモデルの計算だけでは分からない。

30分条件では、点滴開始24時間までのPBMC AUCは\(\mathrm{AUC}_{\infty}\)の43.9%、72時間まででは63.5%だった。これは今回のモデルによる積分値であり、患者の実測でその割合を確認した結果ではない。

\(\mathrm{AUC}_{\infty}\)の一部は、観測窓の後の経過をモデルで補った値になる。比較研究では、短い採血窓で積分した値と、長い尾部を外挿した値を区別する必要がある。後者は消失・分布の仮定へ依存する。

不確実性として、[原著Table 2・4](https://doi.org/10.1038/bjc.2013.738)の周辺ブートストラップ範囲を一つずつ変える54条件も実行した。生成クリアランスの低速度・高速度の上下限を組み合わせると、AUC倍率の最小値と最大値は0.70～5.73となる。しかしこれは**二つの周辺範囲を機械的に組み合わせたシナリオ**であり、倍率の95%信頼区間ではない。元の同時ブートストラップ分布がなければ、その区間は計算できない。独立な仮想患者を作って臨床集団の予測区間とすることも避けた。

### 数値実装の検算 {#_6}

行列指数による解を独立のODEソルバーと照合し、有限期間の積分に残存薬物による積分の残りを加えた値が\(\mathrm{AUC}_{\infty}\)の解析式と一致することを確認した。生成クリアランスの固定、点滴終了の連続性、点滴速度の区分境界、二重計上の防止を含む6件のテストが成功した。本文の数値・図表は`analysis/run_analysis.py`とCSVから生成している。

## 考察 {#_4}

E6201試験では、固定速度投与による生存の改善は事前に設定した有意性基準を満たさず、骨髄抑制は多かった。しかも標準側1000 mg/m²・30分と固定速度側1500 mg/m²・150分は、総用量も異なる ([5](#ref-5))。今回の同用量比較を、その試験の再解析や、点滴時間単独の臨床的検証とは呼べない。

2026年8月のTIGeR-PaCサブ研究も確認した。この研究は局所動脈投与と静脈投与を比べ、血漿ゲムシタビンとdFdUを測定している ([1](#ref-1))。PBMCや腫瘍のdFdCTP測定を、今回の計算へ追加できる資料ではない。投与法の工夫は今も研究されているが、血漿の変化だけから腫瘍内でのゲムシタビンの活性化を判断する問題は残る。

ただし、患者ごとの観測値を用いた再検証ではない。原著の全共変量・個体間変動・残差を再現しておらず、腫瘍内濃度、毒性、生存を計算していない。固定したPBMC中央区画の容積は原著の細胞数・体積の仮定に基づくもので、個人の体積を測定した値ではない。

## 結論 {#_5}

点滴時間を延ばした条件で細胞内曝露が増えたのは、公表モデルの生成クリアランス区分を反映した結果だった。輸送やリン酸化の速度を実測から分離した結果ではない。

さらに、ここで扱った細胞内濃度はPBMCのdFdCTPである。腫瘍内で同じ増加が起こるか、増加が有効性や骨髄抑制をどう変えるかは、この計算からは分からない。血漿AUCが同じでも、細胞内活性化まで同じとは限らず、PBMCの曝露が高い条件をそのまま最良の点滴時間と呼ぶこともできない。

今回の範囲では、血漿AUCだけでは点滴条件を区別できず、細胞内AUCを加えても、その差は活性化のモデル仮定に依存した。ピーク低下と代謝物増加を同じ利点と数えることはできず、安全性と薬効の優劣はこの比較では決まらない。

## データとコードの公開状況 {#_7}

図、数値表、コードは独自に作成した。原著の図、患者データ、補足資料は配布物に含めていない。

[計算コード・数値表・再実行手順](shared/gemcitabine-infusion/gemcitabine-simulation.zip)

## 参照 {#article-references}

1. <span id="ref-1"></span>Novelli, P. M., Zervos, E. E., Zureikat, A. H., Pishvaian, M. J., Meredith, K., Hatoum, H., Nazemzadeh, R., Laroia, S., Kasi, P., Bingham, J., & Agah, R. (2026). Pharmacokinetic and pharmacodynamic sub-study of trans-arterial vs. intravenous gemcitabine in the TIGeR-PaC phase 3 clinical trial. *Cancer Chemotherapy and Pharmacology*, *96*(1), Article 91. [https://doi.org/10.1007/s00280-026-04939-0](https://doi.org/10.1007/s00280-026-04939-0)
2. <span id="ref-2"></span>*Gemcitabine injection, solution* [Package insert]. (2025, September). DailyMed. [https://dailymed.nlm.nih.gov/dailymed/drugInfo.cfm?setid=d80176fe-3e8b-48be-87c2-9c603013b3fa](https://dailymed.nlm.nih.gov/dailymed/drugInfo.cfm?setid=d80176fe-3e8b-48be-87c2-9c603013b3fa) [Section 5.1; cited 2026 Oct 28.]
3. <span id="ref-3"></span>Khatri, A., Williams, B. W., Fisher, J., Brundage, R. C., Gurvich, V. J., Lis, L. G., Skubitz, K. M., Dudek, A. Z., Greeno, E. W., Kratzke, R. A., Lamba, J. K., & Kirstein, M. N. (2013). SLC28A3 genotype and gemcitabine rate of infusion affect dFdCTP metabolite disposition in patients with solid tumours. *British Journal of Cancer*, *110*(2), 304–312. [https://doi.org/10.1038/bjc.2013.738](https://doi.org/10.1038/bjc.2013.738)
4. <span id="ref-4"></span>Garcia‐Cremades, M., Melillo, N., Troconiz, I. F., & Magni, P. (2020). Mechanistic multiscale pharmacokinetic model for the anticancer drug 2’,2’‐difluorodeoxycytidine (gemcitabine) in pancreatic cancer. *Clinical and Translational Science*, *13*(3), 608–617. [https://doi.org/10.1111/cts.12747](https://doi.org/10.1111/cts.12747)
5. <span id="ref-5"></span>Poplin, E., Feng, Y., Berlin, J., Rothenberg, M. L., Hochster, H., Mitchell, E., Alberts, S., O'Dwyer, P., Haller, D., Catalano, P., Cella, D., & Benson, A. B., III. (2009). Phase III, randomized study of gemcitabine and oxaliplatin versus gemcitabine (fixed-dose rate infusion) compared with gemcitabine (30-minute infusion) in patients with pancreatic carcinoma E6201: A trial of the Eastern cooperative oncology group. *Journal of Clinical Oncology*, *27*(23), 3778–3785. [https://doi.org/10.1200/JCO.2008.20.9007](https://doi.org/10.1200/JCO.2008.20.9007)

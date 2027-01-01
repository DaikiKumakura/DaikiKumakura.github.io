<span id="_8"></span>

Zoldonrasib（RMC-9805）は、KRAS G12Dを標的とする経口RAS(ON)阻害剤である。第I相では150–1200 mg QDと300–600 mg BIDが試され、1200 mg QDが第II相の候補用量となった。2026年のAACRでも臨床成績が更新されている ([1](#ref-1))。

1200 mgを一度に投与する代わりに600 mgずつ分ければ、ピークと次回投与前の濃度はどの程度変わるだろうか。公開されているのはQDの平均PK曲線と、同じ日量のQD・BIDでAUCが同程度という記述である。**BIDの実測波形は、この解析に使った資料にはない。**

そこでQDの5用量の平均曲線を数値化して小さなモデルを当てはめ、BIDを予測した。主解析のピーク比は約0.50、投与直前濃度比は約3.4だった。ただし後者はモデルと服薬間隔に強く依存する。どちらも臨床で検証されたBIDの値ではない。

## 問いと用途 {#_1}

QOIは「同じ日量をQDから12時間ごとのBIDへ分割したとき、ピーク、投与直前濃度、24時間AUCはどう変わるか」とした。1200 QD対600 BIDを主比較に、900 QD対450 BID、600 QD対300 BIDも計算する。単位はmgである。

COUは、次の比較PK試験で確かめる条件と測定を絞るための公開集計データ解析である。治療・試験用量の選択、薬効や安全性の優劣、臨床的な同等性を判断するモデルではない。

ここでの\(C_{\mathrm{trough}}\)は**次の投与の直前**の濃度である。吸収ラグがあるため、投与後しばらく下がってから上昇する場合があり、24時間内の厳密な最低濃度とは区別する。

## 使える曲線と使えない情報 {#_2}

PKの入力資料はAACR 2025公開発表資料の8ページである。2026年の新しい臨床成績を、別の時点のPK観測値として混ぜない。([2](#ref-2); [原資料8ページ](https://www.revmed.com/wp-content/uploads/2025/04/AACR-2025-Zoldon-Corporate-Rev.pdf))

表1. 入力資料にある情報と解析での扱い。

| Material | Content | Use |
| --- | --- | --- |
| Cycle 1 Day 15 mean QD curves | 150, 300, 600, 900 and 1200 mg; whole-blood nM; SD error bars | Fit 5 doses × 9 times |
| QD AUC distributions | Boxes and individual points for 600, 900 and 1200 mg | Convert interquartile widths into a conditional variability scale |
| QD–BID AUC comparison | Footnote states comparable exposure at equal daily dose | Qualitative consistency only |
| Mean BID profiles | Not supplied in these materials | No external validation of BID shape |
| PK-group counts and individual series | Not specified in the figure | No estimation of mean sampling error or patient-level NLME |

PDF内の画像を抽出し、軸目盛りで校正した。時間は0.5、1、1.5、2、2.5、4、6、8、24時間。マーカーが重なる点は拡大して読み、不確かな点に印を付けた。投与前0時間は軸と重なり使わず、定常状態として24時間値を投与前値の代わりに用いた。原図との重ね合わせも確認した。読取位置や元図の丸めを、元データと同じ精度とは扱わない。

全血のnMを通して使い、血漿、非結合形、腫瘍内濃度に変換していない。個人別のPKデータを取得した解析ではない。

## モデルと推定 {#_3}

吸収ラグと一次吸収を持つ2コンパートメントモデルを使った。吸収区画、中央区画、末梢区画の薬物量をそれぞれAg、Ac、Apとする。

\[
\dot A_g=-k_a A_g,
\]
\[
\dot A_c=k_a A_g-\frac{CL_*+Q_*}{V_*}A_c+\frac{Q_*}{V_{p*}}A_p,
\qquad
\dot A_p=\frac{Q_*}{V_*}A_c-\frac{Q_*}{V_{p*}}A_p,
\]
\[
C(t)=A_c(t)/V_*.
\]

投与時刻から\(t_{\mathrm{lag}}\)後に、AgへD \(f(D)\)を加える。\(D\)はmg、\(f(600) = 1\)とする。\(f\)は各用量群の**経験的な入力尺度**である。異なる群の背景やクリアランス差も振幅に現れるため、真の吸収率の違いを同定した係数ではない。

分子量を用いず、量をmg、出力をnMで結んでいる。そのためCL*、Q*はmg/(nM·h)、V*、Vp*はmg/nMという換算尺度を含む係数であり、L/hやLの生理学的な\(\mathrm{CL}/F\)・\(V/F\)として読まない。速度比と濃度予測を記述するためのパラメータである。

表2. 共有モデル係数の推定値と換算単位。

| Shared coefficient | Estimate | Unit |
| --- | ---: | --- |
| CL* | 0.11254 | mg/(nM·h) |
| V* | 0.18942 | mg/nM |
| \(Q^*\) | 0.02485 | mg/(nM·h) |
| \(V_p^*\) | 0.13203 | mg/nM |
| \(k_a\) | 0.7680 | /h |
| \(t_{\mathrm{lag}}\) | 0.3137 | h |

QDを15日間重ね合わせ、45点について

\[
\sum_{D,t}\{\log C_{\mathrm{model}}(D,t)-\log\bar C_{\mathrm{obs}}(D,t)\}^2
\]

を最小化した。対数で当てはめても、入力が算術平均である事実は変わらない。この曲線を母集団中央値や典型患者のPKと同定することはできない。SDを独立した平均値の精度重みには使っていない。

表3. 用量別の経験的入力尺度。

| Dose D (mg) | Estimated input scale \(f(D)\) |
| --- | ---: |
| 150 | 0.433 |
| 300 | 1.050 |
| 600 | 1.000 |
| 900 | 1.136 |
| 1200 | 1.042 |

450 mgは300と600 mgの間をlog D・log fで直線補間した。BIDの予測では、同じ1回量ならQDと吸収形状・入力尺度が変わらないと仮定する。

## QDの記述はできるが谷には弱さが残る {#qd}

![QDの公開平均点と当てはめ。黒縁は重なりから手で読んだ点。](shared/zoldonrasib-qd-bid/figures/01-qd-fit.png)

図1：線は集計平均曲線への当てはめ。患者の予測区間を示す図ではない。

対数残差RMSEは0.201。一次吸収を仮定した1コンパートメントモデルより2コンパートメントモデルの当てはまりがよかった。参考の擬似AIC差は43.3だが、時点相関のある集計点の独立誤差を仮定しており、厳密なモデル選択の証拠とは扱わない。

速い相の半減期は約0.90時間、遅い相は約4.76時間だった。ただし\(k_a\)と速い分布速度がほぼ一致し、吸収と分布を区別しにくい。推定係数を薬物固有の機序として解釈しない。150 mgのピーク前の平らな形も十分に表せていない。

1200 mgのモデル\(\mathrm{AUC}_{24}\)は約11,107 nM·h、公開平均点の台形積分は約13,148 nM·hで、モデルは約16%低かった。箱から読んだ中央値約10,846 nM·hに近いが、平均曲線を再現したことにはならない。平均点の積分、個人別AUCの中央値、モデル積分は異なる統計量であり、この差の原因を外れ値や中央値への当てはめだと決めつけない。

900 mg群を全て外し、残りの群から入力尺度を補間する確認も行った。

表4. 推定から除いた900 mg群による点検。

| Metric at 900 mg | From public mean points | Prediction with group omitted | Relative discrepancy |
| --- | ---: | ---: | ---: |
| \(\mathrm{AUC}_{24}\) (nM·h) | 10,182 | 8,182 | −19.6% |
| Maximum of mean curve (nM) | 2,180 | 1,871 | −14.2% |
| 24 h concentration (nM) | 17.77 | 12.89 | −27.5% |

これは未使用用量群の確認であって、BID予測の検証ではない。特に谷側にはずれがあり、8–24時間には中間観測もない。450 mg BIDの補間や投与間隔変更には、この弱さが持ち越される。

## 分割すると基準曲線の山と投与前濃度は変わる {#_4}

![基準モデルのQDとBID。BIDは予測であり観測曲線ではない。](shared/zoldonrasib-qd-bid/figures/02-qd-vs-bid.png)

図2：個人差を加える前のモデル曲線。母集団の典型患者と同定したものではない。

表5. 同日量でのBID/QD曝露比と条件付き残差感度幅。

| Regimen change (mg) | \(C_{\max}\) ratio | \(C_{\mathrm{trough}}\) ratio | \(\mathrm{AUC}_{24}\) ratio |
| --- | ---: | ---: | ---: |
| 1200 QD → 600 BID | 0.496 (0.407–0.596) | 3.417 (1.730–4.650) | 0.960 (0.794–1.155) |
| 900 QD → 450 BID | 0.464 (0.392–0.537) | 3.198 (1.674–4.331) | 0.898 (0.763–1.047) |
| 600 QD → 300 BID | 0.542 (0.449–0.647) | 3.737 (1.926–5.002) | 1.050 (0.871–1.259) |

点は基準モデルのBID/QD比。括弧は残差再標本化1,000回の2.5–97.5パーセンタイルである。**臨床的な95%信頼区間ではない。** 平均曲線の人数・時点相関が不明なまま残差を再標本化しているため、仮定した誤差の下での数値的な感度幅と読む。患者を再抽出したものではなく、読取誤差や構造誤差も十分には含まない。

![同じ日量で分割したときの比と、条件付き残差再標本化の感度幅。](shared/zoldonrasib-qd-bid/figures/03-ratios.png)

図3：線は上記の条件付き感度幅。実際の患者でピークが低下する確率を表さない。

基準モデルでは、1200 mg QDを600 mg BIDにするとピークは約半分、投与前濃度は約3.4倍となる。日量AUC比約0.96は、\(f(600)/f(1200)\)でほぼ決まる。線形収支と入力尺度の帰結であり、臨床的な同等性を示す結果ではない。発表の「AUCが同程度」という脚注とは矛盾しないが、測定値・人数・比較区間がないため、これを検証済みとは呼ばない。

この感度幅に0.8や1.25といった境界を当てはめても、臨床的な同等性・優越性の判定にはならない。点の予測と、測定で検証すべき仮説を分ける。

## 仮想個体と構造の感度 {#_5}

3用量それぞれでAUCの箱ひげ図から対数尺度での四分位範囲を求め、その幅に基づくばらつきを平均し、CL*にだけ\(\log \mathrm{SD} = 0.457\)の変動を仮定した。4,096組に同じ乱数を割り当て、QDとBIDを個体内で比較した。

\[
CL_{*,i}=CL_*\exp(\eta_i),\qquad\eta_i\sim N(0,\sigma^2).
\]

これは個人別データから推定したNLMEでも、実際の母集団の再構成でもない。平均曲線の周囲に変動を追加しても、その集団の平均が元の曲線に保たれるわけではない。したがって絶対濃度のパーセンタイルを臨床集団の予測値として提示せず、条件付きの個体内比を中心に見る。

1200 QD対600 BIDの\(C_{\mathrm{trough}}\)比の5–95パーセンタイルは約2.38–4.29だった。CL*だけが変わる仮定から生じる幅であり、係数の信頼区間ではない。AUC比が全個体でほぼ同じ約0.96なのも、同じ入力尺度と線形収支を使う構造上の帰結である。\(k_a\)にも変動を置く1,024組の感度解析では\(C_{\mathrm{trough}}\)比中央値は約3.5だった。

表6. 1200 QD対600 BIDの構造・読取・服薬間隔感度。

| Setting | \(C_{\max}\) ratio | \(C_{\mathrm{trough}}\) ratio | \(\mathrm{AUC}_{24}\) ratio |
| --- | ---: | ---: | ---: |
| Main analysis | 0.496 | 3.417 | 0.960 |
| Omit overlapping-marker points | 0.424 | 2.857 | 0.821 |
| Set all dose input scales to 1 | 0.517 | 3.559 | 1.000 |
| First-order absorption, 1-compartment | 0.516 | 7.340 | 0.960 |
| BID at 8/16-hour intervals | 0.514 | 2.030 | 0.960 |

8／16時間の行は、二つの次回投与直前濃度の小さい方を使った。全時間の最小値とは区別する。1コンパートメントモデルは当てはまりが悪く、7倍程度の谷の比を同じ重みで信頼しない。試した条件ではピーク低下の方向は共通だったが、BIDの吸収形状自体は未確認であり、方向まで実測で保証されたわけではない。

## BIDの実測波形は検証できていない {#_6}

1200 mg QDの平均曲線を記述できても、600 mg BIDの実測波形は今回の資料にはない。ピーク低下と投与前濃度上昇は、同じ入力・食事・製剤・時間依存PKの仮定を移した予測である。450 mg BIDには未測定1回量の入力補間も加わる。

その変化が忍容性や薬効を改善するかは評価していない。標的占有率や効果閾値を置かず、単剤の集計曲線を併用時の曝露へ移してもいない。BIDの波形が実測と合うことを確認していない段階では、分割の臨床的な利点までは主張できない。

## データとコードの公開状況 {#_7}

読取済みCSV、モデル、再標本化、条件付き仮想個体、図のコードを配布する。PDFや原図画像は再配布しない。読取からやり直す場合だけ公開PDFが必要であり、解析と図の再実行には同梱CSVを使える。

閉形式計算を別実装の微分方程式積分と照合し、AUC収支、補間、合成データから既知の値を復元できるかなども検査した。これらは実装の検査であり、BIDの臨床予測の検証ではない。

入力資料・モデル仮定の確認日は2026年10月23日。

試験登録は [NCT06040541](https://clinicaltrials.gov/study/NCT06040541) ([3](#ref-3)) を参照。公開曲線を数値化した本解析は、登録試験の個人別データ解析ではない。

[解析コード・入力値・集計表・再実行手順](shared/zoldonrasib-qd-bid/zoldonrasib-qd-bid-companion.zip)

## 参照 {#references}

<span id="ref-1"></span>
1. Riess, J., Haura, E. B., Yaeger, R., Johnson, M., Luo, J., Parikh, A. R., Orr, D., Punekar, S. R., Papadopoulos, K., Strickler, J. H., Powderly, J., Wang, J. S., LoRusso, P., Spira, A., Filippou-Frye, M., Patel, H., Lally, S., Yang, M., Hong, D. S., & Arbour, K. C. (2026). Abstract CT021: Preliminary safety and clinical activity of zoldonrasib (RMC-9805), an oral, RAS(ON) G12D-selective, tri-complex inhibitor in patients with previously treated KRAS G12D non-small cell lung cancer (NSCLC). *Cancer Research*, *86*(8_Supplement), CT021–CT021. [https://doi.org/10.1158/1538-7445.AM2026-CT021](https://doi.org/10.1158/1538-7445.AM2026-CT021)

<span id="ref-2"></span>
2. Arbour, K. C., Tanvetyanon, T., Yaeger, R., Parikh, A. R., Oberstein, P., Papadopoulos, K. P., et al. (2025). *Preliminary safety and antitumor activity of zoldonrasib (RMC-9805), an oral, RAS(ON) G12D-selective, tri-complex inhibitor in patients with KRAS G12D non-small cell lung cancer (NSCLC) from a phase 1 study in advanced solid tumors* [Conference presentation]. AACR Annual Meeting 2025. [https://www.revmed.com/wp-content/uploads/2025/04/AACR-2025-Zoldon-Corporate-Rev.pdf](https://www.revmed.com/wp-content/uploads/2025/04/AACR-2025-Zoldon-Corporate-Rev.pdf) [Page 8; data cutoff 2 December 2024.]

<span id="ref-3"></span>
3. ClinicalTrials.gov. (n.d.). *Study of RMC-9805 in participants with KRAS G12D-mutant solid tumors* (NCT06040541). [https://clinicaltrials.gov/study/NCT06040541](https://clinicaltrials.gov/study/NCT06040541)

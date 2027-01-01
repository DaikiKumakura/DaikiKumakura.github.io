<span id="_1"></span>

ダイバラシブ（divarasib）400 mgを200 mgへ下げたときの奏効率は、肺がんと大腸がんで同じように変わるだろうか。第1相の用量群別の奏効と400 mgの薬物動態を組み合わせ、仮想患者4,096人で比較した。個人別の曝露反応解析ではなく、二つの群の集計値に依存する探索的な計算である。

第3相Krascendo 1については、既治療の肺がん338人でソトラシブまたはアダグラシブと比較し、無増悪生存期間と全生存期間の改善が2026年7月に発表されていた。以下は詳細な第3相結果を取り込んだ再評価ではなく、その時点の発表と第1相資料を背景にした用量比較である。2026年11月3日にUCL機関リポジトリの原著本文を読み、薬物動態と奏効率・分母を照合した。奏効人数は、本文の分母と丸められた確認奏効率から逆算した ([1](#ref-1))。

肺がんでは予測奏効率の差（400 mg群から200 mg群を引いた値）の中央値は6パーセントポイントだったが、95%区間は−11〜23ポイントと広い。大腸がんでは差の中央値は24ポイント（3〜43）だった。少数例の非無作為化比較と仮定した低用量の内訳から得た差であり、減量の可否や処方を決める根拠にはならない。

## 何を問うか {#1}

**問い（QOI）**：ダイバラシブの用量を400 mgから200 mgに下げると、奏効率はどれだけ下がると予測されるか。肺がんと大腸がんで違うか。

**使い方（COU）**：用量最適化の試験を設計する前に、公開データでどこまで言えるかを確かめる。承認や処方の判断には使わない。

KRAS G12CはKRASタンパク質の変異で、非小細胞肺がん（NSCLC）と大腸がん（CRC）などで薬剤開発の標的となる。KRAS G12C阻害薬では、用量が繰り返し問題になってきた。ソトラシブは、960 mgと240 mgを比べる試験を求められた（[以前の記事](sotorasib-dose-comparison.html)） ([2](#ref-2))。ダイバラシブは、第1相で50〜400 mgが試され、400 mgが選ばれた。

## 使用したデータ {#2}

表1．入力に用いた公開集計値。

| Item | Value | Source |
|---|---|---|
| Steady-state AUC over 0–24 h at 400 mg | Mean 9,130 ng·h/mL (SD 3,160), 76 patients | Original phase I article, p. 717 |
| Steady-state \(C_{\max}\) at 400 mg | Mean 657 ng/mL (SD 185) | Same |
| Half-life after a single 400-mg dose | 17.6 h (SD 2.7), 4 patients | Same |
| Median time to maximum concentration | 2.0 h | Same |
| Confirmed NSCLC responses | All doses 31/58; 400 mg 22/39; below 400 mg 9/19 | Original phase I article, pp. 714–716; counts inferred from n and rounded confirmed-response percentages |
| Confirmed CRC responses | All doses 16/55; 400 mg 14/39; below 400 mg 2/16 | Original phase I article, pp. 715–716; same inference |
| NSCLC dose counts at long-term follow-up | 400 mg: 44; 200 mg: 10; 100 mg: 5; 50 mg: 6 | PMC12527784, April 2024 cutoff |
| Safety across doses | Nausea 74%, diarrhea 61%, vomiting 58% (mostly grade 1–2); dose reduction 14% | Original phase I article, p. 714 / [Table 2](https://discovery.ucl.ac.uk/id/eprint/10176284/1/nejmoa2303810.pdf#page=5) |

原著のデータ締切は2022年11月21日である。肺がんの投与例は60人だが、確認奏効率の分母はベースラインに測定可能病変がある58人であり、最良総合効果の人数とは区別した。400 mg未満の群の各用量の分母は、今回照合した本文からは確定していない ([1](#ref-1), pp. 712–716)。そこで、長期追跡の肺がんの内訳（50:100:200 mg＝6:5:10）を、肺がんと大腸がんの両方に仮定した。長期追跡はNEJMの報告とデータの時点が違う ([3](#ref-3))。感度分析として、「全員が200 mg」と「全員が50 mg」の場合も計算した。

PKの定常状態の集計は、がん種を横断した評価可能76人で、評価時点は第1サイクル8日目または第2サイクル1日目である。半減期の評価可能例は4人だった。これらは用量別奏効の集団と同じ分母ではない ([1](#ref-1), p. 717)。

## モデル {#3}

モデルは二つの単純な式でできている。

**薬物動態**：経口投与の1コンパートメントモデル（体内を一つの箱とみなし、吸収と消失を一次の速度で表す）。見かけのクリアランスは、400 mgの定常状態のAUCから、\(\mathrm{CL}/F = 400\ \mathrm{mg} \div 9{,}130\ \mathrm{ng\cdot h/mL} = 43.8\ \mathrm{L/h}\)とした。用量に比例すると仮定した（50〜400 mgの比例性は一次資料で確認していない）。個人のAUCは対数正規分布とし、変動係数は35%（AUCの標準偏差÷平均）とした。

半減期と最高濃度到達時間から計算した典型的な\(C_{\max}\)は549 ng/mLで、報告の平均より16%低かった。蓄積の比も、モデルの1.64に対して報告は1.4だった。1区画モデルは濃度推移の形の近似にとどまるが、曝露反応にはAUCだけを使うので、この波形のずれはAUCだけを用いた今回の奏効モデルへは直接入らない。ただし、効果を決める曝露指標がAUCで十分かは検証していない。

**曝露反応**：奏効の確率を、定常状態のAUCのロジスティック関数（確率を0〜1に収めるS字の関数）とした。

$$\mathrm{logit}\,P(\text{奏効})=a+b\,\ln\frac{AUC}{AUC_{\text{ref}}}$$

$AUC_{\text{ref}}$は400 mgの平均AUCである。$b$が傾きで、0なら曝露によらず奏効率は一定である。

**推定**：用量群ごとの奏効率は、その群の仮想患者のAUCのばらつきを含めた確率の平均とした。$a$と$b$は、二つの群（400 mgと400 mg未満）の観測人数に二項分布を当てはめ、その当てはまりの良さ（尤度）から、細かい格子の上で事後分布（データを見た後のパラメータの確からしさ）として求めた。事前分布は平坦とした。データ点が2群、パラメータが2つなので、当てはまりの良さそのものは評価できない。傾き$b$は、実質的に「2群の奏効率の差を、仮定した用量の内訳で書き換えたもの」である。

## 結果 {#4}

![ダイバラシブの曝露反応](shared/divarasib-dose/figures/divarasib_er.png)

**図1.** A：典型的な患者の定常状態の濃度推移（用量比例を仮定）。B：推定した用量と奏効率の関係（実線は事後中央値、帯は95%区間、肺がん58人、大腸がん55人）。丸は400 mgの観測（各39人）、四角は400 mg未満の群の観測（肺がん19人、大腸がん16人）で、仮定した用量の内訳の平均（133 mg）の位置に置いた。四角は複数の用量の混合の値なので、曲線上の一点とは一致しない。

表2．仮定したモデルにおける事後分布の要約。区間は95%信用区間である。

| | NSCLC | CRC |
|---|---|---|
| Slope b (95% interval) | 0.35 (−0.63–1.50) | 2.15 (0.23–7.10) |
| Posterior probability of nonpositive slope | 26% | 0.8% |
| Predicted response at 200 mg | 51% (35–66%) | 13% (3–32%) |
| Predicted response at 300 mg | 54% | 25% |
| Predicted response at 400 mg | 57% (41–72%) | 37% (23–54%) |
| Difference, 400 minus 200 mg | 6 points (−11–23) | 24 points (3–43) |
| Posterior probability of a difference above 10 points | 29% | 88% |

大腸がんの傾きの上限（7.1）は、格子の上端（8）に近く、平坦な事前分布の影響を受けている。

400 mg未満の群の用量の内訳を変えると、結論の強さは動く。肺がんで全員が200 mgだったとすると、差の中央値は11ポイント（−18〜40）、全員が50 mgなら3ポイント（−6〜12）になった。大腸がんでは、どの仮定でも差の中央値は0より大きかった（全員が50 mgなら11ポイント、区間0〜24）。

### 試験で見分けるのに必要な人数 {#_2}

事後中央値の奏効率（肺がん400 mgで57%、200 mgで51%）が真の値だとすると、両側5%、検出力80%で差を示すには、1群あたり約1,200人が要る。200 mgが劣らないこと（非劣性）を10ポイントのマージンで示すにも、真の差を約6ポイントとして、片側2.5%で約2,100人が要る。この仮定では、奏効率の小差を示す試験は大規模になる。忍容性や用量強度を比較する試験の必要人数は、本解析では計算していない。奏効率の必要人数から、安全性を評価する試験の妥当な規模まで決まるわけではない。

## 先行研究との照合 {#5}

- **ソトラシブ**：肺がんで960 mgと240 mgを比べた試験の公開データでは、奏効率の差は＋7.8ポイント（95%区間−4.3〜＋19.8）で不確かだった一方、グレード3以上の治療関連有害事象は960 mgで16ポイント多かった（[以前の記事](sotorasib-dose-comparison.html)）。ダイバラシブの肺がんで曝露反応が平坦に近いことは、同じ種類の薬のこの経験と矛盾しない。ただし、別薬剤の毒性差をダイバラシブの減量効果へ移すことはできない。
- **大腸がん**：KRAS G12C阻害薬の単剤は、大腸がんでは肺がんより効きにくく、EGFR抗体との併用が開発の中心になっている。ダイバラシブもセツキシマブとの併用が試されている。大腸がんの単剤で曝露反応が右上がりに推定されたことは、単剤では標的の抑制が足りず、曝露を上げるほど効く余地がある、という見方と矛盾しない。ただし、低用量群は用量漸増の初期の患者で、患者の背景の違いでも説明できる。

## 群別奏効から分かる範囲 {#6}

言えること：

- 公開された用量群の数字からは、肺がんの用量依存性を明確には推定できない。大腸がんの単剤では依存する可能性があるが、因果的な曝露効果とは区別する。
- 肺がんでは、200 mgと400 mgの奏効率の差を、現実的な規模の試験で見分けることは難しい。

言えないこと：

- **安全性の用量依存性。** 悪心や下痢の率は全用量の合計しか手元になく、用量を下げると毒性がどれだけ減るかは計算できない。用量最適化の判断には、ここが最も重要である。
- **奏効以外の効果。** 無増悪生存期間、奏効の持続、脳転移への効果は扱っていない。
- **患者の選択の違い。** 400 mg未満の群は用量漸増の初期の患者で、400 mgの群と背景が違う可能性がある。曝露反応は、ランダム化された比較ではない。

ダイバラシブの共有結合性KRAS G12C阻害剤としての性質は開発研究に記載されているが、本計算では標的結合や下流応答をモデル化していない ([4](#ref-4))。

## 限界 {#_3}

- 第1相の原著本文で主要PK値・確認奏効率・分母を照合したが、整数の奏効人数は分母と丸めた割合からの逆算である。400 mg未満の群の用量の内訳は仮定であり、補足表や患者個票を再構成したわけではない。
- 薬物動態は用量比例を仮定した。
- データ点が2群しかないので、傾きの推定は、事前分布、格子の範囲、用量の内訳の仮定に影響される。

*2026年11月3日改訂：原著本文の主要PK値・確認奏効率・分母を照合した。入力の数値と解析結果は変更していない。*

## データとコードの公開状況 {#_4}

コード、入力、結果は [divarasib-dose.zip](shared/divarasib-dose/divarasib-dose.zip) にまとめた。表と図は `python analysis/run_analysis.py` で再生成できる（乱数シードは固定）。

<span id="_5"></span>

## 参照 {#article-references}

1. <span id="ref-1"></span>Sacher, A., LoRusso, P., Patel, M. R., Miller, W. H., Jr., Garralda, E., Forster, M. D., Santoro, A., Falcon, A., Kim, T. W., Paz-Ares, L., Bowyer, S., de Miguel, M., Han, S.-W., Krebs, M. G., Lee, J.-S., Cheng, M. L., Arbour, K., Massarelli, E., Choi, Y., . . . Desai, J. (2023). Single-agent divarasib (GDC-6036) in solid tumors with a KRAS G12C mutation. *New England Journal of Medicine*, *389*(8), 710–721. [https://doi.org/10.1056/NEJMoa2303810](https://doi.org/10.1056/NEJMoa2303810) Main-text PK and efficacy sections checked on 2026 Nov 3 in the [UCL Discovery version of record](https://discovery.ucl.ac.uk/id/eprint/10176284/1/nejmoa2303810.pdf), pp. 712–717. Integer response counts inferred from reported denominators and rounded confirmed-response percentages; supplementary tables not re-extracted.
2. <span id="ref-2"></span>Kumakura, D. (n.d.). *How far does a dose-comparison trial support dose selection? Arm-level data for sotorasib 960 mg and 240 mg*. [sotorasib-dose-comparison.html](sotorasib-dose-comparison.html) [Related analysis.]
3. <span id="ref-3"></span>Sacher, A. G., Miller, W. H., Jr, Patel, M. R., Paz-Ares, L., Santoro, A., Ahn, M.-J., Dziadziuszko, R., Freres, P., Luo, J., Bowyer, S., Desai, J., Markman, B., De Miguel, M., Deva, S., Falcon, A., Alonso, G., Guedes, J. D., Kim, S. H., Krebs, M. G., . . . Suchomel, J. (2025). Single-agent divarasib in patients with KRAS G12C –positive non–small cell lung cancer: Long-term follow-up of a phase I study. *Journal of Clinical Oncology*, *43*(30), 3249–3253. [https://doi.org/10.1200/JCO-25-00040](https://doi.org/10.1200/JCO-25-00040) ; [full text](https://pmc.ncbi.nlm.nih.gov/articles/PMC12527784/).
4. <span id="ref-4"></span>Endres, N. F., Do, S., Mroue, R., Terrett, J. A., Saabye, M., Oh, A., Hunsaker, T., Chan, E., Tran, J. C., Nguyen, L. K., Lian, Q., Ma, T. P., Garner, T., Gerosa, L., Beresini, M., Boudreau, A., Bronner, S. M., Cyr, P., Ishisoko, N., . . . Purkey, H. E. (2026). Discovery and characterization of divarasib (GDC-6036), a potent covalent inhibitor of KRAS G12C. *Journal of Medicinal Chemistry*, *69*(5), 5147–5165. [https://doi.org/10.1021/acs.jmedchem.5c02272](https://doi.org/10.1021/acs.jmedchem.5c02272)

標的抗原が多い細胞株なら、T-cell engager（TCE）の濃度を低くしてもよく効くのだろうか。薬効曲線を測ってから説明するのと、まだ薬効を測っていない細胞株を予測するのとでは、使える情報が違う。

5T4×CD3抗体の公開図から観測平均を読み取り、細胞株を一つずつ除外して小さな濃度–薬効モデルを検証した。抗原量で半数効果濃度（\(\mathrm{EC}_{50}\)）を変えると平均誤差は少し下がったが、高濃度での殺細胞効果を外す株が残った。E:T比（開始時のT細胞数と腫瘍細胞数の比）については、一つの細胞株内で別に検証した。

## 問いと使う範囲 {#_1}

解析の問いは、抗原量やE:T比を加えると、薬効データを使っていない細胞株・条件の予測は改善するか、である。利用範囲は、次のin vitro試験で、抗原量だけを測れば足りるか、細胞株ごとの薬効測定も必要かを検討することに限る。

素材はYuanらが定量的システム薬理学（QSP）モデルで解析した5T4×CD3のin vitroデータであり ([1](#ref-1))、実験自体はKemperらが報告している ([2](#ref-2))。Kemperらは、半数阻害濃度（\(\mathrm{IC}_{50}\)）と5T4発現の間に有意な逆相関があること、約6,000分子/cellの低発現でも完全な殺傷を示す株があること、一方でSW780のように発現が高くても部分的な殺傷にとどまる株があることを述べている ([2](#ref-2))。部分殺傷の理由は未解明で、Fas経路やIFN-γシグナルへの感受性の差が候補とされるにとどまる ([2](#ref-2))。本解析は、抗原量が効きやすさに関係する一方で全体を決めはしないというこれらの記述を、株を丸ごと除外する予測課題として数値で確かめるものである。

対象は5T4×CD3、72時間後の殺細胞率である。未知細胞株と未知E:T条件は別々の課題として扱う。DLL3への外挿、ヒトの投与量、サイトカイン放出症候群（CRS）、臨床レジメンの予測には使わない。

## 図の点と実線を分ける {#_2}

Yuanらのモデルは、抗体の結合、T細胞の活性化・分化、腫瘍細胞傷害をつなぐ ([1](#ref-1))。本解析では、原著の[Supplementary Figure S10と本文Figure 6](https://doi.org/10.1208/s12248-026-01259-2)を用いた。確認した範囲は、原著本文（Springer Linkのオープンアクセス版）とKemperらの全文である。補足資料の図表は数値化の元として使い、本文が述べるFigure S10の対象（14株、72時間）とTable S1の発現範囲（9,447〜61,686分子/cell）との整合だけを照合した。補足資料の記載そのものは本文経由でしか確認していない。

対象分子はDuoBody-CD3x5T4（原著記載のCD3結合の解離定数 \(K_D = 683\) nM）に限定した。高親和性変異体（16 nM）のデータは混ぜていない。ここでの殺細胞率は、Alamar Blueによる生存細胞の測定に基づく72時間の指標であり、単一細胞の直接観察による死亡確率とは異なる ([1](#ref-1))。5T4分子数/cellは、DuoBody-CD3x5T4を細胞に結合させ、蛍光標識二次抗体とIgG較正ビーズの標準曲線から求めた結合分子数である ([1](#ref-1))。受容体の絶対数ではなく抗体結合量に基づく推定値であり、測定誤差は図表に示されていない。

原著のモデル適合は、T細胞ドナーも培養条件も異なる677の培養ID（1,525観測）を一つのデータセットにまとめたものである ([1](#ref-1))。Kemperらの実験も1細胞株あたり3〜10ドナーを用いており ([2](#ref-2))、図の「観測平均」はドナーをまたぐ平均である。したがって、平均値からの誤差には、ドナー構成の違いとモデルが曲線を捉え切れない影響が混ざる。この二つは今回の入力からは分けられない。

**表1．** 図から取得した観測平均と用途。

| Source | Extracted information | Use |
| --- | --- | --- |
| Supplementary Table S1 | 14 lines: 5T4 molecules/cell | Predictor for held-out lines |
| Supplementary Figure S10 | E:T = 4:1, 72 hours: 166 observed-mean symbols | Leave-one-line-out evaluation |
| Figure 6 | MDA-MB-468, E:T = 1, 2, 4 and 8:1: 43 observed symbols | Separate leave-one-ratio-out evaluation |

シンボルが観測平均、実線が原著モデルの推定である。**実線を観測値として読み取ってはいない。** 数値の元表は取得できなかったため、点の中心座標と軸の目盛から濃度・殺細胞率へ変換した。公開グラフからの数値抽出が評価者間で高い再現性を示した例はあるが、それは別のソフトウェアと別種のグラフに関する報告である ([3](#ref-3))。本解析では、座標を上下左右に最大2ピクセルずらし、結果がどの程度変わるかを調べた。重なって中心を確定できないS10の低濃度青丸候補2点は除外し、位置と理由を配布ファイルに残した。

166点・43点は患者数でも生物学的反復数でもない。近接したシンボルも平均の表示点として扱い、独立ドナーに数えない。S10とFigure 6には同じ4:1条件の情報が含まれるため、両者を結合して標本数を増やすこともしない。

## 比べたのは三つのHillモデル {#hill}

濃度を \(C\)、殺細胞率を \(E\) として、

\[
E(C,A)=E_{\max}(A)\frac{C^h}{EC_{50}(A)^h+C^h}
\]

を用いた。\(A\) は5T4分子数/cellである。式の形は薬理学で広く使われるHill式であり、受容体結合から経験的な用量反応までを一つの形で表す ([4](#ref-4))。ゼロ濃度での効果は0%、最大効果は0〜100%、傾き \(h\) は0.2〜8の範囲に制約した（`src/models.py`）。これは背景補正された殺細胞率を近似する経験式であり、活性化やシナプス形成の機構パラメータではない。

単調増加と背景0%を仮定しており、低濃度での背景変動や高濃度のhook effectは表さない。したがって、曲線がよく合っても、観測濃度外の最適濃度や殺細胞機序を推定したことにはならない。

\(\mathrm{EC}_{50}\)はその曲線の最大効果の半分となる濃度であり、絶対値で50%の細胞を殺す濃度ではない。最大効果が低い株では特に区別が必要になる。\(h\) は曲線の傾きで、各予測モデルでは株・E:T条件間で共通とした。

**表2．** 比較したHillモデルの構造。

| Model | Variation between lines | Parameters |
| --- | --- | --- |
| shared | None | 3 |
| potency | Antigen-dependent \(\mathrm{EC}_{50}\) | 4 |
| both | Antigen-dependent \(\mathrm{EC}_{50}\) and maximum | 5 |

抗原量の影響は、例えば

\[
\log EC_{50}(A)=a+b\log(A/25000)
\]

と表す。bothではさらに \(\operatorname{logit}(E_{\max}/100)=d+e\log(A/25000)\) とした。25,000は単位を整える基準値であり、薬効の境界ではない。係数の符号を「抗原が多ければ必ず効く」と固定していない。

14株のうち13株だけで係数を推定し、残る1株の濃度と抗原量から予測する。この処理を14回繰り返した。細胞株のように階層構造をもつデータでは、点を無作為に分けると同じ株の点が学習と評価に跨がり、誤差が過小に出る。そのため株単位で分ける検証が推奨されている ([5](#ref-5))。除外株の薬効、株別の適合パラメータ、原著の薬効曲線から作った株分類は予測に使わない。原著の4群は、殺傷プロファイルを目視して定義し、\(\mathrm{Max}_{\mathrm{kill}}\)の共変量として統計的に支持されたものである ([1](#ref-1))。全データの記述には使えても、殺傷の結果から作った分類であり、未知株へ与えられる説明変数ではない。

推定では各株の二乗誤差の合計重みを等しくした。評価指標は、株内の二乗平均平方根誤差（RMSE）を求めて14株で平均した値である。濃度点が多い株だけに平均が引っ張られないようにした。平均絶対誤差（MAE）も併記する。RMSEは大きな外れを重く、MAEは平均的な誤差の大きさを表し、どちらが適切かは誤差分布に依存するという議論がある ([6](#ref-6), [7](#ref-7))。モデルの選択や調整に使った独立検証集団はなく、これは同じ研究内のグループ分割検証である。

## 抗原量を入れても大きな誤差が残る {#_3}

**表3．** 未使用細胞株での予測誤差。

| Model | Mean held-out RMSE | Mean MAE |
| --- | ---: | ---: |
| shared | 19.33 | 14.78 |
| potency | 18.02 | 13.69 |
| both | 18.28 | 13.91 |

単位はいずれも殺細胞率のpercentage point（pp）。MAEは平均絶対誤差。値は `analysis/run.py` → `outputs/tables/model-comparison.csv` の出力による。

potencyはsharedより平均RMSEが丸め前の値から計算して1.32 pp低く、14株中9株で誤差が小さかった。ただし、最大効果にも抗原量を入れたbothはpotencyを上回らなかった。

改善の中身は株ごとに大きく異なる。DU 145（23.18→15.24 pp）、BxPC-3（26.66→20.86 pp）、PC-3（23.09→17.84 pp）、SK-GT-4（19.02→12.72 pp）、MDA-MB-468（21.24→17.44 pp）で誤差が下がった。一方、SCC-9（34.56→40.15 pp）とPANC-1（21.32→27.19 pp）では上がり、5株で悪化した。誤差が最も大きい二株のうちSW780は28.91→28.58 ppでほとんど動かず、SCC-9は悪化した（`outputs/tables/cell-line-errors.csv`）。平均の1.32 ppの低下は、少数の株での大きな改善と、別の少数の株での悪化の差し引きである。

![未使用の4細胞株に対する三つのモデルの予測と観測平均](shared/tce-antigen-effector-prediction/figures/01-held-out-curves.png)

**図1．** 各パネルの株を学習から除外した予測。点は図から読み取った観測平均。4株は、比較的近い例、過大予測、低い最大効果、低濃度からの反応という異なる外れ方を示すために選んだ。全14株の誤差を図2とCSVに示す。

SCC-9では高濃度でも観測平均は約35%にとどまるが、未知株予測は高い効果へ向かう。SW780でも高濃度の効果を過大予測した。一方、DU 145では低濃度から見られる反応を十分に捉えられなかった。

この外れ方は、原著とKemperらが述べる傾向と同じ向きである。原著はSW780とSCC-9が中〜高発現でも部分的な殺傷にとどまることを挙げ ([1](#ref-1))、Kemperらも同様にSW780を挙げている ([2](#ref-2))。PANC-1はこの逆で、抗原量が16,500分子/cellと14株の中で低めでも、株自身の曲線への適合では\(\mathrm{EC}_{50}\)が0.016 nMと低い（`outputs/tables/descriptive-curve-fits.csv`）。Kemperらが低発現でも完全殺傷する株を挙げていることと整合する ([2](#ref-2))。抗原量から効きやすさを外挿すると、効かない側にも効く側にも外れる株が出る。

これは、抗原量が無関係という結果ではない。抗原量を\(\mathrm{EC}_{50}\)や最大効果へ単純に対応させる今回のモデルでは、株ごとの曲線を十分に予測できなかったという結果である。T細胞ドナー構成、株固有の感受性、測定・培養条件も区別できていない。

![14株すべての予測誤差と抗原量・記述的最大効果の関係](shared/tce-antigen-effector-prediction/figures/02-line-errors-antigen.png)

**図2．** 左は各細胞株を1株ずつ除外して予測したときのRMSE。右は各株自身の観測点を用いた記述的Hill適合の最大効果であり、未知株予測ではない。PC-3とSCC-9は抗原量が近くても、適合した最大効果が大きく異なる。右図の推定値を左図の予測へ流用してはいない。

## 読取誤差と株の選び方 {#_4}

点の中心を縦横それぞれ±2 pixelの範囲で動かし、32通りで全14分割を再推定した。これは中心位置を変えた感度分析であり、測定誤差の完全な評価や信頼区間ではない。

**表4．** 読取中心位置変更による誤差の範囲。

| Model | Mean RMSE range |
| --- | ---: |
| shared | 19.22–19.43 |
| potency | 17.92–18.10 |
| both | 18.19–18.37 |

この範囲の中心変更では結論は大きく動かなかった。ただし、読めない点の欠落、抗原定量の誤差、元のドナー間変動をこの操作で補えるわけではない。

株ごとのRMSE差を、14株の中から10,000回復元抽出する方法（ブートストラップ ([8](#ref-8))）で再標本化すると、potencyとsharedの平均差の中央95%範囲は−3.39〜0.79 ppだった。範囲は0を含む。これらは固定された14株に対する記述的な安定性確認である。交差検証の各foldは学習データを共有するため、その誤差の分散には普遍的に不偏な推定量が存在しない ([9](#ref-9))。この範囲は有意差検定の代わりにならない。14株は無作為に採った将来の腫瘍集団でもないため、優越性の証拠には使わない。

## E:T比は一株内で別に検証する {#et}

E:Tはeffector-to-target ratio、すなわち開始時のT細胞数と腫瘍細胞数の比である。原著の本文は、MDA-MB-468の72時間の殺傷が4比率でほぼ同程度であり、1:1だけが低濃度側から右にずれる（効きが弱い）と述べている ([1](#ref-1))。この記述を数値で確かめるため、Figure 6のMDA-MB-468に限り、\(\mathrm{EC}_{50}\)の説明変数を \(\log((E:T)/4)\) に置き換えた。3比率で推定し、残る1比率を予測した。

**表5．** 未使用E:T比に対する予測誤差。

| Held-out E:T | Shared RMSE | E:T-dependent \(\mathrm{EC}_{50}\) RMSE |
| --- | ---: | ---: |
| 1:1 | 14.29 | 7.68 |
| 2:1 | 6.07 | 7.13 |
| 4:1 | 11.19 | 13.39 |
| 8:1 | 11.56 | 7.45 |
| Mean over 4 ratios | 10.77 | 8.91 |

単位はpp。1:1と8:1は、残る比率の範囲外への予測である。2:1と4:1は範囲内だが、すべて同じ株の条件変更であり、新しい株・ドナー・研究施設での検証ではない。

E:Tの係数は4回の当てはめすべてで負（−0.71〜−0.34）であり、E:Tが高いほど\(\mathrm{EC}_{50}\)が低いという向きは一貫した（`fold-parameters.json`、配布コードに含まれない追加の集計）。改善は外挿側の1:1（14.29→7.68 pp）と8:1（11.56→7.45 pp）に集中し、範囲内の2:1と4:1では悪化した。この二つの範囲内条件では、残る3比率から推定したE:Tの項を加えても、共有曲線より予測がよくならなかった。4比率というfold数では、この差の安定性は評価できない。

![MDA-MB-468で一つのE:T比を除外した予測](shared/tce-antigen-effector-prediction/figures/03-held-out-et.png)

**図3．** 各パネルのE:T比の観測点を学習に使わず予測した。比率を加えたモデルは平均では改善したが、4:1の誤差は増えた。72時間の結果だけから、早期の殺細胞速度や別の細胞株でのE:T効果を決めることはできない。原著は、E:Tが高いほど早期の殺傷が速く、72時間までには曲線が近づくことをモデルのシミュレーションで示している ([1](#ref-1))。これはシミュレーションの結果であり、本解析の入力には早期の観測が含まれない。

## 考察 {#discussion}

今回の単純なモデルでは、抗原量は最大効果よりも\(\mathrm{EC}_{50}\)の位置に関する情報を持った。potencyの抗原係数は、14回の当てはめすべてで負（−2.01〜−1.35）だった。抗原量が多い株ほど\(\mathrm{EC}_{50}\)が低いという向きは、どの株を除外しても保たれた。各株自身の曲線へのHill適合から得た記述的な\(\mathrm{EC}_{50}\)と抗原量のSpearman順位相関は−0.45（14株、未補正の両側 \(p = 0.11\)）で、この値は配布コードにない追加計算である。14点では中程度以下の相関も除外できない。Kemperらは\(\mathrm{IC}_{50}\)と5T4発現の有意な逆相関を報告しており ([2](#ref-2))、向きは同じである。ただし、彼らの解析を再現したわけではない。

一方、最大効果は抗原量から読めなかった。記述的な最大効果と抗原量のSpearman順位相関は0.02で（`outputs/results.json`）、bothの最大効果側の係数もfoldにより−0.30〜0.48と符号が一定しなかった。bothがpotencyを上回らなかったことと整合する。SCC-9の抗原量は36,102分子/cellだが、適合した最大効果は約36%にとどまる。誤差の大きな株は、抗原量から期待される効きやすさと最大効果が食い違う株に集中した。食い違いの理由は本解析からは特定できない。Kemperらが候補に挙げるFasやIFN-γシグナルへの感受性の差 ([2](#ref-2))、ドナー構成、抗原量の定量誤差は、いずれも入力に含まれず、検証していない。

誤差の大きさの読み方にも条件がある。入力は平均だけで、同じ条件の反復間のばらつきがない。原著は\(\mathrm{Max}_{\mathrm{kill}}\)に細胞株とT細胞ドナーの効果があること、いくつかのパラメータの個体間変動が100%を超えたことを報告している ([1](#ref-1))。平均RMSE 18.02 ppのうち、予測の改善で減らせる誤差と、ドナー・アッセイ由来のばらつきが残す誤差の下限は、この入力からは分けられない。結果が示すのは、共有曲線に抗原量を足すと誤差がどれだけ変わるかという相対的な差までである。

原著の解析との関係は次のとおりである。原著の最終モデルは、細胞株を\(\mathrm{EC}_{50,\mathrm{act}}\)と\(\mathrm{Max}_{\mathrm{kill}}\)の共変量に入れ、\(\mathrm{Max}_{\mathrm{kill}}\)の4群は殺傷プロファイルの目視で定義した ([1](#ref-1))。今回の結果は、今回試した抗原量だけの対応では最大効果を十分に代替できなかったという点で、この作りと矛盾しない。ただし、原著は全データを使った記述的な当てはめであり、未知株に対する予測精度は報告していない。両者を並べて優劣を判定することはできない。E:Tについては、原著が示す1:1の右方シフトと、本解析のE:T係数の向きが一致した。

同じ株の他のE:T比から予測した場合の誤差は、sharedで6.07〜14.29 ppだった。株を丸ごと除外した場合のMDA-MB-468のshared誤差は21.24 ppである。点の数もfoldの作りも異なるため、厳密な比較ではない。この観測された差は、同じ株の別条件を既に知っている場合と、株自体を知らない場合で予測課題が異なることを示す。ただし、濃度構成も違うため、この誤差の差からE:T効果と株効果の大きさを定量的に比較することはできない。

他の抗原系との関係では、Van De Vyverらがcibisatamab（CEA標的）で、機構モデルが低発現株の部分的な殺傷を予測できたと報告している ([10](#ref-10))。本記事は抄録のみを確認した。標的、分子、モデル構造、検証の設計が異なるため、誤差の大小は比べられない。5T4では最大効果が抗原量から読めなかったという結果が他の標的に当てはまるかは、標的ごとに未知株を除外した検証を行わないと分からない。

## 結論 {#_5}

抗原量を加えると平均誤差は少し下がった（19.33→18.02 pp）。ただし、株単位の差の中央95%範囲は0を含み、5株では悪化した。抗原量が示すのは\(\mathrm{EC}_{50}\)の位置についての限定的な情報であり、最大効果は読めなかった。今回の範囲では、抗原量の測定を未知株の薬効曲線の代わりにはできなかった。E:T比についての結果も、一株内での検証に限られる。

原著QSPは全データを使って株・ドナーの差を記述している ([1](#ref-1))。その実線と今回の未使用株予測は、利用した情報が違う。両者を並べただけで複雑なモデルの優劣を判定することはできない。

## データとコードの公開状況 {#_6}

[観測点の座標・解析コード・全株の結果をダウンロード](shared/tce-antigen-effector-prediction/tce-antigen-effector-prediction-analysis.zip)

```bash
python analysis/download_sources.py
python analysis/digitize.py
python analysis/run.py
python -m unittest discover -s tests
```

乱数シードは2026102606。出典URL、座標、軸校正、除外理由を含む。本文の数値は`outputs/tables/*.csv`と`outputs/results.json`によるが、各foldの回帰係数の範囲と、記述的\(\mathrm{EC}_{50}\)と抗原量のSpearman相関は、配布ZIPのコードの出力ではない追加の集計である。`run.py`の実行後に`outputs/fold-parameters.json`と`descriptive-curve-fits.csv`を読む別のスクリプト[extra-fold-checks.py](shared/tce-antigen-effector-prediction/extra-fold-checks.py)で再現できる。配布物の`run.py`を作業用の別フォルダで再実行し、`model-comparison.csv`が配布物と一致することを確認した。配布物の数値は原著者の個票データではなく、公開図を手動で数値化したもの。Yuanらの資料は[CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)に基づいて利用し、図の数値化・モデル推定・新しい図への変更を行った。

## 参照 {#article-references}

1. <span id="ref-1"></span>Yuan, X., Thalhauser, C., Afzal, N., Kemper, K., An, G., & Li, T. (2026). An in vitro quantitative systems pharmacology platform for characterizing CD3-bispecific antibody-mediated T-cell activation and tumor cell cytotoxicity. *The AAPS Journal*, *28*(5), Article 123. [https://doi.org/10.1208/s12248-026-01259-2](https://doi.org/10.1208/s12248-026-01259-2)
2. <span id="ref-2"></span>Kemper, K., Gielen, E., Boross, P., Houtkamp, M., Plantinga, T. S., de Poot, S. A., Burm, S. M., Janmaat, M. L., Koopman, L. A., van den Brink, E. N., Rademaker, R., Verzijl, D., Engelberts, P. J., Satijn, D., Sasser, A. K., & Breij, E. C. (2022). Mechanistic and pharmacodynamic studies of DuoBody-CD3x5T4 in preclinical tumor models. *Life Science Alliance*, *5*(11), e202201481. [https://doi.org/10.26508/lsa.202201481](https://doi.org/10.26508/lsa.202201481)
3. <span id="ref-3"></span>Drevon, D., Fursa, S. R., & Malcolm, A. L. (2016). Intercoder reliability and validity of WebPlotDigitizer in extracting graphed data. *Behavior Modification*, *41*(2), 323–339. [https://doi.org/10.1177/0145445516673998](https://doi.org/10.1177/0145445516673998)
4. <span id="ref-4"></span>Goutelle, S., Maurin, M., Rougier, F., Barbaut, X., Bourguignon, L., Ducher, M., & Maire, P. (2008). The Hill equation: A review of its capabilities in pharmacological modelling. *Fundamental & Clinical Pharmacology*, *22*(6), 633–648. [https://doi.org/10.1111/j.1472-8206.2008.00633.x](https://doi.org/10.1111/j.1472-8206.2008.00633.x)
5. <span id="ref-5"></span>Roberts, D. R., Bahn, V., Ciuti, S., Boyce, M. S., Elith, J., Guillera‐Arroita, G., Hauenstein, S., Lahoz‐Monfort, J. J., Schröder, B., Thuiller, W., Warton, D. I., Wintle, B. A., Hartig, F., & Dormann, C. F. (2017). Cross‐validation strategies for data with temporal, spatial, hierarchical, or phylogenetic structure. *Ecography*, *40*(8), 913–929. [https://doi.org/10.1111/ecog.02881](https://doi.org/10.1111/ecog.02881)
6. <span id="ref-6"></span>Willmott, C., & Matsuura, K. (2005). Advantages of the mean absolute error (MAE) over the root mean square error (RMSE) in assessing average model performance. *Climate Research*, *30*, 79–82. [https://doi.org/10.3354/cr030079](https://doi.org/10.3354/cr030079)
7. <span id="ref-7"></span>Chai, T., & Draxler, R. R. (2014). Root mean square error (RMSE) or mean absolute error (MAE)? – Arguments against avoiding RMSE in the literature. *Geoscientific Model Development*, *7*(3), 1247–1250. [https://doi.org/10.5194/gmd-7-1247-2014](https://doi.org/10.5194/gmd-7-1247-2014)
8. <span id="ref-8"></span>Efron, B. (1979). Bootstrap methods: Another look at the jackknife. *The Annals of Statistics*, *7*(1), 1–26. [https://doi.org/10.1214/aos/1176344552](https://doi.org/10.1214/aos/1176344552)
9. <span id="ref-9"></span>Bengio, Y., & Grandvalet, Y. (2004). No unbiased estimator of the variance of K-fold cross-validation. *Journal of Machine Learning Research*, *5*, 1089–1105. [https://www.jmlr.org/papers/v5/grandvalet04a.html](https://www.jmlr.org/papers/v5/grandvalet04a.html)
10. <span id="ref-10"></span>Van De Vyver, A. J., Weinzierl, T., Eigenmann, M. J., Frances, N., Herter, S., Buser, R. B., Somandin, J., Diggelmann, S., Limani, F., Lehr, T., Bacac, M., & Walz, A.-C. (2021). Predicting tumor killing and T-cell activation by T-cell bispecific antibodies as a function of target expression: Combining in vitro experiments with systems modeling. *Molecular Cancer Therapeutics*, *20*(2), 357–366. [https://doi.org/10.1158/1535-7163.MCT-20-0269](https://doi.org/10.1158/1535-7163.MCT-20-0269)

<span id="_7"></span>

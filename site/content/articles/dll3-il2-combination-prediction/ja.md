[English](dll3-il2-combination-prediction-en.html)

デルタ様リガンド3（DLL3）を標的とするT-cell engager（TCE）とIL-2変異体の併用で、腫瘍の増殖が単剤より抑えられた。この結果を見たとき、「二つの単剤の作用を足せば説明できる」という仮定は、どこまで成り立つのか。

小細胞肺癌（SCLC）のKP1モデルについて、対照と各単剤の公開平均曲線から増殖速度を推定し、併用群の結果を使わずに予測した。Day 22の併用群の腫瘍体積は読み取り値で約385 mm³、独立した作用を仮定した予測は約810 mm³だった。予測は観測値の約2.10倍になった。ただし、この乖離だけで薬理学的相乗作用や、その原因を証明することはできない。

## 同じ実験の四つの群を比較する

原著は2026年1月27日版のプレプリントであり、査読前の研究である。[原著のFigure 3HとI](https://pmc.ncbi.nlm.nih.gov/articles/PMC12822708/#F3)には、HBS対照、TCE、IL2REH、併用の四群が示されている。HBSは溶媒対照である。IL2REHは原著が「CD25 biased」と記載するIL-2変異体であり、野生型IL-2の群とは区別した([1](#ref-1))。

**表1．** 解析対象と投与条件。

| Model | TCE | TCE schedule | IL2REH schedule | Reported mice per arm |
| --- | --- | --- | --- | --- |
| B16 melanoma | TRP2 TCE | 5 mg/kg every 6 days | 3 µg IL-2 component every 2 days | Control 5; TCE 11; IL2REH 5; combination 11 |
| KP1 SCLC | DLL3 TCE | 5 mg/kg every 4 days | 3 µg IL-2 component every 2 days | 10 in each arm |

表のnは各群のマウス数を示す。今回再取得したのは49個の図上の平均記号であり、個体別の49例ではない。群ごとの脱落、測定値の相関、個体別のばらつきは再構成していない。B16の標的であるTRP2（チロシナーゼ関連タンパク質2）のTCEとKP1のDLL3 TCEを一つの薬剤としてまとめず、別々のベンチマークとして計算した。

解析の問いは、単剤の腫瘍増殖への作用がそのまま併用群に重なると仮定した場合、平均曲線を再現できるか、である。用途は、この非臨床データに対する単純な仮説の検証であり、ヒトの併用量や投与順序を選ぶものではない。

B16側の標的は、TRP2タンパク質そのものではなく、TRP2由来ペプチドとマウスMHC-IであるH2-Kbの複合体（TRP2/Kb）である。DLL3表面分子を狙うKP1系とは標的の提示過程も異なる。また、原著のIL2REHはマウス血清アルブミンとの融合体で、表の3 µgはIL-2成分量を指す。野生型IL-2や別製剤へ投与量を移せる比較ではない ([1](#ref-1))。

## 単剤だけで推定する式

各群の治療開始時の体積を\(V_a(t_0)\)とし、対照・単剤の平均体積を指数増殖で近似した。

\[
\log\frac{V_a(t)}{V_a(t_0)}=g_a(t-t_0).
\]

\(g_a\)は、この観測期間の正味の対数増殖速度である。TCEやIL2REHの直接の殺細胞速度とは解釈しない。推定に用いた期間は、原図の治療開始矢印を基準として、B16ではDay 6–19、KP1ではDay 14–22とした。各三群で観測がそろう期間に限定した。

二つの単剤が正味の増殖速度をそれぞれ独立に変えると仮定すると、併用群の速度は

\[
g_{TI}^{\mathrm{ind}}=g_T+g_I-g_C
\]

となる。\(C,T,I\)は対照、TCE、IL2REHを表す。対照速度を引くのは、二つの単剤速度に共通する自然増殖を二重に数えないためである。併用群の治療開始時の体積だけで尺度を合わせ、その後の併用群の値はパラメータ推定に使っていない。

さらに、指数増殖の仮定が結果にどの程度影響するかを調べるため、同じ時点の単剤・対照の実測平均の比からも予測した。

\[
V_{TI}^{\mathrm{point}}(t)=V_{TI}(t_0)
\frac{V_T(t)/V_T(t_0)\;V_I(t)/V_I(t_0)}{V_C(t)/V_C(t_0)}.
\]

この二つはいずれも、正規化した腫瘍体積に対する積の仮定である。細胞レベルのBliss independenceやLoewe additivityを直接評価したものではない。

## 独立作用の予測は併用群より大きくなった

![Figure 1. 対照・単剤の平均曲線と推定に使用しなかった併用群](shared/dll3-il2-combination-prediction/figures/combination-prediction.svg)

**図1．** 対照・単剤の平均曲線と推定に使わなかった併用群。点線は指数近似による併用予測、黒い×は同時点の実測平均比による予測。縦の点線までの期間で三群の速度を推定し、同じ期間の併用群を照合した。縦軸は対数表示である。

**表2．** 対照・単剤から推定した増殖速度。

| Model | Control rate | TCE rate | IL2REH rate | Predicted combination rate |
| --- | ---: | ---: | ---: | ---: |
| B16/TRP2 | 0.285 | 0.173 | 0.242 | 0.130 |
| KP1/DLL3 | 0.245 | 0.190 | 0.190 | 0.135 |

速度の単位はday⁻¹。丸め前の値と入力期間は`outputs/tables/net-growth.csv`に記録した。

**表3．** 併用群の観測平均と予測。

| Model and comparison day | Observed combination mean | Exponential prediction | Pointwise prediction | Exponential / observed |
| --- | ---: | ---: | ---: | ---: |
| B16/TRP2, day 19 | 22.7 | 122.4 | 144.8 | 5.39 |
| KP1/DLL3, day 22 | 384.8 | 809.8 | 761.7 | 2.10 |

体積の単位はmm³。出力は`outputs/tables/comparison.csv`。KP1の比較点はDay 18とDay 22の2点だけで、Day 22の指数予測/観測は2.10、Day 18は1.63である。指数近似を外しても、Day 22の予測値は観測の約1.98倍だった。したがって、この差を指数増殖の形だけに帰すことはできない。

![Figure 2. 単剤から予測した併用体積と観測値の比](shared/dll3-il2-combination-prediction/figures/prediction-discrepancy.svg)

**図2．** 単剤から予測した併用体積と観測平均の比。B16とKP1は別々の実験モデルである。読み取り感度の幅はマウス間の信頼区間ではない。

## B16の小さな体積は読み取りに敏感

図上の平均を、群ごとに一貫して縦方向±1ピクセル移動させる2,000回の読み取りシナリオを計算した。指数予測/観測の範囲はKP1で1.84–2.41、B16で1.43–19.91だった。この範囲はマウス間の信頼区間ではない。

B16では開始時と併用後の体積がゼロ目盛に近く、1ピクセルの違いが体積の大きな割合を占める。したがって、5.39倍という値を精密な相互作用の大きさとして扱えない。KP1では同じ読み取りシナリオでも予測過大が残った（`outputs/tables/reading-sensitivity.csv`）。この差があるため、二つのモデルの倍率を平均して「一般的な併用効果」とはしていない。

## 二つの予測は独立した裏付けではない

一定速度の式と時点別の比は、同じ対照・単剤の平均曲線を使う。後者は指数増殖の仮定を外すが、正規化体積の積という基準は共有する。このため、二つとも予測過大になったことは時間形状だけで差を説明しにくいという確認であり、独立した実験による相乗作用の再現ではない。

また、単剤群は予測対象と同じ時点まで使用している。併用開始後の併用群のデータを推定から除き、同じ時点までの単剤群のデータで比較した。原著が報告する併用対単剤の群間差と、この積の基準からの乖離も、別の比較である ([1](#ref-1))。

## モデルから外れた部分は機序そのものではない

原著は、TCEによるT細胞の動員とIL2REHによるエフェクター分化を、単一細胞解析などと併せて論じている([1](#ref-1))。本解析は、その機序を腫瘍体積から独立に証明したものではない。免疫細胞の動態、効果の遅れ、時間とともに変わる増殖速度、群平均の構成の変化も、単純な速度加算からの乖離を生む。

今回支持されたのは、KP1/DLL3のこの条件では、単剤から推定した一定速度の独立作用モデルが併用群の増殖抑制を過小評価したということである。正味の増殖速度だけで併用条件を評価すると、単剤では現れなかった抑制を説明から落とす。逆に、この結果だけで用量反応、投与順序、治療間隔を最適化することもできない。比較されたのは原著の一つの投与条件である。

## データとコードの公開状況

[解析コード・読み取り座標・出力表](shared/dll3-il2-combination-prediction/dll3-il2-combination-prediction-analysis.zip)。`analysis/download_sources.py`で公開図を取得し、`analysis/run.py`で全図表を再生成する。`python -m unittest discover -s tests`で単剤だけを使う推定と独立作用式を検査できる。原図は配布物に含めず、取得URL・SHA-256・読み取り規則を保存した。

## 参照

1. <span id="ref-1"></span>Obenaus, M., Poupault, C. L., McGinnis, C. S., Prange, C., Jiang, H., Su, L. L., Chen, X., Miao, Z., Muldoon, J. J., Yao, W., Waghray, D., Sun, Q., Eyquem, J., Hernández-López, R. A., Satpathy, A. T., Sage, J., & Garcia, K. C. (2025, December 6). *T cell engagers control solid tumors through clonal replacement and IL2-driven effector differentiation of CD8 T cells* [Preprint]. openRxiv. [https://doi.org/10.64898/2025.12.04.692214v2](https://doi.org/10.64898/2025.12.04.692214v2) [doi:10.64898/2025.12.04.692214](https://doi.org/10.64898/2025.12.04.692214).


<span id="cite-this-article"></span>
<span id="references"></span>

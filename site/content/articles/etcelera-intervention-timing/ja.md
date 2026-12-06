病気の細胞を健康な状態へ戻す。その薬が同じように効く期間は、病気の最初から最後まで続くだろうか。

2026年10月29日に発表されたEtceleraは、細胞状態を読むCellarity、病態の時間変化を扱うEtiome、摂動と多層の分子測定を担うEmpress Therapeuticsの技術を統合する。注目したいのは細胞数の大きさより、病気が進む途中の「どこで薬を入れるか」を扱おうとしている点だ。ただし、この構想と、適切な介入時期を予測できたという実証は分けて読む必要がある ([1](#ref-1))。

## 対象と確認範囲

10月30日時点のEtceleraとEtiomeの公式発表、Cellarityの公開原著、肝線維化の系譜追跡実験、治療開始時期を比較する研究設計の文献を確認した。Cellarityの原著は、著者研究室が公開した2025年10月23日付の初回公開版を用いた。以下は技術構想の検討であり、Etceleraの専有モデルの再評価ではない。モデルの重みや独立評価用のデータを用いた検証は行っていない。

ここでの問いは、ある遺伝子を抑えた結果を当てられるかだけではない。同じ標的への介入を病態の異なる段階で始めたとき、回復する機能や進行の速さがどう変わるかである。

## 三つの技術をつないで初めて残る問い

公式発表は、転写情報、ケモプロテオミクス、大規模摂動を組み合わせる構想を示す。学習に用いた細胞数は1.5億とされるが、未観測の病期での治療効果をどれだけ当てたかを、この発表からは判断できない ([1](#ref-1))。

表1. 技術構想を介入時期の問題へ読み替えた整理。右列は本記事の解釈であり、各技術がすでに実証した性能の一覧ではない。

| Starting point | Role in reasoning about intervention timing | What remains unresolved |
| --- | --- | --- |
| Transcriptomic descriptions of cell state | Describe what changes and which cell populations are involved | Whether reversing expression restores function |
| A temporal position within disease | Distinguish stages at which targets or biomarkers may matter | Whether initiating treatment at that stage is beneficial |
| Perturbations and target or mechanism identification | Test whether an operation changes state or function | Whether its effect transfers to another stage, tissue, or patient |

ケモプロテオミクスは、化合物とタンパク質の関係を調べる測定を含む。遺伝子を減らした結果と、薬が実際に結合して生じた結果をつなぐときに重要になる。ただし、標的への結合を確認したことと、回復可能な時期を特定したことは同じではない。

Etiomeは2025年の設立発表で、病態を時間に沿って位置付け、段階に対応した指標と治療を結び付ける方針をすでに示していた ([2](#ref-2))。Etceleraの新しさは、この問いを細胞状態や摂動と接続する構想にある。統合したという事実だけで、各データの患者、病期、実験条件がつながったとは限らない。別々の集団で測ったRNAと薬剤応答を合わせるなら、その対応をどこまで検証できたかが残る。

## 発現を戻すことと機能を回復すること

細胞状態を変える化合物探索には、すでに具体的な公開研究がある。DeMeoらの2025年の原著では、転写情報から化合物を選ぶだけでなく、実際の表現型を測り、その結果で探索に使うシグネチャを更新している。対象は造血細胞の分化であり、Etceleraの臨床予測を評価した研究ではない ([3](#ref-3))。

この[原著の図1](https://doi.org/10.1126/science.adi8577)で重要なのは、RNAの方向を反転させることを、そのまま治療の成功条件にしていない点だ。転写情報と欲しい表現型の対応を実験へ戻している。病態に関連する遺伝子が高いから下げる、という発現上の判断を、表現型の測定へ戻して確かめている。

介入時期の予測には、さらに一つ条件が加わる。早期に測ったシグネチャと機能の対応が、後期にも保たれるとは限らない。例えば、傷害を起こす刺激への応答が抑えられても、すでに失われた細胞や組織の構造まで同じ時間で戻るとはいえない。逆に、早期に強い応答を示す経路が、修復にも必要なら、最も早く抑えることが最良とも限らない。これは特定の薬の効果を述べたものではなく、介入時期という問いを立てたときに分離すべき仮説である。

したがって、健康群と疾患群の発現差を小さくしたという結果には、どの病期のどの機能を回復させたかという測定が要る。「健康に近い」という距離の小ささだけでは、介入の価値は確定しない。

## 戻った細胞にも履歴がある

回復を健康への完全な巻き戻しとみなせない例は、古い実験にもある。Kisselevaらは、線維化を起こしたマウスの肝臓で、活性化した肝星細胞を遺伝的に標識して追跡した。傷害源を除いた後に不活性化した細胞は、元の静止細胞に似ていても同一ではなく、再刺激に対してより速く活性化した ([4](#ref-4))。

この研究はEtceleraの評価でも、ヒトのMASH治療試験でもない。ここからすべての細胞に同じ記憶があるとはいえない。それでも、回復後の状態を独立に確かめる理由ははっきりする。一度下がった線維化関連の発現だけを成功条件にすると、再刺激に対する反応の違いを取り逃がす可能性がある。

時間を入れたモデルで重要なのは、細胞を病気の順番に並べられることだけではない。同じように見える現在の状態へ、異なる履歴を経てきた細胞が、同じ介入に同じように反応するかである。

単一細胞RNA-seqでは通常、測定によって細胞を失う。複数時点の細胞を並べた軌道は、同じ細胞を治療の前後で追った記録とは異なる。実時間の反復採取、系譜追跡、培養条件を変える実験などが、別の種類の情報を足す。履歴に関する違いを現在の観測で十分に表せるなら予測できる余地があるが、軌道を描いただけでその条件を満たしたことにはならない。

## 「今始める」と「待つ」を同じ起点で比べる

患者での介入時期を論じる段階では、病期の分類精度から治療効果へ飛ばないようにしたい。あるRNAパターンが速い進行を予測しても、その群で薬を早く始める方が有益とは限らない。進行しやすさは予後の情報であり、早期開始の利益は二つの治療方針の差だからだ。

例えば、ある比較の適格基準を満たした時点を時点0として、同じ追跡時点 \(\tau\) における疾患負担 \(Y_\tau\) を考える。小さい方がよい指標とし、開始時点の病態情報を \(S_0=s\) とする。比較したい量の一例は、

\[
\Delta(s;\tau,d)
=E\!\left[Y_\tau^{\mathrm{start\ now}}-Y_\tau^{\mathrm{defer}\ d}\mid S_0=s,\ \mathrm{eligible\ at}\ 0\right]
\]

である。即時開始と、\(d\) だけ待って開始する方針を、同じ適格集団と同じ追跡起点で比べる。\(\Delta<0\) なら、その条件下で即時開始の疾患負担が小さい。これは推定した結果ではなく、本記事が置いた問いの定義である。

薬剤、投与量、待機中の標準治療、増悪時の救済、開始後の継続・中止条件も、方針に含めて指定する必要がある。即時開始群の投与期間が長くなる設定なら、その差を含めた方針全体の効果であり、純粋な病期の生物学的効果ではない。

観察データで、実際に後から治療を始めた人だけを「待機群」に集めると、開始まで生き残れた人を選ぶことになる。適格性、方針の割当、追跡開始を揃える必要性は、target trialの方法論でも整理されている ([5](#ref-5))。さらに、治療開始を促す病状と転帰の両方を左右する要因を十分に測れているか、比較する両方の方針を取りうる患者が存在するかという条件も残る。細胞の基盤モデルを大きくしても、比較の設計は代替できない。

## Etceleraの構想をどこまで支持できるか

細胞状態、病態の時間軸、摂動を接続する方向には意味がある。標的を選ぶだけでなく、その標的を変える価値が残る時期を考えられるからだ。一方、公開情報から確認できるのは、その問題を扱う技術を統合するという発表と、前身の公開研究の一部までである。Etceleraが介入時期を前向きに選び、比較条件を揃えて機能や臨床転帰を改善したという性能は、確認した資料からは評価できない。

病態を細かく分類できることは有用だ。しかし「この細胞はどこにいるか」と「今なら何を戻せるか」は別の答えを求める。Etceleraを読むときには、細胞数の大きさより、この二つをつなぐ介入の証拠を見たい。

## 参照

<span id="ref-1"></span>
1. Flagship Pioneering. (2026, October 29). *Flagship Pioneering forms Etcelera to move drug discovery from probability to prediction* [Press release]. [https://www.flagshippioneering.com/news/press-release/flagship-pioneering-forms-etcelera-to-move-drug-discovery-from-probability-to-prediction](https://www.flagshippioneering.com/news/press-release/flagship-pioneering-forms-etcelera-to-move-drug-discovery-from-probability-to-prediction) [Cited 2026 Oct 30.]

<span id="ref-2"></span>
2. Etiome. (2025, April 24). *Flagship Pioneering unveils Etiome to pioneer preemptive healthcare* [Press release]. [https://www.etiome.bio/news/flagship-pioneering-unveils-etiome-to-pioneer-preemptive-healthcare](https://www.etiome.bio/news/flagship-pioneering-unveils-etiome-to-pioneer-preemptive-healthcare) [Cited 2026 Oct 30.]

<span id="ref-3"></span>
3. DeMeo, B., Nesbitt, C., Miller, S. A., Burkhardt, D. B., Lipchina, I., Fu, D., Holderrieth, P., Kim, D., Kolchenko, S., Szalata, A., Gupta, I., Kerr, C., Pfefer, T., Rojas-Rodriguez, R., Kuppassani, S., Kruidenier, L., Doshi, P. B., Zamanighomi, M., Collins, J. J., . . . Cortes, M. (2025). Active learning framework leveraging transcriptomics identifies modulators of disease phenotypes. *Science*, *390*(6776), Article eadi8577. [https://doi.org/10.1126/science.adi8577](https://doi.org/10.1126/science.adi8577) [Author-hosted first-release manuscript](https://shaleklab.com/wp-content/uploads/2025/10/science.adi8577.pdf).

<span id="ref-4"></span>
4. Kisseleva, T., Cong, M., Paik, Y., Scholten, D., Jiang, C., Benner, C., Iwaisako, K., Moore-Morris, T., Scott, B., Tsukamoto, H., Evans, S. M., Dillmann, W., Glass, C. K., & Brenner, D. A. (2012). Myofibroblasts revert to an inactive phenotype during regression of liver fibrosis. *Proceedings of the National Academy of Sciences*, *109*(24), 9448–9453. [https://doi.org/10.1073/pnas.1201840109](https://doi.org/10.1073/pnas.1201840109) [Full text](https://pmc.ncbi.nlm.nih.gov/articles/PMC3386114/).

<span id="ref-5"></span>
5. Hernán, M. A., Sauer, B. C., Hernández-Díaz, S., Platt, R., & Shrier, I. (2016). Specifying a target trial prevents immortal time bias and other self-inflicted injuries in observational analyses. *Journal of Clinical Epidemiology*, *79*, 70–75. [https://doi.org/10.1016/j.jclinepi.2016.04.014](https://doi.org/10.1016/j.jclinepi.2016.04.014) [Full text](https://pmc.ncbi.nlm.nih.gov/articles/PMC5124536/).

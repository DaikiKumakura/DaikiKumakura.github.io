「AI創薬で臨床試験に進んだ薬」を数えるとき、バリシチニブを含めるだろうか。生成AIで新しい分子を設計した例を集めるなら外す。機械学習で既存薬の新しい用途を探した例まで含めるなら入る。薬の名前も試験結果も同じだが、何を発見と呼ぶかで答えが変わる。

## AIは創薬のどの工程で使われたか

この3例でヒトの臨床試験を報告したのは、分子設計に生成AIを使ったrentosertibと、既存薬の転用に機械学習を使ったバリシチニブの2例だ。Mithril Medicineの発表が扱ったのはマウスでの結果だった（表1）。臨床試験で薬の効果を確かめても、その薬を見つけるのにAIがどれだけ役立ったかは別に調べる必要がある。

**表1. AIが関わった仕事と各報告で評価された対象**

| Case | What AI helped with | Evidence reported |
| --- | --- | --- |
| Rentosertib | AI target selection and generative molecule design | Phase 2a safety data |
| Baricitinib | Machine learning to build a knowledge graph for repurposing | 28-day mortality in hospitalised patients |
| Mithril Medicine | Claude for laboratory coordination | Results in mice |

AIは人工知能を指す。各行は引用した報告の時点での例で、現在の開発段階を示す一覧ではない。出典は順に ([1](#ref-1))、([2](#ref-2), [3](#ref-3))、([4](#ref-4))。

## Rentosertibの第2a相で何を比べたか

特発性肺線維症の候補薬rentosertibでは、研究チームは創薬標的の選定にAIを使い、標的のタンパク質TNIKを阻害する分子の設計に生成AIを使った。新しい化合物を設計した事例を探すときに、この薬が該当するのはこのためだ ([1](#ref-1))。

第2a相試験では、患者71人をプラセボ群と用量または投与回数が異なる三つの実薬群に無作為に割り付けた。主要評価項目は、治療開始後に新たに発生または悪化した有害事象を少なくとも一つ経験した人の割合だった。肺機能の指標である努力性肺活量の12週間の変化は副次評価項目だった ([1](#ref-1))。

仮に肺機能の差を誤差なく測れたとしても、生成AIを使わずに同じ標的を研究したチームがどんな化合物を選んだかは分からない。無作為に決めたのは患者ごとの投与内容で、研究チームごとの創薬手法は比較していない。[肺機能の測定値が欠けた影響](rentosertib-ph2a.html)は、これとは別に検討できる。

## バリシチニブをAI創薬に含めると何が変わるか

2020年、Richardsonらは薬や疾患などの関係を結び付けた知識グラフを使い、新型コロナウイルス感染症に使える可能性のある既存薬としてバリシチニブを挙げた。グラフの構築には機械学習が使われていた。当時すでに関節リウマチの治療薬だったので、新しかったのは薬と疾患の組み合わせだった ([2](#ref-2))。

その後、英国のRECOVERY試験で入院患者を対象に、通常治療にこの薬を加えた群と通常治療のみの群を比較した。主要評価項目の28日以内の死亡は、追加群で4,148人中514人、通常治療群で4,008人中546人だった。論文が報告した年齢調整後の死亡率比は\(0.87\)（95%信頼区間\(0.77\)〜\(0.99\)）だった ([3](#ref-3))。

この推定値は、試験の対象患者に薬を追加した効果についてのものだ。知識グラフを使った方が、既存の文献を読んで候補を選ぶよりも有効な薬を見つけやすいかどうかは、ここからは分からない。2020年の提案がなければ同じ試験が行われなかったとも言えない。

## 創薬の「18か月」はどこからどこまでか

Anthropicによると、Mithril Medicineの創業者は、外部の11の研究施設との契約や物流、実験の調整にClaudeを使った。筋ジストロフィーの一つの病型について、治療の着想からマウスで結果を得るまでが18か月未満だった ([4](#ref-4))。

一方、rentosertibの開発過程を報告したRenらも18か月という数字を挙げている。こちらは、標的の発見から、開発コードINS018_055の化合物を前臨床開発の候補に選ぶまでの期間だ ([5](#ref-5))。

治療を思いついた時点と標的を発見した時点は必ずしも一致しない。マウスで結果が出た日と、開発を続ける化合物を正式に選んだ日も違いうる。数字が近くても、どちらが速かったかは比べられない。いずれも経過した時間で、AIで短縮できた時間は示していない。[Mithrilの買収発表を検討した記事](mithril-anthropic-acquisition.html)で取り上げた発表本文からClaudeが分子設計を担ったかどうかまでは判定できない。

## AIが創薬を速めたかをどう調べるか

例えば、同じ疾患に転用できる既存薬を探すチームに、同じ日付までの文献と同じ予算を渡す。知識グラフを使えるかどうかをチーム単位で無作為に決める。開始時に各群に割り付けた全チームを分母に、30日後、60日後、90日後に、あらかじめ定めた実験基準を満たす候補を少なくとも一つ見つけた割合を比べる。期限までに候補が出なかったチームも分母に残る。成功したチームだけを残すと、早々に候補を出した少数のチームが手法全体を速く見せてしまう。

これは比較方法の一案で、上の試験で実施された手順ではない。仮に日数が短くなっても、短縮を示せるのはその実験基準に達するまでだ。患者に有効な薬が早く届くかどうかは、さらに先まで追わなければ分からない。

ヒトでの試験報告を条件にすると、生成AIによる新しい分子の設計に限れば1件、既存薬の転用を含めれば2件になる。研究の調整を対象に加えても2件のままだ。マウスでの結果までを扱った報告も含めて初めて、AIの活用事例は3件になる。違いを示すために選んだ例なので、この内訳から業界の成功率は推定できない。AI創薬の件数を比べるときは、まずバリシチニブのような既存薬を数えたかを確かめると、集計の違いが見えてくる。

## 参照

1. <span id="ref-1"></span>Xu, Z., Ren, F., Wang, P., Cao, J., Tan, C., Ma, D., Zhao, L., Dai, J., Ding, Y., Fang, H., Li, H., Liu, H., Luo, F., Meng, Y., Pan, P., Xiang, P., Xiao, Z., Rao, S., Satler, C., . . . Zhavoronkov, A. (2025). A generative AI-discovered TNIK inhibitor for idiopathic pulmonary fibrosis: A randomized phase 2a trial. *Nature Medicine*, *31*(8), 2602–2610. [https://doi.org/10.1038/s41591-025-03743-2](https://doi.org/10.1038/s41591-025-03743-2)
2. <span id="ref-2"></span>Richardson, P., Griffin, I., Tucker, C., Smith, D., Oechsle, O., Phelan, A., Rawling, M., Savory, E., & Stebbing, J. (2020). Baricitinib as potential treatment for 2019-nCoV acute respiratory disease. *The Lancet*, *395*(10223), e30–e31. [https://doi.org/10.1016/S0140-6736(20)30304-4](https://doi.org/10.1016/S0140-6736(20)30304-4)
3. <span id="ref-3"></span>RECOVERY Collaborative Group. (2022). Baricitinib in patients admitted to hospital with COVID-19 (RECOVERY): A randomised, controlled, open-label, platform trial and updated meta-analysis. *The Lancet*, *400*(10349), 359–368. [https://doi.org/10.1016/S0140-6736(22)01109-6](https://doi.org/10.1016/S0140-6736(22)01109-6)
4. <span id="ref-4"></span>Anthropic. (2026, October 27). *Early progress on accelerating drug development with Claude*. [https://www.anthropic.com/research/early-progress-drug-development](https://www.anthropic.com/research/early-progress-drug-development)
5. <span id="ref-5"></span>Ren, F., Aliper, A., Chen, J., Zhao, H., Rao, S., Kuppe, C., Ozerov, I. V., Zhang, M., Witte, K., Kruse, C., Aladinskiy, V., Ivanenkov, Y., Polykovskiy, D., Fu, Y., Babin, E., Qiao, J., Liang, X., Mou, Z., Wang, H., . . . Zhavoronkov, A. (2025). A small-molecule TNIK inhibitor targets fibrosis in preclinical and clinical models. *Nature Biotechnology*, *43*(1), 63–75. [https://doi.org/10.1038/s41587-024-02143-0](https://doi.org/10.1038/s41587-024-02143-0)

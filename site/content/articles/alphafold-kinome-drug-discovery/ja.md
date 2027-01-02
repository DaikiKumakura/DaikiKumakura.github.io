あるタンパク質の特定の位置で、リン酸が付いた分子の割合が正常細胞よりがん細胞で高いとする。そこにリン酸を付けた酵素はどれだろう。**AlphaFold Kinomeは、リン酸が付いた位置ごとに、反応を担いうる酵素を順位付けするAIだ**。創薬では、病気に関わるシグナルをどの酵素までさかのぼって調べるか、候補を絞るのに使える ([1](#ref-1), [2](#ref-2))。

## AlphaFold 3と何が違うのか

タンパク質にリン酸を付ける反応をリン酸化、その反応を担う酵素をプロテインキナーゼと呼ぶ。ある生物が持つキナーゼの総体がキノーム（kinome）だ。質量分析でリン酸化の位置を突き止めても、そこに酵素の名前まで記録されているわけではない。EMBL-EBIによると、ヒトとモデル生物で観測されたセリンとスレオニンのリン酸化部位の95%超で、担当するキナーゼが分かっていない ([2](#ref-2))。

AlphaFold 3で分子の立体構造を予測する場合、組み合わせる分子を先に指定する。AlphaFold Kinomeはこの構造予測の仕組みを使い、同じ部位に対してキナーゼの候補を入れ替え、どの組み合わせが反応に適していそうかを比べる。たとえば過去に測ったリン酸化データにも、候補のリストを付けて読み直せる ([1](#ref-1), [3](#ref-3))。

2026年12月にAlphaFold Databaseで公開された約1億5470万件は、ヒトとモデル生物5種にわたる**キナーゼと部位の組み合わせ**の予測だ。対象は54万8045部位で、同じ部位でも候補の酵素が違えば別の1件になる。今回の対象はセリンまたはスレオニンというアミノ酸のリン酸化で、チロシンのリン酸化は含まれない（[開発チームのプレプリントの図4a](https://storage.googleapis.com/deepmind-media/DeepMind.com/Blog/alphafold-kinome-mapping-the-internal-wiring-of-the-cell/Structure-based%20prediction%20of%20kinase%20signalling%20across%20evolution.pdf#page=9)） ([3](#ref-3))。

## 上位10位に入った47%は何を数えたか

開発チームは、学習から除いたヒトの617部位について、部位ごとに372種類のキナーゼを並べた。実験で知られていた組み合わせは935組ある。部位より組み合わせが多いのは、一つの部位に複数のキナーゼが知られている場合があるからだ ([3](#ref-3))。

ここで、既知のキナーゼが3位と81位に並んだら、予測は当たったと言えるだろうか。開発チームの評価方法に沿って、表1の架空の3部位で数えてみる。

**表1. 同じ予測を部位ごとに数える場合と組み合わせごとに数える場合の違い。順位は説明用の仮定。**

| Site | Known kinase ranks | Best rank | Top 10 hit |
| --- | --- | --- | --- |
| A | 3, 81 | 3 | Yes |
| B | 11 | 11 | No |
| C | 2, 7 | 2 | Yes |

部位Aでは3位の酵素が一つ入ればよい。部位Cは二つ入っても1部位と数える。したがって、既知の酵素が少なくとも一つ上位10位に入ったのは3部位中2部位だ。一方、既知の組み合わせを一つずつ追うと、上位10位に入ったのは5組中3組になる。Aの81位を見落としたことが、後者の数え方には表れる。

開発チームが報告した47.00%は前者で、**617部位のうち290部位で既知のキナーゼが少なくとも一つ上位10位に入った**。各部位で最上位の既知キナーゼの順位を取ると、中央値は12位だった（[プレプリントの表1](https://storage.googleapis.com/deepmind-media/DeepMind.com/Blog/alphafold-kinome-mapping-the-internal-wiring-of-the-cell/Structure-based%20prediction%20of%20kinase%20signalling%20across%20evolution.pdf#page=12)、[図2e](https://storage.googleapis.com/deepmind-media/DeepMind.com/Blog/alphafold-kinome-mapping-the-internal-wiring-of-the-cell/Structure-based%20prediction%20of%20kinase%20signalling%20across%20evolution.pdf#page=5)） ([3](#ref-3))。上位10個の候補のうち何個が正しいかは、この47%からは分からない。まだ報告のない組み合わせにも、実際に反応するものがありうる。

もう一つ、順位の付け方にも違いがある。この評価ではモデルが出す複数のスコアをまとめて順位を付けた。公開データでは予測の不確かさも織り込んで、組み合わせごとに推定した確率で並べる。公開リストで未知の部位を調べたときも47%の割合で正解が見つかるとは限らない ([3](#ref-3))。

## 1位のキナーゼを薬で抑えればよいのか

冒頭のがん細胞で、あるキナーゼが1位になったとする。同じタンパク質の同じ部位を正常細胞で調べたときにも、データベースからは同じ順位が返る。公開順位を引くだけでは、がん細胞と正常細胞でリン酸化の量が違う理由は説明できない。

たとえば1位の酵素がそのがん細胞に存在しなければ、順位が低くても細胞内にある別の酵素のほうが有力になる。実例として、開発チームは脳のシナプスにあるタンパク質の一つ、βアデューシンの701番目のセリンを調べた。シナプスで働く可能性が低い候補の順位を下げると、既知のキナーゼCDK5が3位から1位に上がった（[付録図1a](https://storage.googleapis.com/deepmind-media/DeepMind.com/Blog/alphafold-kinome-mapping-the-internal-wiring-of-the-cell/Structure-based%20prediction%20of%20kinase%20signalling%20across%20evolution.pdf#page=13)） ([3](#ref-3))。

がん細胞の例に戻ろう。リン酸化の増加ががん細胞の増殖を促す場合と、増殖を抑える反応の一部である場合とでは、酵素を抑えたときに予想する変化は逆になる。これは、その部位を介した作用だけを考えた場合の話だ。同じ酵素がほかのタンパク質にも作用する可能性がある。

AlphaFold Kinomeの順位を見てまず知りたいのは、上位のうちどの酵素がその細胞で働いているかだ。創薬標的として選ぶには、もう一つ確かめたい。その酵素を抑えると、がん細胞の増殖は速まるのか、それとも遅くなるのか。

## 参照

1. <span id="ref-1"></span>AlphaFold Kinome team. (2026, December 10). *AlphaFold Kinome: Mapping the internal wiring of the cell*. Google DeepMind. [https://deepmind.google/blog/alphafold-kinome-mapping-the-internal-wiring-of-the-cell/](https://deepmind.google/blog/alphafold-kinome-mapping-the-internal-wiring-of-the-cell/)
2. <span id="ref-2"></span>Allueva y Alava, B. (2026, December 10). *AlphaFold Database to integrate kinase data*. EMBL-EBI. [https://www.ebi.ac.uk/about/news/technology-and-innovation/alphafold-database-to-integrate-kinase-data/](https://www.ebi.ac.uk/about/news/technology-and-innovation/alphafold-database-to-integrate-kinase-data/)
3. <span id="ref-3"></span>Basu, S., Zielinski, M., Assael, Y., Curran, J., Mottram, A., Latysheva, N., Abramson, J., Taylor, C., Cowie, A., Žemgulytė, A., Willmore, L., Leung, N., Tsangalidou, Z., Nowozin, S., Jumper, J., Hassabis, D., Nurse, P., & Kohli, P. (2026). *Structure-based prediction of kinase signalling across evolution* [Preprint]. bioRxiv. [https://doi.org/10.64898/2026.12.10.772706](https://doi.org/10.64898/2026.12.10.772706) [Google DeepMind PDF](https://storage.googleapis.com/deepmind-media/DeepMind.com/Blog/alphafold-kinome-mapping-the-internal-wiring-of-the-cell/Structure-based%20prediction%20of%20kinase%20signalling%20across%20evolution.pdf)

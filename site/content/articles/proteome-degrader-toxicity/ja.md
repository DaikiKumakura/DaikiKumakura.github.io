タンパク質をよく分解する薬が、よい候補とは限らない。標的への作用を保ちながら、標的以外の細胞機能への影響を減らす必要がある。PROTACのような分解薬では、標的に結合する部分に加え、分解装置を呼び込む部分や、それらをつなぐリンカーも設計の対象になる。

2026年10月9日公開のBasuらの論文 ([1](#ref-1)) は、アンドロゲン受容体（AR）を分解する化合物について、プロテオームの変化からミトコンドリアへの影響を探り、構造変更へつなげた研究だ。深層学習の基盤モデルを使う研究ではなく、タンパク質の測定値と勾配ブースティングによる決定木モデルを結び付けている。

この研究で注目したいのは、予測スコアの高さより、**タンパク質の変化を見て、別の実験で作用を確かめ、分子の設計を変える**流れである。公開された補足表を使い、化合物1〜3のスコア、呼吸鎖活性、AR分解の指標を再集計した。改善が見える一方で、濃度を上げると残る影響や、モデル評価の制約も見える。

## 標的がない細胞で標的以外の変化を読む {#_1}

AR分解薬は、ARに結合する部分と、E3ユビキチンリガーゼを呼び込む部分をリンカーでつなぐ。両者の近接を促し、ARを分解へ導く。この設計が意図した標的で働いても、ほかのタンパク質や代謝系への作用がなくなるわけではない。

研究ではARを発現しないHepG2細胞を使い、薬剤処理後のプロテオームを測定している。この系で見る変化は、AR分解の効き目ではなく、主に標的以外への応答である。ミトコンドリアの呼吸鎖、特に複合体Iに関係するタンパク質の変化が、毒性表現型と結び付いた。([1](#ref-1))

モデルは、ガラクトース培地で培養したHepG2細胞のATP量を指標に算出した\(\mathrm{IC}_{50}\)が10 µM未満かどうかを判別する。ガラクトース培地では、グルコース培地より酸化的リン酸化への依存を高めて、ミトコンドリアへの影響を検出しやすくする。ここでの「毒性スコア」は、この実験条件の分類に結び付いた値であり、患者で肝障害が起こる確率ではない。

SHAPで複合体Iのタンパク質が予測に大きく寄与していても、薬がそのタンパク質に直接結合したとは決まらない。細胞の応答として量が変わった可能性もある。著者らは別の機能実験を加え、プロテオームの関連だけでは決まらない作用を調べている。

## 構造を変えると呼吸鎖への影響はどれだけ変わるか {#_2}

化合物2と3では、化合物1のCRBNリクルーターであるレナリドミド部分に7-メトキシ基を加えている。化合物3ではさらに、リンカーのエーテル鎖をピペリジンに置き換えている。ARに結合する部分は共通だが、変更はリンカーだけではない。([1](#ref-1))

最終論文のSupplementary Dataset 5からモデルのスコアを取り出し、元の化合物IDごとに平均した。化合物1は2行、化合物2は1行、化合物3は3行に基づく。これは保存値の集約であり、再学習や新しい化合物の予測ではない。

表1　元の化合物ID単位で集約した配布データに収録されたスコア。

| Compound | Mean saved score | Rows aggregated |
|---|---:|---:|
| 1 | 0.917 | 2 |
| 2 | 0.478 | 1 |
| 3 | 0.359 | 3 |

スコアが下がる方向は、別に測定された呼吸鎖の活性と対応する。ただし、改善の大きさは濃度によって違う。

![化合物1〜3の濃度別NADH依存呼吸鎖活性](shared/proteome-degrader-toxicity/figures/01-respiratory-assay.png)

図1。[Source Data Fig. 6C of the final paper](https://www.nature.com/articles/s41589-026-02347-2)の公開測定値45点を再描画した。各点は同じ濃度の3測定値の平均、誤差棒は標本標準偏差。線は測定点を結んだもので、濃度応答曲線の推定ではない。化合物2・3で存在しない低濃度の値は補っていない。

表2　濃度別のNADH依存呼吸鎖活性。公開値の平均。

| Concentration (µM) | Compound 1 activity (%) | Compound 2 activity (%) | Compound 3 activity (%) |
|---|---:|---:|---:|
| 0.1 | 43.4 | 103.8 | 88.0 |
| 1 | 16.2 | 63.4 | 61.0 |
| 20 | 14.6 | 37.8 | 37.8 |

活性は対照に対する割合で、100%は対照と同程度を表す。0.1 µMでは化合物1の活性が43.4%まで下がる一方、化合物2・3は高い値を保つ。1 µMでも差は残る。しかし20 µMでは、化合物2・3も約38%まで低下する。**作用は弱まったが、全濃度でなくなったわけではない。** 表は公開値の平均で、差の統計的有意性を検定した結果ではない。

このNADH依存の測定は、複合体IからIII・IVへ続く呼吸鎖の機能を調べるものだ。単離した複合体Iへの直接結合を測っているわけではない。論文では、複合体Iを迂回するコハク酸依存のII–III–IV系との比較も行い、複合体Iに関係する影響を支持している。プロテオームの関連から機能実験へ進むことで、構造変更の狙いが具体的になっている。([1](#ref-1))

## 標的分解は残る。ただし「同じ強さ」とは限らない {#_3}

標的以外への影響を減らしても、ARを分解する能力まで失えば設計の目的を満たさない。[原著のSource Data Fig. 5C](https://www.nature.com/articles/s41589-026-02347-2)にあるAR分解\(\mathrm{EC}_{50}\)と、同じ表のスコアを並べると、その関係を確認できる。

![公開された5候補のAR分解EC50とモデルスコア](shared/proteome-degrader-toxicity/figures/02-potency-score.png)

図2。公開された5候補の要約値。横軸はAR分解\(\mathrm{EC}_{50}\)（nM、対数軸）、縦軸は配布データに収録されたスコアを100倍した値。図中の両指標は異なる実験系に由来する。5候補は選ばれた例であり、ライブラリー全体の相関を示す図ではない。

化合物1のAR分解\(\mathrm{EC}_{50}\)は約9.50 nM、化合物3は約27.3 nMで、比は約2.88だ。化合物3にはナノモル濃度域の分解活性が残るが、この点推定だけから同等の分解活性だとは言えない。\(\mathrm{EC}_{50}\)が高くなったことと、呼吸鎖への影響が弱まったことを、両方とも評価に残す必要がある。

また、呼吸鎖活性、HepG2のATP量、AR分解は同じ測定ではない。細胞や条件が違う値を割り算して、患者での治療域に置き換えることもできない。論文には初代ヒト肝細胞やAR陽性細胞、動物での追加実験もあるが、ここで再集計した値は前臨床の測定である。([1](#ref-1))

この段階で判断できるのは、化合物3が「標的分解を残しつつ、特定の呼吸鎖測定で影響を弱めた候補」だということだ。標的分解と呼吸鎖への影響の間にどれほどの余裕があるかは、処理時間や細胞内濃度を対応させた曝露条件がないと定量できない。今回の再集計から、その余裕を数値で確定することはできない。

## 校正に使ったデータでのスコアと新規化合物での予測性能 {#_4}

モデルの評価は、何を新しく予測するかに依存する。公開スコア表213行をFigshareの分割メタデータ（version 1）([2](#ref-2))にIDで照合すると、学習170行、評価43行に一致した。最終論文のスコア表を基準とし、値の異なる旧figshare TableS3とは混ぜていない。

表3　配布データに収録されたスコアと公開分割の照合結果。APは独立評価性能ではない。

| Reaggregated item | Result |
|---|---:|
| Test rows with \(\mathrm{IC}_{50} < 10\) µM | 24 / 43 |
| Test positive fraction | 0.558 |
| Base identifiers present in both training and test sets | 5 |
| Chemical series in the test set | 12 |
| Test series also present in training | 12 |
| AP of saved calibrated scores | 0.847 |

AP（average precision）は、スコアが高い順に並べたときの適合率を、再現率の増分で重み付けして足した指標だ。同点はまとめて計算した。しかし、この0.847を独立した評価性能として読んではいけない。論文Methodsには、**最終モデルの校正に評価用のtest setを使った**と明記されている。配布データに収録されたスコアでのAPには、その校正に使ったラベルが再登場する。

これは論文が報告した個別モデルのAUPRC（narrow search 0.79、wide search 0.78）の再現でもない。ここで計算したのは、校正後に平均された配布データに収録されたスコアの記述的な値である。新規データでの性能を測るなら、学習・モデル選択・校正に使わない評価データを別に用意する必要がある。([1](#ref-1))

分割の単位にも制約がある。元の化合物IDは、公式コードでの集計と同じく、配布データのIDから接尾辞を除いたもので、分子構造の同一性を別途検証したものではない。それでも5つが両側に現れ、化学系列は評価側の12系列すべてが学習側にもある。この分割は既知系列内の測定を評価するもので、新しい系列への一般化を直接示すものではない。新規系列を選別する用途なら、系列ごとに分割した上で、校正用と最終評価用も分ける設計が必要になる。

なお、学習側のメタデータには\(\mathrm{IC}_{50}\)が「>0.032 µM」と記載された1行がある。この下限だけでは10 µM未満かを決められないため、今回のコードでは不明として記録した。評価43行には、この閾値で分類が決まらない値はない。この監査から、該当行が最終学習でどう処理されたかまでは断定していない。

## 呼吸鎖機能とAR分解活性の変化 {#_5}

今回の再集計では、配布データに収録されたスコアの低下に加え、0.1〜1 µMでの呼吸鎖活性の改善とAR分解\(\mathrm{EC}_{50}\)の変化を確認できた。標的以外のタンパク質変化から機能実験と構造変更へ進んだ点に、この研究の具体性がある。

ただし、呼吸鎖への影響が減ったこととAR分解が同じ強さで保たれたことは別である。異なる細胞・測定条件の値から患者での治療域を作ることはできず、低い毒性スコアだけで候補の安全性が確定するわけではない。

## データとコードの公開 {#_6}

[再集計コード・入力CSV・図をダウンロード](shared/proteome-degrader-toxicity/proteome-degrader-toxicity.zip)。Pythonの標準ライブラリだけで集計と6件の計算テストを実行できる。図の再描画にはmatplotlibが必要だ。ZIPの`REPRODUCE.md`に実行手順、`input-provenance.json`に出典URLと元ファイルのハッシュを収録した。

入力は最終論文の補足データ ([3](#ref-3)) から得た[Supplementary Dataset 5](https://media.springernature.com/original/springer-static/esm/art%3A10.1038%2Fs41589-026-02347-2/MediaObjects/41589_2026_2347_MOESM7_ESM.csv)、[Source Data Fig. 5](https://media.springernature.com/original/springer-static/esm/art%3A10.1038%2Fs41589-026-02347-2/MediaObjects/41589_2026_2347_MOESM12_ESM.xlsx)、[Source Data Fig. 6](https://media.springernature.com/original/springer-static/esm/art%3A10.1038%2Fs41589-026-02347-2/MediaObjects/41589_2026_2347_MOESM13_ESM.xlsx)、および[Public split metadata](https://doi.org/10.6084/m9.figshare.28578113)。解析に必要な数値を抽出し、元の表・図・モデルは再配布していない。元論文の図を転載せず、公開数値から独自に描画した。公式コードは公開リポジトリ ([4](#ref-4)) のcommit `1caec1e916a770d04c316f0aa913c1e39e31f4ec`を静的に確認した。

本解析は公開資料を見た後の探索的な再集計である。生のプロテオーム処理、モデルの再学習・校正、系列を除外した評価、臨床安全性の検証は行っていない。

## 参照 {#article-references}

1. <span id="ref-1"></span>Basu, S., Yu, J. S. L., Bosak, J., Bagal, S. K., Crafter, C., Fallan, C., Lemke, O., Freiwald, A., White, M. E. H., Vernardis, S. I., Messner, C. B., Michaloglou, C., Pryde, K., Ramos-Montoya, A., Regan, S., Rodrigo-Brenni, M., Roth, S., Ruffilli, C., Mülleder, M., . . . Ralser, M. (2026). Proteome-guided drug discovery maps and mitigates therapeutic degrader toxicity. *Nature Chemical Biology*. [https://doi.org/10.1038/s41589-026-02347-2](https://doi.org/10.1038/s41589-026-02347-2)
2. <span id="ref-2"></span>Basu, S. (2025). *Proteomic-drug-discovery (Source data)* [Data set]. figshare. [https://doi.org/10.6084/m9.figshare.28578113](https://doi.org/10.6084/m9.figshare.28578113)
3. <span id="ref-3"></span>Basu, S., Yu, J. S. L., Bosak, J., Bagal, S. K., Crafter, C., Fallan, C., et al. (2026). Supplementary Dataset 5 and Source Data for Figures 5 and 6 [Data set]. Supplement to: Proteome-guided drug discovery maps and mitigates therapeutic degrader toxicity. *Nature Chemical Biology*. [https://www.nature.com/articles/s41589-026-02347-2](https://www.nature.com/articles/s41589-026-02347-2)
4. <span id="ref-4"></span>Ralser Laboratory. (n.d.). *Proteomic-drug-discovery* [Computer software]. GitHub. [https://github.com/Ralser-Lab/Proteomic-drug-discovery/tree/1caec1e916a770d04c316f0aa913c1e39e31f4ec](https://github.com/Ralser-Lab/Proteomic-drug-discovery/tree/1caec1e916a770d04c316f0aa913c1e39e31f4ec) [Commit 1caec1e916a770d04c316f0aa913c1e39e31f4ec.]

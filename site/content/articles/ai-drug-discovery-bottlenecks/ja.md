文献・公開資料の確認日：2026年10月6日。2026年の動向を、ボトルネックの移動から考える。

AI創薬について気になるのは、どのモデルが最も賢いかより、**ある工程が速くなったとき、開発全体では何が次の制約になるのか**という問いである。

分子を大量に提案できても、全部を作って試すことはできない。実験を高速化しても、その測定が患者での有効性を予測するとは限らない。臨床試験の登録や運営の待ち時間を減らしても、病態や長期安全性を観察する時間まで同じように短縮できるわけではない。

私の見方は、**AI創薬で重要性が増しているのは、候補を生む能力に加え、実験結果を開発の判断に使える証拠へ変える能力だ**、というものである。これは産業全体で実験設備が不足している、という断定とは違う。公開資料で確認できる変化と、そこから考えられる仮説を分けて見たい。

<span id="_1"></span>

## 対象と確認範囲 {#revision-section-1}

本記事は、査読論文・Perspective、AI研究組織の技術報告、生命科学関連の決算・発表、FDAとFederal Register、Reuters等の報道を横断して確認した論考である。検索日は2026年10月6日。ニュースやSNSを含む全媒体の網羅的調査、産業全体の統計調査、投資収益の予測を実施したものではない。

発表主体の自己報告と独立した検証を区別し、有料資料については確認できた公開部分を用いた。表の数値はそれぞれの公表指標であり、統一基準へ換算していない。図と仮定計算は筆者作成であり、特定の研究開発プログラムの実測ではない。

## AIによる設計と実験の接続 {#1-ai}

2026年には、生命科学へ直接取り組むAI開発組織の動きが目立った。OpenAIは4月にGPT-Rosalindを発表し、9月に対象組織向けの提供を拡大した。Microsoft Researchは9月29日にQuineを発表し、生物学の予測モデルと研究を進める仕組みを組み合わせる構想を示した。いずれも、薬の臨床的成功を証明する発表ではない ([1](#ref-1), [2](#ref-2))。

設計候補を実験で測定した例として、Anthropicは8月、Claudeと専門的なタンパク質設計ツールを組み合わせた実験を報告した。複数の設定を合わせた設計した1,320候補のうち354候補で結合を確認し、15標的中14標的で少なくとも一つの結合タンパク質を得た。単純な合算では26.8%だが、これは一つのモデル・一つの48時間実行の成績ではない。設定別の成績も異なる ([3](#ref-3), [4](#ref-4))。

AdaptyvのTREM2設計イベントでも、人間が設計ツールを運用する10チームと、自律エージェント6チームが候補を提出し、計算上の順位で選んだ100候補を実験した。結合は37件で、人間側25/65、エージェント側12/35だった。差が明確でなかったことを、両者の能力が一般に同等だと読むことはできない。標的は一つで、実験対象は全141候補から選別されている ([5](#ref-5))。

この二つの例から支持できるのは、限定された設計課題でエージェントが実験で結合を確認できる候補を作れる、という点である。結合、機能、体内動態、安全性、患者での便益は、それぞれ検証すべき別の段階になる。

ここで紹介した実験は主にタンパク質・抗体設計であり、その成績を低分子、RNA、細胞治療などの設計全体へ外挿することはできない。また、標的へ作用できることと、その標的への介入がヒトの疾患を改善することは別の問いである。前臨床リードが得られた後も、製造・製剤・品質や非臨床安全性などの検証が残る。

さらに10月2日、XairaはX-Designによる抗体設計の二つの事例を公表した。一つは標的への結合だけでなく、選択性、種間交差反応性、開発に必要な物性を評価し、7週間で前臨床で評価するリード抗体を得たという報告である。ただし、抗原・試薬や狙うエピトープは事前に用意されていた。これは標的探索から臨床までの7週間ではなく、研究主体による限られた事例の報告でもある。「結合した」から「次の開発へ進める」へ、評価の焦点が移る例として読みたい ([6](#ref-6))。

## 設計の高速化が開発全体に届く範囲 {#2}

創薬の反復を、Design–Build–Test–Learn、すなわち設計・作製・測定・学習のループとして見ると、計算の改善が届く範囲を考えやすい。

図1に、設計から実験と臨床評価への接続を示す。

![設計・作製・測定・学習の反復と、臨床での検証を分けた概念図](shared/ai-drug-discovery-bottlenecks/figures/evidence-loop.svg)

*図1．筆者作成の概念図。工程ごとの処理量は異なるため、単純な処理速度の大小を描いたものではない。設計スコアから、実測、臨床的な証拠へ進むには別の検証が必要になる。*

設計を速くすると、作製や測定の待ち時間が相対的に目立つ場合がある。ただし、候補の選別が良くなれば、必要な実験数が減ることもある。自動化、並列実行、工程の重なりによっても、制約の位置は変わる。

したがって、「AIが強くなるほど実験需要は必ず増える」とは言えない。産業動向として検証したいのは、設計数そのものより、**同じ予算・期間で、次の開発判断をどれだけ改善できたか**である。

同じ品質の候補をより少ない費用・時間で得られることや、従来は探索できなかった標的に候補を得ることにも価値がある。その局所的な価値と、開発全体の成功率を改善したという主張は、異なる比較条件で評価すべきだ。

9月のNature CommunicationsのPerspectiveも、生成化学では活性だけでなく、薬物動態や安全性を含む複数の目的をどう両立するかを論じている。評価関数が一つだけ良くても、開発可能な候補へ近づいたとは限らない ([7](#ref-7))。

## 決算から実験需要の変化をどこまで読めるか {#3}

実験需要の増加という仮説を確かめるため、合成、実験、装置、研究受託に関わる公開決算を調べた。以下は同じ市場を測る統計ではなく、変化の幅を確認するための個別例である。

表1に生命科学関連事業の公表指標と比較上の条件を示す。

<span id="table-1"></span>表1．生命科学関連事業の公表指標と比較上の条件

| Business | Period and scope | Reported change | Interpretation limit |
|---|---|---|---|
| Twist Bioscience | Total revenue, fiscal Q3 2026 ending June 30 | $118.4 million; +23% year over year | Total sales, not the quantity of AI-related experiments |
| GenScript Life Science Group | Segment revenue, first half of 2026 | $319 million; +28.8% | Different scope from +27.3% on a comparable group-wide basis |
| Tecan | Total sales in local currencies, first half of 2026 | +3.4% | Currency-adjusted measure; AI-specific sales not separated |
| Revvity Life Sciences | Pro forma organic sales, Q2 2026 | −3% | Adjusted for business scope, currency and other factors |
| Charles River DSA | Discovery and Safety Assessment, Q2 2026 | Reported −1.9%; organic +0.2% | Divestiture and currency adjustments alter the comparison |
| Evotec | Total revenue, first half of 2026 | €300.1 million; −19.2% | Includes effects such as timing of partnership revenue |

出典： ([8](#ref-8), [9](#ref-9), [10](#ref-10), [11](#ref-11), [12](#ref-12), [13](#ref-13))。

この表を、成長率の順位表やAIの恩恵を受ける企業の順位としては使えない。期間、事業、調整方法が違うからだ。一方、実験・研究サービスがすべて同じ方向へ伸びているわけではないことは分かる。

逆に、全体売上が減っていることも、特定の実験や地域で供給制約がないという証拠にはならない。全体の成長と、局所的な待ち時間や不足を分けて確かめる必要がある。

GenScriptはAI創薬関連事業が前年同期から倍増したとも説明している。AI向け需要の存在を示す報告としては重要だが、同事業の売上額や範囲をここから完全には再構成できない。また、売上増加だけでは供給不足を示せない。価格、製品構成、顧客獲得、外注への移行でも売上は増える。

供給制約を主張するなら、納期、稼働率、受注残、実験単価、断った案件、増設後の待ち時間といった情報が必要になる。今回確認した資料だけでは、AIが原因の産業全体の供給不足までは立証できない。

## 実験のAPI化とデータ蓄積による変化 {#4-api}

Adaptyvは4月、標的の照会、実験の注文、費用見積もり、状態確認、構造化結果の取得を可能にするAPIを発表した。これはモデルの出力を実験へ渡し、測定を次の設計へ戻す手間を減らす方向にある。ただし、APIがあることと、実験が無人・即時に完了することは同じではない ([14](#ref-14))。

データを作る規模も増している。Illuminaは7月、Billion Cell Atlasで3億5,000万超の細胞を測定し、6ペタバイト超のデータを生成したと報告した。これは進捗の報告であり、名称にある10億細胞がすでに完成したという意味ではない。Lilaも8月、95万のRNA配列を物理的に合成し、細胞で測定した独自データについて説明している。後者は研究主体の発表であり、全データが独立に検証できる形で公開されたことまでは示さない ([15](#ref-15), [16](#ref-16))。

共有の仕方にも変化がある。Lilly TuneLabは、参加者がモデルを利用し、分子情報を直接共有せずにモデルの学習に参加する連合学習（federated learning）の仕組みを説明している。これはデータの持ち方を工夫する例であって、誰でも全学習データを使えるという話ではない ([17](#ref-17))。

ここで私が重視したいのは、データ量より、その意味を再現できるかである。例えば、タンパク質の実験で「結合しなかった」と記録された候補が、本当に非結合なのか、そもそも発現しなかったのかでは、次のモデルへ渡す情報が変わる。

TREM2の例では100件中、結合37件、非発現11件、非結合52件だった。この区別は、残り63件をまとめて一律に「結合なし」と扱うより有用である。ただし非結合にも、濃度範囲や検出限界などの条件が付く。測定値、失敗の理由、選別の過程、測らなかった候補を残すことが、次の学習の質を決める。

測定系、陽性・陰性対照、反復測定の結果も必要になる。また、高得点の候補だけを測れば、それ以外の領域については評価できない。予算内で独立に選んだ探索候補や対照を含めることは、この偏りを点検する方法の一つである。

## データ生成だけでは足りない理由 {#5}

8月公開のBenderらのNature Reviews Drug DiscoveryのPerspectiveは、データ生成そのものより、それを臨床に関係する判断へ結び付けることを重視している。本記事では公開されている該当部分を参照した。これは「物理的な実験が次の不足になる」という見方への重要な反論である ([18](#ref-18))。

私はこの反論を、実験への投資が不要だという意味には読まない。**測定が増えても、解きたい問いと測定系が合っていなければ、判断の不確実性はあまり減らない**という指摘として受け止める。

例えば、結合を改善したい場面と、患者で十分な曝露を得たい場面では、必要な実験が違う。病態への作用を確認したいなら、測りやすい細胞系の応答だけでは足りないこともある。大量の似た測定を追加するより、予測の前提が崩れる条件を一つ調べる方が、候補の選択を変える場合がある。

この見方では、ボトルネックは一列に並ぶ装置の最も遅いものとは限らない。次の判断を変える証拠が、どの条件で手に入るかが問題になる。

仮に、候補Aは試験管内の活性が高い一方、効果に必要な曝露をヒトで安全に達成できるかが不確かで、候補Bは活性がやや低くても曝露の見通しが良いとする。このとき結合実験を増やすより、曝露予測や安全性の前提を点検する方が、AとBの優先順位を変えうる。必要な曝露を安全に達成できないとの結果なら、Aの継続を見直す理由になる。これは説明用の仮想例であり、具体的な候補薬の比較結果ではない。必要な測定は、まず何を決めたいかを定め、その決定を変える不確実性から選ぶ。単に最も不確かな項目ではなく、測定結果が候補の選択や継続・中止を変えうる項目を、費用と所要時間も含めて優先する。

## 実験需要は増えるのか：仮定を分けて計算する {#6}

議論を整理するため、一定の判断点まで進めるプログラム群の総実験数を、プログラム数\(P\)、1プログラムあたりに必要な反復回数\(R\)、1反復あたりの候補数\(B\)の積として近似する。

\[
E=P\times R\times B
\]

これは同程度の判断点と作業量を持つプログラムを想定した説明用のモデルである。\(R\)と\(B\)を共通の代表値としておき、実験の種類、反復測定、費用、工程間の重複を省いている。プログラムごとの異質性が大きい場合は個別の実験数を足し合わせる必要がある。

表2に実験数に関する仮定計算を示す。

<span id="table-2"></span>表2．実験数に関する仮定計算

| Illustrative assumption | Program-count multiplier | Rounds multiplier | Candidates-per-round multiplier | Experiment-count multiplier |
|---|---:|---:|---:|---:|
| Selection alone improves | 1.0 | 1.0 | 0.5 | 0.5 |
| More programs and better selection | 3.0 | 1.0 | 0.5 | 1.5 |
| More programs and fewer required rounds | 3.0 | 0.5 | 0.5 | 0.75 |

*表の値は筆者が設定した仮定であり、市場予測・実測値ではない。倍率は基準シナリオとの比較。年間の実験需要を直接予測する表ではない。*

ここで反復回数の減少は、1回の所要時間の短縮とは異なる。実験が速くなれば同じ期間に実行できる反復が増える場合もあるため、この表では時間の短縮効果を直接モデル化していない。

同じ「1反復の候補数が半減する」という改善でも、全体の実験数は増えうるし、減りうる。さらに、実験数が増えても単価が下がれば、外部サービスの売上が同じ倍率で増えるとは限らない。内製化すれば外注先の売上には現れない。

したがって、需要増を論じるなら、AIでどの因子が変わったのかを測りたい。今の公開決算は、その一部を見る材料であり、式の全因子を同定できるデータではない。

## 臨床への前進とAIの優位性の証明 {#7-ai}

AIを用いた設計の候補が、臨床で検証される段階へ進んでいることは重要である。

Generate:Biomedicinesのパイプラインは、重症喘息を対象とする抗TSLP抗体GB-0895をPhase IIIとして掲載している。Insilicoは9月10日、特発性肺線維症（IPF）を対象とするrentosertibのPhase IIIで最初の患者への投与を発表した。一方、Reutersは1月、Isomorphic Labsの最初の臨床試験開始目標が、前年末から2026年末へ変更されたと報じた。最後の例は予定についての報道であり、試験開始の確認ではない ([19](#ref-19), [20](#ref-20), [21](#ref-21))。

同じPhase IIIでも、標的の検証段階は異なる。TSLPには既承認薬tezepelumabによる重症喘息でのヒトでの治療効果を検証した実績がある。一方、rentosertibはIPFでのTNIKへの介入を検証している。前者の進展を新標的の妥当性の証明と読むことはできず、既存薬があることもGB-0895自体の有効性・安全性を保証しない ([22](#ref-22), [23](#ref-23))。

rentosertibには、2025年に査読論文として報告されたPhase IIa試験もある。71人を無作為化した12週間の試験で、主要目的は安全性・忍容性、肺機能の変化は副次的評価だった。これは候補薬について患者で得られた証拠である。しかし、非AI設計の候補と同条件で比較した試験ではなく、AIが成功確率を上げたことの直接的な因果証明にはならない ([23](#ref-23))。

IQVIAは5月、AIの関与を確認した新興バイオ企業のプログラムを、同じ企業区分・規模の非AI群と比較し、直近3年間のPhase I成功率が75%、Phase IIは非AI群と同程度、Phase IIIは分析に十分な件数がないと説明した。小規模なコホートであることも明記している。本記事で利用したのは公開解説であり、有料レポートの全プログラム・分母を独立に再計算したものではない ([24](#ref-24))。

この結果は初期開発の成績をみる手がかりだが、AI使用の有無だけが違う比較ではない。適応疾患、標的、モダリティ、資金、経験、候補の選び方による違いが残る。Phase Iの前進から、患者での有効性や承認までの改善を自動的に推論することもできない。

標的探索、分子設計、既存候補の最適化など、AIが関わった工程も同一ではない。また、公開された成功例が目立つこと自体による報告・選択の偏りがあり、進展例だけから全候補の成功率は求められない。

候補を提案する時間だけでは、開発の改善を評価できない。同じ種類の課題で、失敗を見分ける速さと、臨床へ進めた候補の質を比較する必要がある。

## 非臨床評価の選択肢と必要な検証 {#8}

FDAは3月、New Approach Methodologies（NAMs）の利用と検証についてドラフトガイダンスを公表した。規制当局への提出に用いる開発段階の評価を対象とし、創薬研究そのもののガイダンスではない。ヒト由来の試験系や計算モデルなどを、どの目的で、どの範囲まで信頼して使うかという問題である。ドラフトを最終的な実施基準として扱うことはできない ([25](#ref-25))。

9月には、規則中のanimal等の表現をnonclinicalへ整理するdirect final ruleも公表された。ただし、2026年10月6日時点ですでに施行済みではない。掲載文書では施行日を2027年2月4日とし、重大な反対意見があれば撤回する手続きを定めている ([26](#ref-26))。

FDAは、この用語変更が特定の方法を要求したり、証拠の基準を変えたりするものではないと説明している。したがって「動物試験が不要になり、計算だけで薬を開発できる」と読むのは誤りである ([27](#ref-27))。

試験系の選択肢が広がるほど、測定が何を代表しているか、ヒトへの予測にどの程度使えるかの検証が重要になる。実験を減らすことと、必要な証拠を減らすことは別である。

Virtual Biology Initiativeが掲げる測定とモデルの接続も、この隔たりに関わる構想である。発表された計画と、すでに検証された性能は区別している ([28](#ref-28))。

## 結論 {#9}

分子を提案する計算、細胞での応答、患者での有効性では、失敗の意味も分母も異なる。候補を速く作れたという結果を、そのまま臨床開発の成功確率へ置き換えることはできない。



今回読んだ資料を一つの「AI創薬の成功率」にまとめなかったのは、その尺度がそろっていないためだ。


2026年11月2日訂正：表のEvotec上期売上を301百万ユーロから300.1百万ユーロへ訂正した。[SEC掲載の2026年上期報告](https://www.sec.gov/Archives/edgar/data/1412558/000110465926095267/tm2623114d1_ex99-1.htm)のHighlights「Group revenues decreased by 19.2% to €300.1 m」に従う。

## 参照 {#revision-section-2}

1. <span id="ref-1"></span>OpenAI. (2026, April 16). *Introducing GPT-Rosalind for life sciences research*. [https://openai.com/index/introducing-gpt-rosalind/](https://openai.com/index/introducing-gpt-rosalind/) [Updated 2026 Sep 11; cited 2026 Oct 27.]
2. <span id="ref-2"></span>Fusi, N., & Carlson, J. M. (2026, September 29). *Introducing Quine: An AI research system designed for the complexity of biology*. Microsoft Research. [https://www.microsoft.com/en-us/research/blog/introducing-quine-an-ai-research-system-designed-for-the-complexity-of-biology/](https://www.microsoft.com/en-us/research/blog/introducing-quine-an-ai-research-system-designed-for-the-complexity-of-biology/) [Cited 2026 Oct 27.]
3. <span id="ref-3"></span>Anthropic. (2026, August 18). *How Claude is accelerating protein design and analytical chemistry*. [https://www.anthropic.com/research/Claude-accelerates-protein-design](https://www.anthropic.com/research/Claude-accelerates-protein-design) [Cited 2026 Oct 27.]
4. <span id="ref-4"></span>Claude Science, & Shanehsazzadeh, A. (2026, August 18). *Autonomous de novo protein binder design with Claude* [Technical report]. Anthropic. [https://www-cdn.anthropic.com/30bf50e22a01388bb29bf077ee3f244531594b7a.pdf](https://www-cdn.anthropic.com/30bf50e22a01388bb29bf077ee3f244531594b7a.pdf) [Cited 2026 Oct 27.]
5. <span id="ref-5"></span>Adaptyv Bio. (2026, May 13). *Can LLMs design proteins?* [https://www.adaptyvbio.com/blog/agents-vs-humans](https://www.adaptyvbio.com/blog/agents-vs-humans) [Cited 2026 Oct 27.]
6. <span id="ref-6"></span>Xaira Design Team. (2026, October 2). *De novo design of progressable antibodies to therapeutic targets*. Xaira Therapeutics. [https://www.xaira.com/news/de-novo-design-of-progressable-antibodies-to-therapeutic-targets](https://www.xaira.com/news/de-novo-design-of-progressable-antibodies-to-therapeutic-targets) [Cited 2026 Oct 27.]
7. <span id="ref-7"></span>Torren-Peraire, P., Schneider, N., Rodríguez-Pérez, R., Fairhurst, R. A., & Lanini, J. (2026). Multi-objective optimization in the context of generative chemistry. *Nature Communications*, *17*(1), Article 9405. [https://doi.org/10.1038/s41467-026-77324-3](https://doi.org/10.1038/s41467-026-77324-3)
8. <span id="ref-8"></span>Twist Bioscience. (2026, August 3). *Twist Bioscience reports fiscal third quarter 2026 financial results* [Press release]. U.S. Securities and Exchange Commission. [https://www.sec.gov/Archives/edgar/data/1581280/000158128026000044/twst-2026630xex991.htm](https://www.sec.gov/Archives/edgar/data/1581280/000158128026000044/twst-2026630xex991.htm) [Cited 2026 Oct 27.]
9. <span id="ref-9"></span>GenScript. (2026). *GenScript reports 27.3% first-half 2026 revenue growth as AI drug discovery business doubles*. [https://www.genscript.com/genscript-biotech-announces-2026-interim-results.html](https://www.genscript.com/genscript-biotech-announces-2026-interim-results.html) [Cited 2026 Oct 27.]
10. <span id="ref-10"></span>Tecan. (2026). *Tecan reports growth of 3.4% in local currencies and adjusted EBITDA margin of 15.1% for the first half of 2026, outlook confirmed* [Press release]. [https://www.tecan.com/corporate-news/tecan-reports-growth-of-3-4-in-local-currencies-and-adjusted-ebitda-margin-of-15-1-for-the-first-half-of-2026-outlook-confirmed-63595](https://www.tecan.com/corporate-news/tecan-reports-growth-of-3-4-in-local-currencies-and-adjusted-ebitda-margin-of-15-1-for-the-first-half-of-2026-outlook-confirmed-63595) [Cited 2026 Oct 27.]
11. <span id="ref-11"></span>Revvity. (2026, August 4). *Revvity announces financial results for the second quarter of 2026* [Press release]. [https://news.revvity.com/press-announcements/press-releases/press-release-details/2026/Revvity-Announces-Financial-Results-for-the-Second-Quarter-of-2026/default.aspx](https://news.revvity.com/press-announcements/press-releases/press-release-details/2026/Revvity-Announces-Financial-Results-for-the-Second-Quarter-of-2026/default.aspx) [Cited 2026 Oct 27.]
12. <span id="ref-12"></span>Charles River Laboratories. (2026). *Second-quarter 2026 financial results* [Descriptive title]. [https://ir.criver.com/news-releases/news-release-details/charles-river-laboratories-announces-second-quarter-2026-results](https://ir.criver.com/news-releases/news-release-details/charles-river-laboratories-announces-second-quarter-2026-results) [Cited 2026 Oct 6.]
13. <span id="ref-13"></span>Evotec. (2026). *Interim statement 6M 2026*. U.S. Securities and Exchange Commission. [https://www.sec.gov/Archives/edgar/data/1412558/000110465926095267/tm2623114d1_ex99-1.htm](https://www.sec.gov/Archives/edgar/data/1412558/000110465926095267/tm2623114d1_ex99-1.htm) [Cited 2026 Oct 27.]
14. <span id="ref-14"></span>Adaptyv Bio. (2026, April 1). *Adaptyv API: Giving everyone access to a real lab*. [https://www.adaptyvbio.com/blog/adaptyv-api](https://www.adaptyvbio.com/blog/adaptyv-api) [Cited 2026 Oct 27.]
15. <span id="ref-15"></span>Illumina. (2026). *Illumina expands Billion Cell Atlas program with new AI drug developers* [Press release]. [https://www.illumina.com/company/news-center/press-releases/2026/27191.html](https://www.illumina.com/company/news-center/press-releases/2026/27191.html) [Cited 2026 Oct 27.]
16. <span id="ref-16"></span>LILA Editorial Team. (2026, August 28). *From prompt to CAR-T: Inside Lila’s RNA discovery engine*. [https://www.lila.ai/news/inside-lilas-rna-discovery-engine](https://www.lila.ai/news/inside-lilas-rna-discovery-engine) [Cited 2026 Oct 27.]
17. <span id="ref-17"></span>Eli Lilly and Company. (n.d.). *Introducing Lilly TuneLab*. [https://tunelab.lilly.com/](https://tunelab.lilly.com/) [Cited 2026 Oct 27.]
18. <span id="ref-18"></span>Bender, A., Thomas, M. C., Scannell, J. W., Shaywitz, D. A., Ghiandoni, G. M., Greener, J. G., Pruteanu, L.-L., Jacobson, R. D., Handa, K., Hirano, M., Seal, S., Mahale, M., Schmidt, M. F., Ahfeldt, T., Grisoni, F., & Cortes-Ciriano, I. (2026). Artificial intelligence in drug discovery — what it is, where we stand and the path forward. *Nature Reviews Drug Discovery*, *25*(11), 855–876. [https://doi.org/10.1038/s41573-026-01496-2](https://doi.org/10.1038/s41573-026-01496-2)
19. <span id="ref-19"></span>Generate:Biomedicines. (n.d.). *Our pipeline*. [https://generatebiomedicines.com/pipeline/](https://generatebiomedicines.com/pipeline/) [Cited 2026 Oct 27.]
20. <span id="ref-20"></span>Insilico Medicine. (2026, September 10). *Insilico Medicine doses first patient in GENESIS-IPF-3, the world’s first phase III trial of a generative AI-driven innovative drug*. [https://insilico.com/news/isn1009261-insilico-medicine-doses-first-patient-genesis-ipf-3](https://insilico.com/news/isn1009261-insilico-medicine-doses-first-patient-genesis-ipf-3) [Cited 2026 Oct 27.]
21. <span id="ref-21"></span>Reuters. (2026, January 20). *Google-backed Isomorphic Labs delays clinical trial timeline*. Investing.com. [https://www.investing.com/news/stock-market-news/googlebacked-ai-drug-discovery-startup-isomorphic-labs-delays-clinical-trial-timeline-4456134](https://www.investing.com/news/stock-market-news/googlebacked-ai-drug-discovery-startup-isomorphic-labs-delays-clinical-trial-timeline-4456134) [Cited 2026 Oct 27.]
22. <span id="ref-22"></span>US Food and Drug Administration. (n.d.). *FDA approves maintenance treatment for severe asthma*. [https://www.fda.gov/drugs/news-events-human-drugs/fda-approves-maintenance-treatment-severe-asthma](https://www.fda.gov/drugs/news-events-human-drugs/fda-approves-maintenance-treatment-severe-asthma) [Cited 2026 Oct 27.]
23. <span id="ref-23"></span>Xu, Z., Ren, F., Wang, P., Cao, J., Tan, C., Ma, D., Zhao, L., Dai, J., Ding, Y., Fang, H., Li, H., Liu, H., Luo, F., Meng, Y., Pan, P., Xiang, P., Xiao, Z., Rao, S., Satler, C., . . . Zhavoronkov, A. (2025). A generative AI-discovered TNIK inhibitor for idiopathic pulmonary fibrosis: A randomized phase 2a trial. *Nature Medicine*, *31*(8), 2602–2610. [https://doi.org/10.1038/s41591-025-03743-2](https://doi.org/10.1038/s41591-025-03743-2)
24. <span id="ref-24"></span>Roland, A. (2026, May 14). *IQVIA Institute’s Global R&D Trends 2026 report finds credible signal on AI-enabled programs*. IQVIA. [https://www.iqvia.com/blogs/2026/05/iqvia-institutes-global-r-and-d-trends-2026-report-finds-credible-signal-on-ai-enabled-programs](https://www.iqvia.com/blogs/2026/05/iqvia-institutes-global-r-and-d-trends-2026-report-finds-credible-signal-on-ai-enabled-programs) [Cited 2026 Oct 27.]
25. <span id="ref-25"></span>US Food and Drug Administration. (2026, March). *General considerations for the use of new approach methodologies in drug development* [Draft guidance]. [https://www.fda.gov/regulatory-information/search-fda-guidance-documents/general-considerations-use-new-approach-methodologies-drug-development](https://www.fda.gov/regulatory-information/search-fda-guidance-documents/general-considerations-use-new-approach-methodologies-drug-development) [Not for implementation; cited 2026 Oct 27.]
26. <span id="ref-26"></span>US Food and Drug Administration. (2026, September 22). *Nonclinical testing terminology* [Direct final rule; Document 2026-19350]. Federal Register. [https://www.federalregister.gov/documents/2026/09/22/2026-19350/nonclinical-testing-terminology](https://www.federalregister.gov/documents/2026/09/22/2026-19350/nonclinical-testing-terminology) [Cited 2026 Oct 27.]
27. <span id="ref-27"></span>US Food and Drug Administration. (n.d.). *New approach methodologies (NAMs)*. [https://www.fda.gov/science-research/science-and-research-special-topics/new-approach-methodologies-nams](https://www.fda.gov/science-research/science-and-research-special-topics/new-approach-methodologies-nams) [Cited 2026 Oct 27.]
28. <span id="ref-28"></span>Biohub. (2026, April 29). *Biohub launches the Virtual Biology Initiative to galvanize a global effort to create the open data foundation for AI-accelerated biology*. [https://biohub.org/news/virtual-biology-initiative/](https://biohub.org/news/virtual-biology-initiative/) [Cited 2026 Oct 27.]

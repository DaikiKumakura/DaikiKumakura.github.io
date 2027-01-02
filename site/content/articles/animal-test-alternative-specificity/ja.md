ヒト肝臓チップの性能としてよく引かれるのは「感度87%・特異度100%」という組である。その根拠である盲検の27剤は、肝毒性のある22剤と毒性のない5剤からなる ([1](#ref-1))。87%を出した解析が使った非毒性薬はそのうち3剤で、その閾値は非毒性薬を毒性と判定しないように選ばれている。特異度は安全な化合物を誤って止める頻度を決める値である。計算モデルや臓器チップが動物実験の代わりを務めるとき、成り立っていなければならないのはこちらだと私は読む。公表された集計から、二つの指標を区間付きで計算し直した。

## 対象と確認範囲

FDAは2025年4月に、非臨床安全性試験での動物実験を減らす行程表を公表し、モノクローナル抗体から着手した ([2](#ref-2))。1年後の報告では、初のAIベースの医薬品開発ツールを資格認定し、新しい試験法の総合的証拠としての利用を広げる指針案を出したとしている ([3](#ref-3))。2026年9月には、規則中の「動物試験」を「非臨床試験」へ置き換える直接最終規則を公表した。新たな要求は課さず、安全性の証拠そのものに焦点を当てて、それを得る手法には踏み込まないとしている。施行日は2027年2月4日で、2026年12月7日までに重大な反対意見が寄せられた場合は撤回するとしている ([4](#ref-4))。用語の置き換えそのものは[既存の記事](ai-drug-discovery-bottlenecks.html)で扱った。

実際に何が受け入れられたかは、二つの決定に表れている。2025年12月8日、FDAは代謝機能障害関連脂肪肝炎（MASH）の臨床試験で肝生検画像を採点するAIM-NASHを資格認定した。最終的な解釈の責任は病理医が負い、生成された点数を採否する ([5](#ref-5))。2026年6月3日付のFDAの発表によれば、医薬品評価研究センター（CDER）が計算モデルとして初の意向表明書を受理した。ISTAND（新薬のための革新的科学技術アプローチ）の手続きで、新規候補の構造を毒性リスクが既知の参照薬と照合して薬物性肝障害（DILI）を予測するAI肝臓モデルである。発表は、これを3段階の最初の一歩とし、予測を総合的証拠の一部に位置づけている ([6](#ref-6))。受理そのものの日付はこのページに書かれていない。

この領域で動物実験の代替の性能として最も引かれるのは、IQコンソーシアムが推奨した盲検27剤を870個の肝臓チップで評価した研究である ([1](#ref-1))。チップは測定の反復であり、以下の分類率の分母はすべて剤であってチップではない。訂正後の版の[原著のTable 5](https://doi.org/10.1038/s43856-022-00209-1#Tab5)と[原著のTable 6](https://doi.org/10.1038/s43856-022-00209-1#Tab6)の集計を使い、感度と特異度のClopper–Pearson区間、真の特異度がいくつなら偽陽性ゼロが観測されるか、ある下限を得るために必要な非毒性薬の数、陽性的中率と陰性的中率を計算した。チップの測定値自体は再解析していない。

## 閾値は何にかかるのか

この研究は各薬剤を安全域に似た一つの比に要約する。モデルで観測された最小毒性濃度を、臨床での最高血漿中濃度で割った値である。この比は無次元で、閾値を超えた薬剤を非毒性と判定する。原著のTable 5は閾値50を使う。肝スフェロイドの先行研究で使われた値である ([7](#ref-7))。原著のTable 6は非結合形濃度で解析し直し、チップの閾値を375、スフェロイドの閾値を2250としている。87%はTable 6のうち両ドナーの行である。

**表1.** 公表された集計から計算し直した感度と特異度（正確な95%区間）

| Analysis | Threshold | Detected / hepatotoxic | Sensitivity (95% CI) | Correct / non-toxic | Specificity (95% CI) |
| --- | ---: | ---: | ---: | ---: | ---: |
| Chip, donor 1 | 50 | 16/22 | 72.7% (49.8–89.3%) | 5/5 | 100% (47.8–100%) |
| Chip, donor 2 | 50 | 9/15 | 60.0% (32.3–83.7%) | 3/3 | 100% (29.2–100%) |
| Chip, both donors | 50 | 12/15 | 80.0% (51.9–95.7%) | 3/3 | 100% (29.2–100%) |
| Spheroid | 50 | 8/19 | 42.1% (20.3–66.5%) | 2/3 | 66.7% (9.4–99.2%) |
| Chip, donor 1 | 375 | 17/22 | 77.3% (54.6–92.2%) | 5/5 | 100% (47.8–100%) |
| Chip, donor 2 | 375 | 11/15 | 73.3% (44.9–92.2%) | 3/3 | 100% (29.2–100%) |
| Chip, both donors | 375 | 13/15 | 86.7% (59.5–98.3%) | 3/3 | 100% (29.2–100%) |
| Spheroid | 2250 | 9/19 | 47.4% (24.4–71.1%) | 3/3 | 100% (29.2–100%) |

集計は[原著のTable 5](https://doi.org/10.1038/s43856-022-00209-1#Tab5)と[原著のTable 6](https://doi.org/10.1038/s43856-022-00209-1#Tab6)による。スフェロイドの行は、同じ実験の並行群ではなく、既発表のスフェロイドの結果を原著がまとめたものである ([7](#ref-7))。小数第1位までの比率と区間はすべて本記事の計算で、原著は整数の百分率で報告している。4行目の特異度66.7%は、公表された訂正がこの欄の100を67に改めた後の値である ([8](#ref-8))。原著がこの2表で区間を付けているのは感度だけで、閾値375の両ドナーの行は61.5–96.0%である。上の59.5–98.3%に近い。区間の算出法は原著に書かれていない。公表値は8行すべてでWilsonスコア区間と0.6ポイント以内で一致するが、これは著者の記述ではなく私の推論である。

二つめの解析の閾値は、この集計と独立に決められたものではない。著者らは、偽陽性を出さずに感度を最大化するように375を選び、スフェロイドの閾値も同様に特異度100%を保つように選んだと述べている。したがってこの解析の偽陽性欄のゼロは、同じ数剤の上で選んだ動作点の性質であって、集合外で確かめた結果ではない。2表を通じて偽陽性は1件だけで、それは先行研究から引き継いだ閾値でのスフェロイドである。

表からはさらに2点が読める。この研究で特異度の分母が最も大きい解析でも5剤にとどまる。そして87%と100%は同じ薬剤集合から出ていない。両ドナーの行は両方のドナーで試験した18剤、つまり肝毒性15剤と非毒性3剤を対象とし、ドナー1単独なら肝毒性22剤すべてを覆って感度は77.3%になる。この二つの感度は異なる薬剤集合で測られており、その差はドナーの違いではない。チップとスフェロイドの行も非毒性薬を共有していない。非毒性5剤のうち2剤はスフェロイドで試験されておらず、チップの3剤とスフェロイドの3剤で重なるのは1剤である。

## 3剤で特異度をどこまで絞れるか

非毒性薬 \(n\) 剤で偽陽性が1件もない場合、特異度の両側95%区間の下限は \(0.025^{1/n}\) になり、\(n = 3\) で29.2%、\(n = 5\) で47.8%である。逆から見ると、真の特異度が50%のモデルでも非毒性薬3剤を正しく判定することは12.5%の確率で起こる。60%なら21.6%、70%なら34.3%である。3剤での真陰性率100%という報告は、安全な化合物の多くを誤判定するモデルとも両立する。

下限を90%にするには36剤の非毒性薬を正しく判定する必要があり、95%にするには72剤を要する。これは表1で使った両側区間での値である。片側95%の下限なら厳密には29剤と59剤、3の法則の近似 \(3/n\) では30剤と60剤になる。薬剤を順番に試験する必要はない。下限が求めるのは、その規模の集合に偽陽性が1件もないことである。

この非毒性5剤は易しい集合ではない。IQコンソーシアムの一覧は、各薬剤を構造の似た肝毒性薬と対にしている。構造だけで判定するモデルならここで外すはずである。その設計ゆえに1剤ごとの正答には情報がある。ただしそれで3剤が30剤になるわけではない。

## 陽性と出た化合物の読み方

スクリーニングで判断に効くのは、毒性ありと判定された化合物が実際に肝障害を起こす確率である。

\[ \mathrm{PPV} = \frac{\mathrm{sensitivity} \times \pi}{\mathrm{sensitivity} \times \pi + (1 - \mathrm{specificity})(1 - \pi)} \]

ここで \(\pi\) は、検査にかけた化合物のうち実際に肝毒性を持つものの割合である。特異度がちょうど100%なら的中率は \(\pi\) によらず100%になる。だからこそ区間の残りが効いてくる。

**表2.** 感度86.7%のときの陽性的中率（特異度と有病割合別）

| Specificity | PPV at prevalence 20% | PPV at prevalence 40% |
| ---: | ---: | ---: |
| 100% | 100% | 100% |
| 95% | 81.2% | 92.0% |
| 90% | 68.4% | 85.2% |
| 80% | 52.0% | 74.3% |
| 47.8% | 29.3% | 52.5% |
| 29.2% | 23.4% | 44.9% |

上の式による計算。下2行は表1の区間の下限、その上の3行は区間内に置いた参照点であり、6行のいずれも性能の推定値ではない。有病割合は例示である。あるスクリーニングに入る候補のうちヒトで肝障害を起こす割合に確立した基準値はない。著者らが学会抄録を引いてDILIに帰した13%は、安全性に起因する試験失敗に占める割合であって、検査にかけた候補に占める割合ではないため、この基準値にはならない。

陰性的中率の動きはずっと小さい。感度を点推定の86.7%に、有病割合を20%に固定すると、表の特異度の全範囲を通じて96.8%から89.8%へ下がるだけである。感度を代わりにその下限59.5%に置くと、同じ範囲で90.8%から74.3%まで動く。つまりこの安定性は証拠の性質ではなく点推定の性質である。

## 公開ベンチマークはどちらを絞り込んでいるか

閾値375の両ドナーの行で、二つの区間の幅は同等ではない。感度は59.5%から98.3%までの38.8ポイント、特異度は29.2%から100%までの70.8ポイントにわたる。分母の大きいドナー1でも37.5ポイントと52.2ポイントである。公開されたベンチマークは、チップが肝毒性化合物を何割捕まえるかを、安全な化合物を誤って止める頻度より約2倍強く絞り込んでいる。

これは表2とは別の主張である。表2が示すのは、陽性的中率が特異度に敏感で陰性的中率はそうではない、ということである。一方は証拠が何を定めるかの話、他方は与えられた率の組から何が導かれるかの話である。目下の判断については両方が同じ向きを指す。動物実験を置き換える判断は、ベンチマークが最も絞り込めていない量へ重みを移す。

## 分母が決まる場所

FDAの二つの決定は、どちらも一般的な精度の主張ではなく、定められた使用文脈に手法を結び付けている。一つはある疾患の試験での活動性評価に限り、病理医がすべての出力を確認する。もう一つは低分子候補のDILIリスク評価を数ある入力の一つとする ([5](#ref-5), [6](#ref-6))。この構造が、どの分母を当てはめるかを決める。肝臓チップのベンチマーク集合は、IQコンソーシアムの構造が対応する薬剤対に、標準的な非臨床パッケージを動物モデルで通りながら臨床で肝毒性を示した8剤を加えて組まれている ([1](#ref-1))。そうした選び方をした化合物で良い成績を出したモデルは、初期探索のスクリーニングに入る集団とは異なる母集団で測られている。初期探索では、大半の候補がそもそも臨床用量に届かない。

## 限界

区間は、各薬剤を独立な観測とみなし、モデルごとに共通の誤り確率を仮定している。ベンチマーク薬は機序の網羅と構造の対応によって選ばれているため、誤りの確率はその意味で交換可能ではない。区間は参照値であり、新しいスクリーニングで得られる値の推定ではない。表1の行どうしも独立ではない。チップの4行は同じ5剤に由来し、二つの解析は閾値とタンパク結合の補正の有無が同時に異なるため、一つの量を続けて測った結果としては読めない。2解析の間ではどの率も上昇または同等であり、感度と特異度のトレードオフは出ていない。これは二つめの閾値の選び方から見て当然であり、トレードオフがないことの証拠ではない。表2の的中率は率を1組だけ使い、それを生んだ閾値を考慮していない。この手続きに入ったAI肝臓モデルが同じ性質を持つかは、公開された性能データを見つけられなかったため評価していない。ここで述べたのは公表された集計が何を支持するかだけであり、臓器チップや化学構造に基づくモデルが肝障害の生物学をどの程度再現するかには触れていない。

## 結論

答えは、盲検の全集合では非毒性薬5剤、87%を出した解析では3剤である。これらの研究の感度は15剤から22剤を分母とし、区間付きで報告されている。特異度の分母は3剤から5剤で、区間は付いておらず、見出しの解析では偽陽性が出ないように選んだ閾値から出ている。病理医が介在する道具の資格認定から、肝障害を計算で予測する道具の意向表明書の受理へとFDAが進むとき、安全な化合物が生き残るかを決める値は、公開ベンチマークが最も絞り込めていない値である。

## データとコードの公開状況

[再計算用コード](shared/animal-test-alternative-specificity/companion.zip)はPython 3の標準ライブラリで実行でき、Python 3.12.4で動作を確認した。ZIPを展開して `python analysis.py` を実行すると、公表された2×2の集計から本記事の表1と表2、区間、必要な薬剤数、的中率を再計算する。照合用に `expected_output.txt` を同梱した。

## 参照
1. <a id="ref-1"></a> Ewart, L., Apostolou, A., Briggs, S. A., Carman, C. V., Chaff, J. T., Heng, A. R., Jadalannagari, S., Janardhanan, J., Jang, K.-J., Joshipura, S. R., Kadam, M. M., Kanellias, M., Kujala, V. J., Kulkarni, G., Le, C. Y., Lucchesi, C., Manatakis, D. V., Maniar, K. K., Quinn, M. E., . . . Levner, D. (2022). Performance assessment and economic analysis of a human Liver-Chip for predictive toxicology. *Communications Medicine*, *2*, Article 154. [https://doi.org/10.1038/s43856-022-00209-1](https://doi.org/10.1038/s43856-022-00209-1) [Tables 1, 4, 5 and 6 and the accompanying results, as corrected.]
2. <a id="ref-2"></a> U.S. Food and Drug Administration. (2025, April). *Roadmap to reducing animal testing in preclinical safety studies*. [https://www.fda.gov/media/186092/download](https://www.fda.gov/media/186092/download) [Title page undated; the FDA announced the roadmap in April 2025. Executive summary and the section on the monoclonal antibody starting point.]
3. <a id="ref-3"></a> U.S. Food and Drug Administration. (2026, April 20). *FDA achieves year 1 goals in reducing animal testing in drug development* [Press release]. [https://www.fda.gov/news-events/press-announcements/fda-achieves-year-1-goals-reducing-animal-testing-drug-development](https://www.fda.gov/news-events/press-announcements/fda-achieves-year-1-goals-reducing-animal-testing-drug-development) [Retrieved January 2, 2027.]
4. <a id="ref-4"></a> Food and Drug Administration. (2026, September 22). Nonclinical testing terminology. *Federal Register*, *91*, 59988. [https://www.federalregister.gov/documents/2026/09/22/2026-19350/nonclinical-testing-terminology](https://www.federalregister.gov/documents/2026/09/22/2026-19350/nonclinical-testing-terminology) [Direct final rule 2026-19350; summary, dates and preamble.]
5. <a id="ref-5"></a> U.S. Food and Drug Administration. (2025, December 8). *FDA qualifies first AI drug development tool, will be used in 'MASH' clinical trials* [News release]. [https://www.fda.gov/drugs/drug-safety-and-availability/fda-qualifies-first-ai-drug-development-tool-will-be-used-mash-clinical-trials](https://www.fda.gov/drugs/drug-safety-and-availability/fda-qualifies-first-ai-drug-development-tool-will-be-used-mash-clinical-trials) [Retrieved January 2, 2027.]
6. <a id="ref-6"></a> U.S. Food and Drug Administration. (2026, June 3). *FDA accepts first in silico drug development tool under ISTAND program to help predict drug-induced liver injury* [News release]. [https://www.fda.gov/drugs/drug-alerts-and-statements/fda-accepts-first-silico-drug-development-tool-under-istand-program-help-predict-drug-induced-liver](https://www.fda.gov/drugs/drug-alerts-and-statements/fda-accepts-first-silico-drug-development-tool-under-istand-program-help-predict-drug-induced-liver) [Retrieved January 2, 2027; page dated June 3, 2026.]
7. <a id="ref-7"></a> Proctor, W. R., Foster, A. J., Vogt, J., Summers, C., Middleton, B., Pilling, M. A., Shienson, D., Kijanska, M., Ströbel, S., Kelm, J. M., Morgan, P., Messner, S., & Williams, D. (2017). Utility of spherical human liver microtissues for prediction of clinical drug-induced liver injury. *Archives of Toxicology*, *91*(8), 2849–2863. [https://doi.org/10.1007/s00204-017-2002-1](https://doi.org/10.1007/s00204-017-2002-1) [Source of the spheroid results summarised in the tables above.]
8. <a id="ref-8"></a> Ewart, L., Apostolou, A., Briggs, S. A., Carman, C. V., Chaff, J. T., Heng, A. R., Jadalannagari, S., Janardhanan, J., Jang, K.-J., Joshipura, S. R., Kadam, M. M., Kanellias, M., Kujala, V. J., Kulkarni, G., Le, C. Y., Lucchesi, C., Manatakis, D. V., Maniar, K. K., Quinn, M. E., . . . Levner, D. (2023). Author correction: Performance assessment and economic analysis of a human Liver-Chip for predictive toxicology. *Communications Medicine*, *3*, Article 7. [https://doi.org/10.1038/s43856-023-00235-7](https://doi.org/10.1038/s43856-023-00235-7) [Corrects the spheroid specificity in Table 5. A second correction, Article 16, concerns Table 3, which this article does not use.]

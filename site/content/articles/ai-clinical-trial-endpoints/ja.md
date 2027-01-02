創薬研究で使った画像判定AIを、治験で薬が効いたかどうかの判定にも使えるだろうか。**研究時の正解率だけでは判断できない。治療群と対照群で、誤りがどちら向きに出るかが群間差を変える**からだ。

## 同じ画像でも使い道が変わる

米国食品医薬品局（FDA）と欧州医薬品庁（EMA）が2026年に公表した創薬・医薬品開発でのAI利用に関する10原則には、利用目的の明確化と、リスクに応じた性能評価が含まれる ([1](#ref-1), [2](#ref-2))。たとえば、画像から病変の変化を見つける同じモデルでも、三つの使い道がある。

過去の画像を探索し、研究者が読み直す順番を決める。全件を最後まで読み直すなら、上位に出なかった症例も確認できる。ところが上位の症例しか読まなければ、見落とされた症例は仮説を立てる段階から消える。

治験候補者の選定に使う場合、AIが除外した人を誰も再確認しなければ、誤判定は試験に参加できる人を変える。さらに、治療後の画像から主要評価項目の「反応あり」を決める場合は、誤判定が治療効果の推定値に直接入る。

## 正解率が両群とも90%でも差が消える例

各群100人の架空の試験を考える。独立した参照判定で反応ありとされたのは治療群40人、対照群30人とする。説明のために参照判定を正しいと仮定する。表1の偽陰性は反応を見落とした人数、偽陽性は反応がないのにありとした人数だ。

**表1. 参照判定とAI判定で反応ありと数えた人数。全て仮定値で、各群100人。**

| Arm | Reference responders | False negatives | False positives | AI responders |
| --- | ---: | ---: | ---: | ---: |
| Treatment | 40 | 8 | 2 | 34 |
| Control | 30 | 3 | 7 | 34 |

治療群では40人から見落とした8人を引き、誤って加えた2人を足すと34人になる。対照群では30人から3人を引き、7人を足して同じ34人になる。誤判定は各群10人で、正解率はどちらも90%だ。治療群の反応率を6パーセントポイント低く、対照群を4ポイント高く見積もったため、参照判定で10ポイントあった差がゼロになる。

対照群の誤判定10人を、仮に偽陰性8人と偽陽性2人に変えるとどうか。対照群の反応は24人になる。正解率は90%のまま、今度は治療群との差が10ポイントに戻る。両群の反応率を過小評価していても、誤差が群間差では相殺されるためだ。

## 主要評価項目に使う前に何を確かめるか

表1の例なら、参照判定とAI判定の食い違いを群別に残し、それぞれの判定で治療効果の推定値がどれだけ動くかを比較したい。実際の画像では判定者間でも意見が割れる。誰が何を知らされずに読んだか、意見が割れたときにどう参照判定を決めたかも結果の一部になる。

FDAの2025年1月のガイダンス案は、特定の用途に対するモデルの信頼性をリスクに応じて評価する枠組みを示す。これは案の段階の文書だ ([3](#ref-3))。EMAの見解文書では、後期の検証的試験で主要評価項目などに関わる場合、対象となる環境または集団を代表するよう前向きに収集したデータで使用前に性能を検証し、データベース固定と盲検解除の前に前処理とモデルを固定して統計解析計画に記録するよう述べている ([4](#ref-4))。

表1の群間差が消えたことを見てから、元の差が出るよう判定の閾値を選び直せば、薬の結果を使って物差しを調整することになる。EMAもデータを開いた後に事前の規定なくデータ処理やモデルを変えた場合の結果を事後解析として扱う ([4](#ref-4))。研究用のAIを治験に移すときに問われるのは、あらかじめ固定した判定方法で、試験が測りたい差をどれだけ保てるかだ。

## 参照

1. <span id="ref-1"></span>U.S. Food and Drug Administration. (2026). *Guiding principles of good AI practice in drug development*. [https://www.fda.gov/about-fda/artificial-intelligence-drug-development/guiding-principles-good-ai-practice-drug-development](https://www.fda.gov/about-fda/artificial-intelligence-drug-development/guiding-principles-good-ai-practice-drug-development)
2. <span id="ref-2"></span>European Medicines Agency. (n.d.). *Artificial intelligence guidance*. Retrieved January 2, 2027, from [https://www.ema.europa.eu/en/about-us/how-we-work/data-regulation-big-data-other-sources/artificial-intelligence/artificial-intelligence-guidance](https://www.ema.europa.eu/en/about-us/how-we-work/data-regulation-big-data-other-sources/artificial-intelligence/artificial-intelligence-guidance)
3. <span id="ref-3"></span>U.S. Food and Drug Administration. (2025, January). *Considerations for the use of artificial intelligence to support regulatory decision-making for drug and biological products* [Draft guidance]. [https://www.fda.gov/regulatory-information/search-fda-guidance-documents/considerations-use-artificial-intelligence-support-regulatory-decision-making-drug-and-biological](https://www.fda.gov/regulatory-information/search-fda-guidance-documents/considerations-use-artificial-intelligence-support-regulatory-decision-making-drug-and-biological)
4. <span id="ref-4"></span>European Medicines Agency. (2024, September 9). *Reflection paper on the use of artificial intelligence (AI) in the medicinal product lifecycle* (EMA/CHMP/CVMP/83833/2023, p. 6). [https://www.ema.europa.eu/en/documents/scientific-guideline/reflection-paper-use-artificial-intelligence-ai-medicinal-product-lifecycle_en.pdf#page=6](https://www.ema.europa.eu/en/documents/scientific-guideline/reflection-paper-use-artificial-intelligence-ai-medicinal-product-lifecycle_en.pdf#page=6)

早期アルツハイマー病を対象にした第2相CELIA試験で、Biogenは低用量群のClinical Dementia Rating–Sum of Boxes（CDR-SB）の悪化抑制を、76週の26%から96週の38%へ拡大したと報告した。96週の群間差は1.09点とされた。二つの時点では群の構成と治療歴が変わるため、この数字を読むには比較対象を確認する必要がある ([1](#ref-1))。

## 76週と96週で変わった比較条件

CELIAは416人を3つのdiranersen群またはプラセボ群に無作為化した。76週のプラセボ対照期で事前に設定された主要評価は、CDR-SBのベースラインからの変化に対する用量反応で、スポンサーによるとこの主要評価は達成しなかった。報告された26%は低用量群の個別比較で、試験全体の主要評価とは異なる ([1](#ref-1), [2](#ref-2))。

[96週の公表表](https://investors.biogen.com/node/31166/pdf#page=1)は低用量群60人、元プラセボ群115人と見出しに示す。一方、延長解析の対象は前者では同じ用量を続けた人、後者では延長に移行した人と説明される。元プラセボ群の移行者は96週までにdiranersenを0回または1回受けていた。見出しの人数から96週時点の実測数は分からない。元の割付が無作為でも、継続や移行で絞った集団の比較には、追加の条件が入る ([1](#ref-1))。

## 選択だけで差が広がる仮想例

二群がそれぞれ100人で始まり、全員の観測を続けられれば、悪化3点と1点の人がどの群にも50人ずついると仮定する。治療効果を0とすると両群の平均悪化は2点になる。延長に移行する人が、群Aでは悪化3点の人25人と1点の人50人、群Bでは両方50人ずつだった場合を考える。

| Population | Group A mean worsening | Group B mean worsening |
| --- | ---: | ---: |
| Full starting cohort | 2.00 | 2.00 |
| Extension participants | 1.67 | 2.00 |

延長参加者だけを比べると、治療効果を0と置いた例でも約0.33点の差が出る。これはCELIAにおける偏りの有無や大きさの推定ではない。26%から38%への変化を治療効果の時間変化として評価するには、各時点の観測数と欠測、治療の切替、元割付を使った解析、対応する不確実性を確認する必要がある。

## データとコードの公開状況

[再計算用ZIP](shared/extension-trial-selection/companion.zip)を展開して `python analysis.py` を実行すると、仮想例の平均と群間差を再計算できる。患者単位のCELIAデータは使っていない。

## 参照

1. <a id="ref-1"></a> Biogen. (2026, November 17). *Diranersen two-year results from Phase 2 CELIA* [Press release]. [https://investors.biogen.com/node/31166/pdf#page=1](https://investors.biogen.com/node/31166/pdf#page=1) [Week 76 and Week 96 results.]
2. <a id="ref-2"></a> Biogen. (2026, May 14). *Topline results from Phase 2 CELIA study of diranersen* [Press release]. [https://investors.biogen.com/news-releases/news-release-details/topline-results-phase-2-celia-study-diranersen-biib080-first](https://investors.biogen.com/news-releases/news-release-details/topline-results-phase-2-celia-study-diranersen-biib080-first) [Trial design and primary endpoint.]

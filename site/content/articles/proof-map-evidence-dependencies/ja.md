Levent Alpögeが公表したリーマン予想のLean形式化には、読み方の異なる地図がある。Naskręckiのアトラスは構成をたどる手掛かりを収録し、Lžičařの地図はコンパイル済みの型と証明本体に現れる参照を使っている ([1](#ref-1), [2](#ref-2), [3](#ref-3))。地図上の近さは配置方法によって変わる。辺が何を表すかは地図ごとの定義で決まる。

## 参照されることと全経路で通ること

矢印を参照元から参照先へ向ける。架空の宣言TはAとBを参照し、AとBは両方ともCを参照する。TからCまでの参照経路は2本で、Aを経由する経路は1本。Aを経由しないもう1本はBを通る。TからCへのすべての経路がある宣言を通るとき、その宣言はCを支配するという。AとBはいずれもCを支配しない。似た名前や同じテーマによる近接から、参照の有無や支配関係は決められない。

Leanのカーネルによる検査の対象は、指定された環境で宣言された命題と証明項である。依存地図を使えば参照先を探せる。証明の主張を確認するには、対象となる定理の文と前提も調べる必要がある。この記事は実物の形式化を再検査した報告ではない。

## 観測を根拠とする主張では何が増えるか

生物学の論文でも、結論が測定値、解析、研究計画のどれに依存するかをたどれる。たとえば対照群との平均差を計算する式を形式化しても、その差を因果効果として解釈する根拠には、群の割付や欠測の扱いが加わる。計算が仕様を満たすかと、結論を支える研究条件が満たされるかは、別の確認事項である。根拠の図を読むときは、辺が式の参照、仮定、観測による支持のどれを表しているか確かめたい。

## データとコードの公開状況

[再現用ZIP](shared/proof-map-evidence-dependencies/companion.zip)を展開し、Python標準ライブラリで `python analysis.py` を実行すると、架空グラフの参照経路を列挙できる。

## 参照

1. <a id="ref-1"></a> Lean community. (n.d.). *Riemann Hypothesis formalization repository* [Computer software]. GitHub. [https://github.com/leanprover-community/riemann-hypothesis](https://github.com/leanprover-community/riemann-hypothesis) [Source and revision history.]
2. <a id="ref-2"></a> Naskręcki, B. (n.d.). *Riemann proof atlas*. [https://nasqret.github.io/riemann-proof-atlas/daily.html](https://nasqret.github.io/riemann-proof-atlas/daily.html) [Atlas history.]
3. <a id="ref-3"></a> Lžičař, M. (n.d.). *Riemann proof map* [Computer software]. GitHub. [https://github.com/mireklzicar/riemann-proof-map](https://github.com/mireklzicar/riemann-proof-map) [Graph construction and viewer.]

BioReason論文の京都遺伝子ゲノム百科事典（KEGG）由来課題では、Evo2とQwen3-4Bを組み合わせたモデルの正答率が、追加の強化学習を行わない構成の95.17%から、行った構成の98.28%に上がった。評価は290問のテスト集合で行われた。この差が示すのは何かを、論文の表と学習報酬の定義から読む ([1](#ref-1))。

## 290問の表で数えられること

[原著のTable 1](https://openreview.net/pdf/b440ce6c896fafc49a94e23b3af12c4501c8b7b4.pdf#page=8)の表示値を、正答数を290で割って小数第2位まで丸めた結果と照合した。95.17%に対応する整数は276、98.28%に対応する整数は285で、差は9問相当、約3.10パーセントポイントだった。この計算は個々の予測ログの再集計ではない。同じ290問と仮定しても、改善した問題は9〜14問、逆方向に変わった問題は0〜5問と幅がある。二つの合計から、どの項目で変わったかは特定できない ([1](#ref-1))。

3.10ポイントは件数差9を290で割った値であり、個別に丸められた表示値を引くと3.11ポイントになる。

## 最終回答と説明を別の観測として扱う

[原著のAppendix A.3](https://openreview.net/pdf/b440ce6c896fafc49a94e23b3af12c4501c8b7b4.pdf#page=18)は、Group Relative Policy Optimization（GRPO）の報酬に最終回答の文字列一致、短さ、出力形式を使うと説明する。この報酬の記述だけから、説明に含まれる個々の関係が出典と一致した割合は求められない。例えば100件中90件が最終回答に正解していても、出典を追える説明が30件だった場合、両方を満たす件数は20〜30件となり得る。これは二つの基準を別々に数えた仮想例で、BioReasonの説明品質を測った結果ではない ([1](#ref-1))。

説明も採点する場合は、出典と整合する記述の判定基準を定め、最終回答の正誤と組み合わせて集計する。論文の正答率は、指定されたテスト集合の解答成績を比較する材料になる。説明の根拠を評価するには、別に採点した結果が必要になる。

## データとコードの公開状況

[再計算用ZIP](shared/bioreason-answer-evidence/companion.zip)を展開して `python analysis.py` を実行すると、丸め値に対応する件数と、合計から得られる範囲を再計算できる。モデルの実行と説明の実査は行っていない。

## 参照

1. <a id="ref-1"></a> Fallahpour, A., Magnuson, A., Gupta, P., et al. (n.d.). *BioReason: Incentivizing multimodal biological reasoning within a DNA-LLM model* [Manuscript]. OpenReview. [https://openreview.net/pdf/b440ce6c896fafc49a94e23b3af12c4501c8b7b4.pdf#page=8](https://openreview.net/pdf/b440ce6c896fafc49a94e23b3af12c4501c8b7b4.pdf#page=8) [Table 1; Appendix A.3: [https://openreview.net/pdf/b440ce6c896fafc49a94e23b3af12c4501c8b7b4.pdf#page=18](https://openreview.net/pdf/b440ce6c896fafc49a94e23b3af12c4501c8b7b4.pdf#page=18).]

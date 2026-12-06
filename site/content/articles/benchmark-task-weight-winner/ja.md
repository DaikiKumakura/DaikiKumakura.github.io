複数タスクの平均点で順位を付けるとき、タスクの重みは結果を左右し得る。ポルトガル語の選択式ベンチマークの固定版では、14モデルが7タスクの同じ5,196項目に回答している ([1](#ref-1))。公開予測を再採点し、重みだけで首位が入れ替わる余地を調べた。

## 同じ項目のラベルから再採点する

各モデルの公開予測ファイルが採点表のSHA-256と一致することを確認した。報告に記録されたデータセット版、タスク入力のハッシュ、正解ラベルの並びも全モデルで一致した。各タスクでは正解クラスごとの再現率を求め、クラス間で等重み平均してbalanced accuracyを再計算した。ベンチマークの等重み総合点は、この値を7タスクで平均したものである。

首位のSaracura PT-BR 4Bは72.91点、2位のSaracura PT-BR v0は68.48点だった。公開採点表の2位は68.49点で、タスクごとの値を先に丸めると公表値を再現した。以下では丸め前の値を使う。

## 首位は七つのタスクすべてで上回った

一つずつタスクを除いた7通りの平均で、首位は同じだった。さらに各タスクで首位モデルはほかの13モデルすべてを上回った。たとえば事実確認のタスクでは、上位2モデルのbalanced accuracyは45.75%と44.82%である。全91比較の最小差は、攻撃的表現の分類タスクでのkev-4bに対する約0.033パーセントポイントだった。

タスクごとの点差を非負の重みで平均すれば、すべての点差が正である限り総合点差も正となる。どのタスクに重みを集中させても、この固定版では首位モデルに並ぶ重み付けはなかった。首位の頑健性を確認する場合、平均点を比べるだけでなく、個別タスクで誰が上回っているかを見ると、首位交代の可能性が分かる。

この結論の範囲は、公開された14モデルの提出結果、7タスク、固定の採点法である。上位2モデルはベンチマークの訓練分割で調整済みで、一部のモデルには選択肢の48トークン上限があった。0.033ポイントの差から、別の標本でも優位と結論することはできない。モデルを追加する、設問を別の集団から採る、またはタスク内のクラスの重みを変えると、タスクごとの点差そのものが変わり得る。モデルの推論は再実行せず、公開予測だけを再採点した。

## 再現用資料

[採点コードと集計結果](shared/benchmark-task-weight-winner/benchmark-task-weight-winner.zip)。公開採点表と各モデルの予測を固定版 ([1](#ref-1)) から取得して実行する。

## 参照

1. <a id="ref-1"></a>Saracura maintainers. (2026, October 31). *Complete comparable round: 14 models* [Data set]. PT-BR Typed Decisions Bench. [https://huggingface.co/datasets/felhen-ai/ptbr-typed-decisions-bench/tree/11d2412c85441d56ff5bf914c647a7a56d18b75a/results/comparable-round-2026-10-21-complete](https://huggingface.co/datasets/felhen-ai/ptbr-typed-decisions-bench/tree/11d2412c85441d56ff5bf914c647a7a56d18b75a/results/comparable-round-2026-10-21-complete) [Versioned predictions and report. [Published ranking](https://huggingface.co/datasets/felhen-ai/ptbr-typed-decisions-bench/blob/11d2412c85441d56ff5bf914c647a7a56d18b75a/results/comparable-round-2026-10-21-complete/ranking.json).]

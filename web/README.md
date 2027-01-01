# Astro の編集と統合ビルド

[リポジトリの README](../README.md) に環境構築、テスト、プレビュー、記事の予約公開と公開前検査の手順をまとめています。ここでは画面の編集箇所と、Python で生成した記事に Astro のデザインを適用する仕組みを説明します。

## ビルドの流れ

依存物の復元後、リポジトリ直下で `bash web/build.sh --strict-translations` を実行します。出力先が共通なので、ビルドは必ず1つずつ実行します。

1. [Python の生成処理](../site/build.py) が記事、用語集、ツール、ソフトの説明、フィードを `site/dist/` に出力します。
2. [data.py](tools/data.py) が公開対象の記事を集計し、論文とパッケージのデータを同期します。
3. Astro がホームと主要ページを `web/dist/` に出力し、[highlight.mjs](scripts/highlight.mjs) が記事のコードに色を付けます。
4. [overlay.py](tools/overlay.py) が Astro のページを `site/dist/` に組み込みます。記事のヘッダー・フッター・配色をそろえ、旧URLやサイトマップも調整します。プレビューと配信にはこの統合後の `site/dist/` を使います。

別リポジトリで公開するパッケージの説明サイトは、各ワークフローが [pkgdown.py](tools/pkgdown.py) をコミット指定で取得します。このリポジトリでの修正を反映するには、各ワークフローの参照先も更新します。

## ページの編集

表のパスは [web/src/pages/](src/pages/) からの相対パスです。各ページの本文は `index.astro` にあります。

| ページ | 編集箇所 |
|---|---|
| Home | `_home/index.astro` の肩書きと代表論文 `TOP`、`_home/Attractor.astro` の図の解説。ルートの `index.astro` が読み込みます。 |
| CV | `cv/_cv.ts` に職歴、学歴、受賞。専門と要約は `cv/index.astro`。 |
| Research | `research/_research.ts` に問い、方法、成果へのリンク。図は `research/_figures/`。ホームも同じデータを使います。 |
| Blog | `blog/index.astro` が Posts、`blog/archive.astro` が Archive。分類は `blog/_topics.txt`、公開件数の計算は `blog/_archive.ts`。 |
| Publications | `publications/_publications.json` に表示用の書誌情報と日付。 |
| Packages | `packages/_packages.json` に並び、要約、補足 `note`、使用例 `example`。 |
| Talks | `talks/` の `_talks.json`、`_organized.json`、`_outreach.json`。 |

### 公開データの同期

- **記事**　[記事フォルダ](../site/content/articles/) のうち、公開済みで分類表にある記事を Archive、残りの公開記事を Posts に載せます。Posts が空のときは「New posts will appear here.」を表示し、Archive タブは常に残します。[ホームの最新3本](src/components/Recent.astro) は両方から公開日時順に選び、利用できる各言語版へリンクします。`src/data/` の `posts.json`、`archive.json`、`recent.json` は自動生成されます。
- **用語集**　[参照ページ](../site/content/reference/) の日英本文と `meta.json` を編集します。分類は `site/build.py` の `REFERENCE_TOPICS`、記事との相互リンクは `related_articles` で管理します。引用欄の題名と正規URLは表示中の言語に合わせます。
- **論文・パッケージ**　新規レコードは [site.json](../site/content/site.json) に追加します。同期時に既存の論文を DOI、パッケージを識別子で照合し、画面用の補足を保持します。元データの変更後は上表の JSON の差分も確認します。

### 共通部分

氏名・メニュー・外部リンクは [site.ts](src/data/site.ts)、全体の配色とレイアウトは [global.css](src/styles/global.css)、記事の表示は [articles.css](src/styles/articles.css)、画面の動きは [smooth.ts](src/scripts/smooth.ts) で調整します。

幅760px以下では氏名と Menu を1行にまとめます。標準の popover を使うため、JavaScript が無効でも記事や404ページで操作できます。非対応ブラウザでは一覧を表示します。

確認用の静的コピーが必要な場合だけ、統合ビルド後に `web/` で `PUBLIC_OLD=https://daikikumakura.github.io/ npx astro build`、続いて `node scripts/flat.mjs` を実行します。既定の出力先 `web/flat/` は毎回作り直されます。

## アトラクター
上田アトラクター x″ + kx′ + x³ = B cos t（k = 0.05、B = 7.5）の断面。値と名前は Y. Ueda, "Uncovering the Nature of Chaos" 2.1節による
（https://chaos.amp.i.kyoto-u.ac.jp/en/wp-content/uploads/2023/11/UNCyu.pdf）。
1961年11月27日に最初に観察されたのは別の式の Broken Egg attractor なので、この絵に1961年とは書かない。
図はすべて静止画です。再生成する場合は NumPy と Pillow を用意し、`web/` で `python tools/fold.py` を実行します。周期を7等分した各時点の図を `web/src/assets/` に出力します。
3色は、2周期前の x の位置で点を 60:25:15 に分けたもの。折りたたみで離れた部分が層になる様子が見える。

## 色「藍・若竹・金」（2026-12-31 確定）
どのページでも同じ役割で使い、項目ごとには変えない。共通の色は `web/src/styles/global.css` の先頭に定義しています。

| 役割 | 変数 | 色 | OKLCH（明るさ 鮮やかさ 色相） | 使うところ |
|---|---|---|---|---|
| 背景 | `--bg` | #161a1e | .215 .010 252 | 全体 |
| ベース | `--base` | #588ed2 | .64 .118 255 | リンクの下線、図の比べる線、絵の60% |
| サブ | `--second` | #71c59f | .76 .100 163 | 種別の文字、コードの文字列、絵の25% |
| アクセント | `--accent` | #fbbb2d | .83 .160 82 | 最も明るく鮮やかな色。今いる場所、選択中、一覧への入口（All …）、著者名の本人、first author、図の主役の線、絵の15% |

考え方：3色は色相の違う系統にし（青・緑・金）、ベースとサブは隣り合う寒色、金を最も明るく鮮やかにして主従をつける。色相が離れすぎた組は調和しにくい（Schloss & Palmer 2011, https://pmc.ncbi.nlm.nih.gov/articles/PMC3037488）。
暗い背景では鮮やかすぎる色がちらつくので彩度を抑える（https://codelabs.developers.google.com/codelabs/design-material-darktheme）。
灰色はアクセントやベースと近い色相をわずかに混ぜる（https://www.radix-ui.com/colors/docs/palette-composition/composing-a-palette）。赤系は使わない。

## コードの配色
[code-theme.mjs](src/styles/code-theme.mjs) で指定します。ページの3色と同じ役割で塗り、色を付けるのは意味のある所だけにする（全部に色を付けると何も目立たない）。

| 部分 | 色 | 背景 #0f1216 との比 |
|---|---|---|
| 名前（関数の定義は太字） | #dbdee2 | 13.9 |
| 骨組み：function, if, return, library | #7cafe8 | 8.2 |
| 文字列 | #60bf95 | 8.4 |
| 数値・定数 | #f3e4b8 | 14.8 |
| 実行結果（`#>` の行だけ。金の帯も付ける） | #fbbb2d | 11.0 |
| 引数の名前 | #afb8c3 | 9.4 |
| コメント | #8b939c | 6.0 |
| 演算子 | #999fa6 | 7.0 |

記事では実行結果を `#> ` で始める。Copy は実行結果を除いて写す。R、Python、Julia、MATLAB で確認済み。

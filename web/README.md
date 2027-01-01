# 新しいページ（Astro）と、記事への重ね合わせ

サイトは2つの部分でできている。
- `site/`（Python）：記事、用語集、ツール、ソフトの説明。予約公開、日英、引用、フィードもここ。
- `web/`（Astro）：ホーム、CV、Research、Blog、Publications、Packages、Talks。`web/tools/overlay.py` が `site/dist` に重ね、記事などのバナー・フッター・見た目もそろえる。

作り方（リポジトリの一番上で）：

    python -m pip install -r site/requirements.txt
    npm ci --prefix web
    bash web/build.sh --strict-translations
    python web/tools/check.py
    python -m http.server 8000 --bind 127.0.0.1 --directory site/dist

## ページの編集

以下は `web/src/pages/` からの相対パス。各ページの本文は `index.astro` にある。`_` で始まるデータや部品は個別のURLを持たない。

| ページ | 編集箇所 |
|---|---|
| Home | `_home/index.astro` の肩書きと代表論文 `TOP`。`_home/Attractor.astro` に図の解説。ルートの `index.astro` が読み込む。 |
| CV | `cv/_cv.ts` に職歴、学歴、受賞。専門と要約は `cv/index.astro`。 |
| Research | `research/_research.ts` に問い、方法、成果へのリンク。図は `research/_figures/`。ホームでも問いを使う。 |
| Blog | `blog/index.astro` が Posts、`blog/archive.astro` が Archive。既存356本の分類は `blog/_topics.txt`。公開済み件数は `blog/_archive.ts` で計算する。 |
| Publications | `publications/_publications.json` に書誌の詳しい日付。 |
| Packages | `packages/_packages.json` に並び、要約、補足 `note`、例 `example`（名前とURL）。 |
| Talks | `talks/_talks.json`、`_organized.json`、`_outreach.json` を手で更新する。 |

- 記事本文と予約は `site/content/articles/` で管理。分類表にない新規記事だけが公開時にPostsに出る。ホームの最新3本は、PostsとArchiveを合わせて `web/tools/data.py` が選び、`src/components/Recent.astro` が並べる。Postsが空でもArchiveへの案内を表示する。
- 論文とパッケージの追加は `site/content/site.json` から。`web/tools/data.py` が既存の補足を保持して同期する。記事一覧の `web/src/data/{posts,archive,recent}.json` は生成物。直接編集しない。
- 氏名、メニュー、外部リンクは `web/src/data/site.ts` にまとめている。
- 見た目は `src/styles/global.css`（全体）と `src/styles/articles.css`（記事など）、動きは `src/scripts/smooth.ts`。
- **スマホのメニュー**：760px以下で氏名と Menu の1行にたたむ。HTML標準の popover だけで開閉するので、JSが動かなくても、記事や404でも使える。popover のない古いブラウザでは一覧のまま出る。
- **ビルドは1つずつ動かす**。2つ重なると出力が混ざり、古い見た目のページが残る。
- 確認用の写し：`PUBLIC_OLD=https://daikikumakura.github.io/ npx astro build` のあと `node scripts/flat.mjs`。

## アトラクター
上田アトラクター x″ + kx′ + x³ = B cos t（k = 0.05、B = 7.5）の断面。値と名前は Y. Ueda, "Uncovering the Nature of Chaos" 2.1節による
（https://chaos.amp.i.kyoto-u.ac.jp/en/wp-content/uploads/2023/11/UNCyu.pdf）。
1961年11月27日に最初に観察されたのは別の式の Broken Egg attractor なので、この絵に1961年とは書かない。
絵はすべて静止画で、`python tools/fold.py`（numpy と Pillow、約25秒）が計算して `src/assets/` に書き出す。周期を7等分した瞬間を順に使う。
3色は、2周期前の x の位置で点を 60:25:15 に分けたもの。折りたたみで離れた部分が層になる様子が見える。

## 色「藍・若竹・金」（2026-12-31 確定）
どのページでも同じ役割で使い、項目ごとには変えない。指定は `src/styles/global.css` の先頭だけ。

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
`src/styles/code-theme.mjs`。ページの3色と同じ役割で塗り、色を付けるのは意味のある所だけにする（全部に色を付けると何も目立たない）。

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

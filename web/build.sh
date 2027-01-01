#!/usr/bin/env bash
# サイト全体を作り、site/dist に出す。使い方: bash web/build.sh [site/build.py に渡す引数]
set -euo pipefail
cd "$(dirname "$0")/.."
python site/build.py "$@" | tail -c 400   # 記事、用語集、ツール、ソフトの説明
python web/tools/data.py                  # 記事の一覧、論文、パッケージのデータ
(cd web && ASTRO_TELEMETRY_DISABLED=1 npx astro build | tail -3)   # 新しいページ
node web/scripts/highlight.mjs            # 記事のコードの配色
python web/tools/overlay.py               # 重ねる

# 重ねたあとの site/dist を調べる。問題が1つでもあれば止める。--live を付けると、公開中のサイトマップの URL が残っているかも見る
# （記事だけは、site/check_dropped_urls.py が警告で知らせる。わざと下げることがあるため）
import html, json, pathlib, re, sys, urllib.parse, urllib.request
web = pathlib.Path(__file__).resolve().parents[1]; site = web.parent / 'site'; D = site / 'dist'; U = 'https://daikikumakura.github.io/'; bad = []
text = {f.relative_to(D).as_posix(): f.read_text(encoding='utf-8') for f in D.rglob('*.html')}
files = {f.relative_to(D).as_posix() for f in D.rglob('*') if f.is_file()}
def target_file(path):
    return path if path in files else (path.rstrip('/') + '/index.html').lstrip('/')
have = lambda p: target_file(p) in files
ids = {n: set(re.findall(r'\sid="([^"]+)"', s)) for n, s in text.items()}; other = tuple(p.split('/')[0] + '/' for p in __import__('ast').literal_eval(re.search(r'EXTRA_SITEMAPS = (\(.*?\))', (site / 'build.py').read_text(encoding='utf-8'))[1])) # ほかのリポジトリが出しているページ
links = 0
for n, s in text.items():
    if 'id="analytics-settings"' in s and not re.search(r'<script\b[^>]*src="[^"]*assets/analytics\.js"', s):
        bad.append(f'Analytics settings button has no script in {n}')
    if 'http-equiv="refresh"' in s:
        t = html.unescape(re.search(r'url=([^"]+)"', s)[1])
        path, _, anchor = t.removeprefix(U).partition('#')
        p = target_file(urllib.parse.unquote(path.split('?')[0]))
        if p not in files or 'http-equiv="refresh"' in text.get(p, ''):
            bad.append(f'転送先がない、または転送が続く: {n} → {t}')
        elif anchor and urllib.parse.unquote(anchor) not in ids.get(p, set()):
            bad.append(f'転送先の見出しがない: {n} → {t}')
        continue
    if n.startswith('etc_files') or 'google' in n: continue
    c = re.findall(r'<link rel="canonical" href="([^"]+)"', s); me = U + (n[:-10] if n == 'index.html' or n.endswith('/index.html') else n)
    if n != '404.html' and c != [me]: bad.append(f'正規 URL が違う: {n} {c}')
    if '<aside class="cite"' in s:
        citation = re.search(r'<aside class="cite"[^>]*>.*?<a href="([^"]+)"', s, re.S)
        if not citation or citation[1] != me: bad.append(f'引用先が表示中のページと違う: {n}')
    if n != '404.html' and 'noindex' in s: bad.append(f'検索除けが残っている: {n}')
    if s.count('<h1') != 1: bad.append(f'h1 が {s.count("<h1")} 個: {n}')
    for h in re.findall(r'\s(?:href|src)="([^"]+)"', s) + re.findall(r'url\((/[^)]+)\)', s):
        h = html.unescape(h)
        if h.startswith(U): h = '/' + h[len(U):]
        if re.match(r'[a-z][\w+.-]*:|//', h, re.I): continue
        p, _, a = h.partition('#'); q = urllib.parse.unquote(urllib.parse.urljoin('/' + n, p.split('?')[0] or '/' + n)).lstrip('/') if p else n; links += 1
        if q.startswith(other): continue
        if not have(q): bad.append(f'行き先がない: {n} → {h}'); continue
        t = target_file(q)
        if a and t in ids and urllib.parse.unquote(a) not in ids[t]: bad.append(f'見出しがない: {n} → {h}')
sm = (D / 'sitemap.xml').read_text(encoding='utf-8'); locs = re.findall(r'<url><loc>([^<]+)', sm)
for u in locs:
    p = u.removeprefix(U)
    if not have(p) or 'http-equiv="refresh"' in text.get(p, ''): bad.append(f'サイトマップの行き先がない: {u}')
if len(locs) != len(set(locs)): bad.append('サイトマップに同じ URL が2回ある')
blob = '\n'.join(text.values()) + '\n'.join((D / f).read_text(encoding='utf-8') for f in files if f.endswith(('.xml', '.txt')))
wait = [f.parent.name for f in (site / 'content/articles').glob('*/meta.json') if f'writing/{f.parent.name}.html' not in files]
found = set(re.findall(r'writing/([a-z0-9-]+?)(?:-en|-ja)?\.html', blob)); bad += [f'公開前の記事が出ている: {s}' for s in wait if s in found]
if '--live' in sys.argv:
    for u in re.findall(r'<url><loc>([^<]+)', urllib.request.urlopen(U + 'sitemap.xml', timeout=30).read().decode()):
        p = u.removeprefix(U)
        if not have(p) and not p.startswith('writing/'): bad.append(f'公開中の URL がなくなる: {u}')
print(f'ページ {len(text)}、リンク {links}、サイトマップ {len(locs)}、公開前の記事 {len(wait)}、問題 {len(bad)}'); print('\n'.join(bad[:40])); sys.exit(bool(bad))

# site/dist（記事などのページ）に web/dist（新しいページ）を重ねる。site/ の仕組みは変えない。
# 1 新しいページに検索用の情報を付けて置く  2 前のページは新しい URL へ転送  3 記事などのバナー・フッター・見た目をそろえる  4 サイトマップなどの URL を直す
import copy, html, json, pathlib, re, shutil, subprocess, sys
web = pathlib.Path(__file__).resolve().parents[1]; site = web.parent / 'site'; D, W = site / 'dist', web / 'dist'; sys.path.insert(0, str(site))
import build, seo
U = build.SITE_URL; MOVED = {'profile.html': 'cv/', 'publication.html': 'publications/', 'activity.html': 'talks/', 'software.html': 'packages/', 'writing.html': 'blog/archive/'}
read = lambda p: p.read_text(encoding='utf-8'); write = lambda p, s: (p.parent.mkdir(parents=True, exist_ok=True), p.write_text(s, encoding='utf-8', newline='\n'))
absolute = re.compile(re.escape(U) + r'(' + '|'.join(map(re.escape, MOVED)) + r')(?![\w-])')
relative = re.compile(r'(\shref=")(?:\.\./)?(' + '|'.join(map(re.escape, MOVED)) + r')(?=["#])')
new = lambda s: relative.sub(lambda m: m[1] + '/' + MOVED[m[2]], absolute.sub(lambda m: U + MOVED[m[1]], s)).replace('/cv/#selected-analyses', '/blog/archive/')
SECTION = {'cv/': 'CV', 'research/': 'Research', 'blog/': 'Blog', 'blog/archive/': 'Archive', 'publications/': 'Publications', 'packages/': 'Packages', 'talks/': 'Talks'}
S = build.read_json(site / 'content/site.json'); old = {n: read(D / n) for n in MOVED}

# 1 新しいページ
dates = {p['url'].split('doi.org/')[1]: p['date'] for p in build.read_json(web / 'src/pages/publications/_publications.json')}
C = copy.deepcopy(S)
for p in C['publications']: p['year'] = dates[p['doi']]
shutil.copytree(W / 'assets', D / 'assets', dirs_exist_ok=True); pages, back = [], {v: k for k, v in MOVED.items()}
for f in sorted(W.rglob('index.html')):
    url = f.relative_to(W).as_posix().removesuffix('index.html'); name = back.get(url) or url or 'index.html'; s = read(f)
    alt = ''.join(re.findall(r'<link rel="alternate" hreflang="(?!x-default)[^>]*>', old.get(name, '')))
    s = seo.enrich(s.replace('</head>', alt + '</head>'), name, C, U).replace('</head>', f'<link rel="canonical" href="{U}{url}">\n</head>')
    if url:
        trail = [('Home', U)] + ([('Blog', U + 'blog/')] if url == 'blog/archive/' else []) + [(SECTION[url], U + url)]
        crumbs = {'@context': 'https://schema.org', '@type': 'BreadcrumbList', 'itemListElement': [{'@type': 'ListItem', 'position': i, 'name': n, 'item': u} for i, (n, u) in enumerate(trail, 1)]}
        s = s.replace('</head>', '<script type="application/ld+json">' + json.dumps(crumbs) + '</script>\n</head>')
    write(D / url / 'index.html', new(s)); pages.append(url)
env = build.Environment(loader=build.FileSystemLoader(site / 'templates'), autoescape=True)
def go(source, url):
    s = read(D / url / 'index.html'); write(D / source, env.get_template('redirect.html').render(target=U + url, source=source, title=html.unescape(re.search(r'<title>(.*?)</title>', s)[1]), description=html.unescape(re.search(r'<meta name="description" content="([^"]*)"', s)[1])))

# 2 転送
# 旧 education.html は授業の記録。Python 版の activity.html#teaching に対応する節は Talks にない。
for source, url in {**MOVED, 'education.html': MOVED['activity.html'], 'research.html': 'research/', 'home.html': ''}.items():
    go(source, url)

# 3 記事など
css = max((W / 'assets').glob('*.css'), key=lambda p: p.stat().st_size); write(D / 'assets/style.css', read(css) + '\n' + read(web / 'src/styles/articles.css'))
for f in (web / 'static').iterdir(): shutil.copy(f, D / ('assets' if f.name in ('articles.js', 'og-default.png', 'favicon.svg') else '') / f.name)
part = lambda url, tag: re.search(rf'<{tag}\b.*?</{tag}>', read(D / url / 'index.html'), re.S)[0]
plain = lambda s: s.replace(' aria-current="page"', '').replace('<i class="on"></i>', '')
bars = {'writing': part('blog/archive', 'header'), 'software': part('packages', 'header'), '': plain(part('', 'header'))}; foot = re.sub(r'\sdata-astro-[\w-]+(?:="[^"]*")?', '', part('', 'footer'))
words = {'>Writing</a></nav>': '>Blog archive</a></nav>', '>Software</a> ›': '>Packages</a> ›', '>All software</a>': '>All packages</a>', '"name": "Writing", "item"': '"name": "Blog archive", "item"', '"name": "Software", "item"': '"name": "Packages", "item"'}
posts = {D / v['url'] for p in build.read_json(web / 'src/data/posts.json') for v in p.values() if isinstance(v, dict)}   # これから書く記事は、Archive ではなく Blog に属する
done = {D / u / 'index.html' for u in pages}; n = 0
for f in D.rglob('*.html'):
    if f in done: continue
    s = read(f); t = new(s)
    if f == D / '404.html': t = t.replace(f'"{U}assets/style.css"', '"/assets/style.css"').replace('<main>', '<header></header><main>').replace('</main>', '</main><footer></footer>').replace('>Profile<', '>CV<').replace('>Writing<', '>Blog<').replace('>Software<', '>Packages<').replace('>Publication<', '>Publications<')
    if '<header>' in t:
        top = f.relative_to(D).parts[0]; t = re.sub(r'<header>.*?</header>', lambda _: bars[next((k for k in bars if k and top.startswith(k)), '')], t, count=1, flags=re.S); t = re.sub(r'<footer>.*?</footer>', lambda _: foot, t, count=1, flags=re.S); n += 1
        # The 404 template does not load analytics.js, so its consent control has no handler.
        if f == D / '404.html':
            t = re.sub(r'<button\b[^>]* id="analytics-settings"[^>]*>.*?</button>', '', t, count=1, flags=re.S)
        t = t.replace('</title>', '</title>\n  <link rel="preload" href="' + re.search(r'/assets/cv-regular[^)"\']+', read(css))[0] + '" as="font" type="font/woff" crossorigin>', 1)
        t = t.replace('</body>', '<script defer src="/assets/articles.js"></script>\n</body>')
        for a, b in words.items(): t = t.replace(a, b)
        if f in posts: t = t.replace('/blog/archive/', '/blog/').replace('Blog archive', 'Blog')
    if t != s: write(f, t)

# 4 機械が読むファイル
# 新しいページの更新日は、そのページのファイルを最後にコミットした日。履歴が浅い写しでは正しい日が出ないので書かない
git = lambda *a: subprocess.run(['git', '-C', str(web), *a], capture_output=True, text=True, encoding='utf-8').stdout.strip()
deep = git('rev-parse', '--is-shallow-repository') == 'false'; changed = lambda *p: git('log', '-1', '--format=%cs', '--', *(f'src/pages/{x}' for x in p)) if deep else ''
latest = lambda name: max((p['date'] for p in build.read_json(web / f'src/data/{name}.json')), default='')
updated = {'': max(latest('recent'), changed('_home', 'cv', 'research', 'publications', 'packages')), 'blog/': max(latest('posts'), changed('blog/index.astro')), **{u: changed(u) for u in ('cv/', 'research/', 'publications/', 'packages/', 'talks/')}}
for f in [*D.glob('*.xml'), *D.glob('llms*.txt')]:
    s = new(read(f))
    if f.name in ('sitemap.xml', 'sitemap-pages.xml'):
        for url in pages:
            loc = f'<loc>{U}{url}</loc>'; day = updated.get(url) if deep else None
            if loc not in s: s = s.replace('</urlset>', f'<url>{loc}</url></urlset>')
            if day: s = re.sub(re.escape(loc) + r'(?:<lastmod>[^<]*</lastmod>)?', lambda _: f'{loc}<lastmod>{day}</lastmod>', s, count=1)
    if f.name == 'llms.txt':
        for a, b in {'[Profile](': '[CV](', '[Writing](': '[Blog archive](', '[Software](': '[Packages](', '[Publication](': '[Publications](', '[Activity](': '[Talks]('}.items(): s = s.replace('- ' + a + U, '- ' + b + U, 1)
        s = s.replace(f'- [Blog archive]({U}', f'- [Research]({U}research/)\n- [Blog]({U}blog/)\n- [Blog archive]({U}', 1)
    write(f, s)
print(f'新しいページ {len(pages)}、見た目をそろえたページ {n}')

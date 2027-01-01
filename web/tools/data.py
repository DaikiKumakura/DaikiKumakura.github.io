# 新しいページのデータを、公開サイトの元データ（site/）から作る。python site/build.py の後に python web/tools/data.py
# archive.json: これまでの記事。src/pages/blog/_topics.txt の分類で並べる。posts.json: topics.txt にない記事（これから書く記事）
# recent.json: 両方を合わせて、公開日時の新しい順に3本。ホームに載せる
# どれも、今回のビルドで実際に出力された記事だけを載せる。だから予約記事は、公開日が来るまで題名も出ない
import json, pathlib, re, sys
from datetime import datetime
web = pathlib.Path(__file__).resolve().parents[1]; site = web.parent / 'site'; dist, data = site / 'dist', web / 'src/data'; sys.path.insert(0, str(site)); import build
load = lambda p: json.loads(p.read_text(encoding='utf-8'))
pages = web / 'src/pages'
publications = pages / 'publications/_publications.json'
packages = pages / 'packages/_packages.json'
save = lambda path, v: path.write_text(json.dumps(v, ensure_ascii=False, indent=1) + '\n', encoding='utf-8')
topics, place = [], {}
for l in (web / 'src/pages/blog/_topics.txt').read_text(encoding='utf-8').splitlines():
    if l.startswith('= '): topics.append({'name': l[2:], 'parts': []})
    elif ':' in l and not l.startswith('#'):
        name, slugs = l.split(':'); part = {'name': name, 'list': []}; topics[-1]['parts'].append(part)
        for s in slugs.split():
            if s in place: sys.exit(f'topics.txt の2か所にある記事: {s}')
            place[s] = part
posts, live = [], 0
for f in (site / 'content/articles').glob('*/meta.json'):
    m, s = load(f), f.parent.name
    if m.get('draft') or not (dist / f'writing/{s}.html').is_file(): continue
    r = {'slug': s, 'date': m['date'], 'at': build.published_at(m).isoformat()}
    for c in m['locales']: r[c] = {'title': m['locales'][c]['title'], 'summary': m['locales'][c]['summary'], 'url': f"writing/{s}{'' if c == m['source_language'] else '-' + c}.html"}
    if s in place: place[s]['list'].append(r); live += 1; [r[c].pop('summary') for c in m['locales']]
    else: posts.append(r)
order = lambda xs: sorted(xs, key=lambda r: (datetime.fromisoformat(r['at']), r['slug']), reverse=True)
for t in topics:
    for p in t['parts']: p['list'] = order(p['list'])
    t['parts'] = [p for p in t['parts'] if p['list']]
save(data / 'archive.json', [t for t in topics if t['parts']]); save(data / 'posts.json', order(posts))
save(data / 'recent.json', order(posts + [r for t in topics for p in t['parts'] for r in p['list']])[:3])

# 論文：日付は _publications.json に手で書いた細かい日付を優先し、site.json に増えた論文は自動で足す
S = load(site / 'content/site.json'); known = {p['url']: p for p in load(publications)}; pubs = []
for p in S['publications']:
    u = 'https://doi.org/' + p['doi']; k = known.get(u, {})
    pubs.append({'id': p['id'], 'kind': k.get('kind') or {'journal': 'j', 'preprint': 'p', 'proceedings': 'c', 'review': 'r', 'thesis': 't'}[p['kind']], 'date': k.get('date') or p.get('online_date') or str(p['year']),
                 'title': k.get('title') or p.get('title_translation', p['title']), 'authors': k.get('authors') or ', '.join(a['name'] for a in p['author_list']), 'venue': k.get('venue') or p['venue'], 'url': u})
save(publications, sorted(pubs, key=lambda p: p['date'], reverse=True))

# パッケージ：並びと短い説明は _packages.json、言語・版・リンクは site.json。増えたものは末尾に足す
# リンクは「説明書、最初の例、ソース」。スマホでも1行に収まる短い名前にする。例は _packages.json の example があればそれを使う
def links(s, p):
    got = {l['label'].split(' (')[0]: [l['label'], l['url']] for l in s['links']}
    start = p.get('example') or got.get('Get started') or got.get('Tutorial')
    docs = got.get('Documentation')
    return [x for x in (docs and ['Docs', docs[1]], start, ['Source', s['url']]) if x]
soft = {s['id']: s for s in S['software']}; old = [p for p in load(packages) if p['name'] in soft]; packs = []
for p in old + [{'name': n, 'summary': s['list_description'].rstrip('.')} for n, s in soft.items() if n not in {p['name'] for p in old}]:
    s = soft[p['name']]; v = re.search(r'v(\d[\d.]*)', s['status'])
    packs.append({'name': p['name'], 'language': p.get('language') or s['tech'], 'version': v[1] if v else p.get('version') or s['status'].lower(), 'summary': p['summary'], 'url': f"software/{s['slug']}.html", **{k: p[k] for k in ('note', 'example') if p.get(k)}, 'links': links(s, p)})
save(packages, packs)
print(f'Archive {live}本、Posts {len(posts)}本、論文 {len(pubs)}本、パッケージ {len(packs)}件')

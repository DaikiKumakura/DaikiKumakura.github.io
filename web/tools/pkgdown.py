"""Finish a pkgdown build and fail before deployment on broken local links.

Run in a package checkout. The workflow pins this file to a portfolio commit.
Only the generated site is edited. Source links point at the exact build revision.
"""
from html import escape, unescape
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import urljoin, urlsplit, urlunsplit, unquote
from xml.etree import ElementTree as ET
import re
import subprocess
import sys

HOST = 'https://daikikumakura.github.io'
NS = 'http://www.sitemaps.org/schemas/sitemap/0.9'
ET.register_namespace('', NS)
CANON = re.compile(r'<link\b[^>]*\brel=["\']canonical["\'][^>]*>', re.I)
ANCHOR = re.compile(r'(<a\s[^<>]*?\bhref\s*=\s*)(["\'])(.*?)\2', re.I | re.S)


class Links(HTMLParser):
    def __init__(self):
        super().__init__()
        self.links = set()

    def handle_starttag(self, tag, attrs):
        if tag == 'a' and dict(attrs).get('href'):
            self.links.add(dict(attrs)['href'])


def finish(docs, repo):
    def git(*args):
        return subprocess.check_output(['git', '-C', repo, *args], text=True, encoding='utf-8').strip()

    name = git('remote', 'get-url', 'origin').rstrip('/').split('/')[-1].removesuffix('.git')
    if not re.fullmatch(r'[\w.-]+', name):
        raise ValueError('Unexpected package name')
    base = f'{HOST}/{name}/'
    revision = git('rev-parse', 'HEAD')
    tracked = set(git('ls-files').splitlines())
    sitemap = docs / 'sitemap.xml'
    tree = ET.parse(sitemap)
    root = tree.getroot()
    pages = {}

    for entry in list(root):
        loc = entry.find(f'{{{NS}}}loc')
        if loc is None or not loc.text.startswith(base):
            raise ValueError(f'Invalid sitemap entry in {sitemap}')
        path = loc.text[len(base):]
        if path == '404.html':
            root.remove(entry)
            continue
        if path.startswith('/') or '..' in path.split('/'):
            raise ValueError(path)
        if path.endswith('/index.html') or path == 'index.html':
            path = path[:-len('index.html')]
        loc.text = base + path
        page = docs / (path + 'index.html' if not path or path.endswith('/') else path)
        if not page.is_file() or path in pages:
            raise ValueError(f'Missing or duplicate page: {page}')
        pages[path] = page
    if '' not in pages:
        raise ValueError('Package home page missing')

    def resolve(raw, current):
        target = urlsplit(urljoin(base + current, raw))
        if target.scheme not in ('http', 'https') or target.netloc != urlsplit(HOST).netloc:
            return raw
        path = target.path.removeprefix(f'/{name}/')
        if path == '/CITATION.cff' and name == 'superslim':
            path = 'CITATION.cff'
        if path.startswith('/'):
            return raw  # Cross-site links are checked against production separately.
        if path == 'index.html' or path.endswith('/index.html'):
            path = path[:-len('index.html')]
        path = {'NEWS.html': 'news/', 'README.html': ''}.get(path, path)
        if path in pages or (docs / unquote(path)).is_file():
            dest = base + path
        else:
            source = path.removesuffix('.html') + '.md' if path.endswith('.html') else path
            if source in tracked:
                kind = 'blob'
            elif source.endswith('/') and any(f.startswith(source) for f in tracked):
                kind = 'tree'
            else:
                raise ValueError(f'{name}/{current}: broken link {raw!r}')
            dest = f'https://github.com/DaikiKumakura/{name}/{kind}/{revision}/{source}'
        final = urlsplit(dest)
        if final.path == target.path and final.netloc == target.netloc:
            return raw
        return urlunsplit((*final[:3], target.query, target.fragment))

    edges = {}
    for path, page in pages.items():
        html = page.read_text(encoding='utf-8')
        tag = f'<link rel="canonical" href="{base}{path}">'
        if CANON.search(html):
            html = CANON.sub(lambda _: tag, html)
        else:
            html = html.replace('</head>', tag + '\n</head>', 1)
        if html.count(tag) != 1:
            raise ValueError(f'Invalid canonical in {page}')

        def rewrite(match):
            original = unescape(match[3])
            dest = resolve(original, path)
            if dest == original:
                return match[0]
            return match[1] + '"' + escape(dest, quote=True) + '"'

        html = ANCHOR.sub(rewrite, html)
        parsed = Links()
        parsed.feed(html)
        edges[path] = set()
        for href in parsed.links:
            if resolve(href, path) != href:
                raise ValueError(f'Unresolved link in {page}: {href}')
            link = urljoin(base + path, href).split('#')[0].split('?')[0]
            if link.startswith(base):
                edges[path].add(link[len(base):])
        page.write_text(html, encoding='utf-8')

    # Some pkgdown menus list individual tutorials but omit their index.
    seen = {''}
    queue = ['']
    for p in queue:
        for link in edges[p] - seen:
            if link in pages:
                seen.add(link)
                queue.append(link)
    missing = pages.keys() - seen
    labels = {'articles/': 'All tutorials', f'reference/{name}-package.html': 'Package overview',
              'README-GUIDE.html': 'User guide', 'SPEC.html': 'Specification',
              'LICENSE-text.html': 'License terms'}
    if missing - labels.keys():
        raise ValueError(f'Unlinked pages: {sorted(missing - labels.keys())}')
    if missing:
        links = ' · '.join(f'<a href="{base}{p}">{labels[p]}</a>' for p in sorted(missing))
        home = pages[''].read_text(encoding='utf-8')
        if '</main>' not in home:
            raise ValueError('Missing main element')
        pages[''].write_text(home.replace('</main>', f'<p>{links}</p>\n</main>', 1), encoding='utf-8')
    tree.write(sitemap, encoding='utf-8', xml_declaration=True)
    print(f'{name}: {len(pages)} pages, {len(missing)} added navigation links')


if __name__ == '__main__':
    finish(Path(sys.argv[1]), Path.cwd())

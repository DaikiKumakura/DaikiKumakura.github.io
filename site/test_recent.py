"""The home page lists the three newest published articles from Posts and Archive together (web/tools/data.py)."""
import json
import os
import shutil
import subprocess
import sys
import tempfile
import unittest
from datetime import datetime
from pathlib import Path
import build

WEB = build.BASE.parent / 'web'
NOW = '2026-06-10T12:00:00+09:00'


class RecentTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.root = Path(self.temp.name)
        for folder in ('web/tools', 'web/src/data', 'web/src/pages/blog', 'web/src/pages/publications', 'web/src/pages/packages', 'site/content/articles', 'site/dist/writing'):
            (self.root / folder).mkdir(parents=True)
        shutil.copy(WEB / 'tools/data.py', self.root / 'web/tools')
        for name in ('publications/_publications.json', 'packages/_packages.json'):
            (self.root / 'web/src/pages' / name).write_text('[]', encoding='utf-8')
        (self.root / 'site/content/site.json').write_text('{"publications": [], "software": []}', encoding='utf-8')

    def tearDown(self):
        self.temp.cleanup()

    def article(self, slug, at, langs=('en', 'ja'), source='ja', draft=False):
        folder = self.root / 'site/content/articles' / slug
        folder.mkdir()
        fixture = build.read_json(build.BASE / 'fixtures/articles/japanese-note/meta.json')
        text = next(iter(fixture['locales'].values()))
        meta = {**fixture, 'date': at[:10], 'draft': draft, 'source_language': source,
                'locales': {c: {**text, 'title': f'{slug} {c}', 'summary': f'About {slug}'} for c in langs}}
        meta.pop('publish_at', None)
        if len(at) > 10:
            meta['publish_at'] = at
        (folder / 'meta.json').write_text(json.dumps(meta, ensure_ascii=False), encoding='utf-8')
        for c in langs:
            (folder / f'{c}.md').write_text('Text.\n', encoding='utf-8')

    def run_data(self, archive=(), now=NOW, extra=()):
        """Write a page for each article build.py would publish at `now`, then run data.py on the result."""
        (self.root / 'web/src/pages/blog/_topics.txt').write_text('= Topic\nPart: ' + ' '.join(archive) + '\n', encoding='utf-8')
        pages = self.root / 'site/dist/writing'
        for old in pages.iterdir():
            old.unlink()
        for a in build.load_articles(self.root / 'site/content', now=datetime.fromisoformat(now)):
            (pages / f"{a['slug']}.html").write_text('', encoding='utf-8')
        for slug in extra:
            (pages / f'{slug}.html').write_text('', encoding='utf-8')
        env = {**os.environ, 'PYTHONPATH': str(build.BASE), 'PYTHONIOENCODING': 'utf-8', 'PYTHONDONTWRITEBYTECODE': '1'}
        done = subprocess.run([sys.executable, str(self.root / 'web/tools/data.py')], capture_output=True, text=True, encoding='utf-8', env=env)
        self.assertEqual(done.returncode, 0, done.stderr)
        self.recent, self.posts, self.topics = (build.read_json(self.root / f'web/src/data/{n}.json') for n in ('recent', 'posts', 'archive'))
        return [r['slug'] for r in self.recent]

    def three(self):
        self.article('a', '2026-06-01T09:00:00+09:00')
        self.article('b', '2026-06-02T09:00:00+09:00')
        self.article('c', '2026-06-03T09:00:00+09:00')
        self.article('d', '2026-06-04T09:00:00+09:00')

    def test_archive_only(self):
        self.three()
        self.assertEqual(self.run_data(archive='abcd'), ['d', 'c', 'b'])
        self.assertEqual(self.posts, [])

    def test_one_post_is_mixed_with_the_archive_by_time(self):
        self.three()
        self.assertEqual(self.run_data(archive='abd'), ['d', 'c', 'b'])
        self.assertEqual([p['slug'] for p in self.posts], ['c'])
        self.assertEqual([a['slug'] for t in self.topics for p in t['parts'] for a in p['list']], ['d', 'b', 'a'])

    def test_three_or_more_posts(self):
        self.three()
        self.assertEqual(self.run_data(), ['d', 'c', 'b'])
        self.assertEqual(len(self.posts), 4)
        self.assertEqual(self.run_data(archive='d'), ['d', 'c', 'b'])

    def test_same_day_uses_the_time_and_the_offset(self):
        self.article('morning', '2026-06-05T09:00:00+09:00')
        self.article('evening', '2026-06-05T18:00:00+09:00')
        self.article('noon', '2026-06-05T13:00:00+09:00')
        self.article('utc', '2026-06-05T08:00:00+00:00')  # 17:00 in Japan
        self.article('day', '2026-06-05')
        self.assertEqual(self.run_data(archive=['evening', 'day']), ['evening', 'utc', 'noon'])

    def test_scheduled_article_appears_at_its_time(self):
        self.article('old', '2026-06-01T09:00:00+09:00')
        self.article('new', '2026-06-10T18:00:00+09:00')
        self.assertEqual(self.run_data(archive=['old', 'new'], now='2026-06-10T17:59:59+09:00'), ['old'])
        for name in ('recent', 'posts', 'archive'):
            self.assertNotIn('new', (self.root / f'web/src/data/{name}.json').read_text(encoding='utf-8'))
        self.assertEqual(self.run_data(archive=['old', 'new'], now='2026-06-10T18:00:00+09:00'), ['new', 'old'])

    def test_draft_is_left_out_even_if_a_page_exists(self):
        self.article('public', '2026-06-01T09:00:00+09:00')
        self.article('draft', '2026-06-02T09:00:00+09:00', draft=True)
        self.assertEqual(self.run_data(), ['public'])
        self.assertEqual(self.run_data(extra=['draft']), ['public'])

    def test_languages_of_one_article_are_one_entry(self):
        self.article('both', '2026-06-03T09:00:00+09:00')
        self.article('english', '2026-06-02T09:00:00+09:00', langs=('en',), source='en')
        self.article('japanese', '2026-06-01T09:00:00+09:00', langs=('ja',))
        self.assertEqual(self.run_data(archive=['both']), ['both', 'english', 'japanese'])
        self.assertEqual([{c: r[c]['url'] for c in ('en', 'ja') if c in r} for r in self.recent], [
            {'en': 'writing/both-en.html', 'ja': 'writing/both.html'}, {'en': 'writing/english.html'}, {'ja': 'writing/japanese.html'}])

    def test_no_article(self):
        self.assertEqual(self.run_data(), [])


if __name__ == '__main__':
    unittest.main()

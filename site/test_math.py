"""Regression coverage for TeX escaping through Markdown and the shared template."""
from pathlib import Path
import tempfile
import unittest
import build
import json
import re
from seo import enrich


class MathRenderingTests(unittest.TestCase):
    def test_preserves_math_but_leaves_code_literal(self):
        with tempfile.TemporaryDirectory() as temporary:
            folder = Path(temporary)
            (folder / 'ja.md').write_text(
                r'Inline \(A_1+A_2\).' + '\n\n' +
                r'\[\Omega=\begin{pmatrix}1&0\\0&1\end{pmatrix}\]' + '\n\n' +
                '```text\n' + r'\(code_only\)' + '\n```\n', encoding='utf-8')
            rendered, _ = build.render_body({'folder': folder, 'meta': {'math': True}}, 'ja')
            self.assertIn(r'\(A_1+A_2\)', rendered)
            self.assertIn(r'1&amp;0\\0&amp;1', rendered)
            self.assertEqual(rendered.count('class="math"'), 2)
            self.assertIn(r'<code class="language-text">\(code_only\)', rendered)

    def test_dollar_delimiters_are_rewritten_for_mathjax(self):
        with tempfile.TemporaryDirectory() as temporary:
            folder = Path(temporary)
            (folder / 'ja.md').write_text(
                '- $w < 0.20$：a\n- $w_g \\ge 0.95$ and `$x$`\n\n$$\nU = a_1\n$$\n\nPrice $5 and $6.\n', encoding='utf-8')
            rendered, _ = build.render_body({'folder': folder, 'meta': {'math': True}}, 'ja')
            self.assertIn(r'<span class="math">\(w &lt; 0.20\)</span>', rendered)
            self.assertIn(r'<span class="math">\(w_g \ge 0.95\)</span>', rendered)
            self.assertIn('<span class="math">\\[\nU = a_1\n\\]</span>', rendered)
            self.assertIn('<code>$x$</code>', rendered)
            self.assertIn('Price $5 and $6.', rendered)
            self.assertNotIn('$w', rendered)

    def test_math_in_alt_text_becomes_plain_text(self):
        with tempfile.TemporaryDirectory() as temporary:
            folder = Path(temporary)
            (folder / 'ja.md').write_text(r'![Loss for \(R\ge2\) and \(R<2\)](a.png)' + '\n\n' + r'\(R\ge2\)', encoding='utf-8')
            rendered, _ = build.render_body({'folder': folder, 'meta': {'math': True}}, 'ja')
            self.assertIn('alt="Loss for R≥2 and R&lt;2"', rendered)
            self.assertEqual(rendered.count('class="math"'), 1)

    def test_math_in_heading_reaches_the_contents_list_and_a_plain_id(self):
        with tempfile.TemporaryDirectory() as temporary:
            folder = Path(temporary)
            (folder / 'en.md').write_text(r'## Trough and \(C_{\max}\) at \(b < 0.5\)' + '\n\ntext\n', encoding='utf-8')
            rendered, toc = build.render_body({'folder': folder, 'meta': {'math': True}}, 'en')
            self.assertIn('id="trough-and-cmax-at-b-05"', rendered)
            self.assertIn(r'<span class="math">\(C_{\max}\)</span>', toc)
            self.assertIn('href="#trough-and-cmax-at-b-05"', toc)
            self.assertNotIn('PLACEHOLDER', (rendered + toc).upper())

    def test_plain_text_of_tex(self):
        for tex, plain in {r'\(\mathrm{EC}_{50}\)': 'EC50', r'\(C_{\max}\)': 'Cmax', r'\(10^{-3}\)': '10⁻³', r'\(1{,}157 \times 2\)': '1,157 ×2',
                           r'\(\gamma \ge 0.5\)': 'γ≥0.5', r'\[\dfrac{a}{b}\]': 'a/b', '$k_a$': 'ka'}.items():
            self.assertEqual(build.tex_plain(tex), plain)

    def test_summary_terms_are_typeset_and_the_rest_is_escaped(self):
        self.assertEqual(str(build.typeset('Cmax <b> Cmaxx', {'Cmax': r'C_{\max}'})), r'<span class="math">\(C_{\max}\)</span> &lt;b&gt; Cmaxx')
        self.assertEqual(str(build.typeset('a < b', None)), 'a &lt; b')

    def test_every_article_has_balanced_math_delimiters(self):
        for path in (build.BASE / 'content/articles').glob('*/*.md'):
            text = re.sub(r'^```[\s\S]*?^```|`[^`\n]*`', '', path.read_text(encoding='utf-8'), flags=re.M)
            self.assertEqual(text.count(r'\('), text.count(r'\)'), path)

    def test_template_uses_single_runtime_backslash(self):
        template = (build.BASE / 'templates/base.html').read_text(encoding='utf-8')
        self.assertIn(r"inlineMath:[['\\(','\\)']]", template)
        self.assertNotIn(r"inlineMath:[['\\\\(','\\\\)']]", template)

    def test_article_schema_matches_visible_language_and_citations(self):
        site = json.loads((build.BASE / 'content/site.json').read_text(encoding='utf-8'))
        page = '<html lang="ja"><head><title>PK | Daiki Kumakura</title><meta name="description" content="PK study"></head><p class="meta">Daiki Kumakura · 2026-10-02 · Tutorial</p><a href="https://doi.org/10.1111/cts.13825">Paper</a><img src="shared/study/pk.svg"></html>'
        rendered = enrich(page, 'writing/study.html', site, build.SITE_URL)
        data = json.loads(re.search(r'application/ld\+json">(.*?)</script>', rendered)[1])
        self.assertEqual(data['@type'], 'Article')
        self.assertEqual(data['inLanguage'], 'ja')
        self.assertEqual(data['datePublished'], '2026-10-02')
        self.assertEqual(data['citation'], ['https://doi.org/10.1111/cts.13825'])
        self.assertEqual(data['image'], [build.SITE_URL + 'writing/shared/study/pk.svg'])

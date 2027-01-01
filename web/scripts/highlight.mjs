// 記事のコードブロックに、新しい配色を塗る。言語の指定がない古いブロックは中身から見分け、分からなければ塗らない
import fs from 'node:fs'; import path from 'node:path'; import { createHighlighter } from 'shiki'; import { theme, marks } from '../src/styles/code-theme.mjs';
const D = path.resolve(import.meta.dirname, '../../site/dist'), langs = ['r', 'python', 'bash', 'julia', 'matlab', 'cpp', 'json', 'yaml'];
const h = await createHighlighter({ themes: [theme], langs });
const plain = (s) => s.replaceAll('&lt;', '<').replaceAll('&gt;', '>').replaceAll('&quot;', '"').replace(/&#(x?)([0-9a-f]+);/gi, (_, x, v) => String.fromCodePoint(parseInt(v, x ? 16 : 10))).replaceAll('&amp;', '&');
const guess = (s) => (/(<-|\blibrary\(|\bfunction\(|%>%|\|>|::|install\.packages\()/.test(s) ? 'r' : /^\s*(import |from \w+ import|def |print\()/m.test(s) ? 'python' : /^\s*(\$ |uv |pipx |superslim |pip |git |curl |docker |Rscript |python |npm |cd |mkdir |bash |bwa|conda |sudo )/m.test(s) ? 'bash' : '');
let n = 0, none = [];
for (const dir of ['writing', 'software', 'glossary', 'tools', 'catalog', 'about']) for (const f of fs.readdirSync(path.join(D, dir)).filter((f) => f.endsWith('.html'))) {
  const p = path.join(D, dir, f), s = fs.readFileSync(p, 'utf8');
  const out = s.replace(/<pre><code(?: class="language-([^"]+)")?>([\s\S]*?)<\/code><\/pre>/g, (_, l, body) => {
    const src = plain(body).replace(/\n$/, ''), lang = { sh: 'bash', shell: 'bash', py: 'python', R: 'r' }[l] ?? (langs.includes(l) ? l : l ? 'text' : guess(src) || 'text');
    if (lang === 'text') none.push(`${dir}/${f}`); n++;
    const name = { r: 'R', python: 'Python', bash: 'Shell', julia: 'Julia', matlab: 'MATLAB', cpp: 'C++', json: 'JSON', yaml: 'YAML' }[lang];
    return `<div class="code"><p><span>${name ?? 'Text'}</span><button type="button">Copy</button></p>${h.codeToHtml(src, { lang, theme: theme.name, transformers: [marks] })}</div>`;
  });
  if (out !== s) fs.writeFileSync(p, out);
}
console.log(`コード ${n}か所、言語が分からないもの ${none.length}か所`, [...new Set(none)].slice(0, 12).join(' '));

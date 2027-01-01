// 確認用：dist/ を、相対リンクだけの平らなフォルダ flat/ に写す（どの場所に置いても開ける）
import fs from 'node:fs'; import path from 'node:path';
const D = 'dist', F = process.env.FLAT ?? 'flat'; fs.rmSync(F, { recursive: true, force: true }); fs.cpSync(`${D}/assets`, `${F}/assets`, { recursive: true });
const pages = fs.readdirSync(D, { recursive: true }).map((f) => f.replaceAll('\\', '/')).filter((f) => f.endsWith('index.html'));
const flat = (u) => (u.replace(/^\/|\/$/g, '').replaceAll('/', '-') || 'index') + '.html';
for (const f of pages) {
  let s = fs.readFileSync(path.join(D, f), 'utf8').replace(/(?<=["'(])\/assets\//g, 'assets/').replace(/href="(\/[^"#]*)(#[^"]*)?"/g, (_, u, h = '') => `href="${flat(u)}${h}"`);
  if (f === 'index.html') s = s.replace('</title>', '</title><meta name="claude:search" content="Personal site of the researcher Daiki Kumakura: CV, research, blog, publications, packages and talks. Dark gray with a blue base, a green secondary and a gold accent, a top banner, smooth page changes and a still Ueda attractor. Works on phones.">');
  fs.writeFileSync(path.join(F, flat('/' + f.replace(/index\.html$/, ''))), s);
}
for (const f of fs.readdirSync(`${F}/assets`)) if (f.endsWith('.css')) { const p = `${F}/assets/${f}`; fs.writeFileSync(p, fs.readFileSync(p, 'utf8').replaceAll('/assets/', '')); }
// 記事・ソフト・ツールのページの見本（site/dist にある重ね合わせ後のもの）。ほかの記事へのリンクは公開中のサイトへ
const U = 'https://daikikumakura.github.io/', S = '../site/dist'; fs.copyFileSync(`${S}/assets/style.css`, `${F}/assets/article.css`); fs.copyFileSync('static/articles.js', `${F}/assets/articles.js`);
{ const p = `${F}/assets/article.css`; fs.writeFileSync(p, fs.readFileSync(p, 'utf8').replaceAll('/assets/', '')); }
const names = new Set(fs.readdirSync(F)), sample = process.argv.slice(2);
for (const f of sample) {
  let s = fs.readFileSync(path.join(S, f), 'utf8').replace(/<script defer src="[^"]*(analytics|scroll-regions)\.js"[^>]*><\/script>/g, '').replace(/<section id="analytics-notice"[\s\S]*?<\/section>/, '').replace(/<button type="button" id="analytics-settings"[\s\S]*?<\/button>/, '').replace('</title>', '</title><meta name="robots" content="noindex">');
  s = s.replace(/\s(href|src)="([^"]+)"/g, (m, k, u) => {
    if (/^(#|mailto:|data:)/.test(u)) return m; const to = new URL(u, U + f); if (to.origin + '/' !== U) return m; const p = to.pathname.slice(1);
    if (p.endsWith('style.css')) return ` ${k}="assets/article.css"`; if (p === 'assets/articles.js' || p.startsWith('assets/cv-')) return ` ${k}="${p}"`;
    if (/\.(png|svg|jpe?g)$/.test(p) && k === 'src') { const n = path.basename(f, '.html') + '-' + path.basename(p); fs.copyFileSync(path.join(S, decodeURIComponent(p)), path.join(F, 'assets', n)); return ` src="assets/${n}"`; }
    const n = sample.includes(p) ? path.basename(p) : flat('/' + p); return ` ${k}="${sample.includes(p) || names.has(n) && !/\.\w+$/.test(p) ? n + to.hash : to.href}"`; });
  fs.writeFileSync(path.join(F, path.basename(f)), s);
}
for (const f of names) if (f.endsWith('.html')) { const p = path.join(F, f); fs.writeFileSync(p, fs.readFileSync(p, 'utf8').replace(/href="https:\/\/daikikumakura\.github\.io\/([^"#]+)"/g, (m, p) => (sample.includes(p) ? `href="${path.basename(p)}"` : m))); }

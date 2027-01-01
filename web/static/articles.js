// 記事など。コードの Copy（実行結果の #> の行は写さない）と、画面より長い数式の横スクロール
for (const b of document.querySelectorAll('.code button')) b.onclick = async () => {
  const pre = b.closest('.code').querySelector('pre'), s = [...pre.querySelectorAll('.line:not(.out)')].map((l) => l.textContent).join('\n').trim();
  try { await navigator.clipboard.writeText(s); b.textContent = 'Copied'; } catch { b.textContent = 'Press Ctrl+C'; getSelection()?.selectAllChildren(pre); }
  setTimeout(() => { b.textContent = 'Copy'; }, 2000);
};
const long = () => { const all = [...document.querySelectorAll('mjx-container:not([display])')]; all.forEach((m) => m.classList.remove('long')); const w = all.map((m) => m.scrollWidth > (m.closest('p,li,td,div')?.clientWidth ?? innerWidth) || m.getBoundingClientRect().right > document.documentElement.clientWidth); all.forEach((m, i) => m.classList.toggle('long', w[i])); };
addEventListener('load', () => { window.MathJax?.startup?.promise?.then(long); let t; addEventListener('resize', () => { clearTimeout(t); t = setTimeout(long, 200); }); });

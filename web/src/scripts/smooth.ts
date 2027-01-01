// ページが替わるたびに、目次の印を用意する
const all = <T extends HTMLElement>(s: string) => [...document.querySelectorAll<T>(s)];
let clean = () => {};

function toc() {
  const box = document.querySelector('.toc'), links = all<HTMLAnchorElement>('.toc a'); if (!box || !links.length) return () => {};
  const mark = document.createElement('i'); mark.className = 'mark'; box.append(mark);
  const parts = links.map((a) => document.getElementById(a.hash.slice(1))!); let on = -1, wait = 0, chosen = -1; // chosen: 押した項目。自分でスクロールするまで印を保つ
  const show = () => { wait = 0; const line = innerHeight * 0.3; let n = 0; parts.forEach((p, i) => { if (p.getBoundingClientRect().top < line) n = i; }); if (innerHeight + scrollY >= document.documentElement.scrollHeight - 4) n = parts.length - 1; if (chosen >= 0) n = chosen;
    if (n !== on) { links[on]?.removeAttribute('aria-current'); links[n].setAttribute('aria-current', 'true'); on = n; } mark.style.transform = `translateY(${links[n].offsetTop}px)`; mark.style.height = links[n].offsetHeight + 'px'; };
  const ask = () => { wait ||= requestAnimationFrame(show); }; show(); requestAnimationFrame(() => mark.classList.add('go'));
  const free = () => { chosen = -1; }; links.forEach((a, i) => { a.onclick = () => { chosen = i; ask(); }; });
  for (const e of ['wheel', 'touchmove', 'keydown']) addEventListener(e, free, { passive: true });
  addEventListener('scroll', ask, { passive: true }); addEventListener('resize', ask); return () => { removeEventListener('scroll', ask); removeEventListener('resize', ask); for (const e of ['wheel', 'touchmove', 'keydown']) removeEventListener(e, free); };
}

// 許可を得たあとだけ、ページ移動をアクセス解析に数える（最初の1ページは analytics.js が数える）
let first = true;
function count() { const w = window as unknown as { gtag?: (...a: unknown[]) => void }; if (!first) w.gtag?.('event', 'page_view', { page_location: location.origin + location.pathname, page_title: document.title }); first = false; }

document.addEventListener('astro:page-load', () => { clean(); clean = toc(); count(); });

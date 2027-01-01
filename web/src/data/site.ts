// 記事やソフトの説明（site/ が作るページ）の場所。確認用の写しを作るときだけ PUBLIC_OLD に公開サイトの URL を入れる
export const PREVIEW = !!import.meta.env.PUBLIC_OLD, OLD: string = import.meta.env.PUBLIC_OLD ?? '/';
export const NAME = 'Daiki Kumakura';
export const NAV = [['CV', '/cv/'], ['Research', '/research/'], ['Blog', '/blog/'], ['Publications', '/publications/'], ['Packages', '/packages/'], ['Talks', '/talks/']] as const;
export const LINKS = [['GitHub', 'https://github.com/DaikiKumakura'], ['ORCID', 'https://orcid.org/0000-0001-9859-0720'], ['Google Scholar', 'https://scholar.google.com/citations?user=K9cxOc4AAAAJ'], ['LinkedIn', 'https://www.linkedin.com/in/daiki-kumakura-6b68a743a/']] as const;
export const KIND: Record<string, string> = { j: 'Journal article', p: 'Preprint, not peer reviewed', c: 'Proceedings', r: 'Review', t: 'Doctoral thesis' };
export const full = (u: string) => (/^http/.test(u) ? u : OLD + u);
export const long = (d: Date | string) => new Date(d).toLocaleDateString('en-US', { year: 'numeric', month: 'short', day: 'numeric', timeZone: 'UTC' });
// 2026-12-10、2026-03、2020 のどの細かさの日付でも、分かっている所まで書く
export const when = (d: string) => (d.length > 7 ? long(d) : d.length > 4 ? month(d) : d);
export const month = (d: string) => new Date(d.slice(0, 7) + '-01').toLocaleDateString('en-US', { year: 'numeric', month: 'short', timeZone: 'UTC' });

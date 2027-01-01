// コードブロックの配色。サイトの3色と同じ役割にそろえる（色は README の「コードの配色」）
// 藍 = 言葉の骨組み（if, function, return）、若竹 = 文字列、淡い金 = 数値、金 = 実行結果だけ。名前と記号は無彩色のまま
export const C = { bg: '#0f1216', text: '#dbdee2', keyword: '#7cafe8', string: '#60bf95', number: '#f3e4b8', result: '#fbbb2d', arg: '#afb8c3', comment: '#8b939c', punct: '#999fa6' };
const t = (scope, foreground, fontStyle) => ({ scope, settings: { foreground, ...(fontStyle && { fontStyle }) } });
export const theme = {
  name: 'ueda', type: 'dark', colors: { 'editor.background': C.bg, 'editor.foreground': C.text },
  settings: [
    { settings: { background: C.bg, foreground: C.text } },
    t(['keyword.operator', 'keyword.accessor'], C.punct),
    t(['variable.parameter', 'entity.name.tag.yaml', 'support.type.property-name'], C.arg),
    t(['keyword', 'keyword.control', 'keyword.operator.word', 'keyword.operator.logical.python', 'storage', 'storage.type', 'storage.modifier', 'support.type'], C.keyword),
    t(['string', 'string punctuation', 'punctuation.definition.string', 'constant.character.escape'], C.string),
    t(['constant.numeric', 'constant.language', 'constant.numeric punctuation', 'keyword.other.unit'], C.number),
    t(['entity.name.function.python', 'entity.name.type.class.python', 'entity.name.function.definition', 'entity.name.function.julia', 'entity.name.function.matlab'], C.text, 'bold'),
    t(['comment', 'comment punctuation', 'punctuation.definition.comment'], C.comment),
  ],
};
const LANG = { r: 'R', python: 'Python', julia: 'Julia', matlab: 'MATLAB', cpp: 'C++', bash: 'Shell', json: 'JSON', yaml: 'YAML' };
const text = (n) => (n.type === 'text' ? n.value : (n.children ?? []).map(text).join(''));
// 「#>」で始まる行は実行結果：印は控えめに、値は金で示す。言語名も見出しに出す
export const marks = {
  name: 'ueda-marks',
  line(node) {
    const s = text(node), def = s.match(/^\s*([\w.]+)\s*(?:<-|=)\s*function\b/);
    if (def) { const k = node.children.find((x) => text(x).includes(def[1])); if (k) k.properties.style += ';font-weight:bold'; } // R の関数の定義も、ほかの言語と同じく太字に
    if (!s.startsWith('#>')) return;
    const span = (v, style, cls) => ({ type: 'element', tagName: 'span', properties: { style, ...(cls && { class: cls }) }, children: [{ type: 'text', value: v }] });
    const m = s.match(/^#>\s?(\[\d+\]\s?)?/)[0]; node.properties.class = 'line out'; node.children = [span(m, `color:${C.comment}`), span(s.slice(m.length), `color:${C.result}`)];
  },
  pre(node) { const l = this.options.lang; if (LANG[l]) node.properties['data-name'] = LANG[l]; },
};

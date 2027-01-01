// Archive の数と分野。公開済みの記事だけが archive.json に入る（tools/data.py）ので、数は作り直すたびに合う
import topics from '../../data/archive.json';
export const count = topics.flatMap((t) => t.parts).reduce((n, p) => n + p.list.length, 0);
const names = topics.map((t) => t.name.replace(/^[A-Z](?=[a-z])/, (c) => c.toLowerCase()));
export const subjects = new Intl.ListFormat('en').format(names);

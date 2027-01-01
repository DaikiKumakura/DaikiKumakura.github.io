// Archive の記事数。公開済みの記事だけが archive.json に入る（tools/data.py）ので、数は作り直すたびに合う
import topics from '../../data/archive.json';
export const count = topics.flatMap((t) => t.parts).reduce((n, p) => n + p.list.length, 0);

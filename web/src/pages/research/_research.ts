import publications from '../publications/_publications.json';
import { full } from '../../data/site';

export const RESEARCH = [
  { id: 'mathematical-biology', name: 'Mathematical biology',
    question: 'Which mechanisms could produce the curve we observe, and can the data tell them apart?',
    approach: 'I write differential equations and stochastic models for drug exposure, cell growth and genetic variation, then ask which of their parameters the available measurements can identify.' },
  { id: 'bioinformatics', name: 'Bioinformatics',
    question: 'What can genomes and gene expression tell us about the cells behind a measurement?',
    approach: 'I build software that estimates cell composition from bulk gene expression, and I compare genomes and microbial communities, so that a measured signal can be traced to the cells behind it.' },
] as const;

function paper(id: string, label: string) {
  const pub = publications.find(p => p.id === id);
  if (!pub) throw new Error(`Missing publication: ${id}`);
  return { label, url: pub.url, type: pub.kind === 'p' ? 'Preprint' : 'Paper' };
}
function software(name: string) {
  return { label: name, url: full(`software/${name}.html`), type: 'R package' };
}

export const fields = [
  { name: 'Pharmacometrics', methods: [RESEARCH[0]],
    question: 'When can a drug concentration curve distinguish slow absorption from slow elimination?',
    work: [software('pkident'), { label: 'Oral drug absorption', type: 'Analysis', url: full('writing/oral-pk-flip-flop-formulation-en.html') }],
    example: 'flipflop' },
  { name: 'Oncology', methods: [RESEARCH[1]],
    question: 'Does a stronger RNA signal in a tumor mean more cells of one type or more activity per cell?',
    work: [software('bulkdeconv')], example: 'cells' },
  { name: 'Genetics', methods: [RESEARCH[0]],
    question: 'If we only observe variants that reach fixation, can we tell whether selection favored them?',
    work: [paper('sde-fix-2026', 'Wright–Fisher models')], example: 'fixation' },
  { name: 'Microbiology', methods: RESEARCH,
    question: 'What do growth curves and genomes reveal about differences among microbes and the communities they form?',
    work: [paper('growth-2023', 'Microbial growth curves'), paper('rumoiensis-2020', 'Comparative genomics'), paper('milk-2022', 'The infant gut microbiome')],
    example: 'community' },
  { name: 'Ecology', methods: [RESEARCH[0]],
    question: 'Can models of plankton dynamics help predict harmful algal blooms?',
    work: [paper('bloom-2026', 'Bloom forecasts in Chile'), paper('causal-2025', 'Plankton interactions')], example: 'forecast' },
];

import publications from '../publications/_publications.json';
import { full } from '../../data/site';

export const RESEARCH = [
  { id: 'mathematical-biology', name: 'Mathematical biology',
    question: 'Which biological mechanisms could produce the patterns we observe?',
    approach: 'I use differential equations and stochastic models to connect cell growth, genetic variation and drug exposure to measurable changes over time.' },
  { id: 'bioinformatics', name: 'Bioinformatics',
    question: 'What can genomes and gene expression tell us about the cells in a sample?',
    approach: 'I compare genomes, analyze microbial communities and develop software to estimate cell composition from gene expression data.' },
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
  { name: 'Microbial ecology', methods: RESEARCH,
    question: 'How do differences among microbes shape growth in culture and adaptation to new environments?',
    work: [paper('growth-2023', 'Microbial growth curves'), paper('rumoiensis-2020', 'Comparative genomics')],
    example: 'grow' },
  { name: 'Marine ecology', methods: [RESEARCH[0]],
    question: 'Can models of plankton dynamics help predict harmful algal blooms?',
    work: [paper('bloom-2026', 'Bloom forecasts in Chile'), paper('causal-2025', 'Plankton interactions')] },
  { name: 'Gut microbial ecology', methods: [RESEARCH[1]],
    question: 'How do milk components, gut microbes and metabolites vary together in early life?',
    work: [paper('milk-2022', 'The infant gut microbiome')] },
  { name: 'Population genetics', methods: [RESEARCH[0]],
    question: 'If we only observe variants that reach fixation, can we tell whether selection favored them?',
    work: [paper('sde-fix-2026', 'Wright–Fisher models')] },
  { name: 'Cancer genomics', methods: [RESEARCH[1]],
    question: 'Does a stronger RNA signal in a tumor mean more cells of one type or more activity per cell?',
    work: [software('bulkdeconv')], example: 'signal' },
  { name: 'Pharmacometrics', methods: [RESEARCH[0]],
    question: 'When can a drug concentration curve distinguish slow absorption from slow elimination?',
    work: [software('pkident'), { label: 'Oral drug absorption', type: 'Analysis', url: full('writing/oral-pk-flip-flop-formulation-en.html') }],
    example: 'same' },
];

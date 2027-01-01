// 研究は分野の単位で3つ。1つにつき、問い1文（ホームにも出る）、進め方1文、図1枚、読む先。個別の薬や細胞の話は読む先に任せる
export const RESEARCH = [
  { id: 'mathematical-modeling', name: 'Mathematical modeling', fig: 'same',
    question: 'When several mechanisms explain the same data, which measurement would tell them apart?',
    approach: 'I write each explanation as equations, check which of its parameters the data can determine, and compare what each one predicts for a new condition.',
    links: [['When oral PK cannot tell absorption from elimination', 'writing/oral-pk-flip-flop-formulation-en.html', 'Article'], ['pkident', 'software/pkident.html', 'R package']] },
  { id: 'mathematical-biology', name: 'Mathematical biology', fig: 'grow',
    question: 'What are individual cells doing when only the whole population can be measured?',
    approach: 'I turn assumptions about how cells grow, share roles and affect one another into equations, and work out what a measured total can and cannot reveal.',
    links: [['Disentangling the growth curve of microbial culture', 'https://doi.org/10.1016/j.jtbi.2023.111597', 'Journal article, first author']] },
  { id: 'bioinformatics', name: 'Bioinformatics', fig: 'signal',
    question: 'Does a stronger signal mean more cells, or more activity in each cell?',
    approach: 'I analyze gene expression and microbiome data, write software for it, and check what each score measures and which samples it can compare.',
    links: [['bulkdeconv', 'software/bulkdeconv.html', 'R package'], ['Dynamic Associations of Milk Components With the Infant Gut Microbiome and Fecal Metabolites in a Mother–Infant Model by Microbiome, NMR Metabolomic, and Time-Series Clustering Analyses', 'https://doi.org/10.3389/fnut.2021.813690', 'Journal article, co-author']] },
] as const;

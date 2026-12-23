// the questions each study answers (jose, 2026-12-23): the filter on /en/projects/ and the ways in
// under "projects" in the menu. a study can answer more than one. a new study needs a line here,
// or it shows under "all" only.
export const QUESTIONS = [
  { key: 'energy', label: 'energy' },
  { key: 'daylight', label: 'daylight' },
  { key: 'comfort', label: 'comfort' },
  { key: 'sun', label: 'sun and shade' },
  { key: 'glass', label: 'glass and facade' },
] as const;
export type QuestionKey = (typeof QUESTIONS)[number]['key'];

export const STUDY_QUESTIONS: Record<string, QuestionKey[]> = {
  'the-glass-box-trap': ['glass', 'energy', 'comfort'],
  'l34': ['daylight', 'sun'],
  'oak-road': ['energy'],
  'casa-castillo': ['comfort'],
  'melbourne-house': ['sun', 'comfort'],
  'coral-palms-house': ['energy'],
  'private-bank-offices': ['sun', 'comfort', 'daylight', 'energy'],
  'nairobi-office-tower': ['daylight'],
  'lotus-hall': ['energy'],
  'las-vaquitas-offices': ['glass', 'energy', 'daylight'],
  'los-oliu': ['sun', 'comfort'],
  '845-boylston': ['sun'],
  'l12-ocean-reef': ['glass'],
  'new-chautauqua-institute': ['glass', 'sun'],
  'tide-mill-housing': ['comfort'],
  'blue-tide': ['daylight'],
  'saltwood-house': ['daylight'],
  'manzil-basit': ['comfort'],
  'santa-maria-office-plaza': ['glass', 'energy'],
};

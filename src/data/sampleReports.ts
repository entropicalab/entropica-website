// the sample reports (jose, 2026-12-09; the third, appendix G, 2026-12-28). the source for the home page viewer
// (SampleReport.astro). the summary pages (/en/sample-reports/<slug>/) are gone
// (jose, 2026-12-23): a preview on the home page, the rest by email. the summary
// fields below (title … limits) are no longer shown; kept as the reports' one-page text.
//
// every number comes from the PDFs in C:\Entropica\#marketing\sample report\
// (sources.md and sources-tower.md list the file behind each one). the
// summaries give the answer and the method only: no payback, no chiller cost.
// those stay in the PDFs, which go out by email only.
//
// key: must match REPORTS in mailer/sample-report.gs.

export interface ReportPage { n: number; cap: string; alt: string }
export interface Stat { v: string; k: string; d: string }
export interface SampleReport {
  key: 'bank' | 'tower' | 'appendixg';
  // a line above the viewer (the appendix G sample must always say 'sample · own study')
  note?: string;
  // its own page, if any: linked from the note on the home tab
  href?: string;
  slug: string;
  tab: string;
  sub: string;
  dir: string;
  total: number;
  size: string;
  date: string;
  more: string;
  pages: ReportPage[];
  // the summary page (not shown; the appendix G report leaves these out)
  title?: string;
  description?: string;
  h1?: string;
  lede?: string;
  stats?: Stat[];
  question?: string;
  compared?: string;
  findings?: string[];
  method?: string;
  limits?: string;
  project?: { href: string; label: string };
}

export const sampleReports: SampleReport[] = [
  {
    key: 'bank',
    slug: 'white-roof-coating',
    tab: 'bank branch',
    sub: 'white roof coating',
    dir: '/reports/white-roof-coating',
    total: 15, size: '0.7',
    date: '2026-12-28',
    more: 'the answer in one page, costs with local prices, the findings, and the method and its limits.',
    pages: [
      { n: 1, cap: 'the cover', alt: 'sample report cover: white roof coating on an existing bank branch' },
      { n: 3, cap: 'location and climate', alt: 'report page: the building, its location in chitré, panamá, and the climate data' },
      { n: 5, cap: 'roof constructions', alt: 'report page: a table of the five roof constructions compared, with solar absorptance, emittance and insulation' },
      { n: 7, cap: 'model and context', alt: 'report page: an axonometric of the model, with the old roof marked in amber' },
      { n: 8, cap: 'a/c electricity by roof option', alt: 'report page: a bar chart of a/c electricity for each roof option, from 75.5 to 69.0 kWh per m² a year' },
      { n: 9, cap: 'when the coating saves', alt: 'report page: a heatmap of the hourly a/c saving by month and hour, largest at 16:00 in the dry season' },
      { n: 10, cap: 'insulation under a white roof', alt: 'report page: a slope chart showing that insulation helps the gray roof but makes the white roof worse' },
      { n: 12, cap: 'three other products', alt: 'report page: a table of results for a shade roof, a concrete breezeblock and low-e glass on the same building' },
    ],
    title: 'white roof coating on a bank branch: sample report · entrópica',
    description: 'a white roof coating on an existing bank branch in panamá cuts the a/c electricity by 8.6%, 88% of what a new roof would save. a sample energy simulation study by entrópica.',
    h1: 'a white roof coating cuts this bank branch’s a/c by 8.6%.',
    lede: 'that is 88% of what a new roof would save, without a new roof. a sample study on an existing branch in chitré, panamá, in the driest part of the country.',
    stats: [
      { v: '−8.6%', k: 'a/c electricity, new coating', d: '75.5 to 69.0 kWh/m² a year, whole branch' },
      { v: '−6.0%', k: 'a/c electricity, aged coating', d: '75.5 to 71.0 kWh/m² a year' },
      { v: '35.3 °C', k: 'peak roof surface', d: 'instead of 45.4 °C on the old gray roof' },
    ],
    question: 'how much does a white coating on the old roof cut the a/c electricity of the whole branch?',
    compared: 'the old roof as is, against 50 mm insulation, a white coating (new and aged) and a white coating with 50 mm insulation. a new roof over the whole old building is the reference.',
    findings: [
      'the new coating cuts the a/c electricity of the whole branch by 8.6%: 88% of the saving of a new roof.',
      'the peak cooling load drops from 90.0 kW to 84.0 kW.',
      'the saving depends on how the coating ages: −6.0% once it soils, 61% of the new-roof saving.',
      'insulation under the white coating makes it worse: 71.1 instead of 69.0 kWh/m² a year, because the a/c runs in the day only.',
      'the saving is largest in the afternoon and in the dry season.',
    ],
    method: 'energyplus 24.2 through honeybee-energy (ladybug tools). four zones, 705 m² of floor. a/c at 24 °C in bank hours, COP 3.2. weather: chitré, one typical year (TMYx). one run for each roof option.',
    limits: 'a simulation of an unbuilt design (2021), made in 2026, with two fixed values for the coating: new and aged.',
    project: { href: '/en/projects/private-bank-offices/', label: 'the project: private bank offices' },
  },
  {
    key: 'tower',
    slug: 'glass-and-facade-office-tower',
    tab: 'office tower',
    sub: 'glass and facade',
    dir: '/reports/glass-facade-tower',
    total: 17, size: '0.9',
    date: '2026-12-28',
    more: 'the answer in one page, the chiller size, where each product wins, the findings, and the method and its limits.',
    pages: [
      { n: 1, cap: 'the cover', alt: 'sample report cover: glass and facade options on a 30-floor office tower' },
      { n: 3, cap: 'location and climate', alt: 'report page: panamá city climate, with the air temperature for every hour of the year and the sun on each facade direction' },
      { n: 5, cap: 'the tower', alt: 'report page: the twisting 30-floor tower, with the three simulated floors marked in amber' },
      { n: 6, cap: 'glass and facade options', alt: 'report page: a table of six glass types and two facades with overhangs, with U-value, SHGC and glass share' },
      { n: 8, cap: 'a/c electricity by glass', alt: 'report page: a bar chart of a/c electricity for each option, from 113.5 to 59.4 kWh per m² a year' },
      { n: 9, cap: 'where the cooling comes from', alt: 'report page: a stacked bar of the heat the a/c removes in a year, showing that less than a third comes through the glass' },
      { n: 11, cap: 'when the overhangs save', alt: 'report page: a heatmap of the hourly cooling the overhangs save, largest on dry-season afternoons' },
      // page 12 is fixed in the PDF (−17.5%, 23 dec) but stays out: the viewer is a preview, the rest goes by email (jose, 2026-12-23)
      // { n: 12, cap: 'less glass, then the overhang', alt: 'report page: a/c electricity against shade depth for a full glass wall and a 40% window band, with clear and selective glass: less glass does most of the work and the overhang finishes it' },
      { n: 13, cap: 'the desk by the glass', alt: 'report page: curves of the working hours too warm at a desk, by distance from the glass, for four options' },
    ],
    title: 'glass and facade options on a 30-floor office tower: sample report · entrópica',
    description: 'six glass types and a facade with overhangs on a 30-floor office tower in panamá city: the facade cuts the a/c by 16.9%, better glass alone by 6.5% at best. a sample energy simulation study by entrópica.',
    h1: 'on a glass office tower, the facade decides and the glass follows.',
    lede: '40% glass with 1 m overhangs and selective glass, against the tower as built: a glass box with double reflective glass. a sample study on an existing 30-floor tower in panamá city, hot and humid all year.',
    stats: [
      { v: '−16.9%', k: 'a/c electricity', d: '71.4 to 59.4 kWh/m² a year (22.6 to 18.8 kBtu/ft²)' },
      { v: '−319 kW', k: 'chiller, whole tower (91 RT)', d: '1,860 kW instead of 2,180 kW as built' },
      { v: '2.2%', k: 'working hours too warm at a desk 1 m from the glass', d: '29.4% in the tower as built' },
    ],
    question: 'can any glass rescue an all-glass office tower in a hot, humid climate?',
    compared: 'the tower as built (double reflective glass) against single clear, single tinted, double selective, triple selective and electrochromic glass, and a facade with 40% glass and 1 m (3.3 ft) overhangs.',
    findings: [
      'better glass alone, on the same glass box, cuts the a/c by 6.5% at best (electrochromic).',
      'the facade with overhangs and selective glass cuts it by 16.9% against the tower as built, and by 11.1% against the best glass box.',
      'less than a third of the cooling comes through the glass. people, computers, lights and humid outdoor air make the rest.',
      'less glass does most of the work: selective glass in a 40% band cuts the a/c by 17.5% before any shade; a 1 m overhang adds 7.2% more.',
      'at a desk 1 m from the glass, better glass does win: too warm 29.4% of working hours as built, 17.5% with electrochromic, 2.2% with overhangs and selective glass.',
    ],
    method: 'energyplus 24.2 through honeybee-energy, ladybug tools and pythermalcomfort. three typical floors stand for 30. a/c at 24 °C (75 °F), weekdays 7:00–19:00, COP 3.2. weather: panamá city, one typical year (TMYx).',
    limits: 'a simulation of the existing tower, made in 2026. no measurements on site. typical center-of-glass values by type: no products, no frames. an independent study, not commissioned by the owner or by any manufacturer.',
  },
  {
    // the sample ASHRAE 90.1 appendix G model (strategy, 28 dec: 'a third sample
    // report, appendix G'). numbers and wording: facts.md, 'sample appendix G model'
    // (approved; v5 numbers, 29 dec: a baseline correction, never a better design). always 'sample · own study'. never certified, approved,
    // compliant or LEED-reviewed. not a project card, not a lab note.
    // source: C:\Entropica\056-AppendixG-sample\report\ (13 pages). page 9 (energy cost),
    // 4, 5, 11 and the close stay in the PDF.
    key: 'appendixg',
    slug: 'appendix-g-office-tower',
    tab: 'office tower',
    sub: 'ASHRAE 90.1 appendix G',
    note: 'sample · own study. a sample ASHRAE 90.1-2019 appendix G model: a generic 15-floor office tower in panamá, PCI 0.565 against a target of 0.626, with its PRM forms, mandatory-provisions checklist and model files.',
    href: '/en/ashrae-90-1-appendix-g-sample/',
    dir: '/reports/appendix-g-tower',
    total: 13, size: '0.4',
    date: '2026-12-28',
    more: 'the climate, the building, the energy cost and the PCI, and what the tools did and what was set by hand. the PRM forms, the checklist and the model files on request.',
    pages: [
      { n: 1, cap: 'the cover', alt: 'sample report cover: a sample ASHRAE 90.1-2019 appendix G model of a 15-floor office tower, PCI 0.565 against a target of 0.626' },
      { n: 2, cap: 'the answer', alt: 'report page: the proposed design meets the target with a margin of 9.8%: PCI 0.565, energy cost −43.5% against the baseline building, EUI 76.9 kWh per m² a year, 50.2 unmet load hours' },
      { n: 3, cap: 'what appendix G asks', alt: 'report page: the proposed design against the baseline building built with the rules of table G3.1, and how the performance cost index is worked out' },
      { n: 6, cap: 'inputs: envelope and lighting', alt: 'report page: a table of walls, roof, glass and lighting power in the proposed design and the baseline building' },
      { n: 7, cap: 'inputs: HVAC and plant', alt: 'report page: a table of the air system, chillers, pumps and controls in the proposed design and the baseline building (system 8)' },
      { n: 8, cap: 'where the energy goes', alt: 'report page: a bar chart of the energy by end use, 1,120.6 against 1,985.0 MWh a year; lighting, chillers, pumps and fans make the difference' },
      { n: 10, cap: 'three measures, then the corrections', alt: 'report page: the first design missed the target at PCI 0.639; LED lighting, full-depth daylight dimming and variable primary chilled-water flow took it under, two reviews tightened the inputs and the baseline, and a second baseline chiller (ASHRAE interpretation IC 90.1-2019-3) brought it to 0.565 against 0.626' },
      { n: 12, cap: 'method and limits', alt: 'report page: the status (a sample, not reviewed by a rating authority and not submitted), what is not included, and the model simplifications' },
    ],
  },
];

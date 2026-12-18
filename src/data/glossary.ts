// the terms in our studies, in plain words (jose, 2026-12-09). one source for
// the tooltips on the home page and the summary pages, and the "terms" section
// of /en/faq/ (with DefinedTermSet structured data).
//
// `match` is what the text says; the first match on a page gets a tooltip.
// keep each definition to one or two sentences a client can repeat. every
// term lists its sources; they show under it on /en/faq/#terms. a standard we
// can't link (paywalled) is named without a url.

export interface Source { label: string; url?: string }
export interface Term { term: string; name: string; match: RegExp; def: string; sources: Source[] }

export const glossary: Term[] = [
  { term: 'kWh/m² a year', name: 'energy use per square meter', match: /kWh\/m² a year/, def: 'energy per square meter of floor in one year. it lets buildings of different sizes be compared.', sources: [{ label: 'ENERGY STAR: what is energy use intensity (EUI)', url: 'https://www.energystar.gov/buildings/benchmark/understand-metrics/what-eui' }] },
  { term: 'COP', name: 'coefficient of performance', match: /\bCOP\b/, def: 'how much heat the a/c removes for each unit of electricity it uses. at COP 3.2, 1 kWh of electricity removes 3.2 kWh of heat.', sources: [{ label: 'energyplus input output reference: chiller reference COP', url: 'https://bigladdersoftware.com/epx/docs/9-5/input-output-reference/group-plant-equipment.html' }] },
  { term: 'RT', name: 'ton of refrigeration', match: /\bchiller\b/, def: 'chillers are sized in tons of refrigeration (RT). 1 RT is 3.517 kW of cooling.', sources: [{ label: 'ton of refrigeration: 12,000 Btu/h = 3.517 kW', url: 'https://en.wikipedia.org/wiki/Ton_of_refrigeration' }] },
  { term: 'U-value', name: 'thermal transmittance', match: /\bU-value\b/, def: 'how much heat passes through a material, per m² and per degree of difference between inside and outside, in W/m²K. lower insulates better.', sources: [{ label: 'U.S. DOE: fenestration, key terms', url: 'https://bsesc.energy.gov/sites/default/files/Fenestration%20-%20Define%20Key%20Terms_0.pdf' }, { label: 'NFRC energy performance label', url: 'https://nfrc.org/energy-performance-label/' }] },
  { term: 'SHGC', name: 'solar heat gain coefficient', match: /\bSHGC\b/, def: 'the share of the sun’s heat that gets through the glass, from 0 to 1. lower lets in less heat.', sources: [{ label: 'U.S. DOE: fenestration, key terms', url: 'https://bsesc.energy.gov/sites/default/files/Fenestration%20-%20Define%20Key%20Terms_0.pdf' }, { label: 'NFRC energy performance label', url: 'https://nfrc.org/energy-performance-label/' }] },
  { term: 'selective glass', name: 'spectrally selective glass', match: /\bselective glass\b/, def: 'low-e glass that lets in most of the daylight but blocks much of the sun’s heat.', sources: [{ label: 'lawrence berkeley national laboratory: spectrally selective glazings', url: 'https://eta-publications.lbl.gov/publications/spectrally-selective-glazings' }] },
  { term: 'electrochromic glass', name: 'electrochromic glass', match: /\belectrochromic\b/, def: 'glass that tints on demand, with a small voltage, to cut the sun when it is strongest.', sources: [{ label: 'U.S. DOE building technologies office: electrochromic windows report (2023)', url: 'https://www.energy.gov/sites/default/files/2023-12/bto-electrochromic-window-report-121123.pdf' }] },
  { term: 'PMV', name: 'predicted mean vote', match: /\bPMV\b/, def: 'how warm or cool most people feel indoors (ASHRAE 55), from −3 (cold) to +3 (hot). between −0.5 and +0.5 counts as comfortable.', sources: [{ label: 'ASHRAE standard 55: thermal environmental conditions for human occupancy' }, { label: 'CBE thermal comfort tool (ASHRAE 55), UC berkeley', url: 'https://comfort.cbe.berkeley.edu/' }] },
  { term: 'UTCI', name: 'universal thermal climate index', match: /\bUTCI\b/, def: 'how hot it feels outdoors, in °C, from air temperature, sun, wind and humidity. 32 °C or more is strong heat stress.', sources: [{ label: 'bröde et al. (2012): deriving the operational procedure for the UTCI, international journal of biometeorology', url: 'https://doi.org/10.1007/s00484-011-0454-1' }, { label: 'copernicus: european state of the climate 2024, thermal stress', url: 'https://climate.copernicus.eu/esotc/2024/thermal-stress' }] },
  { term: 'sDA', name: 'spatial daylight autonomy', match: /\bsDA\b/, def: 'the share of a floor that gets at least 300 lux of daylight for at least half of the occupied hours. LEED uses it.', sources: [{ label: 'IES LM-83: spatial daylight autonomy (sDA) and annual sunlight exposure (ASE)' }, { label: 'LEED v4 and v4.1: daylight credit' }] },
  { term: 'ASE', name: 'annual sunlight exposure', match: /\bASE\b/, def: 'the share of a floor that gets more than 1,000 lux of direct sun for more than 250 hours a year: a sign of glare and heat. LEED uses it.', sources: [{ label: 'IES LM-83: spatial daylight autonomy (sDA) and annual sunlight exposure (ASE)' }, { label: 'LEED v4 and v4.1: daylight credit' }] },
  { term: 'CFD', name: 'computational fluid dynamics', match: /\bCFD\b/, def: 'a simulation of how air moves around and through a building.', sources: [{ label: 'openfoam: the CFD software we use', url: 'https://www.openfoam.com/' }] },
  { term: 'TMYx', name: 'typical meteorological year', match: /\bTMYx\b/, def: 'one year of hourly weather built from many real years, so the results show a normal year, not a hot or a cool one.', sources: [{ label: 'climate.onebuilding.org: climate data sources (TMYx)', url: 'https://climate.onebuilding.org/sources' }] },
  { term: 'ASHRAE 90.1 Appendix G', name: 'performance rating method', match: /ASHRAE 90\.1 Appendix G/, def: 'the method LEED uses to compare the energy cost of a design with a baseline building of the same shape.', sources: [{ label: 'ASHRAE standard 90.1: normative appendix G, performance rating method' }, { label: 'U.S. DOE building energy codes program: performance-based compliance', url: 'https://www.energycodes.gov/technical-assistance/software-tools/performance-based-compliance' }] },
];

const esc = (s: string) => s.replace(/&/g, '&amp;').replace(/"/g, '&quot;').replace(/</g, '&lt;');

// wraps the first match of each term in `html` with a tooltip, once per page:
// pass the same `seen` set for every call on that page. `html` may already
// hold markup; matches inside tags are not touched (terms never appear there).
let n = 0;
export function withTerms(html: string, seen: Set<string>): string {
  for (const t of glossary) {
    if (seen.has(t.term)) continue;
    const m = html.match(t.match);
    if (!m || m.index === undefined) continue;
    // skip a match inside a tag
    const before = html.slice(0, m.index);
    if (before.lastIndexOf('<') > before.lastIndexOf('>')) continue;
    seen.add(t.term);
    const id = `term-${++n}`;
    html = `${before}<span class="term" tabindex="0" aria-describedby="${id}">${m[0]}<span class="term-tip" role="tooltip" id="${id}"><b>${esc(t.name)}.</b> ${esc(t.def)}</span></span>${html.slice(m.index + m[0].length)}`;
  }
  return html;
}

// the terms in our studies, in plain words (jose, 2026-12-09). one source for
// the tooltips on the home page and the summary pages, and the "terms" section
// of /en/faq/ (with DefinedTermSet structured data).
//
// `match` is what the text says; the first match on a page gets a tooltip.
// keep each definition to one or two sentences a client can repeat.

export interface Term { term: string; name: string; match: RegExp; def: string }

export const glossary: Term[] = [
  { term: 'kWh/m² a year', name: 'energy use per square meter', match: /kWh\/m² a year/, def: 'energy per square meter of floor in one year. it lets buildings of different sizes be compared.' },
  { term: 'COP', name: 'coefficient of performance', match: /\bCOP\b/, def: 'how much heat the a/c removes for each unit of electricity it uses. at COP 3.2, 1 kWh of electricity removes 3.2 kWh of heat.' },
  { term: 'ton', name: 'ton of refrigeration', match: /\bchiller\b/, def: 'chillers are sized in tons of refrigeration. one ton is 3.517 kW of cooling.' },
  { term: 'U-value', name: 'thermal transmittance', match: /\bU-value\b/, def: 'how much heat passes through a material, per m² and per degree of difference between inside and outside, in W/m²K. lower insulates better.' },
  { term: 'SHGC', name: 'solar heat gain coefficient', match: /\bSHGC\b/, def: 'the share of the sun’s heat that gets through the glass, from 0 to 1. lower lets in less heat.' },
  { term: 'selective glass', name: 'spectrally selective glass', match: /\bselective glass\b/, def: 'low-e glass that lets in most of the daylight but blocks much of the sun’s heat.' },
  { term: 'electrochromic glass', name: 'electrochromic glass', match: /\belectrochromic\b/, def: 'glass that tints on demand, with a small voltage, to cut the sun when it is strongest.' },
  { term: 'PMV', name: 'predicted mean vote', match: /\bPMV\b/, def: 'how warm or cool most people feel indoors (ASHRAE 55), from −3 (cold) to +3 (hot). between −0.5 and +0.5 counts as comfortable.' },
  { term: 'UTCI', name: 'universal thermal climate index', match: /\bUTCI\b/, def: 'how hot it feels outdoors, in °C, from air temperature, sun, wind and humidity. 32 °C or more is strong heat stress.' },
  { term: 'sDA', name: 'spatial daylight autonomy', match: /\bsDA\b/, def: 'the share of a floor that gets at least 300 lux of daylight for at least half of the occupied hours. LEED uses it.' },
  { term: 'ASE', name: 'annual sunlight exposure', match: /\bASE\b/, def: 'the share of a floor that gets more than 1,000 lux of direct sun for more than 250 hours a year: a sign of glare and heat. LEED uses it.' },
  { term: 'CFD', name: 'computational fluid dynamics', match: /\bCFD\b/, def: 'a simulation of how air moves around and through a building.' },
  { term: 'TMYx', name: 'typical meteorological year', match: /\bTMYx\b/, def: 'one year of hourly weather built from many real years, so the results show a normal year, not a hot or a cool one.' },
  { term: 'ASHRAE 90.1 Appendix G', name: 'performance rating method', match: /ASHRAE 90\.1 Appendix G/, def: 'the method LEED uses to compare the energy cost of a design with a baseline building of the same shape.' },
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

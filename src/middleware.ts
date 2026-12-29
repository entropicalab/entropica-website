// acronyms keep their capitals everywhere (jose, 2026-12-21).
// the site is lowercase by default (entropica.css) and most copy is authored
// lowercase, so 'pv' or 'utci' would show as written. this pass runs on every
// html page (at build and in dev), finds the acronyms in the visible text and
// writes them in their own form inside span.caps-in (text-transform: none).
// it never touches tags, attributes, scripts, styles, svg, <title> or code.
import { defineMiddleware } from 'astro:middleware';

// canonical forms. matched as whole words, any case.
const FORMS = [
  'PV', 'UK', 'USA', 'USD', 'sDA', 'ASE', 'UDI', 'UTCI', 'PMV', 'HVAC', 'CFD', 'IWEC', 'TMYx', 'TMY3', 'TMY',
  'EPW', 'SHGC', 'VLT', 'WWR', 'EUI', 'UV', 'RT', 'COP', 'kWh/m²·yr', 'kWh/m²', 'W/m²', 'MWh', 'kWh', 'GWh', 'kW', 'MW', 'kWp', 'MBtu', 'dB', 'LEED', 'ASHRAE', 'NDA', 'PDF', 'SoBA',
  'NNE', 'ENE', 'ESE', 'SSE', 'SSW', 'WSW', 'WNW', 'NNW', 'Part L',
  // the appendix G sample (strategy, 2026-12-28)
  'appendix G', 'PCI', 'PRM',
  // okinawa (2026-12-29)
  'LEDs', 'LED', 'PAR', 'JGMY',
  // from the graphs assistant's text rule (answers 261221, 15; jose, 2026-12-21)
  'MRT', 'ACH50', 'ACH', 'MVHR', 'ICF', 'BS EN', 'DHW', 'ERV', 'ASHP',
];
const byLower = new Map(FORMS.map((f) => [f.toLowerCase(), f]));
const words = [...FORMS].sort((a, b) => b.length - a.length).map((f) => f.replace(' ', '\\s+'));
const RE = new RegExp(`(?<![\\w/.-])(${words.join('|')})(?![\\w/-])`, 'gi');

// a number and its unit never break apart: the plain space between them
// becomes a non-breaking space (brand book 2026.2, numbers; jose, 2026-12-21).
// percent takes no space at all, so it is not in this list.
const UNIT_SPACE = /(\d) (?=(?:°C|°F|kWh\/m²|kWh|MWh|GWh|kWp|kW|MW|W\/m²|kBtu\/ft²|kBtu|MBtu|lx|dB|RT|m²|ft²|m\/s|mph|mm|cm|km|m|ft|h|in(?=\)))(?![\w/]))/g;

const SKIP = /^<(script|style|svg|title|textarea|code|pre)\b/i;
const TOKEN = /(<script\b[\s\S]*?<\/script>|<style\b[\s\S]*?<\/style>|<svg\b[\s\S]*?<\/svg>|<title\b[\s\S]*?<\/title>|<textarea\b[\s\S]*?<\/textarea>|<pre\b[\s\S]*?<\/pre>|<code\b[\s\S]*?<\/code>|<!--[\s\S]*?-->|<[^>]+>)/i;

// plain capitals (no span) for text that css never lowercases: alt text,
// meta descriptions and the json-ld descriptions that search engines show.
const plain = (s: string) => s.replace(RE, (m) => byLower.get(m.toLowerCase().replace(/\s+/g, ' ')) ?? m);
const ATTR = /(\salt="|<meta\s[^>]*?(?:name|property)="(?:description|og:description|twitter:description|og:image:alt|twitter:image:alt)"[^>]*?\scontent=")([^"]*)/gi;
const LD = /(<script type="application\/ld\+json">)([\s\S]*?)(<\/script>)/gi;

export function capsHtml(html: string): string {
  html = html
    .replace(ATTR, (_m, a, v) => a + plain(v))
    .replace(LD, (_m, a, body, c) => a + body.replace(/("(?:description|caption|abstract)":")((?:[^"\\]|\\.)*)/g, (_x: string, k: string, v: string) => k + plain(v)) + c);
  const parts = html.split(TOKEN);
  let inCaps = 0;
  for (let i = 0; i < parts.length; i++) {
    const p = parts[i];
    if (!p) continue;
    if (p[0] === '<') {
      if (/^<span\b[^>]*class="[^"]*\bcaps-in\b/.test(p)) inCaps++;
      else if (inCaps && /^<\/span>/.test(p)) inCaps--;
      continue;
    }
    if (SKIP.test(p)) continue;
    if (inCaps) { parts[i] = p.replace(UNIT_SPACE, '$1\u00a0'); continue; }
    parts[i] = p.replace(UNIT_SPACE, '$1\u00a0').replace(RE, (m) => `<span class="caps-in">${byLower.get(m.toLowerCase().replace(/\s+/g, ' ')) ?? m}</span>`);
  }
  return parts.join('');
}

export const onRequest = defineMiddleware(async (_ctx, next) => {
  const res = await next();
  if (!(res.headers.get('content-type') ?? '').includes('text/html')) return res;
  const html = await res.text();
  return new Response(capsHtml(html), { status: res.status, statusText: res.statusText, headers: res.headers });
});

"""
build the projects-collection `study` entries from claudia's sim-poster web
exports (posters/web/<slug>_manifest.json), so no page text is retyped.

usage:  python -X utf8 tools/studies_from_manifest.py            (all pages)
        python -X utf8 tools/studies_from_manifest.py casa-castillo

for each page it:
- copies the .webp graphics into public/projects/<site slug>/ (never the
  .png: no download links on the site, jose 2026-11-11) and deletes the old
  graphics listed in `old` (handoff 261220)
- writes story (the h1 story title), lede (intro), description, eyebrow (tag),
  key numbers, panels, method and credits from the manifest
- keeps the interactive layer of the old panel with the same number
  (cc_06 <- casa-castillo_06_*), except hotspots that come with the export
  (<image>_hotspots.json, px of the png), which are converted to % here
- applies the site rules the exports break: tons -> RT, no space before %,
  no competition placement, no glass supplier name

site slugs and urls stay as they are (/en/projects/<slug>/), whatever the
export calls them.
"""
import json, re, shutil, sys
from pathlib import Path
import yaml

ROOT = Path(__file__).resolve().parents[1]
CONTENT = ROOT / 'src/content/projects/en'
PUBLIC = ROOT / 'public/projects'
E = Path('C:/Entropica')

PAGES = {
    # site slug: (export folder, manifest stem, metric key-number index, extra)
    # the redrawn isometric (cc_03) is the same drawing, scaled 0.896 and moved:
    # old hotspots refit from the extent of the coloured surfaces, old -> new (% of the image)
    'casa-castillo': (E / '00-Inactivos/006-CasaCastilloPAN/posters/web', 'casa-castillo-roof-parasol', 4,
                      {'remap': {3: ((16.30, 27.95, 83.84, 81.23), (19.81, 27.73, 80.32, 75.45))}}),
    'manzil-basit': (E / '00-Inactivos/003-MeryBeyUAE/posters/web', 'manzil-basit', 0, {}),
    'private-bank-offices': (E / '00-Inactivos/016-GlobalChitre/posters/web', 'oficinas-privadas-de-banca', 1, {}),
    'new-chautauqua-institute': (E / '00-Inactivos/016-NCI-Singapore-UPenn2017/posters/web', 'new-chautauqua-institute', None, {}),
    # l12: the front / back views (00, 00b) are already the house lens on the page
    'l12-ocean-reef': (E / '00-Inactivos/034-CasaValencia/posters/web', 'l12-ocean-reef', 0, {'skip': {'00', '00b'}}),
    'coral-palms-house': (E / '037-CoralPalmsHouse/posters/web', 'coral-palms-house', 0,
                          {'new': {'typology': 'residential', 'order': 15}}),
    '845-boylston': (E / '00-Inactivos/026-Brookline/posters/web', '845-boylston', 0,
                     {'new': {'typology': 'residential', 'order': 16}}),
    'oak-road': (E / '00-Inactivos/028-OakRoad/posters/web', 'oak-road', 1,
                 {'new': {'typology': 'residential', 'order': 17}}),
    'saltwood-house': (E / '00-Inactivos/013-MBrownSaltwoodHouse/posters/web', 'saltwood-house', 0,
                       {'new': {'typology': 'residential', 'order': 18}}),
    'nairobi-office-tower': (E / '00-Inactivos/027-Kenya/posters/web', 'nairobi-office-tower', 0,
                             {'new': {'typology': 'commercial', 'order': 19}}),
    # a case study, not a paid project: served under resources (jose, 2026-12-20)
    'the-glass-box-trap': (E / '00-Inactivos/047-ElTornillo/posters/web', 'the-glass-box-trap', 0,
                           {'new': {'typology': 'commercial', 'order': 0}, 'set': {'kind': 'own study', 'report': 'tower'}}),
    # off the site 2026-12-23 (it was the tower sample report in full); back in projects 2026-12-24 as a prompt for the report:
    # the first panel and the method, then the report preview and its email form (jose). 'report' in the md does that
    # a lab note with a study: a generic block, not a real building (strategy, 24 dec). /en/blog/balconies-or-glass/
    'balconies-or-glass': (E / '054-BalconiesGlass/posters/web', 'balconies-or-glass', 0,
                           {'new': {'typology': 'residential', 'order': 0}, 'resource': True,
                            'set': {'kind': 'own study', 'cardImage': '/projects/balconies-or-glass/261223_balconies-or-glass_options_v01.webp'}}),
    'tide-mill-housing': (E / '00-Inactivos/014-TideMill/posters/web', 'tide-mill-housing', 0,
                          {'new': {'typology': 'residential', 'order': 20}}),
    # coming soon until 2026-12-21; their placeholder pages keep the detail photo and order
    'blue-tide': (E / '00-Inactivos/041BTP_BlueTide/posters/web', 'blue-tide', 1, {}),
    'los-oliu': (E / '00-Inactivos/008-LOL/posters/web', 'los-oliu', 3, {}),
    # an architecture page that gets a study (handoff 261221): its own lede, brief,
    # approach and location stay (the eyebrow is the study tag, as on the other studies); the metric is the one jose chose
    'l34': (E / '015-RAD/posters/web', 'l34', None,
            {'keep': ('lede', 'location', 'brief', 'approach'),
             'metric': {'value': '90', 'unit': '%', 'label': 'of daytime hours with useful daylight in the sea living room',
                        'note': 'simulated in 2026, with the veranda as drawn.'}}),
    # handoff 261221. never the street, the suburb or the clients: the folder name holds the street
    'melbourne-house': (E / '00-Inactivos/030-AlisonVictoria/posters/web', 'melbourne-house', 3,
                        {'new': {'typology': 'residential', 'order': 23},
                         'set': {'heroImage': '/projects/melbourne-house/261221_melbourne-house_winter_v01.webp'}}),
    # handoff 261221 (lotus hall simulation study): the 2026 rerun. name only SoBA; no client, no person
    # (the folder name holds a person's name). brief, approach, award, hero and gallery stay
    'lotus-hall': (E / '00-Inactivos/011-RWangKunshan/posters/web', 'lotus-hall', None,
                   {'keep': ('lede', 'location', 'brief', 'approach'),
                    'metric': {'value': '24', 'unit': '%', 'label': 'less heat to remove in summer, 1% less to add in winter',
                               'note': 'simulated, 2026 rerun: leaf roof and chosen materials against a hall with no leaf roof and base materials. design by SoBA (soft build architecture).'}}),
    # handoff 261222 (las vaquitas offices study): the architecture page keeps its lede, brief, approach and the
    # strategies (strategy's lines of 23 dec). never the client
    'las-vaquitas-offices': (E / '00-Inactivos/075-LasVaquitas/posters/web', 'las-vaquitas-offices', 0,
                             {'keep': ('lede', 'location', 'brief', 'approach')}),
    # handoff 261222 (santa maría office plaza study): energy only, no money; never the developer (the folder holds its initials).
    # card: −9% a/c, green glass made double (strategy, 23 dec). rows 62, 63, 108 to 110 open until jose sees the page
    'santa-maria-office-plaza': (E / '00-Inactivos/024-GRStMaria/posters/web', 'santa-maria-office-plaza', 1,
                                 {'new': {'typology': 'commercial', 'order': 24}}),
}

NBSP = '\u00a0'


def as_list(v):
    # a manifest may give the method as one string: one item per sentence (l12, 2026-12-21)
    if isinstance(v, str):
        return [x.strip().rstrip('.') + '.' for x in re.split(r'(?<=\.)\s+', v) if x.strip()]
    return v


def fix(s):
    if not isinstance(s, str):
        return s
    s = re.sub(r'(\d)\s+%', r'\1%', s)                        # "−46 %" -> "−46%"
    s = re.sub(r'([Nn])eighbour', r'\1eighbor', s)            # us spelling, site-wide (jose, 2026-12-21)
    s = re.sub(r'(\d[\d.,]*)-ton\b', r'\1 RT', s)            # "1.7-ton a/c"
    s = re.sub(r'(\d[\d.,]*)\s*tons?\b', r'\1 RT', s)         # "91 tons" -> "91 RT"
    s = s.replace('per ton,', 'per RT,').replace('per ton ', 'per RT ')
    s = re.sub(r',?\s*2nd place', '', s)                      # placements are private
    s = s.replace('the glass supplier, profil 2000 / metra, proposed', 'the glass supplier proposed')
    s = s.replace('oficinas privadas de banca', 'private bank offices')   # the site is in english
    for bad in ('profil 2000', 'metra', 'merybey', 'valencia', 'tornillo', 'saint-gobain', 'gobain'):
        assert bad not in s.lower(), (bad, s)
    return s


CONT = ('on ', 'of ', 'in ', 'from ', 'to ', 'for ', 'with ', 'at ', 'as ', 'than ', 'over ', 'under ', 'by ',
        'between ', 'inside ', 'outside ', 'during ', 'per ', 'when ', 'where ', 'each ',
        'every ', 'against ', 'comes ', 'meets ', 'given ', 'stays ', 'stay ')

# words that are units; anything else after the number goes to the label
UNITS = {'points', 'kWh/m²·yr', 'h', '°C', '°F', 'kW', 'kWh', 'kWp', 'MWh', 'lx', 'm', 'm²', 'kWh/m²', 'W/m²', 'dB', 'pts', 'RT', 'm/s', 'mm', 'cm'}


def unit_split(u):
    """'h of sun a day' -> ('h', 'of sun a day'); 'louvers per floor' -> ('', 'louvers per floor')"""
    for g in ('%', '×'):
        if u.startswith(g):
            return g, u[1:].strip()
    if u.startswith('°') and not u.startswith(('°C', '°F')):
        return '°', u[1:].strip()
    m = re.match(r'^(\S+ \([^)]*\))\s*(.*)$', u)        # "m (200 ft)" keeps its bracket
    if m and m.group(1).split(' ')[0] in UNITS:
        return m.group(1), m.group(2)
    unit, _, rest = u.partition(' ')
    return (unit, rest.strip()) if unit in UNITS else ('', u)


def split_value(v, u):
    """manifest (value, unit-ish) -> (value with its unit, leftover words)"""
    v, u = fix(v.strip()), fix(u.strip())
    unit, rest = unit_split(u) if u else ('', '')
    if unit in ('%', '×', '°'):
        return v + unit, rest
    return (f'{v}{NBSP}{unit}' if unit else v), rest


def key_numbers(meta):
    out = []
    for kn in meta['key_numbers']:
        if len(kn) == 2:
            value, label = fix(kn[0]).replace(' ×', '×'), fix(kn[1])
        else:
            value, rest = split_value(kn[0], kn[1])
            meaning = fix(kn[2])
            if rest and meaning:
                label = f'{rest} {meaning}' if meaning.startswith(CONT) else f'{rest}: {meaning}'
            else:
                label = rest or meaning
        out.append({'value': value, 'label': label})
    return out


def panel_numbers(p):
    rows = p.get('numbers') or p.get('bullets') or []
    out = []
    for r in rows:
        if isinstance(r, dict):
            out.append({k: fix(v) for k, v in r.items()})
            continue
        if isinstance(r, str):                     # l12: "−46% heat through the glass"
            m = re.match(r'^([−+]?[\d.,]+(?:\s*(?:→|–| to )\s*[−+]?[\d.,]+)?)\s?([%×])?\s*(.*)$', fix(r))
            if not m:
                out.append({'value': '', 'label': fix(r)})
                continue
            v, g, rest = m.group(1), m.group(2) or '', m.group(3)
            if g:
                out.append({'value': v + g, 'label': rest})
                continue
            unit, lab = unit_split(rest)
            out.append({'value': v, 'unit': unit, 'label': lab} if unit else {'value': v, 'label': lab})
            continue
        if len(r) == 2:
            out.append({'value': fix(r[0]).replace(' ×', '×'), 'label': fix(r[1])})
            continue
        v, u, label = fix(r[0]), fix(r[1]), fix(r[2])
        unit, rest = unit_split(u) if u else ('', '')
        lab = (f'{rest} {label}' if label.startswith(CONT) else f'{rest}: {label}') if rest and label else (rest or label)
        if unit in ('%', '×', '°'):
            out.append({'value': v + unit, 'label': lab})
        elif unit:
            out.append({'value': v, 'unit': unit, 'label': lab})
        else:
            out.append({'value': v, 'label': lab})
    return out


def num(pid):
    m = re.search(r'(\d+)[a-z]?$', pid)
    return int(m.group(1)) if m else None


def old_interactives(fm, slug):
    out = {}
    for p in (fm.get('study') or {}).get('panels', []):
        m = re.search(rf'{re.escape(slug)}_(\d+)_', p['image'])
        if m and p.get('interactive'):
            out[int(m.group(1))] = p['interactive']
    return out


# exports named <date>_<slug>_<topic>_vNN carry no panel number, so the
# interactive layer is also kept by topic (jose, 2026-12-30: a rebuild of
# los oliu dropped its hotspots). '261221_los-oliu_pergola_v01.webp' and
# '261228_los-oliu_pergola_v02.webp' share the topic 'los-oliu_pergola'.
def topic(image):
    stem = Path(image).stem
    return re.sub(r'_v\d+$', '', re.sub(r'^\d{6}_', '', stem))


def old_interactives_by_topic(fm):
    return {topic(p['image']): p['interactive'] for p in (fm.get('study') or {}).get('panels', []) if p.get('interactive')}


def hotspots_pct(path, w, h):
    d = json.loads(path.read_text(encoding='utf-8'))
    spots = []
    for s in d['hotspots']:
        poly = [[round(x / w * 100, 2), round(y / h * 100, 2)] for x, y in s['polygon']]
        spots.append({'label': fix(s['label']), 'shapes': [poly], 'body': fix(s['text'])})
    return {'type': 'hotspots', 'spots': spots}


def read_md(path):
    t = path.read_text(encoding='utf-8')
    _, fmt, body = t.split('---', 2)
    return yaml.safe_load(fmt), body


# caption and label corrections jose approved after the export (#tasks/261221 caption questions for jose.md).
# applied on every rebuild until the poster sources carry them.
EDITS = {
    # chiller money stays internal (jose, 22 dec): kW (RT) only on the site
    'the-glass-box-trap': [(' smaller: usd 64,000–109,000 less on day one, before any bill.', ' smaller.'),
                           ("'money: edemet mtd average price 2025 (asep), b/. 0.2167 per kWh. chiller usd 700–1,200 per RT, chiller only. glass prices: estimate ranges, not quotes.'", "''"),
                           # overhang panel: strategy's lines, approved 23 dec (facts.md rows 27 to 31)
                           ("'a shade works on a window, not on a glass wall'", "'less glass does most of the work; the overhang finishes it'"),
                           ("'the impact of shade depth on a/c electricity: lines for a glass wall with single tinted and with selective glass, shade 0 to 1.5 m, and two points for the window band. tinted: 99.3 to 86.4; selective: 77.6 to 70.9; window band clear 70.4, selective 59.4 kWh/m².'",
                            "'the impact of shade depth on a/c electricity: four lines, shade 0 to 1.5 m, for a glass wall with single tinted glass (99.3 to 86.4 kWh/m²) and with selective glass (77.6 to 70.9), and a 40% window band with clear glass (81.9 to 67.5) and with selective glass (64.0 to 58.1).'"),
                           ("'over a glass wall from slab to slab, a 1.5 m shade cuts the a/c by 13%. put the same selective glass in a 40% band under 1 m of shade and the cut is 23%.'",
                            "'on a glass wall, a 1.5 m shade cuts the a/c by 13%; on a window band with clear glass, by 18%. with selective glass, cutting the glass to a 40% band does most of the work (77.6 → 64.0 kWh/m² a year) and a 1 m overhang finishes it (to 59.4).'"),
                           ("'1.5 m shade on a glass wall'", "'less glass (selective, 40% band, no shade)'"),
                           ("'−13%'", "'−17.5%'")],
    'los-oliu': [('and the glass still gets about half of what it got.',
                  'and by 17:00 the glass gets three quarters of what it got.')],
    'coral-palms-house': [("'0%'", "'less than 1%'"),
                          ('the typical house would need almost all of it.',
                           'the typical house would need almost three quarters of it: three times as much.')],
    'lotus-hall': [(' and gave −36% heat to cool. the 2026 rerun', '. the 2026 rerun'),
                   ('status: simulated, for a private client. design by SoBA; energy studies by entrópica.', 'status: simulated in 2026. design by SoBA; energy studies by entrópica.')],
    # facts.md has no row yet for these two (website-strategy handoff 261223, point 5)
    'santa-maria-office-plaza': [(' no cost figures: the 2022 payback is told in words only.', ' energy only: no cost figures.'),
                                 ('(u 5.7, shgc 0.51)', '(U-value 5.7 W/m²K, SHGC 0.51)'), ('(u 5.7, shgc 0.42)', '(U-value 5.7, SHGC 0.42)'),
                                 ('(u 2.8, shgc 0.30)', '(U-value 2.8, SHGC 0.30)'), ('(u 2.8, shgc 0.39)', '(U-value 2.8, SHGC 0.39)'),
                                 ('from 25 to 49 m,', 'from 25 to 49 m (82 to 161 ft),'), ('five parking levels of 5 m.', 'five parking levels of 5 m (16 ft).'),
                                 ('cooling to 24 °C on', 'cooling to 24 °C (75 °F) on')],
    # facts.md rows 102 and 108 (strategy, 23 dec): 72% as drawn is back; the box's 78 is context only, never beside the facades
    'balconies-or-glass': [('-storey', '-story'), ('8 storeys', '8 stories'),  # us spelling
                           ("'balconies or better glass: what cools a panamá apartment'", "'on the a/c, a deep balcony matches good glass'")],  # strategy, 24 dec: the bal_05 headline under the title until Jose words the page headline
    'las-vaquitas-offices': [(' (74 as drawn, 78 in the existing box)', ' (74 as drawn)'), (' (72% as drawn, 66% in the box)', ' (72% as drawn, 66% in the existing box)'),
                             ('the existing box is one floor under the roof;', 'the existing box is one floor under the roof (its a/c electricity, 78 kWh/m² a year, is context only);')],
    '845-boylston': [('in winter they give back little: the loss stays almost the same.',
                      'in winter they give back little: the loss stays almost the same, and the east building loses a little more.')],
}

# every page: no defensive notes (jose, 21 dec). the exports still carry them.
EVERY_PAGE = [
    # US spelling (brand book language rules), for exports written before the 21 dec text rule
    ('colour', 'color'), ('grey', 'gray'), ('centre', 'center'), ('metre', 'meter'), ('modelled', 'modeled'),
    ('modelling', 'modeling'), ('neighbour', 'neighbor'), ('favour', 'favor'),
    (' the clients stay anonymous; the address is not given.', ''),
    (' the client stays anonymous; the towers are not named.', ''),
    (' the clients stay anonymous.', ''), (' the client stays anonymous.', ''),
    (' the owners stay anonymous.', ''), (' the developer stays anonymous.', ''),
    ('status: simulated. nothing was measured.', 'status: simulated, for a private client.'),
    ('status: simulated, design stage. nothing was measured.', 'status: simulated at design stage.'),
    ('status: simulated. sample study by entrópica; the tower is not named and nothing was measured.',
     'status: a sample study, simulated by entrópica.'),
]


def apply_edits(node, edits):
    if isinstance(node, str):
        for a, b in edits:
            node = (b.strip("'") if node == a.strip("'") else node) if a.startswith("'") else node.replace(a, b)
        return node
    if isinstance(node, list):
        # a list item edited down to nothing is dropped (e.g. a method line taken off)
        return [y for y in (apply_edits(x, edits) for x in node) if y != '']
    if isinstance(node, dict):
        return {k: apply_edits(v, edits) for k, v in node.items()}
    return node


def write_md(path, fm, body='\n'):
    y = yaml.dump(fm, allow_unicode=True, sort_keys=False, width=10000, default_flow_style=False)
    path.write_text(f'---\n{y}---{body}', encoding='utf-8')


def build(slug):
    folder, stem, metric_i, extra = PAGES[slug]
    m = json.loads((folder / f'{stem}_manifest.json').read_text(encoding='utf-8'))
    meta = m['meta']
    panels_src = m.get('panels') or m.get('sections')
    md = CONTENT / f'{slug}.md'
    new = 'new' in extra
    if md.exists():
        fm, body = read_md(md)
    else:
        assert new, slug
        fm, body = {}, '\n'
    olds = old_interactives(fm, slug)
    olds_t = old_interactives_by_topic(fm)
    pub = PUBLIC / slug
    pub.mkdir(parents=True, exist_ok=True)

    # remove the old graphics (the handoff's "remove" lists: <slug>_NN_*.webp)
    for f in pub.glob(f'{slug}_[0-9][0-9]_*.webp'):
        f.unlink()

    panels = []
    for p in panels_src:
        if p['id'] in extra.get('skip', set()):
            continue
        webp = p.get('webp') or p['image'].replace('.png', '.webp')
        src = folder / webp if (folder / webp).exists() else folder / 'graphics' / Path(webp).name
        shutil.copy2(src, pub / Path(webp).name)
        panel = {'headline': fix(p['headline']), 'image': f'/projects/{slug}/{Path(webp).name}'}
        n = num(p['id'])
        if p.get('hotspots'):
            panel['interactive'] = hotspots_pct(folder / p['hotspots'], p['width'], p['height'])
        elif topic(webp) in olds_t and n not in olds and not new:
            panel['interactive'] = olds_t[topic(webp)]
        elif n in olds and not new:
            panel['interactive'] = olds[n]
            if n in extra.get('remap', {}):
                (a0, b0, a1, b1), (c0, d0, c1, d1) = extra['remap'][n]
                fx = lambda x: round(c0 + (x - a0) * (c1 - c0) / (a1 - a0), 2)
                fy = lambda y: round(d0 + (y - b0) * (d1 - d0) / (b1 - b0), 2)
                for s in panel['interactive']['spots']:
                    s['shapes'] = [[[fx(x), fy(y)] for x, y in poly] for poly in s['shapes']]
        panel.update({'width': p['width'], 'height': p['height'], 'alt': fix(p['alt']), 'caption': fix(p['caption'])})
        nums = panel_numbers(p)
        if nums:
            panel['numbers'] = nums
        panels.append(panel)

    kns = key_numbers(meta)
    tags = meta.get('tags') or []
    base = {
        'title': fm.get('title') or fix(meta.get('project')),
        'slug': slug,
        'locale': 'en',
        'eyebrow': fix(tags[0]) if tags else fm.get('eyebrow'),
        'story': fix(meta['title']),
        'lede': fix(meta['intro']),
        'description': fix(meta['description']),
        'location': fix(meta.get('location') or fm.get('location')),
        'year': fm.get('year', meta.get('year')),
    }
    if extra.get('resource'):
        base.update({'resource': True, 'date': str(meta.get('date'))})
    if new:
        # a page that exists keeps its order: the grid order is set by hand (jose, 2026-12-21)
        base.update({'typology': extra['new']['typology'], 'featured': False, 'order': fm.get('order', extra['new']['order'])})
    # keep the site-only fields (hero, detail, role, order, metric, ...)
    for k, v in fm.items():
        if k not in base and k not in ('study', 'brief', 'approach'):
            base[k] = v
    for k in extra.get('keep', ()):
        if k in fm:
            base[k] = fm[k]
    if extra.get('metric'):
        base['metric'] = extra['metric']
    base.update(extra.get('set', {}))
    if metric_i is not None:
        kn = kns[metric_i]
        mv = re.match(r'^([−+]?[\d.,]+(?: → [\d.,]+%?)?)\s*(.*)$', kn['value'].replace(NBSP, ' '))
        val, unit = (mv.group(1), mv.group(2)) if mv else (kn['value'], '')
        base['metric'] = {'value': val, 'unit': unit, 'label': kn['label']}  # whole label: the number needs its values (jose, 2026-12-21)
        if fm.get('metric', {}).get('note'):
            base['metric']['note'] = fm['metric']['note']
    base['study'] = {
        'keyNumbers': kns,
        'panels': panels,
        'method': [fix(x) for x in as_list(meta.get('method', []))],
        'credits': fix(meta.get('credits', '')),
    }
    if (fm.get('study') or {}).get('figure'):
        base['study']['figure'] = fm['study']['figure']
    base = apply_edits(base, EVERY_PAGE + EDITS.get(slug, []))  # a quoted old string replaces a whole value only
    write_md(md, base, body)
    print(f'{slug}: {len(panels)} panels, {len(kns)} key numbers, interactive on '
          f'{[i for i, p in enumerate(panels, 1) if "interactive" in p]}')


if __name__ == '__main__':
    for s in (sys.argv[1:] or PAGES):
        build(s)

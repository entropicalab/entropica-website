"""l34 and melbourne house: the data charts made live, from claudia's 2026 reruns.
  l34: 015-RAD/sim_2026 climate.json, r1/r1_summary.json (sun on the sea glass by depth and floor),
       r2/r2_summary.json (daylight), r4/r4_summary.json (the veranda as a room)
  melbourne: tools/charts/melbourne_climate.json (run melbourne_climate_lb.py first) and the zone means
       as printed in the poster (030 posters/src_261221/alv26_panels.py zones(); the zone masks are not saved)
the l34 facade drawing and the melbourne sun-hour plans stay images.
  python tools/charts/l34_melbourne.py   (run from the website folder)"""
import json, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from set_interactive import set_interactive

INK, OTHER, AMBER, BARRO, OCRE = '#1c1c1c', '#8a8a8a', '#fab31e', '#923719', '#fab31e'  # ocre #a56d00 banned (jose, 2026-12-28): amber
S = Path('C:/Entropica/015-RAD/sim_2026')
J = lambda p: json.loads((S / p).read_text(encoding='utf-8'))
MONTHS = ['jan', 'feb', 'mar', 'apr', 'may', 'jun', 'jul', 'aug', 'sep', 'oct', 'nov', 'dec']

# ------------------------------------------------------------------ l34 · the sea face gets the morning sun
C = J('climate.json')
FACES = [('roof', 'roof'), ('sea (ese)', 'sea face (ESE)'), ('street (wnw)', 'street face (WNW)'), ('long side (ssw)', 'long side (SSW)'), ('long side (nne)', 'long side (NNE)')]
set_interactive('l34', 'climate', {
    'type': 'bars', 'decimals': 0, 'yUnit': 'kWh/m²', 'change': False, 'yLabel': 'sun on each face, a year (kWh/m²)',
    'categories': [{'label': lab, **({'note': f"{C['ese_before_noon_pct']:.0f}% of it before noon"} if k == 'sea (ese)' else {})} for k, lab in FACES],
    'bars': [{'label': 'sun a year', 'colors': [AMBER if k == 'sea (ese)' else OTHER for k, _ in FACES], 'values': [C[k] for k, _ in FACES]}],
})

# ------------------------------------------------------------------ l34 · how deep is enough (floor +300)
R1 = J('r1/r1_summary.json'); F = '11.98'   # floor +300: 806 with no veranda, 344 as drawn (the poster's numbers)
DEP = [(0, 'd0'), (0.5, 'd050'), (1.0, 'd100'), (1.5, 'd150'), (2.0, 'd200'), (2.5, 'd250'), (3.0, 'd300'), (3.5, 'd350')]
d0 = R1['d0'][F]
set_interactive('l34', 'depth', {
    'type': 'curves',
    'series': [{'label': 'a straight veranda, with its planter', 'color': INK, 'points': [[x, round(R1[k][F])] for x, k in DEP]}],
    'refs': [{'value': round(R1['as_built'][F]), 'label': f"the veranda as drawn: {R1['as_built'][F]:.0f}"}],
    'ticks': [{'x': x, 'label': f'{x:g} m' if x == 3.5 else f'{x:g}'} for x, _ in DEP],
    'yTicks': [0, 200, 400, 600, 800], 'yUnit': 'kWh/m²', 'xUnit': 'm', 'decimals': 0,
    'yLabel': 'sun on the sea glass of floor +300, a year (kWh/m²)', 'xLabel': 'depth of the veranda',
    'table': {'head': ['veranda depth', 'sun on the glass', 'against no veranda'],
              'rows': [[f'{x:g} m', f'{R1[k][F]:.0f} kWh/m²', '' if x == 0 else f'−{100 * (1 - R1[k][F] / d0):.0f}%'] for x, k in DEP]
                      + [['as drawn', f"{R1['as_built'][F]:.0f} kWh/m²", f"−{100 * (1 - R1['as_built'][F] / d0):.0f}%"]]},
})

# ------------------------------------------------------------------ l34 · the veranda takes the glare, not the useful light
R2 = J('r2/r2_summary.json')
CASES = [('d0', 'no veranda'), ('d100', '1 m'), ('d200', '2 m'), ('as_built', 'veranda as drawn'), ('d300', '3 m')]
set_interactive('l34', 'daylight', {
    'type': 'bars', 'stack': True, 'decimals': 0, 'yUnit': '%', 'yLabel': 'daytime hours in the sea living room, floor +300 (%)',
    'categories': [{'label': lab, 'note': f"median {R2[k]['median_lx']:.0f} lx · sDA {R2[k]['sda_300_50']:.0f}%"} for k, lab in CASES],
    'bars': [{'label': 'too dark (below 100 lx)', 'color': INK, 'values': [round(R2[k]['udi_dark']) for k, _ in CASES]},
             {'label': 'useful (100–2,000 lx)', 'color': AMBER, 'values': [round(R2[k]['udi_useful']) for k, _ in CASES]},
             {'label': 'too bright (over 2,000 lx)', 'color': BARRO, 'values': [round(R2[k]['udi_too_bright']) for k, _ in CASES]}],
})

# ------------------------------------------------------------------ l34 · the veranda as a room
R4 = J('r4/r4_summary.json')
PER = [('morning', 'morning, 7:00–11:00'), ('afternoon', 'afternoon, 14:00–18:00')]
set_interactive('l34', 'veranda', {
    # the plan, beside the bars (graphs assistant's answers 261221, 8)
    'drawing': {'image': '/projects/l34/261221_l34_veranda-plan_v01.webp', 'width': 787, 'height': 1282,
                'alt': 'the impact of the veranda on morning sun: a plan of the +300 veranda, colored by the share of morning hours in the sun.'},
    'type': 'bars', 'decimals': 0, 'yUnit': '%', 'change': False,
    'yLabel': 'hours with strong heat stress or more, a standing person (UTCI 32 °C or more) (%)',
    'categories': [{'label': lab, 'note': f"the veranda floor is in the sun {R4['sunlit_share_' + k]:.0f}% of these hours"} for k, lab in PER],
    'bars': [{'label': 'on an open terrace', 'color': OTHER, 'values': [round(R4[f'open_{k}']['strong_or_more']) for k, _ in PER]},
             {'label': 'on the veranda', 'color': INK, 'values': [round(R4[f'veranda_{k}']['strong_or_more']) for k, _ in PER]}],
})

# ------------------------------------------------------------------ melbourne · the sun is welcome in winter
# claudia's monthly values (answers 261221, 12): the same run as the caption, one decimal
_cm = json.loads(Path('C:/Entropica/00-Inactivos/030-AlisonVictoria/sim_2026/climate_monthly.json').read_text())
M = {'sun': _cm['in_the_sun'], 'shade': _cm['in_the_shade']}
set_interactive('melbourne-house', 'climate', {
    'type': 'curves',
    'series': [{'label': 'in the sun', 'color': OCRE, 'points': [[i, round(v, 1)] for i, v in enumerate(M['sun'])]},
               {'label': 'in the shade', 'color': INK, 'dash': True, 'points': [[i, round(v, 1)] for i, v in enumerate(M['shade'])]}],
    'ticks': [{'x': i, 'label': m} for i, m in enumerate(MONTHS)],
    'yTicks': [0, 25, 50, 75, 100], 'yUnit': '%', 'decimals': 1,
    'yLabel': 'share of 9:00–17:00 hours with no thermal stress (UTCI 9 to 26 °C, 48 to 79 °F), each month (%)', 'xLabel': 'month',
    'table': {'head': [''] + MONTHS, 'rows': [[lab] + [f'{v:.1f}%' for v in M[k]] for k, lab in (('sun', 'in the sun'), ('shade', 'in the shade'))]},
})

# ------------------------------------------------------------------ melbourne · four parts of the lot
# claudia's zone means (answers 261221, 13; sim_2026/zones.json), june to august mean day and 21 december, as the page's caption rounds them
Z = [('street garden', 9.1, 11.2), ('north courtyard', 6.9, 8.2), ('west side', 3.2, 7.6), ('back garden', 2.0, 10.6)]  # 9.13, 6.95, 3.19, 1.99 · 11.18, 8.18, 7.61, 10.64
set_interactive('melbourne-house', 'zones', {
    'type': 'bars', 'decimals': 1, 'yUnit': 'h', 'change': False, 'yLabel': 'hours of direct sun a day, mean over each part of the lot',
    'categories': [{'label': z, **({'note': 'the biggest part of the lot: 102 m² (1,103 ft²)'} if z == 'back garden' else {})} for z, *_ in Z],
    'bars': [{'label': 'winter, june to august, mean day', 'color': OCRE, 'values': [w for _, w, _ in Z]},
             {'label': 'summer, 21 december', 'color': OTHER, 'values': [s for *_, s in Z]}],
})
print('l34: 4 charts, melbourne house: 2 charts set')

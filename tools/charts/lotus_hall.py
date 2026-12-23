"""lotus hall: the interactive charts, built from claudia's 2026 rerun.
the same series as posters/src_261221/lotus26_panels.py; values from sim_2026/results.json.
the roof panel: the leaf roof drawing (graphs assistant, 22 dec) beside live bars of the sun through the glass.
  python tools/charts/lotus_hall.py   (run from the website folder)"""
import json, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from set_interactive import set_interactive

R = json.loads(Path('C:/Entropica/00-Inactivos/011-RWangKunshan/sim_2026/results.json').read_text())
C = R['cases']
SLUG = 'lotus-hall'
INK, OTHER, OTHER_LIGHT = '#1c1c1c', '#8a8a8a', '#c4c4c4'
COOL, HEAT = '#317a89', '#b1483c'   # agua 4 (heat to remove), calor 4 (heat to add), as in the graphics
MONTHS = ['jan', 'feb', 'mar', 'apr', 'may', 'jun', 'jul', 'aug', 'sep', 'oct', 'nov', 'dec']
r1 = lambda v: round(float(v), 1)

# 01 · as much heat to add as to remove: each month, base materials, no leaf roof
b = C['base_noroof']
set_interactive(SLUG, 'climate', {
    'type': 'bars', 'decimals': 1, 'yUnit': 'MWh', 'change': False,
    'yLabel': 'heat to add and heat to remove each month (MWh), base materials, no leaf roof',
    'categories': [{'label': m} for m in MONTHS],
    'bars': [{'label': 'heat to add (heating)', 'color': HEAT, 'values': [r1(v) for v in b['heating_monthly_mwh']]},
             {'label': 'heat to remove (cooling)', 'color': COOL, 'values': [r1(v) for v in b['cooling_monthly_mwh']]}],
})

# 03 · the materials: a year, base against proposed, no leaf roof
a, d = C['base_noroof'], C['design_noroof']
set_interactive(SLUG, 'materials', {
    'type': 'bars', 'decimals': 0, 'yUnit': 'MWh', 'yLabel': 'MWh a year, no leaf roof',
    'categories': [{'label': 'sun through the glass'}, {'label': 'heat to remove (cooling)'}, {'label': 'heat to add (heating)'}],
    'bars': [{'label': 'base materials (2020)', 'color': OTHER, 'values': [round(a['window_solar_mwh']), round(a['cooling_mwh']), round(a['heating_mwh'])]},
             {'label': 'proposed materials', 'color': INK, 'values': [round(d['window_solar_mwh']), round(d['cooling_mwh']), round(d['heating_mwh'])]}],
})

# 04 · both together, month by month: the bare hall against the leaf roof with the proposed materials
z = C['design_roof']
set_interactive(SLUG, 'year', {
    'type': 'bars', 'decimals': 1, 'yUnit': 'MWh', 'change': False,
    'yLabel': 'heat to remove and heat to add each month (MWh)',
    'categories': [{'label': m} for m in MONTHS],
    'bars': [{'label': 'heat to remove, bare hall', 'color': OTHER, 'values': [r1(v) for v in a['cooling_monthly_mwh']]},
             {'label': 'heat to remove, leaf roof + proposed materials', 'color': COOL, 'values': [r1(v) for v in z['cooling_monthly_mwh']]},
             {'label': 'heat to add, bare hall', 'color': OTHER_LIGHT, 'values': [r1(v) for v in a['heating_monthly_mwh']]},
             {'label': 'heat to add, leaf roof + proposed materials', 'color': HEAT, 'values': [r1(v) for v in z['heating_monthly_mwh']]}],
})
print("lotus hall: 4 charts set (the roof: drawing beside bars)")

# 02 · the leaf roof: the sun through all the glass in summer (jun to aug) and winter (dec to feb), bare hall, with and without the roof
# (graphs assistant's README 261222_lotus-hall_roof-drawing: window_solar_monthly_mwh, months 5-7 and 11, 0, 1)
SEASON = {'summer': (5, 6, 7), 'winter': (11, 0, 1)}
sun = {k: {s: sum(C[k]['window_solar_monthly_mwh'][i] for i in m) for s, m in SEASON.items()} for k in ('base_noroof', 'base_roof')}
cut = {s: round(100 * (1 - sun['base_roof'][s] / sun['base_noroof'][s])) for s in SEASON}
assert cut == {'summer': 25, 'winter': 27}  # facts.md, approved (Jose, 22 dec)
set_interactive(SLUG, 'roof', {
    'drawing': {'image': '/projects/lotus-hall/261222_lotus-hall_roof-drawing_v01.webp', 'width': 2160, 'height': 1700,
                'alt': 'the impact of the leaf roof on the sun through the glass: an axon of the 2024 leaf roof over the hall, with height lines every 1 m and the 2020 walls dashed, where the roof reaches past the glass.'},
    'type': 'bars', 'decimals': 0, 'yUnit': 'MWh', 'change': False,
    'yLabel': 'sun through all the glass in three months (MWh), base materials',
    'categories': [{'label': 'summer (jun to aug)', 'note': f"the roof keeps {cut['summer']}% out"},
                   {'label': 'winter (dec to feb)', 'note': f"the roof keeps {cut['winter']}% out"}],
    'bars': [{'label': 'no leaf roof', 'color': OTHER, 'values': [round(sun['base_noroof'][s]) for s in SEASON]},
             {'label': 'leaf roof', 'color': INK, 'values': [round(sun['base_roof'][s]) for s in SEASON]}],
})

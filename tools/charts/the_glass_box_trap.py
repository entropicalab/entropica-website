"""the glass box trap: the interactive charts, built from claudia's 2026 rerun.
the same cases as posters/src_261220/tor26_panels.py; values from sim_2026
(energy_results, comfort_results, climate) and sim_export (hourly cooling, heat sources).
  python tools/charts/the_glass_box_trap.py   (run from the website folder)"""
import csv, json, sys
from pathlib import Path
import numpy as np
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from set_interactive import set_interactive

SRC = Path('C:/Entropica/00-Inactivos/047-ElTornillo')
E = json.loads((SRC / 'sim_2026/energy_results.json').read_text())
C = json.loads((SRC / 'sim_2026/comfort_results.json').read_text())
K = json.loads((SRC / 'sim_2026/climate.json').read_text())
HOURLY = list(csv.DictReader(open(SRC / 'sim_export/tor_cooling_hourly.csv')))
SOURCES = list(csv.DictReader(open(SRC / 'sim_export/tor_heat_sources.csv')))
SLUG = 'the-glass-box-trap'
INK, OTHER, AMBER, BARRO, MAREJADA, LIGHT = '#1c1c1c', '#8a8a8a', '#fab31e', '#923719', '#0a5763', '#c4c4c4'
LAB = {'N0': 'no glass at all', 'G1': 'single clear', 'G2': 'single tinted', 'G3': 'double reflective (as built)', 'G4': 'double selective low-e',
       'G5': 'triple selective', 'G6': 'electrochromic', 'T1': 'designed, clear glass', 'T2': 'designed, selective glass'}
k = lambda c: round(E[c]['kwh_m2'], 1)
RT = lambda c: E[c]['tons'] * 10          # the whole tower, 30 floors
KW = lambda c: RT(c) * 3.517
# the 23 dec rerun moved single clear to 2,995 kW; facts.md row 15 has 2,996 approved (asked of simulations, 23 dec)
PUB_KW = {'G1': 2996}
KWP = lambda c: PUB_KW.get(c, KW(c))

# 01 · no glass rescues the glass box
ROWS = ['G1', 'G2', 'G3', 'G4', 'G5', 'G6', 'T1', 'T2']
SHORT = {'G3': 'double reflective', 'G4': 'double selective', 'G6': 'electro-chromic', 'T1': 'designed, clear', 'T2': 'designed, selective'}
set_interactive(SLUG, 'ladder', {
    'type': 'bars', 'decimals': 1, 'yUnit': 'kWh/m²', 'yLabel': 'a/c electricity (kWh/m² a year)', 'change': False,
    'categories': [{'label': SHORT.get(c, LAB[c]), **({'sub': 'as built'} if c == 'G3' else {})} for c in ROWS],
    'bars': [{'label': 'a/c electricity', 'values': [k(c) for c in ROWS],
              'colors': [AMBER if c == 'T2' else INK if c == 'G3' else OTHER for c in ROWS]}],
    'refs': [{'value': k('N0'), 'label': f"no glass at all: {k('N0')}"}],
})

# 02 · what the a/c removes, by where the heat comes from
PARTS = [('window_solar', 'sun through the glass', AMBER), ('window_other', 'heat through the glass', '#fcd27a'),
         ('outdoor_air', 'humid outdoor air', MAREJADA), ('equipment', 'computers and equipment', OTHER),
         ('people', 'people', '#a9a9a9'), ('lights', 'lights', LIGHT)]
SC = [('G3', 'glass box as built'), ('G6', 'glass box, electro-chromic'), ('T2', 'designed facade')]
src = {(r['case'], r['source']): float(r['kwh_yr_3floors']) / 1000 for r in SOURCES}
set_interactive(SLUG, 'sources', {
    'type': 'bars', 'stack': True, 'decimals': 0, 'yUnit': 'MWh', 'yLabel': 'heat the a/c removes in a year, 3 office floors (MWh)',
    'categories': [{'label': lab} for _, lab in SC],
    'bars': [{'label': nm, 'color': col, 'values': [round(src[(c, key)]) for c, _ in SC]} for key, nm, col in PARTS],
})

# 03 · the chiller pays first: the cooling load of every hour, largest first, down to the last hour with any cooling
CH = [('G1', 'single clear', OTHER, True), ('G3', 'double reflective (as built)', INK, True), ('G6', 'electrochromic', OTHER, False), ('T2', 'designed, selective glass', BARRO, False)]
srt = {c: np.sort(np.array([float(r[f'{c}_cooling_w_m2']) for r in HOURLY]))[::-1] for c, *_ in CH}
last = max(int((srt[c] > 0.5).sum()) for c, *_ in CH)
idx = sorted(set(list(range(0, last, 25)) + [last]))
set_interactive(SLUG, 'chiller', {
    'type': 'curves',
    'series': [{'label': lab, 'color': col, **({'dash': True} if c == 'G3' else {}), 'points': [[i, round(float(srt[c][i]), 1)] for i in idx]}
               for c, lab, col, _ in CH],
    'ticks': [{'x': x, 'label': f'{x:,}'} for x in range(0, last, 1000)] + [{'x': last, 'label': f'{last:,} h'}],
    'yTicks': [0, 50, 100, 150], 'yUnit': 'W/m²', 'xUnit': 'h', 'decimals': 0,
    'yLabel': 'cooling load, every hour of the year, largest first (W/m²)', 'xLabel': 'hours of the year, sorted',
    'table': {'head': ['', 'peak', 'chiller, whole tower', 'hours with cooling'],
              'rows': [[LAB[c], f"{E[c]['peak_w_m2']:.0f} W/m²", f'{KWP(c):,.0f} kW ({RT(c):.0f} RT)', f'{int((srt[c] > 0.5).sum()):,} h'] for c, *_ in CH]},
})

# 04 · a shade works on a window, not on a glass wall
XS = [0, 0.5, 1.0, 1.5]
set_interactive(SLUG, 'shade', {
    'type': 'curves',
    'series': [{'label': 'glass wall, single tinted', 'color': OTHER, 'points': [[x, k(c)] for x, c in zip(XS, ['G2', 'S2_05', 'S2_10', 'S2_15'])]},
               {'label': 'glass wall, selective', 'color': INK, 'points': [[x, k(c)] for x, c in zip(XS, ['G4', 'S4_05', 'S4_10', 'S4_15'])]},
               # the window band was run at 1 m only (published rows): two points, not lines across every depth (strategy, 23 dec).
               # the band at every depth (simulations' csv of 23 dec) waits for facts.md rows 27 to 31
               {'label': 'window band, clear (1 m only)', 'color': AMBER, 'marker': True, 'points': [[1.0, k('T1')]]},
               {'label': 'window band, selective (1 m only)', 'color': MAREJADA, 'marker': True, 'points': [[1.0, k('T2')]]}],
    'ticks': [{'x': x, 'label': f'{x:.1f} m' if x == 1.5 else f'{x:g}'} for x in XS],
    'yTicks': [40, 60, 80, 100], 'yUnit': 'kWh/m²', 'xUnit': 'm', 'decimals': 1,
    'yLabel': 'a/c electricity (kWh/m² a year)', 'xLabel': 'depth of the shade',
    'table': {'head': ['shade depth', 'glass wall, single tinted', 'glass wall, selective'],
              'rows': [[f'{x:g} m', f'{k(a)} kWh/m²', f'{k(b)} kWh/m²'] for x, a, b in zip(XS, ['G2', 'S2_05', 'S2_10', 'S2_15'], ['G4', 'S4_05', 'S4_10', 'S4_15'])]
                      + [['window band, 1 m', f"{k('T1')} kWh/m² (clear)", f"{k('T2')} kWh/m² (selective)"]]},
})

# 05 · the desk by the glass
D = C['G3']['distances']
DK = [('G3', 'double reflective (as built)', INK, True), ('G4', 'double selective low-e', OTHER, False), ('G6', 'electrochromic', OTHER, True), ('T2', 'designed, selective glass', BARRO, False)]
pick = [1, 3, 7, 11]
set_interactive(SLUG, 'desk', {
    'type': 'curves',
    'series': [{'label': lab, 'color': col, **({'dash': True} if dash else {}), 'points': [[d, round(100 * v, 1)] for d, v in zip(D, C[c]['mean_exceed_by_distance'])]}
               for c, lab, col, dash in DK],
    'ticks': [{'x': x, 'label': f'{x} m' if x == 4 else str(x)} for x in (0.25, 1, 2, 3, 4)],
    'yTicks': [0, 20, 40, 60], 'yUnit': '%', 'xUnit': 'm', 'decimals': 0,
    'yLabel': 'working hours too warm at the desk (%)', 'xLabel': 'distance from the glass',
    'table': {'head': [''] + [f'{D[i]:g} m' for i in pick],
              'rows': [[lab] + [f"{100 * C[c]['mean_exceed_by_distance'][i]:.0f}%" for i in pick] for c, lab, *_ in DK]},
})

# 06 · the climate: sun on a wall by the direction it faces
s = K['sun_vertical_kwh_m2']; DIRS = ['n', 'ne', 'e', 'se', 's', 'sw', 'w', 'nw']
# brand sol ramp, in claudia's classes: 600–800, 800–1,000, 1,000–1,200 kWh/m²
cls = lambda v: '#f8d59d' if v < 800 else '#fabf58' if v < 1000 else '#fab31e'
set_interactive(SLUG, 'climate', {
    'type': 'bars', 'decimals': 0, 'yUnit': 'kWh/m²', 'yLabel': 'sun on a wall in a year, by the direction it faces (kWh/m²)', 'change': False,
    'categories': [{'label': d.upper()} for d in DIRS],
    'bars': [{'label': 'sun on the wall', 'values': [round(s[d]) for d in DIRS], 'colors': [cls(s[d]) for d in DIRS]}],
})
print('the glass box trap: 6 charts set')

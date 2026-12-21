"""oak road: the interactive charts, built from claudia's 2026 rerun.
the same series as posters/src/oak_panels.py; values from sim_2026 (panel_data.npz, energy_results.json).
the roof panel stays a drawing.
  python tools/charts/oak_road.py   (run from the website folder)"""
import json, sys
from pathlib import Path
import numpy as np
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from set_interactive import set_interactive

SRC = Path('C:/Entropica/00-Inactivos/028-OakRoad/sim_2026')
Z = np.load(SRC / 'panel_data.npz')
R = json.loads((SRC / 'energy_results.json').read_text())
C = R['cases']
SLUG = 'oak-road'
INK, OTHER, AMBER, MAREJADA = '#1c1c1c', '#8a8a8a', '#fab31e', '#0a5763'
SOL4, CALOR4, CALOR2 = '#fabf58', '#b1483c', '#ea957a'
MONTHS = ['jan', 'feb', 'mar', 'apr', 'may', 'jun', 'jul', 'aug', 'sep', 'oct', 'nov', 'dec']
GEN = C['deep']['pv']['all']['gen']

# 01 · the sun and the heat come in opposite seasons: each month as a share of its own peak month
sun, heat = Z['sun_ssw'], Z['as_built_heat'] / 1000
set_interactive(SLUG, 'climate', {
    'type': 'bars', 'decimals': 0, 'yUnit': '%', 'change': False,
    'yLabel': "each month, as a share of its own biggest month (%)",
    'categories': [{'label': m, 'note': f'sun on the south-south-west slope: {s:.0f} kWh/m² · heat the house needs as built: {h:.1f} MWh'}
                   for m, s, h in zip(MONTHS, sun, heat)],
    'bars': [{'label': f'sun on the south-south-west roof slope (june: {sun.max():.0f} kWh/m²)', 'color': SOL4, 'values': [round(100 * v / sun.max()) for v in sun]},
             {'label': f'heat the house needs as built (january: {heat.max():.1f} MWh)', 'color': CALOR4, 'values': [round(100 * v / heat.max()) for v in heat]}],
})

# 03 · fabric first: electricity a year with a heat pump, against what the whole roof makes
CASES = [('as_built', 'as built'), ('part_l', 'part L refurbishment'), ('deep', 'deep retrofit')]
mwh = lambda v: round(v / 1000, 2)
set_interactive(SLUG, 'fabric', {
    'type': 'bars', 'stack': True, 'decimals': 1, 'yUnit': 'MWh', 'yLabel': 'electricity a year, heat pump (MWh)',
    'categories': [{'label': lab} for _, lab in CASES],
    'bars': [{'label': 'space heating', 'color': CALOR4, 'values': [mwh(C[c]['hp_space']) for c, _ in CASES]},
             {'label': 'hot water', 'color': CALOR2, 'values': [mwh(C[c]['hp_dhw']) for c, _ in CASES]},
             {'label': 'lights and appliances', 'color': OTHER, 'values': [mwh(C[c]['lights'] + C[c]['appliances']) for c, _ in CASES]}],
    'refs': [{'value': round(GEN / 1000, 2), 'label': f'pv on the whole roof makes {GEN / 1000:.1f} MWh a year'}],
})

# 04 · net zero over the year, not in winter: used, made and taken from the grid, each month
use, gen, imp = Z['use_deep'], Z['gen_all'], Z['imp_deep0']
set_interactive(SLUG, 'gap', {
    'type': 'bars', 'decimals': 0, 'yUnit': 'kWh', 'change': False, 'yLabel': 'deep retrofit, each month (kWh)',
    'categories': [{'label': m} for m in MONTHS],
    'bars': [{'label': 'used', 'color': INK, 'values': [round(v) for v in use]},
             {'label': 'made by the pv', 'color': AMBER, 'values': [round(v) for v in gen]},
             {'label': 'taken from the grid (hour by hour, so it can pass used minus made)', 'color': MAREJADA, 'values': [round(v) for v in imp]}],
})

# 05 · what a battery can and cannot do: grid import against battery size
sw, tot, win = Z['sweep'], Z['imp_tot'], Z['imp_win']
B = C['deep']['pv']['all']['batt']
pick = ['0', '5', '10', '20', '40', '100']
def b(k, f): return B[k][f] if isinstance(B[k], dict) else None
set_interactive(SLUG, 'battery', {
    'type': 'curves',
    'series': [{'label': 'grid import, the whole year', 'color': INK, 'points': [[float(x), round(float(v))] for x, v in zip(sw, tot)]},
               {'label': 'grid import, november to february', 'color': MAREJADA, 'points': [[float(x), round(float(v))] for x, v in zip(sw, win)]}],
    'ticks': [{'x': x, 'label': f'{x} kWh' if x == 40 else str(x)} for x in (0, 10, 20, 30, 40)],
    'yTicks': [0, 1000, 2000, 3000, 4000], 'yUnit': 'kWh', 'xUnit': 'kWh', 'decimals': 0,
    'yLabel': 'electricity taken from the grid in a year (kWh)', 'xLabel': 'battery size',
    'table': {'head': ['battery', 'grid import, year', 'of which november to february'],
              'rows': [[f'{k} kWh', f"{B[k]['import_kwh']:,.0f} kWh", f"{B[k]['import_winter']:,.0f} kWh" if 'import_winter' in B[k] else '']
                       for k in pick if isinstance(B.get(k), dict)]
                      + [['seasonal store for zero import', f"{C['deep']['pv']['all']['seasonal_store_kwh']:,.0f} kWh", '']]},
})
print('oak road: 4 charts set (the roof stays a drawing)')

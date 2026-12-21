"""coral palms house: the interactive charts, built from claudia's 2026 rerun.
the same cases and parts as posters/src/cph_panels.py; values straight from
sim_2026 (results.json, gains.json, hourly_cool.npz, pv.json) and the colón epw.
  python tools/charts/coral_palms.py   (run from the website folder)"""
import csv, json, sys
from pathlib import Path
import numpy as np
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from set_interactive import set_interactive

SRC = Path('C:/Entropica/037-CoralPalmsHouse')
R = json.loads((SRC / 'sim_2026/results.json').read_text())
G = json.loads((SRC / 'sim_2026/gains.json').read_text())
PV = json.loads((SRC / 'sim_2026/pv.json').read_text())
H = np.load(SRC / 'sim_2026/hourly_cool.npz')
EPW = SRC / 'PAN_CL_Colon-Jimenez.Intl.AP.787830_TMYx.epw'
SLUG = 'coral-palms-house'
BARRO, MAREJADA, BRISA, OTHER, INK, AMBER = '#923719', '#0a5763', '#59718b', '#8a8a8a', '#1c1c1c', '#fab31e'
AC = lambda c: R[c]['ac_elec_kwh'] / 1000
r1 = lambda v: round(float(v), 1)
MONTHS = ['jan', 'feb', 'mar', 'apr', 'may', 'jun', 'jul', 'aug', 'sep', 'oct', 'nov', 'dec']
STARTS = [0, 31, 59, 90, 120, 151, 181, 212, 243, 273, 304, 334]

# 01 · climate: daily means of air temperature and dew point, against the indoor dew point
rows = list(csv.reader(open(EPW)))[8:]
t = np.array([float(r[6]) for r in rows]); dp = np.array([float(r[7]) for r in rows])
td, dd = t.reshape(365, 24).mean(1), dp.reshape(365, 24).mean(1)
TGT = 15.8
mt = [t.reshape(365, 24)[a:b].mean() for a, b in zip(STARTS, STARTS[1:] + [365])]
md = [dp.reshape(365, 24)[a:b].mean() for a, b in zip(STARTS, STARTS[1:] + [365])]
set_interactive(SLUG, 'climate', {
    'type': 'curves', 'xFmt': 'day',
    'series': [{'label': 'air temperature, daily mean', 'color': BARRO, 'points': [[i, r1(v)] for i, v in enumerate(td)]},
               {'label': 'dew point, daily mean', 'color': MAREJADA, 'points': [[i, r1(v)] for i, v in enumerate(dd)]}],
    'ticks': [{'x': s + 14, 'label': m} for s, m in zip(STARTS, MONTHS)],
    'yTicks': [10, 15, 20, 25, 30, 35],
    'refs': [{'value': TGT, 'label': f'inside: dew point {TGT} °C (60 °F)'}],
    'yLabel': 'outdoor air, colón (°C)', 'xLabel': 'day of the year', 'yUnit': '°C', 'decimals': 1,
    'table': {'head': ['month', 'air temperature', 'dew point', 'dew point above indoors'],
              'rows': [[m, f'{a:.1f} °C', f'{b:.1f} °C', f'+{b - TGT:.1f} °C'] for m, a, b in zip(MONTHS, mt, md)]
                      + [['year', f'{t.mean():.1f} °C', f'{dp.mean():.1f} °C', f'+{dp.mean() - TGT:.1f} °C']]},
})

# 02 · the ladder: a/c electricity after each design move
LADDER = [('typical__slab_bare', 'typical house', None), ('roof__slab_bare', 'roof insulation', 'ins'), ('walls__slab_bare', 'wall insulation', 'ins'),
          ('glass__slab_bare', 'double low-e glass', 'ins'), ('glass__slab_ins', 'slab insulation', 'ins'), ('glass__raised_ins', 'raised floor', 'floor'),
          ('glass__raised_ins__tight', 'airtight envelope', 'air'), ('glass__raised_ins__tight_erv', 'heat-recovery ventilation', 'air'),
          ('glass__raised_ins__tight_erv26', '26 °C + ceiling fans', 'fans')]
steps = [{'label': lab, 'value': r1(AC(c)), **({'group': g} if g else {})} for c, lab, g in LADDER]
steps.append({'label': 'full design', 'value': steps[-1]['value']})
set_interactive(SLUG, 'ladder', {
    'type': 'waterfall', 'steps': steps, 'unit': 'MWh', 'decimals': 1, 'xLabel': 'a/c electricity (MWh a year)',
    'groups': [{'id': 'ins', 'label': 'insulation', 'color': BARRO}, {'id': 'floor', 'label': 'raised floor', 'color': '#c8714f', 'bracket': False},
               {'id': 'air', 'label': 'air', 'color': BRISA}, {'id': 'fans', 'label': '26 °C and fans', 'color': OTHER, 'bracket': False}],
})

# 03 · where the heat comes from: heat the a/c removes, by where it comes in
CASES = [('typical__slab_bare', 'typical house'), ('glass__raised_ins', 'insulated, raised floor'), ('glass__raised_ins__tight_erv26', 'full design')]
PARTS = [('roof', 'roof', BARRO), ('walls', 'walls', '#b1483c'), ('floor', 'floor', '#d36b56'), ('glass', 'glass', '#ea957a'),
         ('leakage', 'leaks', MAREJADA), ('fresh_air', 'fresh air', '#519aa7'), ('internal', 'people, lights, plugs', OTHER)]
def val(g, k):
    if k == 'internal': return g['people'] + g['lights'] + g['plugs']
    if k == 'fresh_air': return g['fresh_air'] - g['hr']
    return max(g[k], 0)
set_interactive(SLUG, 'heat', {
    'type': 'bars', 'stack': True, 'decimals': 1, 'yUnit': 'MWh', 'yLabel': 'heat the a/c removes in a year (MWh), by where it comes in',
    'categories': [{'label': lab} for _, lab in CASES],
    'bars': [{'label': nm, 'color': col, 'values': [r1(val(G[c], k)) for c, _ in CASES]} for k, nm, col in PARTS],
})

# 04 · raised floor or slab on the ground
FL = [('typical', 'typical__slab_bare', 'typical__raised_bare'), ('insulated', 'glass__slab_ins', 'glass__raised_ins'),
      ('insulated + air', 'glass__slab_ins__tight_erv', 'glass__raised_ins__tight_erv')]
set_interactive(SLUG, 'floor', {
    'type': 'bars', 'decimals': 1, 'yUnit': 'MWh', 'yLabel': 'a/c electricity (MWh a year)',
    'categories': [{'label': lab} for lab, *_ in FL],
    'bars': [{'label': 'slab on ground', 'color': OTHER, 'values': [r1(AC(s)) for _, s, _ in FL]},
             {'label': 'raised floor', 'color': INK, 'values': [r1(AC(r)) for _, _, r in FL]}],
})

# 05 · a smaller machine: the cooling load of every hour, largest first (every 40th hour, plus the peak and the end)
MC = [('typical__slab_bare', 'typical house', INK), ('glass__raised_ins', 'insulated + raised', OTHER), ('glass__raised_ins__tight_erv26', 'full design', BARRO)]
idx = sorted(set(list(range(0, 8760, 40)) + [8759]))
def hours_above(s, kw): return int((s > kw).sum())
srt = {c: np.sort(H[c])[::-1] for c, *_ in MC}
set_interactive(SLUG, 'machine', {
    'type': 'curves',
    'series': [{'label': lab, 'color': col, 'points': [[i, round(float(srt[c][i]), 2)] for i in idx]} for c, lab, col in MC],
    'ticks': [{'x': x, 'label': f'{x:,}'} for x in (0, 2000, 4000, 6000)] + [{'x': 8759, 'label': '8,760 h'}],
    'yTicks': [0, 10, 20, 30, 40], 'yUnit': 'kW', 'xUnit': 'h', 'decimals': 1,
    'yLabel': 'cooling load, every hour of the year, largest first (kW)', 'xLabel': 'hours of the year, sorted',
    'table': {'head': ['', 'peak', 'a/c size', 'median hour'],
              'rows': [[lab, f'{srt[c][0]:.1f} kW', f'{srt[c][0] / 3.517:.1f} RT', f'{np.median(srt[c]):.1f} kW'] for c, lab, _ in MC]},
})

# 06 · net zero on the roof: the pv area each case needs, against the roof
PVC = [('typical', 'typical house'), ('insulated_raised', 'insulated, raised'), ('air', '+ air measures'), ('full', 'full design')]
set_interactive(SLUG, 'roof', {
    'type': 'bars', 'decimals': 0, 'yUnit': 'm²', 'yLabel': 'pv area for net zero (m²), sunniest roof first',
    'categories': [{'label': lab, 'note': f"{PV[k]['kwp']:.1f} kWp · {PV[k]['elec_kwh'] / 1000:.1f} MWh a year · {PV[k]['share']:.0f}% of the roof"} for k, lab in PVC],
    'bars': [{'label': 'pv area', 'color': AMBER, 'values': [round(PV[k]['pv_m2']) for k, _ in PVC]}],
    'refs': [{'value': PV['roof_area_m2'], 'label': f"the whole roof: {PV['roof_area_m2']:g} m²"}],
})
print('coral palms: 6 charts set')

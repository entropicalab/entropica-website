"""blue tide and los oliu: the interactive charts, built from claudia's 2026 reruns.
blue tide: 041 sim_2026 (summary.json, points.npy), as posters/src_261221/btp26_panels.py.
los oliu: 008 sim_2026/summary.json, as posters/src_261221/lol26_panels.py.
the daylight plans (blue tide), the sky view and the shadow drawing (los oliu) stay images.
  python tools/charts/blue_tide_los_oliu.py   (run from the website folder)"""
import json, sys
from pathlib import Path
import numpy as np
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from set_interactive import set_interactive

INK, OTHER, AMBER, MAREJADA, BARRO = '#1c1c1c', '#8a8a8a', '#fab31e', '#0a5763', '#923719'
MONTHS = ['jan', 'feb', 'mar', 'apr', 'may', 'jun', 'jul', 'aug', 'sep', 'oct', 'nov', 'dec']

# ------------------------------------------------------------------ blue tide
BT = Path('C:/Entropica/00-Inactivos/041BTP_BlueTide/sim_2026')
S = json.loads((BT / 'summary.json').read_text())
D = np.load(BT / 'points.npy', allow_pickle=True).item()
CASES = [('existing', 'as found'), ('designed', 'open plan')]

# 03 · the hours: share of the 9:00–17:00 hours too dark, useful, too bright, over the whole floor
set_interactive('blue-tide', 'hours', {
    'type': 'bars', 'stack': True, 'decimals': 0, 'yUnit': '%', 'yLabel': 'share of the 9:00–17:00 hours over the whole floor (%)',
    'categories': [{'label': lab, 'note': f"median {S[k]['median_lx']:.0f} lx · sDA {S[k]['sda_300_50']:.0f}%"} for k, lab in CASES],
    'bars': [{'label': 'too dark (below 100 lx)', 'color': INK, 'values': [round(S[k]['udi_dark']) for k, _ in CASES]},
             {'label': 'useful (100–3,000 lx)', 'color': AMBER, 'values': [round(S[k]['udi_useful']) for k, _ in CASES]},
             {'label': 'too bright (over 3,000 lx)', 'color': BARRO, 'values': [round(S[k]['udi_too_bright']) for k, _ in CASES]}],
})

# 04 · how far the daylight reaches: mean share of hours with 300 lx, in 0.2 m bands from the SSE glass
Y0, WALL = -12.97, -9.60 - -12.97
dist = D['P'][:, 1] - Y0; b = np.arange(0, 8.0, 0.2)
prof = {k: [round(100 * float(D[k]['da'][(dist >= x) & (dist < x + 0.2)].mean())) for x in b[:-1]] for k, _ in CASES}
mid = [round(x + 0.1, 1) for x in b[:-1]]
at = lambda k, m: prof[k][int(m / 0.2)]
set_interactive('blue-tide', 'depth', {
    'type': 'curves',
    'series': [{'label': 'as found', 'color': INK, 'dash': True, 'points': [[x, v] for x, v in zip(mid, prof['existing'])]},
               {'label': 'open plan', 'color': AMBER, 'points': [[x, v] for x, v in zip(mid, prof['designed'])]}],
    'ticks': [{'x': x, 'label': f'{x} m' if x == 8 else str(x)} for x in (0, 2, 4, 6, 8)],
    'yTicks': [0, 25, 50, 75, 100], 'yUnit': '%', 'xUnit': 'm', 'decimals': 0,
    'yLabel': 'share of 9:00–17:00 hours with 300 lx or more (%)', 'xLabel': f'distance from the SSE glass (the offices as found had their wall at {WALL:.1f} m)',
    'table': {'head': ['distance from the glass', 'as found', 'open plan'],
              'rows': [[f'{m:g} m ({m * 3.281:.0f} ft)', f"{at('existing', m)}%", f"{at('designed', m)}%"] for m in (1, 2, 3, 4, 5, 6, 7)]
                      + [['desk-hours that need electric light', f"{S['existing']['lights_on']:.0f}%", f"{S['designed']['lights_on']:.0f}%"]]},
})

# ------------------------------------------------------------------ los oliu
LO = json.loads(Path('C:/Entropica/00-Inactivos/008-LOL/sim_2026/summary.json').read_text())
M = LO['monthly']; H = LO['by_hour']

# 03 · month by month: sun on the living-room glass, open sky, with the towers, with the towers and the pergola
set_interactive('los-oliu', 'months', {
    'type': 'bars', 'decimals': 0, 'yUnit': 'kWh/m²', 'change': False, 'yLabel': 'sun on the living-room glass, each month (kWh/m²)',
    'categories': [{'label': m, 'note': f"the towers take {100 * (1 - t / o):.0f}%"} for m, o, t in zip(MONTHS, M['open'], M['towers'])],
    'bars': [{'label': 'open sky (no towers)', 'color': OTHER, 'values': [round(v) for v in M['open']]},
             {'label': 'with the towers', 'color': INK, 'values': [round(v) for v in M['towers']]},
             {'label': 'with the towers and the pergola', 'color': AMBER, 'values': [round(v) for v in M['pergola']]}],
})

# 04 · the pergola: sun on the glass by the hour of the day, over the year
HRS = list(range(6, 19))
set_interactive('los-oliu', 'pergola', {
    'type': 'curves',
    'series': [{'label': 'with the towers', 'color': INK, 'points': [[h + 0.5, round(H['towers'][h], 1)] for h in HRS]},
               {'label': 'with the towers and the pergola', 'color': AMBER, 'points': [[h + 0.5, round(H['pergola'][h], 1)] for h in HRS]}],
    'ticks': [{'x': h, 'label': f'{h}:00'} for h in (6, 9, 12, 15, 18)],
    'yTicks': [0, 50, 100, 150, 200], 'yUnit': 'kWh/m²', 'decimals': 0,
    'yLabel': 'sun on the living-room glass in a year, by the hour of the day (kWh/m²)', 'xLabel': 'hour of the day',
    'table': {'head': ['hour', 'with the towers', 'with the pergola', 'the pergola takes'],
              'rows': [[f'{h}:00–{h + 1}:00', f"{H['towers'][h]:.0f} kWh/m²", f"{H['pergola'][h]:.0f} kWh/m²", f"{100 * (1 - H['pergola'][h] / H['towers'][h]):.0f}%"] for h in HRS if H['towers'][h] > 1]
                      + [['the year', f"{LO['towers']:.0f} kWh/m²", f"{LO['pergola']:.0f} kWh/m²", f"{100 * (1 - LO['pergola'] / LO['towers']):.0f}%"]]},
})

# 05 · the terrace: daytime hours in strong heat stress or more (UTCI above 32 °C)
TP, TT = LO['terrace_pergola'], LO['terrace_towers']
PER = [('morning', 'morning'), ('afternoon', 'afternoon'), ('day', 'the whole day')]
set_interactive('los-oliu', 'terrace', {
    'type': 'bars', 'decimals': 0, 'yUnit': '%', 'yLabel': 'daytime hours with strong heat stress or more on the terrace (UTCI above 32 °C, 90 °F), a standing person (%)',
    'categories': [{'label': lab} for _, lab in PER],
    'bars': [{'label': 'in the open', 'values': [round(TT[k]['strong_or_more']) for k, _ in PER]},
             {'label': 'under the pergola', 'values': [round(TP[k]['strong_or_more']) for k, _ in PER]}],
})
print('blue tide: 2 charts, los oliu: 3 charts set')

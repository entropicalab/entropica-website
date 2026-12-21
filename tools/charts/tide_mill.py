"""tide mill housing: the interactive charts, built from claudia's 2026 rerun.
the same series as posters/src/tide_panels.py; values from sim_2026 (newhaven.epw,
climate_results, energy_results, outdoor_results). the forms panel stays a drawing.
  python tools/charts/tide_mill.py   (run from the website folder)"""
import csv, json, sys
from pathlib import Path
import numpy as np
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from set_interactive import set_interactive

SRC = Path('C:/Entropica/00-Inactivos/014-TideMill/sim_2026')
K = json.loads((SRC / 'climate_results.json').read_text())
E = json.loads((SRC / 'energy_results.json').read_text())
O = json.loads((SRC / 'outdoor_results.json').read_text())
SLUG = 'tide-mill-housing'
INK, OTHER, AMBER, MAREJADA = '#1c1c1c', '#8a8a8a', '#fab31e', '#0a5763'
AIRE = ['#e2ebf0', '#c1d0db', '#9db1c1', '#7b90a5', '#5b7188', '#3e5268', '#243447']
MONTHS = ['jan', 'feb', 'mar', 'apr', 'may', 'jun', 'jul', 'aug', 'sep', 'oct', 'nov', 'dec']

# 01 · a mild coast, a strong wind: 16 directions x 4 speed classes, % of all hours (as the poster kit bins them)
rows = list(csv.reader(open(SRC / 'newhaven.epw')))[8:]
wd = np.array([float(r[20]) for r in rows]); ws = np.array([float(r[21]) for r in rows])
EDGES = (0.5, 3, 5, 8, 99)
idx = np.round((wd % 360) / 22.5).astype(int) % 16
vals = [[round(float(((idx == i) & (ws >= EDGES[k]) & (ws < EDGES[k + 1])).sum() / len(ws) * 100), 1) for k in range(4)] for i in range(16)]
set_interactive(SLUG, 'wind', {
    'type': 'windrose',
    'sectors': ['N', 'NNE', 'NE', 'ENE', 'E', 'ESE', 'SE', 'SSE', 'S', 'SSW', 'SW', 'WSW', 'W', 'WNW', 'NW', 'NNW'],
    'bins': [{'label': '0.5–3 m/s', 'color': AIRE[2]}, {'label': '3–5 m/s', 'color': AIRE[3]},
             {'label': '5–8 m/s (11–18 mph)', 'color': AIRE[5]}, {'label': 'over 8 m/s (18 mph)', 'color': AIRE[6]}],
    'values': vals, 'calm': round(float((ws < 0.5).mean() * 100), 1),
})

# 02 · out of the wind first: daytime hours comfortable outdoors, each month, four spots
CM = K['comfort_monthly']; CY = K['comfort']
SP = [('shelter_sun', 'sun, out of the wind', AMBER, False), ('shelter_shade', 'shade, out of the wind', INK, False),
      ('open_sun', 'sun, in the open', AMBER, True), ('open_shade', 'shade, in the open', INK, True)]
set_interactive(SLUG, 'outdoors', {
    'type': 'curves',
    'series': [{'label': lab, 'color': col, **({'dash': True} if d else {}), 'points': [[i, round(100 * v)] for i, v in enumerate(CM[k])]} for k, lab, col, d in SP],
    'ticks': [{'x': i, 'label': m} for i, m in enumerate(MONTHS)],
    'yTicks': [0, 25, 50, 75, 100], 'yUnit': '%', 'decimals': 0,
    'yLabel': 'daytime hours comfortable outdoors, each month (%)', 'xLabel': 'month',
    'table': {'head': ['', 'the year'] + MONTHS[4:9],
              'rows': [[lab, f'{100 * CY[k]:.0f}%'] + [f'{100 * v:.0f}%' for v in CM[k][4:9]] for k, lab, *_ in SP]},
})

# 04 · the heating hardly changes: heat a year for the three forms, with the best garden of each
FORMS = [('bar', 'bar'), ('l', 'L-form'), ('court', 'courtyard')]
set_interactive(SLUG, 'heating', {
    'type': 'bars', 'decimals': 1, 'yUnit': 'kWh/m²', 'change': False, 'yLabel': 'heat a year, same envelope (kWh/m²)',
    'categories': [{'label': lab, 'note': f"best 500 m² of garden: comfortable {100 * O[k]['best_500m2']:.0f}% of the daytime hours (open field: {100 * O['open_field']['comfort_day']:.0f}%)"} for k, lab in FORMS],
    'bars': [{'label': 'heat a year', 'colors': [OTHER, AMBER, OTHER], 'values': [round(E[k]['heat_kwh_m2'], 1) for k, _ in FORMS]}],
})
print('tide mill: 3 charts set (the forms panel stays a drawing)')

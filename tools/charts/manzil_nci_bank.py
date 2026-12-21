"""manzil basit, new chautauqua institute and the private bank offices: the remaining
interactive charts, from claudia's 2026 reruns. drawings, renders and maps stay images.
  manzil: 003 sim_export mb_ladder_check.csv, mb_roof_cases.csv (mb26_panels.py ladder(), roof())
  NCI: 016-NCI sim_export/sg_ladder_check.csv (sg26_panels.py ladder())
  bank: 016-GlobalChitre sim_2026 energy_results.json, rebuild_261220/cf_<case>.npz, the chitré epw
        (opb26_panels.py walk(), oldroof()); climate from bank_climate.json (run bank_climate_lb.py first)
  python tools/charts/manzil_nci_bank.py   (run from the website folder)"""
import csv, json, sys
from pathlib import Path
import numpy as np
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from set_interactive import set_interactive

INK, OTHER, AMBER, BARRO, BRISA, MAREJADA = '#1c1c1c', '#8a8a8a', '#fab31e', '#923719', '#59718b', '#0a5763'
ROOT = Path('C:/Entropica/00-Inactivos')
MONTHS = ['jan', 'feb', 'mar', 'apr', 'may', 'jun', 'jul', 'aug', 'sep', 'oct', 'nov', 'dec']
rd = lambda p: list(csv.DictReader(open(p, encoding='utf-8')))

# ------------------------------------------------------------------ manzil basit · six moves, ranked (a waterfall of comfortable hours)
L = rd(ROOT / '003-MeryBeyUAE/sim_export/mb_ladder_check.csv')
LAB = {'r0_base': 'base room', 'r1_orientation': 'orientation', 'r2_shading': 'window shading', 'r3_double_roof': 'double roof (1.5:1 shade, 0.30 m gap)',
       'r4a_air_exchange': 'windows open (air exchange)', 'r4b_felt_air_movement': 'felt air movement', 'r5_evaporative': 'evaporative cooling'}
GRP = {'r1_orientation': 'sun', 'r2_shading': 'sun', 'r3_double_roof': 'sun', 'r4a_air_exchange': 'air', 'r4b_felt_air_movement': 'air', 'r5_evaporative': 'air'}
steps = [{'label': LAB[r['step']], 'value': round(float(r['pct_comfortable']), 1), **({'group': GRP[r['step']]} if r['step'] in GRP else {})} for r in L]
steps.append({'label': 'all six moves', 'value': steps[-1]['value']})
set_interactive('manzil-basit', 'ladder', {
    'type': 'waterfall', 'steps': steps, 'unit': '%', 'decimals': 1, 'xLabel': 'comfortable hours, no air-conditioning (% of the year)',
    'groups': [{'id': 'sun', 'label': 'keep the sun out', 'color': BARRO}, {'id': 'air', 'label': 'move and cool the air', 'color': BRISA}],
})

# ------------------------------------------------------------------ manzil basit · a bigger roof shade beats a bigger air gap
RC = rd(ROOT / '003-MeryBeyUAE/sim_export/mb_roof_cases.csv')
val = {(float(r['shade_ratio']), float(r['air_gap_m'])): float(r['pct_wind_005']) for r in RC}
SR, GAPS = [1.0, 1.25, 1.5], [0.3, 0.6, 0.9]
set_interactive('manzil-basit', 'roof', {
    'type': 'curves',
    'series': [{'label': f'air gap {g:.2f} m', 'color': c, **({'dash': True} if g == 0.9 else {}), 'points': [[s, round(val[(s, g)], 2)] for s in SR]}
               for g, c in zip(GAPS, [AMBER, INK, OTHER])],
    'ticks': [{'x': s, 'label': f'{s:g} : 1'} for s in SR], 'yTicks': [32, 33, 34, 35, 36], 'yUnit': '%', 'decimals': 1,
    'yLabel': 'comfortable hours, still air (% of the year)', 'xLabel': 'roof shade, as a share of the roof it covers',
    'table': {'head': ['roof shade'] + [f'gap {g:.2f} m' for g in GAPS],
              'rows': [[f'{s:g} : 1'] + [f'{val[(s, g)]:.1f}%' for g in GAPS] for s in SR]},
})

# ------------------------------------------------------------------ NCI · shade first, then glass, then air
N = rd(ROOT / '016-NCI-Singapore-UPenn2017/sim_export/sg_ladder_check.csv')
NL = {'r0_base': 'the room as built: closed, clear glass', 'r1_sun_shades': 'sun shades: 0.7 m louvers and fins',
      'r2_better_glass': 'better glass: ASHRAE 189.1, zone 1', 'r3_natural_ventilation': 'natural ventilation: openings open'}
NG = {'r1_sun_shades': 'sun', 'r2_better_glass': 'glass', 'r3_natural_ventilation': 'air'}
steps = [{'label': NL[r['step']], 'value': round(float(r['pct_comfortable']), 1), **({'group': NG[r['step']]} if r['step'] in NG else {})} for r in N]
steps.append({'label': 'all three', 'value': steps[-1]['value']})
set_interactive('new-chautauqua-institute', 'ladder', {
    'type': 'waterfall', 'steps': steps, 'unit': '%', 'decimals': 1, 'xLabel': 'comfortable hours in the room (% of the year)',
    'groups': [{'id': 'sun', 'label': 'shade', 'color': BARRO, 'bracket': False}, {'id': 'glass', 'label': 'glass', 'color': AMBER, 'bracket': False},
               {'id': 'air', 'label': 'air', 'color': BRISA, 'bracket': False}],
})

# ------------------------------------------------------------------ bank · a longer walk, in the shade
G = ROOT / '016-GlobalChitre'
def walk(case):
    z = np.load(G / f'sim_2026/rebuild_261220/cf_{case}.npz'); ns = int(z['ns']); h = z['day'] % 24; b = (h >= 8) & (h < 17)
    u = z['utci'][ns:, :][:, b]
    return z['s'], 100 * (u >= 32).mean(1), u.mean(1)
W = {k: walk(k) for k in ('before', 'after_noroof', 'after')}
WS = [('before', 'before (via the parking)', OTHER, False), ('after_noroof', 'the block, no roof', INK, True), ('after', 'the 2021 design', AMBER, False)]
set_interactive('private-bank-offices', 'walk', {
    'type': 'curves',
    'series': [{'label': lab, 'color': c, **({'dash': True} if d else {}), 'points': [[round(float(s), 2), round(float(v), 1)] for s, v in zip(W[k][0], W[k][1])]} for k, lab, c, d in WS],
    'ticks': [{'x': x, 'label': f'{x} m' if x == 25 else str(x)} for x in (0, 5, 10, 15, 20, 25)],
    'yTicks': [0, 25, 50, 75, 100], 'yUnit': '%', 'xUnit': 'm', 'decimals': 0,
    'yLabel': 'bank hours with strong heat stress (UTCI 32 °C or more), along the walk (%)', 'xLabel': 'distance from the street curb',
    'table': {'head': ['', 'walk to the door', 'bank hours with strong heat stress', 'mean UTCI, bank hours'],
              'rows': [[lab, f'{W[k][0][-1]:.1f} m', f'{W[k][1].mean():.0f}%', f'{W[k][2].mean():.1f} °C'] for k, lab, *_ in WS]},
})

# ------------------------------------------------------------------ bank · paint the old roof before you build a new one
E = json.loads((G / 'sim_2026/energy_results.json').read_text())
RR = [('after_2m', 'as is (grey membrane)'), ('after_2m_insul', '+ 50 mm insulation'), ('after_2m_coolinsul', '+ white coating + insulation'),
      ('after_2m_coolaged', '+ white coating, aged'), ('after_2m_cool', '+ white coating, new')]
k = lambda c: round(E[c]['kwh_m2'], 1)
share = lambda c: 100 * (E['after_2m']['kwh_m2'] - E[c]['kwh_m2']) / (E['after_2m']['kwh_m2'] - E['after_full']['kwh_m2'])
set_interactive('private-bank-offices', 'oldroof', {
    'type': 'bars', 'decimals': 1, 'yUnit': 'kWh/m²', 'change': False, 'yLabel': 'a/c electricity of the old building (kWh/m² a year)',
    'categories': [{'label': lab, **({'note': f'{share(c):.0f}% of the saving of a full new roof'} if c != 'after_2m' else {})} for c, lab in RR],
    'bars': [{'label': 'a/c electricity', 'colors': [OTHER, OTHER, OTHER, OTHER, AMBER], 'values': [k(c) for c, _ in RR]}],
    'refs': [{'value': k('before'), 'label': f"before the project: {k('before')}"}, {'value': k('after_full'), 'label': f"a full new roof: {k('after_full')}"}],
})

# ------------------------------------------------------------------ bank · the climate: daytime heat stress in sun and in shade, each month
# computed by bank_climate_lb.py with the ladybug tools python (ladybug-comfort UTCI and SolarCal)
CL = json.loads((Path(__file__).with_name('bank_climate.json')).read_text())
ms, mh = CL['sun'], CL['shade']
RAIN = [10.2, 0.6, 3.5, 22.1, 115.7, 137.6, 96.6, 125, 160.8, 223.2, 126.9, 44.2]   # mm, los santos (opb_data.py)
set_interactive('private-bank-offices', 'climate', {
    'type': 'bars', 'decimals': 0, 'yUnit': '%', 'change': False, 'yLabel': 'daytime hours (7:00–19:00) with strong heat stress, UTCI 32 °C or more (%)',
    'categories': [{'label': m, 'note': f'rain: {r:g} mm'} for m, r in zip(MONTHS, RAIN)],
    'bars': [{'label': f'in the sun (the year: {CL['sun_y']:.0f}%)', 'color': AMBER, 'values': [round(v) for v in ms]},
             {'label': f'in the shade (the year: {CL['shade_y']:.0f}%)', 'color': INK, 'values': [round(v) for v in mh]}],
})
print('manzil 2, NCI 1, bank 3 charts set')

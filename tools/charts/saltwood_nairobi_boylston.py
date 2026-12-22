"""saltwood house, nairobi office tower and 845 boylston: the interactive charts,
built from claudia's 2026 reruns. the site drawings, plans and maps stay images.
  saltwood: 013 sim_2026/results.json (salt_panels.py screen())
  nairobi: 027 sim_2026 point_metrics.npz + dist.npy (nbo_panels.py glare())
  boylston: 026 sim_2026 zone_results.json, sunhours.npz, zones.npz (boy_panels.py seasons(), cost())
  python tools/charts/saltwood_nairobi_boylston.py   (run from the website folder)"""
import json, sys
from pathlib import Path
import numpy as np
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from set_interactive import set_interactive

INK, OTHER, AMBER = '#1c1c1c', '#8a8a8a', '#fab31e'
ROOT = Path('C:/Entropica/00-Inactivos')

# ------------------------------------------------------------------ saltwood · the screen: median daylight in the two upper rooms
R = json.loads((ROOT / '013-MBrownSaltwoodHouse/sim_2026/results.json').read_text())
SC = [('no_screen', 'no screen'), ('clear_rail', 'clear glass rail'), ('design', 'the timber screen')]
set_interactive('saltwood-house', 'screen', {
    # the section, beside the bars (graphs assistant's answers 261221, 17)
    'drawing': {'image': '/projects/saltwood-house/261221_saltwood-house_screen-section_v01.webp', 'width': 1052, 'height': 1084,
                'alt': 'the impact of the privacy screen on the west room: a section through the window, with the obscured glass and the wooden louvers 1.5 m out.'},
    'type': 'bars', 'decimals': 0, 'yUnit': 'lx', 'change': False, 'yLabel': 'median daylight in the room (lx)',
    'categories': [{'label': 'west room', 'note': f"the screen takes {100 * (1 - R['design']['N1A']['median_lx'] / R['no_screen']['N1A']['median_lx']):.0f}%"},
                   {'label': 'south-east room', 'note': f"the screen takes {100 * (1 - R['design']['N1b']['median_lx'] / R['no_screen']['N1b']['median_lx']):.0f}%"}],
    'bars': [{'label': lab, 'color': col, 'values': [round(R[c]['N1A']['median_lx']), round(R[c]['N1b']['median_lx'])]}
             for (c, lab), col in zip(SC, [OTHER, '#c4c4c4', INK])],
})

# ------------------------------------------------------------------ nairobi · glare by distance from the glass
PM = np.load(ROOT / '027-Kenya/sim_2026/point_metrics.npz'); DIST = np.load(ROOT / '027-Kenya/sim_2026/dist.npy')
NR = json.loads((ROOT / '027-Kenya/sim_2026/results.json').read_text())
prof = {v: [round(100 * float(PM[f'{v}_f3k'][(DIST >= a) & (DIST < a + 1)].mean()), 1) for a in range(9)] for v in ('low', 'high')}
set_interactive('nairobi-office-tower', 'glare', {
    'type': 'curves',
    'series': [{'label': 'ground level', 'color': OTHER, 'points': [[a + 0.5, v] for a, v in enumerate(prof['low'])]},
               {'label': 'at 64 m', 'color': AMBER, 'points': [[a + 0.5, v] for a, v in enumerate(prof['high'])]}],
    'ticks': [{'x': a, 'label': f'{a} m' if a == 8 else str(a)} for a in range(1, 9)],
    'yTicks': [0, 10, 20, 30, 40], 'yUnit': '%', 'xUnit': 'm', 'decimals': 1,
    'yLabel': 'share of the office hours above 3,000 lx (%)', 'xLabel': 'distance from the glass',
    'table': {'head': ['distance from the glass', 'ground level', 'at 64 m'],
              'rows': [[f'{a}–{a + 1} m', f"{prof['low'][a]:.1f}%", f"{prof['high'][a]:.1f}%"] for a in range(5)]
                      + [['floor above 3,000 lx for 250 h or more', f"{100 * NR['low']['area_any_3000_250h']:.0f}%", f"{100 * NR['high']['area_any_3000_250h']:.0f}%"]]},
})

# ------------------------------------------------------------------ boylston · seasons: sun lost by each neighbor, first proposal and setbacks
B = json.loads((ROOT / '026-Brookline/sim_2026/zone_results.json').read_text())
ROWS = [('2411', 'northwest house', 22), ('2398', 'east building', 27), ('2410', 'west house', 55), ('2407', 'house farther west', 71), ('2389', 'long building north', 64)]
SEASON = {'winter': 'december to february', 'summer': 'june to august'}
rows = []
for s in ('winter', 'summer'):
    for k, nm, m in ROWS:
        r = B[s][k]
        rows.append({'label': f'{nm} · {s}', 'a': round(r['existing'] - r['first'], 1), 'b': round(r['existing'] - r['setback'], 1),
                     'note': f"{m} m from the site. {SEASON[s]}: {r['existing']:.0f} h of sun today"})
set_interactive('845-boylston', 'seasons', {
    'type': 'dumbbell', 'cases': ['first proposal', 'setbacks'], 'xUnit': ' h', 'xLabel': 'hours of sun lost in the season, against today',
    'rows': rows,
})

# ------------------------------------------------------------------ boylston · the cost of the setbacks: what is left, as a share of the first proposal
A = np.load(ROOT / '026-Brookline/sim_2026/sunhours.npz'); ACC = A['acc']
FPM = np.load(ROOT / '026-Brookline/sim_2026/zones.npz')['footprints']
Yy = ACC.sum(1); mask = ~FPM
ground = {i: float((Yy[0] - Yy[i])[mask].sum()) for i in (1, 2)}
VOL = {1: 26185, 2: 18911}   # m³, the 2022 model (boy_panels.py cost())
nw = {i: B['winter']['2411']['existing'] - B['winter']['2411'][s] for i, s in ((1, 'first'), (2, 'setback'))}
items = [('building volume', 100 * VOL[2] / VOL[1], f'{VOL[2]:,} of {VOL[1]:,} m³'),
         ('sun lost on the ground, whole year', 100 * ground[2] / ground[1], 'all ground in the view, outside the buildings'),
         ('winter sun lost, northwest garden', 100 * nw[2] / nw[1], f'{nw[2]:.0f} of {nw[1]:.0f} h')]
set_interactive('845-boylston', 'cost', {
    'type': 'bars', 'decimals': 0, 'yUnit': '%', 'change': False, 'yLabel': 'the setbacks version, as a share of the first proposal (%)',
    'categories': [{'label': lab, 'note': note} for lab, _, note in items],
    'bars': [{'label': 'setbacks', 'colors': [INK, OTHER, OTHER], 'values': [round(v) for _, v, _ in items]}],
    'refs': [{'value': 100, 'label': 'the first proposal'}],
})
print('saltwood 1, nairobi 1, boylston 2 charts set')

# ------------------------------------------------------------------ nairobi · the day, hour by hour: floor maps on four dates, three hours, two floors
# grid: 0.6 m points turned to true north; on the 0.6 m lattice they fill 47 x 89 cells. the plan is drawn as the
# 2026 poster draws it (the lattice turned 180°), so north points to the lower right, 130° clockwise from up.
G = np.loadtxt(ROOT / '027-Kenya/sim_2026/grid_low_true.pts')[:, :2]
th = np.radians(-140.00367); Rot = np.array([[np.cos(th), np.sin(th)], [-np.sin(th), np.cos(th)]])
L = G @ Rot.T
row = np.round((L[:, 0] - L[:, 0].min()) / 0.6).astype(int); col = np.round((L[:, 1] - L[:, 1].min()) / 0.6).astype(int)
row, col = row.max() - row, col.max() - col
NX, NY = int(col.max() + 1), int(row.max() + 1)
assert len(set(zip(row, col))) == len(G)
lx = lambda v: [int(round(x)) if x < 100 else int(round(x, -1)) for x in v]  # 10 lx steps above 100 lx
DATES = [('mar', '21 mar'), ('jun', '21 jun'), ('sep', '21 sep'), ('dec', '21 dec')]
maps = {f'{d}-{h}': {'values': [lx(PM[f'{f}_21{d}_{h}']) for f in ('low', 'high')],
                     'median': [int(round(float(np.median(PM[f'{f}_21{d}_{h}'])))) for f in ('low', 'high')]}
        for d, _ in DATES for h in (9, 12, 15)}
assert maps['mar-15']['median'] == [229, 653]  # the caption's numbers
out = Path('public/projects/nairobi-office-tower/data'); out.mkdir(parents=True, exist_ok=True)
(out / 'day-maps.json').write_text(json.dumps({
    'nx': NX, 'ny': NY, 'cell': 0.6, 'north': 130, 'cells': [int(r * NX + c) for r, c in zip(row, col)],
    'floors': ['ground level', 'at 64 m'], 'dates': [{'key': d, 'label': lab} for d, lab in DATES], 'hours': [9, 12, 15],
    'start': 'mar-15', 'maps': maps}, separators=(',', ':')), encoding='utf-8')
set_interactive('nairobi-office-tower', 'day', {'type': 'floormaps', 'data': '/projects/nairobi-office-tower/data/day-maps.json'})

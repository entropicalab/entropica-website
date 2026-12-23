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

# ------------------------------------------------------------------ boylston · why winter is different: a live section
# the 2026 section drawing (posters/src/boy_panels.py section()): the building 12 m deep along the ray, the garden 22 to 34 m
# from its face, the northwest house 34 to 46 m and 4.35 m high. the sun at 9:30 on 21 december, boston logan: 17.51°
# (noaa formula; the drawing's ladybug sun gives the same 67 m / 218 ft and 59 m / 192 ft)
set_interactive('845-boylston', 'section', {'type': 'shadow-section', 'section': {
    'sun': 17.51, 'when': '9:30 on 21 december', 'width': 12, 'start': 21, 'min': 6, 'max': 24,
    'heights': [{'label': 'setbacks, 18.5 m', 'h': 18.5}, {'label': 'first proposal, 21 m', 'h': 21}],
    'zones': [{'label': 'garden', 'from': 22, 'to': 34}, {'label': 'house', 'from': 34, 'to': 46, 'h': 4.35}]}})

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
pct = lambda v: [int(round(100 * x)) for x in v]
nb = lambda n: f'{n:,}\u00a0lx'
FLOORS = ['ground level', 'at 64 m']
# the plan's linework over each floor (simulations, 261223 plan-lines, box in its json): the png covers the lattice plus
# one spare cell on each side. the web copy thickens the lines first so the partitions still read at about 4.5 px a cell
# (24 px a cell in the export). both floors have the same plate (jose, 2026-12-23)
from PIL import Image, ImageFilter
SRC = Path('C:/Entropica/00-Inactivos/027-Kenya/posters/web')
box = json.loads((SRC / '261223_nairobi-office-tower_plan-lines_v01.json').read_text(encoding='utf-8'))
assert (box['nx'], box['ny'], box['pad_cells']) == (NX, NY, 1)
lines = []
for fl in FLOORS:
    name = box['images'][fl]
    im = Image.open(SRC / name).convert('RGBA')
    r, g, b_, a = im.split()
    a = a.filter(ImageFilter.MaxFilter(5))
    im = Image.merge('RGBA', (r.filter(ImageFilter.MinFilter(5)), g.filter(ImageFilter.MinFilter(5)), b_.filter(ImageFilter.MinFilter(5)), a))
    im = im.resize((im.width // 2, im.height // 2), Image.LANCZOS)
    web = Path('public/projects/nairobi-office-tower') / name.replace('.png', '.webp')
    im.save(web, 'WEBP', lossless=True)
    lines.append('/projects/nairobi-office-tower/' + web.name)
base = {'nx': NX, 'ny': NY, 'north': 130, 'cells': [int(r * NX + c) for r, c in zip(row, col)], 'floors': FLOORS, 'lines': lines, 'linesPad': 1}
out = Path('public/projects/nairobi-office-tower/data'); out.mkdir(parents=True, exist_ok=True)

# the day, hour by hour: four dates x three hours, the median under each floor
DATES = [('mar', '21 mar'), ('jun', '21 jun'), ('sep', '21 sep'), ('dec', '21 dec')]
LXS = {'title': 'daylight at desk height (lx), with the weather of that hour', 'edges': [100, 300, 1000, 3000],
       'colors': ['#f5ead7', '#f8e0bb', '#f8d69d', '#f9bf58', '#fab21d'], 'ticks': ['100', '300', '1,000', '3,000'], 'tip': '{v}\u00a0lx at this spot'}
maps, rows = {}, []
for d, dl in DATES:
    for h in (9, 12, 15):
        med = [int(round(float(np.median(PM[f'{f}_21{d}_{h}'])))) for f in ('low', 'high')]
        maps[f'{d}|{h}'] = {'scale': 'lx', 'values': [lx(PM[f'{f}_21{d}_{h}']) for f in ('low', 'high')], 'stat': [nb(m) for m in med], 'statLabel': 'median over the floor'}
        rows.append([f'{dl}, {h}:00'] + [nb(m) for m in med])
assert maps['mar|15']['stat'] == [nb(229), nb(653)]  # the caption's numbers
(out / 'day-maps.json').write_text(json.dumps({**base,
    'axes': [{'key': 'date', 'options': [{'key': d, 'label': l} for d, l in DATES]}, {'key': 'hour', 'options': [{'key': str(h), 'label': f'{h}:00'} for h in (9, 12, 15)]}],
    'start': {'date': 'mar', 'hour': '15'}, 'scales': {'lx': LXS}, 'maps': maps,
    'table': {'caption': 'median over the floor, with the weather of that hour.', 'head': [''] + FLOORS, 'rows': rows}}, separators=(',', ':')), encoding='utf-8')
set_interactive('nairobi-office-tower', 'day', {'type': 'floormaps', 'data': '/projects/nairobi-office-tower/data/day-maps.json'})

# a year of daylight: enough daylight (300 lx), and too much (3,000 lx)
sda = [round(100 * NR[f]['sDA']) for f in ('low', 'high')]; glare = [round(100 * NR[f]['area_any_3000_250h']) for f in ('low', 'high')]
assert sda == [48, 60]  # the caption's numbers
(out / 'year-maps.json').write_text(json.dumps({**base,
    'axes': [{'key': 'measure', 'options': [{'key': 'enough', 'label': 'enough daylight'}, {'key': 'too', 'label': 'too much'}]}],
    'start': {'measure': 'enough'},
    'scales': {
        'enough': {'title': 'share of the office hours with 300 lx or more (%)', 'edges': [25, 50, 75],
                   'colors': ['#f5ead7', '#f8d69d', '#f9bf58', '#fab21d'], 'ticks': ['25', '50', '75'], 'tip': '300\u00a0lx or more for {v}% of the office hours'},
        'too': {'title': 'share of the office hours above 3,000 lx (%); 7% is 250 hours', 'edges': [2, 7, 15, 30],
                'colors': ['#f3efea', '#fde4d4', '#f6c0a8', '#ea957a', '#d36b56'], 'ticks': ['2', '7', '15', '30'], 'tip': 'above 3,000\u00a0lx for {v}% of the office hours'}},
    'maps': {'enough': {'scale': 'enough', 'values': [pct(PM[f'{f}_f300']) for f in ('low', 'high')], 'stat': [f'{v}%' for v in sda],
                        'statLabel': 'of the floor with 300 lx for half the office hours (sDA)'},
             'too': {'scale': 'too', 'values': [pct(PM[f'{f}_f3k']) for f in ('low', 'high')], 'stat': [f'{v}%' for v in glare],
                     'statLabel': 'of the floor above 3,000 lx for 250 hours or more'}},
    'table': {'caption': 'share of the floor; office hours 8:00–18:00 every day (3,650 h).', 'head': [''] + FLOORS,
              'rows': [['300 lx for half the office hours (sDA)'] + [f'{v}%' for v in sda],
                       ['above 3,000 lx for 250 h or more'] + [f'{v}%' for v in glare],
                       ['median daylight over the year'] + [nb(int(round(NR[f]['median_lx']))) for f in ('low', 'high')]]}}, separators=(',', ':')), encoding='utf-8')
set_interactive('nairobi-office-tower', 'year', {'type': 'floormaps', 'data': '/projects/nairobi-office-tower/data/year-maps.json'})

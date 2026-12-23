"""los oliu: the live sky. the two towers' outline seen from the middle of the living-room glass (boxes from the
2020 model, sim_2026/lol_sun.py), the minutes their shadow is on the glass each day (sim_2026/shadow_days.json, any
of 9 points on the glass), and the towers' monthly share of the sun on the glass (summary.json). the sun path itself
is computed in the page (NOAA formulas) for the tocumen weather station, standard time UTC−5.
  python tools/charts/los_oliu_sky.py   (run from the website folder)"""
import json, sys
from pathlib import Path
import numpy as np
from scipy.spatial import ConvexHull
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from set_interactive import set_interactive

S = Path('C:/Entropica/00-Inactivos/008-LOL/sim_2026')
TOWERS = [(-290.2, 23.2, 0, -242.2, 78.2, 150.0), (-352.6, 15.4, 0, -323.8, 55.0, 128.0)]   # lol_sun.py
GX = -13.55 - 4.30
EYE = np.array([GX - 0.05, 8.46, 1.3])          # middle of the living-room glass (lol26_panels.py)
SLUG = 'los-oliu'

def azalt(p):
    d = np.asarray(p, float) - EYE
    return np.degrees(np.arctan2(d[..., 0], d[..., 1])) % 360, np.degrees(np.arctan2(d[..., 2], np.hypot(d[..., 0], d[..., 1])))

towers = []
for x0, y0, z0, x1, y1, z1 in TOWERS:
    a, h = azalt(np.array([(x, y, z) for x in (x0, x1) for y in (y0, y1) for z in (z0, z1)]))
    pts = np.c_[a, np.maximum(h, 0)]
    towers.append([[round(float(u), 2), round(float(v), 2)] for u, v in pts[ConvexHull(pts).vertices]])
    dist = np.hypot(*(np.array([(x0 + x1) / 2, (y0 + y1) / 2]) - EYE[:2]))
    print(f'tower {z1:.0f} m: {dist:.0f} m away, top {max(p[1] for p in towers[-1]):.1f}°')
assert 32 < max(p[1] for t in towers for p in t) < 34, 'the caption says up to about 33°'

days = json.loads((S / 'shadow_days.json').read_text())
R = json.loads((S / 'summary.json').read_text())
share = [round(100 * (1 - t / o)) for o, t in zip(R['monthly']['open'], R['monthly']['towers'])]
assert share[7] == 20 and share[3] == 17, 'facts.md row 81 (august 80% still reaches the glass), april 83%'

out = Path('public/projects/los-oliu/data'); out.mkdir(parents=True, exist_ok=True)
(out / 'sky.json').write_text(json.dumps({
    'lat': 9.071, 'lon': -79.383, 'tz': -5,
    'towers': towers,
    'shadow': {d[5:]: [s, e] for d, s, e in days},     # 'mm-dd': [first, last] minute of the day
    'share': share,
}, separators=(',', ':')))
set_interactive(SLUG, 'sky', {'type': 'sky', 'data': '/projects/los-oliu/data/sky.json'})
print('los oliu: sky set,', len(days), 'days with shadow')

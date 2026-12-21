"""colour-map headers for the study pages (brand book 2026.2, color-maps.md).

real data only: each map is a window of a study's own hourly result, or of the
site's weather file, cropped to 25 days x 6 hours (square cells, 1/25 of the
width). writes src/data/colormaps.json. rerun after a study's data changes:
    python tools/colormaps.py
"""
import json, math, statistics, datetime
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DAYS, HOURS = 25, 6

RAMPS = {
    'sol': ['#f5ead7', '#f7e0ba', '#f9ca7d', '#fabf58', '#fab31e'],  # 5 classes (steps 1,2,4,5,6)
    'calor': ['#fde4d4', '#f6c0a8', '#ea957a', '#d36b56', '#b1483c', '#892a29', '#5b161a'],
    'confort': ['#014555', '#236e7d', '#5a98a0', '#96c1c3', '#dedede', '#deab8a', '#c8714f', '#a0422d', '#6b1e1b'],
}
DARK = {'calor': 4, 'confort': None}  # informational only


def classify(v, edges):
    for i, e in enumerate(edges):
        if v < e:
            return i
    return len(edges)


def best_window(values, edges, hours_from, hours_to):
    """the 25-day x 6-hour window with the most texture (spread of classes)."""
    best = None
    for h0 in range(hours_from, hours_to - HOURS + 1):
        for d0 in range(0, 365 - DAYS + 1, 2):
            cls = [classify(values[(d0 + d) * 24 + h0 + h], edges) for h in range(HOURS) for d in range(DAYS)]
            score = (len(set(cls)), statistics.pstdev(cls))
            if best is None or score > best[0]:
                best = (score, h0, d0)
    return best[1], best[2]


def day_label(d):
    t = datetime.date(2021, 1, 1) + datetime.timedelta(days=d)
    return f"{t.strftime('%b').lower()} {t.day}"


def epw_column(path, col):
    out = []
    with open(path, encoding='latin-1') as f:
        for i, line in enumerate(f):
            if i < 8:
                continue
            out.append(float(line.split(',')[col]))
    return out[:8760]


def build(slug, values, ramp, edges, labels, unit, quantity, place, tool, hours=(0, 24)):
    h0, d0 = best_window(values, edges, *hours)
    grid = [[classify(values[(d0 + d) * 24 + h0 + h], edges) for d in range(DAYS)] for h in range(HOURS)]
    raw = [values[(d0 + d) * 24 + h0 + h] for h in range(HOURS) for d in range(DAYS)]
    window = f"{day_label(d0)} – {day_label(d0 + DAYS - 1)}, {h0:02d}–{h0 + HOURS:02d} h"
    return {
        'slug': slug, 'ramp': ramp, 'colors': RAMPS[ramp], 'grid': grid, 'labels': labels, 'unit': unit,
        'window': window, 'h0': h0, 'd0': d0,
        'source': f"{quantity} · {window} · {place} · {tool}",
        'raw': raw,
    }


def hourly(rel):
    return json.loads((ROOT / 'public' / rel).read_text(encoding='utf-8'))


maps = []

# private bank offices: sun on the roof is the story; the chitré weather file
chitre = 'C:/Entropica/00-Inactivos/016-GlobalChitre/wx/PAN_HE_Chitre-Valderrama.AP.787956_TMYx.epw'
ghi = epw_column(chitre, 13)
m = build('private-bank-offices', ghi, 'sol', [200, 400, 600, 800],
          ['under 200', '200–400', '400–600', '600–800', '800 and more'], 'W/m²',
          'sun on a flat roof (global horizontal radiation), W/m²', 'chitré TMYx', 'weather file', hours=(6, 18))
v = m['raw']; m['alt'] = 'the impact of the midday sun on a flat roof in chitré, hour by hour'
m['summary'] = f"in this window a flat roof gets 600 W/m² or more in {round(100 * sum(x >= 600 for x in v) / len(v))}% of the hours."
maps.append(m)

# l12 ocean reef: the living room with no a/c, against the adaptive comfort temperature
d = hourly('projects/l12-ocean-reef/data/living-room-hourly.json')
ft = [x / 10 for x in d['cases']['design']['fromTarget']]
m = build('l12-ocean-reef', ft, 'confort', [-3.5, -2.5, -1.5, -0.5, 0.5, 1.5, 2.5, 3.5],
          ['−3.5', '−2.5', '−1.5', '−0.5', '0', '+0.5', '+1.5', '+2.5', '+3.5'], '°C',
          'living room, no a/c, the glass as built: degrees from the comfort temperature, °C', 'tocumen typical year', 'EnergyPlus', hours=(8, 22))
v = m['raw']; m['alt'] = 'the impact of the glass on comfort in the living room with no a/c, hour by hour'
m['summary'] = f"in this window the living room stays within 3.5 °C of the comfort temperature in {round(100 * sum(abs(x) <= 3.5 for x in v) / len(v))}% of the hours."
maps.append(m)

# casa castillo: indoor temperature with the parasol roof
d = hourly('projects/casa-castillo/data/main-house-hourly.json')
op = [x / 10 for x in d['cases']['design']['operative']]
m = build('casa-castillo', op, 'calor', [24, 26, 28, 30, 32, 34],
          ['under 24', '24–26', '26–28', '28–30', '30–32', '32–34', '34 and more'], '°C',
          'main house with the parasol roof: indoor temperature, °C', 'santiago de veraguas TMYx', 'EnergyPlus', hours=(6, 22))
v = m['raw']; m['alt'] = 'the impact of the parasol roof on the temperature inside the house, hour by hour'
m['summary'] = f"in this window the house is at 30 °C or more in {round(100 * sum(x >= 30 for x in v) / len(v))}% of the hours, with the parasol in place."
maps.append(m)

# manzil basit: the final room, free-running, in abu dhabi
d = hourly('projects/manzil-basit/data/room-hourly.json')
op = [x / 10 for x in d['cases']['design']['operative']]
m = build('manzil-basit', op, 'calor', [22, 25, 28, 31, 34, 37],
          ['under 22', '22–25', '25–28', '28–31', '31–34', '34–37', '37 and more'], '°C',
          'the final room, free-running: indoor temperature, °C', 'abu dhabi IWEC', 'EnergyPlus')
v = m['raw']; m['alt'] = 'the impact of the six passive moves on the temperature inside the room, hour by hour'
m['summary'] = f"in this window the final room stays under 31 °C in {round(100 * sum(x < 31 for x in v) / len(v))}% of the hours, with no a/c."
maps.append(m)

# new chautauqua institute: outdoor heat stress in singapore (utci in the shade)
d = hourly('projects/new-chautauqua-institute/data/climate-hourly.json')
u = [x / 10 for x in d['utci']]
m = build('new-chautauqua-institute', u, 'confort', [-27, -13, 0, 9, 26, 32, 38, 46],
          ['extreme cold', 'very strong cold', 'strong cold', 'moderate cold', 'no stress (9–26)', 'moderate heat (26–32)', 'strong heat (32–38)', 'very strong heat (38–46)', 'extreme heat'], '°C UTCI',
          'heat stress in the shade (UTCI), °C', 'singapore IWEC', 'ladybug tools', hours=(6, 22))
v = m['raw']; m['alt'] = 'the impact of the singapore climate on outdoor heat stress in the shade, hour by hour'
m['summary'] = f"in this window the shade is under heat stress (UTCI 26 °C or more) in {round(100 * sum(x >= 26 for x in v) / len(v))}% of the hours."
maps.append(m)

import re
nb = lambda t: re.sub(r'(\d) (W/m²|°C|h\b)', '\\1\u00a0\\2', t)
out = {}
for m in maps:
    for k in ('window', 'source', 'summary'):
        m[k] = nb(m[k])
    used = sorted({c for row in m['grid'] for c in row})
    m['key'] = [{'color': m['colors'][i], 'label': m['labels'][i]} for i in range(min(used), max(used) + 1)]
    m.pop('raw'); m.pop('labels')
    out[m['slug']] = m
    print(m['slug'], m['window'], used, '|', m['summary'])

(ROOT / 'src/data/colormaps.json').write_text(json.dumps(out, ensure_ascii=False, indent=1), encoding='utf-8')

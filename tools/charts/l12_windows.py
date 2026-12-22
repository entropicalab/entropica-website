"""l12 ocean reef: point at a window to see the heat through it.
claudia's window outlines (graphs assistant's answers 261221, 10 and 11):
  00-Inactivos/034-CasaValencia/posters/web/l12-ocean-reef_heat_windows.json
'where the heat comes in' (front: east and south) gets the outlines; the back view
(north and west) is a new panel right after it, added here if the page lacks it,
since the export does not have it yet. run after every rebuild of the page:
  python tools/charts/l12_windows.py   (run from the website folder)"""
import json, sys, yaml
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from set_interactive import set_interactive

SLUG = 'l12-ocean-reef'
J = json.loads(Path('C:/Entropica/00-Inactivos/034-CasaValencia/posters/web/l12-ocean-reef_heat_windows.json').read_text(encoding='utf-8'))

# the model's room names, as the page names them (PB ground, P1 first, P2 top floor)
ROOM = {
    'PB-CtoVisitas': 'guest room, ground floor', 'Atrio': 'atrium / stair', 'PB-BanoVisitas': 'guest bathroom, ground floor',
    'P1-BanoPrincipal': 'master bathroom', 'P1-ClosetPrincipal1': 'master closet', 'P1-CtoPrincipal': 'master bedroom',
    'P1-Bano1': 'bathroom, first floor', 'P2-Gym': 'gym', 'P2-HallDenOficina': 'den and hall, top floor',
    'P2-BanoGym': 'gym bathroom', 'PB-Comedor': 'living / dining', 'PB-Lavanderia': 'laundry',
    'PB-CtoServicio': 'service room', 'PB-Cocina': 'kitchen', 'P1-Cto1': 'bedroom 1', 'P1-Cto2': 'bedroom 2',
    'P1-Cto3': 'bedroom 3', 'P1-Bano3': 'bathroom, bedroom 3', 'P2-CtoVisitas': 'guest room, top floor',
    'P2-Condensadoras': 'condenser room',
}
SET = {'set1': 'acoustic double glass (set 1)', 'set2': 'double glass (set 2)', 'set3': 'single glass (set 3)'}
KBTU = 0.317  # kWh/m² → kBtu/ft²

def spots(view):
    out = []
    for w in J[view]['windows']:
        s, m = w['kwh_m2_yr']['single'], w['kwh_m2_yr']['mix']
        a = w['area_m2']
        head = f"{w['facade']} facade, {a:.1f} m² ({a * 10.764:.0f} ft²) of glass. heat through it a year, per m² of glass: "
        if w['glass_set_mix'] == 'set3':
            body = head + f"{s:.0f} kWh/m² ({s * KBTU:.0f} kBtu/ft²) with single glass. the mix keeps single glass here."
        else:
            body = head + (f"{s:.0f} kWh/m² ({s * KBTU:.0f} kBtu/ft²) with single glass; {m:.0f} ({m * KBTU:.0f}) with "
                           f"{SET[w['glass_set_mix']]}, {100 * (1 - m / s):.0f}% less.")
        out.append({'label': ROOM[w['room']], 'shapes': w['polygons']['single'] + w['polygons']['mix'], 'body': body})
    # same room twice (atrium, gym, bedroom 1): number the windows
    seen = {}
    for sp in out:
        seen[sp['label']] = seen.get(sp['label'], 0) + 1
    count = {}
    for sp in out:
        if seen[sp['label']] > 1:
            count[sp['label']] = count.get(sp['label'], 0) + 1
            sp['label'] = f"{sp['label']}, window {count[sp['label']]}"
    return {'type': 'hotspots', 'spots': out}

# the back view, after 'where the heat comes in'
p = Path(f'src/content/projects/en/{SLUG}.md')
_, fm, body = p.read_text(encoding='utf-8').split('---', 2)
d = yaml.safe_load(fm)
P = d['study']['panels']
if not any('_heat-back_' in x['image'] for x in P):
    i = next(i for i, x in enumerate(P) if '_heat_' in x['image'])
    P.insert(i + 1, {
        'headline': 'where the heat comes in, at the back',
        'image': f'/projects/{SLUG}/261221_l12-ocean-reef_heat-back_v01.webp', 'width': 2160, 'height': 1050,
        'alt': 'the impact of the glass mix on the heat through the north and west windows: the back of the house twice, single glass and the mix, each window colored by its heat per m² of glass.',
        'caption': 'the north and west windows, colored the same way. they take 19.2 MWh a year with single glass and 12.1 with the mix (65.5 and 41.3 MBtu), much less than the front: the north glass gets little direct sun. the mix halves the heat through the north bedroom windows and keeps single glass in the kitchen, laundry and service rooms to the west, so the west saves least.',
        'numbers': [{'value': '19.2 to 12.1', 'unit': 'MWh', 'label': 'a year through the north and west glass'}],
    })
    p.write_text(f"---\n{yaml.dump(d, allow_unicode=True, sort_keys=False, width=10000, default_flow_style=False)}---{body}", encoding='utf-8')

set_interactive(SLUG, 'heat', spots('front'))
set_interactive(SLUG, 'heat-back', spots('back'))
print('l12: outlines on 13 front and 11 back windows')

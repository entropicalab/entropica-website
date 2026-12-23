"""clickable drawings from the graphs assistant's hotspot files.
for every study panel that is still a plain image, look for '<image stem>_hotspots.json' in the
project folders' posters/web (the casa castillo format: image, width, height, units 'px of the png,
origin top-left', hotspots[{id, label, text, kind, polygon | polygons, model?}]) and set the panel to
'hotspots', with the polygons in percent of the image. panels that already have a live chart are left alone.
  python tools/charts/hotspots_from_exports.py            (run from the website folder)
  python tools/charts/hotspots_from_exports.py --dry      (list what it would set)"""
import json, sys, glob, yaml
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from set_interactive import set_interactive

DRY = '--dry' in sys.argv
# the copies of a drawing, by the last part of the export's region ids
COPY = {'before': 'before', 'block': 'block, no roof', 'design': '2021 design',
        'alone': 'glass block alone', 'roof': '+ roof', 'breezeblock': '+ roof + breezeblock',
        'with': 'with the rooflights (as designed)', 'without': 'rooflights closed'}  # the drawings' own titles
# a drawing whose tags are codes: the button says what the code is, in code order
CODES = {('casa-castillo', 'elements'): {'e1': 'sliding wall', 'e2': 'sliding wall', 'e3': 'sliding wall', 'e4': 'sliding wall',
                                          'e5': 'roof panel', 'e6': 'roof panel'}}
EXPORTS = {Path(p).name: Path(p) for p in glob.glob('C:/Entropica/00-Inactivos/*/posters/web/*_hotspots.json') + glob.glob('C:/Entropica/0[0-9][0-9]-*/posters/web/*_hotspots.json')}

done = []
for md in sorted(Path('src/content/projects/en').glob('*.md')):
    d = yaml.safe_load(md.read_text(encoding='utf-8').split('---', 2)[1])
    for p in (d.get('study') or {}).get('panels', []):
        if p.get('interactive') and p['interactive'].get('type') != 'hotspots':
            continue
        stem = Path(p['image']).stem
        src = EXPORTS.get(f'{stem}_hotspots.json')
        if not src:
            continue
        J = json.loads(src.read_text(encoding='utf-8'))
        W, H = J['width'], J['height']
        assert abs(W / H - p['width'] / p['height']) < 0.01, (stem, 'export and page image differ in shape')
        pc = lambda poly: [[round(100 * x / W, 2), round(100 * y / H, 2)] for x, y in poly]
        spots = []
        for h in J['hotspots']:
            polys = h.get('polygons') or [h['polygon']]
            s = {'label': h['label'], 'shapes': [pc(q) for q in polys], 'body': h['text']}
            if h.get('model'):
                s['model'] = h['model']
            spots.append(s)
        # one button per region: the same label and text on several copies of the drawing become one region with
        # all its shapes (845's tree crowns, l34's two copies); the same label with different text is named by its
        # copy, from the end of the export's id (jose, 2026-12-23)
        ids = [h.get('id', '') for h in J['hotspots']]
        merged, by = [], {}
        for s, hid in zip(spots, ids):
            k = (s['label'], s['body'])
            if k in by:
                by[k]['shapes'] += s['shapes']
                continue
            by[k] = s; s['_id'] = hid; merged.append(s)
        dup = {s['label'] for s in merged if sum(t['label'] == s['label'] for t in merged) > 1}
        for s in merged:
            tail = s.pop('_id').split('-')[-1]
            if dup and tail in COPY:
                s['group'] = COPY[tail]
            assert s['label'] not in dup or s.get('group'), (stem, s['label'], tail, 'name this copy in COPY')
        spots = merged
        names = CODES.get((d['slug'], stem.split('_')[2]))
        if names:
            spots = sorted(spots, key=lambda s: s['label'])
            for s in spots:
                s['label'] = f"{s['label']}, {names[s['label']]}"
        word = stem.split('_')[2]
        done.append(f"{d['slug']}: {word} ({len(spots)} regions)")
        if not DRY:
            set_interactive(d['slug'], word, {'type': 'hotspots', 'spots': spots})

print('\n'.join(done) or 'no new hotspot files')

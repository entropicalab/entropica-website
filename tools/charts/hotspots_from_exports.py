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
EXPORTS = {Path(p).name: Path(p) for p in glob.glob('C:/Entropica/00-Inactivos/*/posters/web/*_hotspots.json')}

done = []
for md in sorted(Path('src/content/projects/en').glob('*.md')):
    d = yaml.safe_load(md.read_text(encoding='utf-8').split('---', 2)[1])
    for p in (d.get('study') or {}).get('panels', []):
        if p.get('interactive'):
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
        word = stem.split('_')[2]
        done.append(f"{d['slug']}: {word} ({len(spots)} regions)")
        if not DRY:
            set_interactive(d['slug'], word, {'type': 'hotspots', 'spots': spots})

print('\n'.join(done) or 'no new hotspot files')

"""set the interactive layer of one study panel, found by a word in its image name.
  python tools/set_interactive.py <slug> <image-word> '<json spec>'
the yaml is rewritten with the converter's settings (sorted as written, wide lines)."""
import json, sys, yaml
from pathlib import Path

def set_interactive(slug, word, spec):
    import json
    spec = json.loads(json.dumps(spec, default=lambda o: o.item() if hasattr(o, 'item') else str(o)))  # numpy values become plain numbers
    p = Path(f'src/content/projects/en/{slug}.md')
    t = p.read_text(encoding='utf-8')
    _, fm, body = t.split('---', 2)
    d = yaml.safe_load(fm)
    hits = [x for x in d['study']['panels'] if f'_{word}_' in x['image']]
    assert len(hits) == 1, (slug, word, [x['image'] for x in d['study']['panels']])
    hits[0]['interactive'] = spec
    y = yaml.dump(d, allow_unicode=True, sort_keys=False, width=10000, default_flow_style=False)
    p.write_text(f'---\n{y}---{body}', encoding='utf-8')

if __name__ == '__main__':
    set_interactive(sys.argv[1], sys.argv[2], json.loads(sys.argv[3]))

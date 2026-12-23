"""santa maría office plaza: the interactive charts, from the 2026 rerun (sim_2026/energy_results.json, profiles.json).
energy only, no money (jose, 22 dec). values as in facts.md rows 62, 63, 109 (open until jose sees the page).
  python tools/charts/santa_maria_office_plaza.py   (run from the website folder)"""
import json, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from set_interactive import set_interactive

S = Path('C:/Entropica/00-Inactivos/024-GRStMaria/sim_2026')
E = json.loads((S / 'energy_results.json').read_text(encoding='utf-8'))
P = json.loads((S / 'profiles.json').read_text(encoding='utf-8'))
SLUG = 'santa-maria-office-plaza'
INK, OTHER = '#1c1c1c', '#8a8a8a'
ac = lambda c: round(E[c]['ac_kwh_m2'], 1)
pct = lambda a, b: round(100 * (b - a) / a)
sgn = lambda v: f'+{v}%' if v > 0 else f'−{-v}%'
# SV/DV single/double green (vidrio verde), SN/DN single/double black (negro)
assert (ac('SV'), ac('DV'), ac('SN'), ac('DN')) == (75.1, 68.5, 70.7, 73.9), 'facts.md rows 62, 63'

# 02 · four glasses, one building
set_interactive(SLUG, 'glasses', {
    'type': 'bars', 'decimals': 1, 'yUnit': 'kWh/m²', 'change': False,
    'yLabel': 'a/c electricity (kWh/m² a year)',
    'categories': [{'label': 'green glass', 'note': f"double: {sgn(pct(ac('SV'), ac('DV')))}"},
                   {'label': 'black glass', 'note': f"double: {sgn(pct(ac('SN'), ac('DN')))}"}],
    'bars': [{'label': 'single', 'color': OTHER, 'values': [ac('SV'), ac('SN')]},
             {'label': 'double', 'color': INK, 'values': [ac('DV'), ac('DN')]}],
})

# 03 · the second pane keeps the heat in: black glass, a year of heat through the glass
g = lambda c: round(P[c]['win_gain_mwh']); l = lambda c: round(P[c]['win_loss_mwh'])
assert (g('SN'), g('DN'), l('SN'), l('DN')) == (942, 898, 434, 273), 'facts.md row 109'
set_interactive(SLUG, 'heat', {
    'type': 'bars', 'decimals': 0, 'yUnit': 'MWh', 'change': False,
    'yLabel': 'heat through the black glass in a year (MWh)',
    'categories': [{'label': 'sun heat in', 'note': f"double: {sgn(pct(g('SN'), g('DN')))}"},
                   {'label': 'heat out', 'note': f"double: {sgn(pct(l('SN'), l('DN')))}"}],
    'bars': [{'label': 'single black', 'color': OTHER, 'values': [g('SN'), l('SN')]},
             {'label': 'double black', 'color': INK, 'values': [g('DN'), l('DN')]}],
})
print('santa maría office plaza: 2 charts set')

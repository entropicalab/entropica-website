"""melbourne house climate panel: share of 9:00-17:00 hours with no thermal stress (UTCI 9-26 °C), each month, in the sun and in the shade.
same method as 030 posters/src_261221/alv26_panels.py climate(): sun MRT from SolarCal (body fully exposed), shade MRT = air,
weather-file wind clipped 0.5-17 m/s. needs ladybug + ladybug-comfort (the ladybug tools python):
  C:/Users/joseb/ladybug_tools/python/python.exe tools/charts/melbourne_climate_lb.py
writes tools/charts/melbourne_climate.json, read by l34_melbourne.py."""
import json
from pathlib import Path
import numpy as np
from ladybug.epw import EPW
from ladybug_comfort.utci import universal_thermal_climate_index as utci
from ladybug_comfort.collection.solarcal import OutdoorSolarCal

D = Path('C:/Entropica/00-Inactivos/030-AlisonVictoria/AUS_VIC_Scoresby.Res.Inst.958670_TMYx')
e = EPW(str(next(D.glob('*.epw'))))
t = np.array(e.dry_bulb_temperature.values, float); rh = np.array(e.relative_humidity.values, float)
v = np.clip(np.array(e.wind_speed.values, float), 0.5, 17)
mrt = np.array(OutdoorSolarCal(e.location, e.direct_normal_radiation, e.diffuse_horizontal_radiation, e.horizontal_infrared_radiation_intensity,
                               e.dry_bulb_temperature, fraction_body_exposed=1.0, floor_reflectance=0.25).mean_radiant_temperature.values, float)
sh = np.array([utci(a, a, w, r) for a, w, r in zip(t, v, rh)]); su = np.array([utci(a, m, w, r) for a, m, w, r in zip(t, mrt, v, rh)])
mon = np.repeat(np.arange(12), [x * 24 for x in (31, 28, 31, 30, 31, 30, 31, 31, 30, 31, 30, 31)]); hrs = np.tile(np.arange(24), 365)
day = (hrs >= 9) & (hrs < 17)
comf = lambda u: 100 * float(((u >= 9) & (u <= 26)).mean())
w = np.isin(mon, (5, 6, 7)) & day; s = np.isin(mon, (11, 0, 1)) & day
out = dict(sun=[comf(su[(mon == m) & day]) for m in range(12)], shade=[comf(sh[(mon == m) & day]) for m in range(12)],
           winter_sun=comf(su[w]), winter_shade=comf(sh[w]), summer_sun=comf(su[s]), summer_shade=comf(sh[s]))
Path(__file__).with_name('melbourne_climate.json').write_text(json.dumps(out, indent=1))
print({k: (round(v, 1) if isinstance(v, float) else None) for k, v in out.items()})

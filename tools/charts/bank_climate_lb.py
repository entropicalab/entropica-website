"""the bank's climate panel: daytime hours (7:00-19:00) with UTCI 32 °C or more, in sun and in shade, each month.
needs ladybug + ladybug-comfort (run with the ladybug tools python):
  C:/Users/joseb/ladybug_tools/python/python.exe tools/charts/bank_climate_lb.py
same method as 016 posters/src/opb_data.py climate(): sun MRT from SolarCal, shade MRT = air, wind clipped 0.5-17 m/s.
writes tools/charts/bank_climate.json, read by manzil_nci_bank.py."""
import json
from pathlib import Path
import numpy as np
from ladybug.epw import EPW
from ladybug_comfort.utci import universal_thermal_climate_index as utci
from ladybug_comfort.collection.solarcal import OutdoorSolarCal

e = EPW('C:/Entropica/00-Inactivos/016-GlobalChitre/wx/PAN_HE_Chitre-Valderrama.AP.787956_TMYx.epw')
t = np.array(e.dry_bulb_temperature.values, float); rh = np.array(e.relative_humidity.values, float)
v = np.clip(np.array(e.wind_speed.values, float), 0.5, 17)
mrt = np.array(OutdoorSolarCal(e.location, e.direct_normal_radiation, e.diffuse_horizontal_radiation, e.horizontal_infrared_radiation_intensity,
                               e.dry_bulb_temperature, fraction_body_exposed=1.0, floor_reflectance=0.25).mean_radiant_temperature.values, float)
sh = np.array([utci(a, a, w, r) for a, w, r in zip(t, v, rh)]); su = np.array([utci(a, m, w, r) for a, m, w, r in zip(t, mrt, v, rh)])
starts = [0, 31, 59, 90, 120, 151, 181, 212, 243, 273, 304, 334]
month = np.repeat(np.arange(12), np.diff(np.r_[starts, 365]) * 24); hour = np.tile(np.arange(24), 365)
day = (hour >= 7) & (hour < 19)
out = dict(sun=[100 * float((su[day & (month == m)] >= 32).mean()) for m in range(12)],
           shade=[100 * float((sh[day & (month == m)] >= 32).mean()) for m in range(12)],
           sun_y=100 * float((su[day] >= 32).mean()), shade_y=100 * float((sh[day] >= 32).mean()))
Path(__file__).with_name('bank_climate.json').write_text(json.dumps(out, indent=1))
print(round(out['sun_y'], 1), round(out['shade_y'], 1))

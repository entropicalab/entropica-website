---
title: oak road
slug: oak-road
locale: en
eyebrow: renewables study
story: net zero on a uk roof, and the winter a battery cannot cover
lede: 'oak road is a detached brick house near manchester. the owners asked what rooftop pv could do. we rebuilt the 2022 energy model, added a heat pump, and tested three envelopes against the whole roof of pv. the roof makes the house net zero only after a deep retrofit, and even then the grid carries it through the winter: a battery moves energy from day to night, not from summer to winter.'
description: whether rooftop pv makes a uk house net zero, how much the fabric matters, and why no home battery closes the winter gap.
location: near manchester, england
year: 2026
typology: residential
featured: false
order: 17
metric:
  value: −63
  unit: '%'
  label: of the electricity as built (12,409 kWh a year) against a deep retrofit (4,567 kWh a year), both with a heat pump
study:
  keyNumbers:
  - value: 10 kWp
    label: 'on the whole roof: 6,646 kWh a year from 48 m² (515 ft²) of pv on three roof planes'
  - value: −63%
    label: of the electricity as built (12,409 kWh a year) against a deep retrofit (4,567 kWh a year), both with a heat pump
  - value: +2,079 kWh
    label: 'a year: net balance of the deep-retrofit house with the whole roof: net zero'
  - value: 407 kWh
    label: 'from the grid in december: the roof makes 115 kWh that month, the house uses 473 kWh'
  - value: −60%
    label: 'of grid import with a 10 kWh battery: 3,121 to 1,246 kWh a year; 100 kWh only reaches 1,142 kWh'
  panels:
  - headline: the sun and the heat come in opposite seasons
    image: /projects/oak-road/261218_oak-road_climate_v01.webp
    width: 2160
    height: 2200
    alt: 'the impact of manchester''s seasons on pv and heating: monthly sun on the roof slope above monthly heat demand of the house as built.'
    caption: in december the south-south-west roof slope gets 15% of its june sun. the house needs most of its heat in the same months.
    numbers:
    - value: 15%
      label: 'of june''s sun, in december: 18 against 122 kWh/m² on the best roof slope'
  - headline: the whole roof, three planes
    image: /projects/oak-road/261218_oak-road_roof_v02.webp
    width: 2160
    height: 2200
    alt: 'the impact of roof orientation on pv output: a generic isometric of the house with each roof plane coloured by its yearly sun.'
    caption: pv on all three roof planes makes 6,646 kWh a year. the north-north-east slope gets less sun, but without it the deep-retrofit house falls 328 kWh short of net zero.
    numbers:
    - value: '917'
      unit: kWh/m²
      label: 'of sun: south-south-west slope'
    - value: '892'
      unit: kWh/m²
      label: 'of sun: front hip'
    - value: '713'
      unit: kWh/m²
      label: 'of sun: north-north-east slope'
  - headline: fabric first
    image: /projects/oak-road/261218_oak-road_fabric_v01.webp
    width: 2160
    height: 2200
    alt: 'the impact of the envelope on electricity use: stacked bars of heating, hot water and appliances for three envelopes, against the yearly pv output of the whole roof.'
    caption: with a heat pump, the house as built uses almost twice what the roof can make. a part l refurbishment comes close; only a deep retrofit goes under the line.
    numbers:
    - value: 12.4 → 4.6
      unit: MWh
      label: 'a year: electricity, as built to deep retrofit'
  - headline: net zero over the year, not in winter
    image: /projects/oak-road/261218_oak-road_gap_v01.webp
    width: 2160
    height: 2200
    alt: 'the impact of the season on net zero: monthly electricity used and made by the deep-retrofit house.'
    caption: the deep-retrofit house makes 2,079 kWh more than it uses in a year, but from november to february it takes 1,478 kWh from the grid.
    numbers:
    - value: '407'
      unit: kWh
      label: from the grid in december
  - headline: what a battery can and cannot do
    image: /projects/oak-road/261218_oak-road_battery_v01.webp
    width: 2160
    height: 2200
    alt: 'the impact of battery size on grid import: grid import a year against battery size from 0 to 40 kWh, with the winter share.'
    caption: 'a 10 kWh battery cuts grid import by 60%. a battery ten times larger saves only 104 kWh more: what is left comes in winter, and zero import would need a seasonal store of about 1,189 kWh.'
    numbers:
    - value: −60%
      label: of grid import with a 10 kWh battery
    - value: 1,189
      unit: kWh
      label: of seasonal storage for zero grid import
  method:
  - 'geometry: the 2022 energy model of the house, 14 rooms, 135 m² (1,450 ft²), 42 m² (452 ft²) of glass. the 2022 model treated every room face as outside wall; the rerun joins the rooms.'
  - 'weather: manchester barton tmyx. ground under the floor: kiva 2-d model. family of four, heating to 20 °C by day and 16 °C at night, no cooling.'
  - 'envelopes (assumed, no specification available): as built, a 1970s-80s brick house with an empty cavity; part l refurbishment; deep retrofit with external insulation, triple glazing and heat-recovery ventilation.'
  - 'heat pump (assumed; the brief was pv only): air source, 40% of the ideal efficiency, flow temperature lowered in mild weather. hot water for four at 55 °C.'
  - 'pv: 75% of each roof plane after the rooflights, 21% modules, 80% system performance, sun from the weather file on each plane. battery: usable capacity, 5 kW, 95% efficient each way.'
  - 'tools: energyplus 24.2, ladybug tools, python.'
  credits: 'energy study: entrópica. the owners stay anonymous.'
---

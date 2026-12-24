---
title: new chautauqua institute
slug: new-chautauqua-institute
locale: en
kind: academic
eyebrow: academic work
story: a facade that reads the city's shadow
lede: 'the new chautauqua institute is a 2017 studio project for a research and residence building on a car-park site in central singapore, by josé barría, bhakti kothari and neeharika siram. this page follows one idea from an early version of the design: a cage of horizontal louvers that tightens as the building rises out of its neighbors'' shade. in 2026 the archived models were rerun and every number here was recomputed.'
description: in dense singapore the city shades the lower floors. louvers that tighten with height cut the sun on the glass by 71% and keep 94% daylight.
location: singapore
year: 2017
typology: mixed-use
role: team project, upenn arch 708
roleNote: josé barría, bhakti kothari, neeharika siram
status: academic project
featured: false
order: 11
tile: /projects/new-chautauqua-institute/261221_new-chautauqua-institute_tile_v01.png
loupe: /projects/new-chautauqua-institute/261221_new-chautauqua-institute_loupe_v01.png
heroImage: /projects/new-chautauqua-institute/01.jpg
detail:
  src: /projects/new-chautauqua-institute/detail.webp
  alt: 'ai visualization of a detail of the new chautauqua institute: horizontal timber louvres and planted balconies along a concrete frame'
  caption: detail · ai visualization
heroCaption: ai visualization, loosely based on the 2017 studio project
heroAlt: 'ai visualization loosely based on the new chautauqua institute: a mid-rise building wrapped in horizontal timber louvers, with planted terraces and roof solar panels, on a tree-lined street in singapore'
metric:
  value: −71
  unit: '%'
  label: 'sun on the glass behind the louvers: 389 to 114 kWh/m² a year'
  note: academic team project, university of pennsylvania, 2017. models rerun in 2026. the image is an ai visualization.
study:
  keyNumbers:
  - value: 92%
    label: of the hours of the year in heat stress, even in the shade (utci above 26 °C)
  - value: 35% → 74%
    label: 'comfortable hours in one office room: shades, better glass, natural ventilation'
  - value: 2.9×
    label: more sun on the top floor's glass than on the first, before any shading
  - value: 7–14
    label: louvers per floor, from the first floor to the top
  - value: −71%
    label: of the sun on the glass behind the louvers (389 to 114 kWh/m² a year)
  - value: 94%
    label: of the floor area with enough daylight (sDA) behind the louvers
  panels:
  - headline: hot and wet, all year
    image: /projects/new-chautauqua-institute/261220_new-chautauqua-institute_climate_v01.webp
    width: 2160
    height: 2200
    alt: 'the impact of the singapore climate on comfort outdoors: hour-by-hour charts of air temperature and of felt temperature in the shade, nearly all hours in heat stress.'
    caption: 'every hour of the year in singapore. the air averages 27.5 °C and 84% humidity, with almost no seasons. in the shade, 92% of the hours are in heat stress: the street is never cool, so shade and moving air are the tools.'
    numbers:
    - value: '27.5'
      unit: °C
      label: mean air temperature
    - value: 92%
      label: of the hours in heat stress in the shade
    interactive:
      type: heat-heatmap
      data: /projects/new-chautauqua-institute/data/climate-hourly.json
  - headline: shade first, then glass, then air
    image: /projects/new-chautauqua-institute/261220_new-chautauqua-institute_ladder_v01.webp
    width: 2160
    height: 2200
    alt: 'the impact of shades, glass and ventilation on comfort in one office room: four hour-by-hour strips, too-warm hours in dark red, comfortable hours in gray: 35, 52, 57 and 74%.'
    caption: one office room, the same weather, one change at a time. the room as built is comfortable 35% of the year. sun shades take it to 52%, better glass to 57%, and natural ventilation to 74%. shade comes first.
    numbers:
    - value: 35%
      label: the room as built
    - value: 74%
      label: with shades, better glass and natural ventilation
    interactive:
      type: waterfall
      steps:
      - label: 'the room as built: closed, clear glass'
        value: 35.0
      - label: 'sun shades: 0.7 m louvers and fins'
        value: 52.1
        group: sun
      - label: 'better glass: ASHRAE 189.1, zone 1'
        value: 56.9
        group: glass
      - label: 'natural ventilation: openings open'
        value: 74.4
        group: air
      - label: all three
        value: 74.4
      unit: '%'
      decimals: 1
      xLabel: comfortable hours in the room (% of the year)
      groups:
      - id: sun
        label: shade
        color: '#923719'
        bracket: false
      - id: glass
        label: glass
        color: '#fab31e'
        bracket: false
      - id: air
        label: air
        color: '#59718b'
        bracket: false
  - headline: the city shades the bottom, the sky burns the top
    image: /projects/new-chautauqua-institute/261220_new-chautauqua-institute_shadow_v01.webp
    interactive:
      type: lines
      xLabel: floor
      yLabel: sun on the glass, no louvers (kWh/m² a year)
      yUnit: ' kWh/m²'
      xTicks:
      - floor 1
      - floor 2
      - floor 3
      - floor 4
      - floor 5
      series:
      - label: no louvers
        points:
        - - 1
          - 208.2
        - - 2
          - 271.0
        - - 3
          - 360.9
        - - 4
          - 502.6
        - - 5
          - 602.6
    width: 2160
    height: 2200
    alt: 'the impact of the neighbors on the sun on the glass: bars of yearly sun for each floor along the height, from 208 kWh/m² on the first floor to 603 on the top floor.'
    caption: 'yearly sun on the glass of the box with no louvers, floor by floor. the first floor gets 208 kWh/m²; the top floor, above the neighbors'' 20 m roofs, gets 603: 2.9 times more. the facade does not need the same shade at every height.'
    numbers:
    - value: '208'
      unit: kWh/m²·yr
      label: first floor, no louvers
    - value: '603'
      unit: kWh/m²·yr
      label: top floor, no louvers
  - headline: louvers that tighten with height
    image: /projects/new-chautauqua-institute/261220_new-chautauqua-institute_barcode_v01.webp
    interactive:
      type: bars
      yLabel: louvers per floor
      decimals: 0
      change: false
      categories:
      - label: floor 1
        sub: 208 kWh/m²
        note: 'one more louver sits below the first floor: 50 in all'
      - label: floor 2
        sub: 271 kWh/m²
      - label: floor 3
        sub: 361 kWh/m²
      - label: floor 4
        sub: 503 kWh/m²
      - label: floor 5
        sub: 603 kWh/m²
      bars:
      - label: as drawn in 2017
        values:
        - 7
        - 7
        - 10
        - 11
        - 14
      - label: in proportion to the sun
        values:
        - 5
        - 7
        - 9
        - 13
        - 15
    width: 2160
    height: 2200
    alt: 'the impact of height on the louver spacing: the 2017 louvers at true height, paired bars per floor (as drawn and in proportion to the sun) and the sun each floor gets.'
    caption: 'the 2017 louvers at true height, and how many each floor gets: 7, 7, 10, 11, 14. dividing the 49 louvers of floors 1 to 5 in proportion to the sun on each floor gives 5, 7, 9, 13, 15. the 2017 spacing follows the sun closely.'
    numbers:
    - value: 7–14
      label: louvers per floor, as drawn
    - value: 5–15
      label: louvers per floor, in proportion to the sun
  - headline: same louvers, placed by the sun
    image: /projects/new-chautauqua-institute/261220_new-chautauqua-institute_trade_v01.webp
    interactive:
      type: lines
      xLabel: floor
      yLabel: sun on the glass behind the louvers (kWh/m² a year)
      yUnit: ' kWh/m²'
      xTicks:
      - floor 1
      - floor 2
      - floor 3
      - floor 4
      - floor 5
      series:
      - label: even spacing
        points:
        - - 1
          - 24.7
        - - 2
          - 41.4
        - - 3
          - 70.7
        - - 4
          - 139.0
        - - 5
          - 220.6
      - label: 2017 spacing
        points:
        - - 1
          - 62.2
        - - 2
          - 69.3
        - - 3
          - 103.6
        - - 4
          - 151.5
        - - 5
          - 182.6
    width: 2160
    height: 2200
    alt: 'the impact of louver spacing on the sun on the glass: steps per floor for the 2017 spacing and for even spacing.'
    caption: 'the same 50 louvers, spaced as in 2017 or evenly. with the 2017 spacing the top floor gets 17% less sun (183 against 221 kWh/m²), and the lower floors, already shaded by the city, get more sun and more daylight (62 against 25 on the first floor). over the whole facade the 2017 spacing lets in a little more sun (114 against 99): it moves the shade, it adds none.'
    numbers:
    - value: −17%
      label: of the sun on the top floor
    - value: 62 vs 25
      unit: kWh/m²·yr
      label: first floor, 2017 against even
  - headline: less glare, the same light
    image: /projects/new-chautauqua-institute/261220_new-chautauqua-institute_daylight_v01.webp
    interactive:
      type: bars
      yLabel: floor area with enough daylight, sDA (%)
      yUnit: '%'
      decimals: 0
      categories:
      - label: floor 1
        note: 'over-lit hours: 13.7% no louvers · 5.5% 2017 · 0.5% even'
      - label: floor 2
        note: 'over-lit hours: 17.0% no louvers · 4.6% 2017 · 1.2% even'
      - label: floor 3
        note: 'over-lit hours: 22.1% no louvers · 7.3% 2017 · 3.5% even'
      - label: floor 4
        note: 'over-lit hours: 30.9% no louvers · 12.2% 2017 · 9.3% even'
      - label: floor 5
        note: 'over-lit hours: 36.7% no louvers · 9.9% 2017 · 17.6% even'
      bars:
      - label: no louvers
        values:
        - 96.69
        - 99.26
        - 100
        - 100
        - 100
      - label: 2017 louvers
        values:
        - 81.99
        - 89.34
        - 98.9
        - 100
        - 100
      - label: even louvers
        values:
        - 74.82
        - 85.29
        - 99.08
        - 100
        - 100
    width: 2160
    height: 2200
    alt: 'the impact of the louvers on daylight: per-floor bars of floor area with enough daylight and of hours above 3,000 lx, for no louvers, even spacing and the 2017 spacing.'
    caption: 'daylight on every floor with no louvers, even louvers and the 2017 louvers. with the 2017 louvers, 94% of the floor area gets enough daylight (no louvers: 99%). the first floor keeps 82% against 75% with even spacing, and the over-lit hours on the top floor fall from 37% to 10%.'
    numbers:
    - value: 94%
      label: of the floor area with enough daylight, 2017 louvers
    - value: 37% → 10%
      label: over-lit hours on the top floor
  - headline: the sun stays on the louvers
    image: /projects/new-chautauqua-institute/261220_new-chautauqua-institute_street_v01.webp
    width: 2160
    height: 2200
    alt: 'the impact of the louvers on the sun on the glass, seen from the street: a perspective of the louvered box with the yearly sun on the glass, leaders to the top floor (183 kWh/m²) and the first floor (62).'
    caption: 'the box from the northeast street corner, with the yearly sun computed on the glass behind the louvers from the same camera. 389 kWh/m² a year on bare glass becomes 114: 62 on the first floor and 183 on the top floor.'
    numbers:
    - value: −71%
      label: of the sun on the glass behind the louvers
    interactive:
      type: hotspots
      spots:
      - label: floor 1
        shapes:
        - - - 42.09
            - 71.1
          - - 20.75
            - 69.6
          - - 11.78
            - 72.35
          - - 11.78
            - 70.75
          - - 20.75
            - 63.4
          - - 42.09
            - 67.42
        body: 'sun on the glass behind the louvers: 62 kWh/m² a year (20 kBtu/ft²), against 208 with no louvers (−70%). 7 louvers on this floor, 0.30 m (1 ft) deep, about every 0.57 m (1.9 ft); opaque rings in the model (the 2017 file has no material).'
      - label: floor 2
        shapes:
        - - - 42.09
            - 67.42
          - - 20.75
            - 63.4
          - - 11.78
            - 70.75
          - - 11.78
            - 69.14
          - - 20.75
            - 57.21
          - - 42.09
            - 63.75
        body: 'sun on the glass behind the louvers: 69 kWh/m² a year (22 kBtu/ft²), against 271 with no louvers (−74%). 7 louvers on this floor, 0.30 m (1 ft) deep, about every 0.57 m (1.9 ft); opaque rings in the model (the 2017 file has no material).'
      - label: floor 3
        shapes:
        - - - 42.09
            - 63.75
          - - 20.75
            - 57.21
          - - 11.78
            - 69.14
          - - 11.78
            - 67.54
          - - 20.75
            - 51.01
          - - 42.09
            - 60.07
        body: 'sun on the glass behind the louvers: 104 kWh/m² a year (33 kBtu/ft²), against 361 with no louvers (−71%). 10 louvers on this floor, 0.30 m (1 ft) deep, about every 0.40 m (1.3 ft); opaque rings in the model (the 2017 file has no material).'
      - label: floor 4
        shapes:
        - - - 42.09
            - 60.07
          - - 20.75
            - 51.01
          - - 11.78
            - 67.54
          - - 11.78
            - 65.93
          - - 20.75
            - 44.82
          - - 42.09
            - 56.39
        body: 'sun on the glass behind the louvers: 152 kWh/m² a year (48 kBtu/ft²), against 503 with no louvers (−70%). 11 louvers on this floor, 0.30 m (1 ft) deep, about every 0.36 m (1.2 ft); opaque rings in the model (the 2017 file has no material).'
      - label: floor 5
        shapes:
        - - - 42.09
            - 56.39
          - - 20.75
            - 44.82
          - - 11.78
            - 65.93
          - - 11.78
            - 64.33
          - - 20.75
            - 38.63
          - - 42.09
            - 52.71
        body: 'sun on the glass behind the louvers: 183 kWh/m² a year (58 kBtu/ft²), against 603 with no louvers (−70%). 14 louvers on this floor, 0.30 m (1 ft) deep, about every 0.29 m (0.9 ft); opaque rings in the model (the 2017 file has no material).'
  method:
  - 'climate: singapore iwec weather file (changi, 1.37° n). utci in the shade with mean radiant temperature equal to air temperature.'
  - 'office room ladder: the archived 2017 energyplus room (7 × 12 × 4 m, south glass, free-running), rerun in energyplus 9.1 for all 8,760 hours; adaptive comfort (ashrae 55, 90%), still air. the 2017 boards used the weather-file wind indoors and one june week, so they read differently. better glass: ashrae 189.1 zone 1 values (assumed).'
  - 'building: an early 2017 version of the design, a 25.0 × 51.5 m box of five floors above an open ground floor, wrapped in 50 horizontal louvers 0.30 m deep, on the 2017 site model with its neighbors. glass assumed full height at the inner face of the columns.'
  - 'sun on the glass: radiance (rcontrib), cumulative perez sky in 145 patches from the weather file, context included, no ground reflection. the even case moves the same 50 louvers to equal spacing.'
  - 'daylight: radiance two-phase daylight coefficients (577-patch sky, 6 bounces), work plane 0.75 m on a 1.5 m grid, 8-18 h. sDA = share of floor area with 300 lx or more half of the hours. assumed: glass visible transmittance 0.60, open floors with no core, reflectances 0.2 floor, 0.5 walls, 0.8 ceiling.'
  - 'north: as in the 2017 site model; the real lot runs about n30e.'
  - 'graphics redrawn in december 2026 from the saved results (sim_export): the sun by height and the daylight are shown floor by floor, and the street view reuses the november 2026 render.'
  credits: 'team: josé barría, bhakti kothari, neeharika siram. critics: william braham, mostapha sadeghipour roudsari. arch 708 environmental building design studio, university of pennsylvania, spring 2017. 2026 rerun and graphics: josé barría. this is an academic project, not an entrópica commission.'
---

---
title: casa castillo
slug: casa-castillo
locale: en
kind: client study
eyebrow: bioclimatic study
story: a parasol over the house
lede: 'casa castillo is a family country house in panamá''s dry arc. this close to the equator the sun passes almost overhead, so the design puts a second roof 0.30 m above the first: a parasol. we tested the house with and without it, and all 64 ways to set the sliding panels of its patio.'
description: a second roof 0.30 m above a house in panamá cuts the hottest roof hour by 25 °C and adds 450 comfortable hours a year, with no air-conditioning.
location: los santos, panamá
year: 2020
typology: residential
role: simulations + strategy validation
roleNote: 'design: labhaus studio'
roleNoteUrl: https://www.instagram.com/labhausstudio/
featured: true
order: 3
tile: /projects/casa-castillo/261221_casa-castillo_tile_v01.png
loupe: /projects/casa-castillo/261221_casa-castillo_loupe_v01.png
heroImage: /projects/casa-castillo/01.jpg
detail:
  src: /projects/casa-castillo/detail.webp
  alt: 'ai visualization of a detail of casa castillo: the timber underside of the roof, slatted timber sliding panels and a raised timber deck with steps'
  caption: detail · ai visualization
heroCaption: ai illustration, based on the 2020 study model
heroAlt: 'ai illustration of casa castillo, based on the 2020 study model: a long, low house on stilts under a thin flat roof, with louvered panels, on a grassy hillside among palms and trees'
metric:
  value: '+450'
  unit: h
  label: comfortable hours a year (3,441 to 3,891), no air-conditioning
  note: simulated with the local climate before construction. design by labhaus studio, simulation by entrópica.
study:
  keyNumbers:
  - value: 74%
    label: of the direct sun on a flat roof comes from higher than 45°
  - value: −99%
    label: of the yearly sun on the main roof (1,900 to 16 kWh/m²)
  - value: −25 °C
    label: on the roof surface in its hottest hour (60.4 to 35.2 °C)
  - value: −5.5 °C
    label: on the ceiling at 3–4 pm, average day of the year
  - value: +450 h
    label: comfortable hours a year (3,441 to 3,891), no air-conditioning
  - value: 418–644 kWh/m²
    label: daytime sun on the patio, best to worst of 64 panel settings (868 with no panels)
  panels:
  - headline: the sun stands over the house
    image: /projects/casa-castillo/261220_casa-castillo_sunpath_v01.webp
    width: 2160
    height: 2200
    alt: 'the impact of latitude on where the sun comes from: a sun path diagram with north up, hourly sun positions colored by air temperature, most of them inside the 45° ring.'
    caption: 'the yearly path of the sun over the site, one dot per daylight hour, colored by air temperature. at 7.8° north the sun passes almost overhead: 74% of the direct sun that falls on a flat roof comes from higher than 45°. the roof is where the heat comes in.'
    numbers:
    - value: 74%
      label: of the direct sun on a flat roof, from higher than 45°
    interactive:
      type: sunpath
      data: /projects/casa-castillo/data/sunpath.json
  - headline: a second roof, 0.30 m up
    image: /projects/casa-castillo/261220_casa-castillo_section_v01.webp
    interactive:
      type: hotspots
      spots:
      - label: parasol
        shapes:
        - - - 16.0
            - 35.55
          - - 54.67
            - 35.55
          - - 54.67
            - 35.08
          - - 16.0
            - 35.08
        body: the second roof, 0.30 m above the slab roof, with a 1.00 m overhang.
      - label: slab roof
        shapes:
        - - - 16.0
            - 37.65
          - - 54.67
            - 37.65
          - - 54.67
            - 36.95
          - - 16.0
            - 36.95
        body: the slab roof of the house. under the parasol it stays in the shade.
      - label: main house
        shapes:
        - - - 28.86
            - 50.65
          - - 48.95
            - 50.65
          - - 48.95
            - 37.65
          - - 28.86
            - 37.65
        body: the rooms of the main house, cut east to west.
      - label: walls
        shapes:
        - - - 27.9
            - 50.65
          - - 28.86
            - 50.65
          - - 28.86
            - 37.65
          - - 27.9
            - 37.65
        body: cut walls, 0.20 m.
      - label: ventilated plenum
        shapes:
        - - - 20.76
            - 53.03
          - - 88.0
            - 53.03
          - - 88.0
            - 51.35
          - - 20.76
            - 51.35
        body: 'the house and the patio deck stand on 0.5 m stilts: open air between the ground and the floors.'
      - label: patio
        shapes:
        - - - 49.9
            - 50.65
          - - 88.0
            - 50.65
          - - 88.0
            - 38.72
          - - 49.9
            - 38.72
        body: '8.00 x 19.10 m under a frame with six sliding panels: four walls and two roof panels.'
      - label: air gap
        shapes:
        - - - 16.0
            - 36.95
          - - 54.67
            - 36.95
          - - 54.67
            - 35.55
          - - 16.0
            - 35.55
        body: 0.30 m of open air between the roof and the parasol. the air moves; the sun does not.
      - label: the lowest sun
        shapes:
        - - - 16.8
            - 67.12
          - - 61.24
            - 80.21
          - - 61.24
            - 81.5
          - - 16.8
            - 68.4
        body: sun lower than 16.7° above the horizon is the only direct sun that reaches the roof over the rooms.
    width: 2160
    height: 2200
    alt: 'the impact of a second roof on the sun that reaches the house: an east-west section through the main house and the patio, raised on 0.5 m stilts, with a detail of the west edge and the lowest sun ray at 16.7°.'
    caption: the parasol covers the slab roof and its 1 m overhang, 0.30 m above it. air moves through the gap; sun lower than 16.7° above the horizon is the only direct sun that can pass under it and reach the roof over the rooms.
    numbers:
    - value: '0.30'
      unit: m
      label: gap between the roof and the parasol
    - value: 16.7°
      label: lowest sun that reaches the roof over the rooms
  - headline: the sun lands on the parasol instead
    image: /projects/casa-castillo/261220_casa-castillo_isometric_v01.webp
    interactive:
      type: hotspots
      spots:
      - label: roof of the house
        shapes:
        - - - 19.54
            - 54.82
          - - 32.53
            - 62.53
          - - 67.92
            - 43.36
          - - 54.93
            - 35.66
        body: 16 kWh/m² of sun a year under the parasol, against 1,900 without it.
      - label: parasol
        shapes:
        - - - 19.54
            - 46.67
          - - 53.85
            - 27.6
          - - 68.19
            - 35.66
          - - 33.88
            - 55.0
        body: lifted in the drawing to show the roof below. it gets 1,900 kWh/m² a year.
      - label: walls
        shapes:
        - - - 21.33
            - 55.45
          - - 46.6
            - 70.41
          - - 46.6
            - 75.69
          - - 21.33
            - 61.18
        body: the walls and the patio get the sun the parasol lets through.
      - label: patio and pool house
        shapes:
        - - - 57.62
            - 48.82
          - - 67.92
            - 43.27
          - - 80.46
            - 51.15
          - - 80.46
            - 56.53
          - - 69.0
            - 62.79
          - - 57.62
            - 69.06
        body: the patio with its panels, and the pool house. the patio sun, setting by setting, is further down.
    width: 2160
    height: 2200
    alt: 'the impact of the parasol on the sun on each surface: an exploded isometric of the house colored by yearly sun, the lifted parasol dark amber, the main roof under it pale.'
    caption: yearly sun on every surface, with the parasol lifted to show the roof under it. the parasol takes 1,900 kWh/m² a year; the main roof under it gets 16, down from 1,900 without it.
    numbers:
    - value: 1,900
      unit: kWh/m²·yr
      label: main roof, without the parasol
    - value: '16'
      unit: kWh/m²·yr
      label: main roof, under the parasol
  - headline: the roof stops burning
    image: /projects/casa-castillo/261220_casa-castillo_roof_v01.webp
    width: 2160
    height: 2200
    alt: 'the impact of the parasol on the roof surface temperature: two hour-by-hour charts of the year, without and under the parasol.'
    caption: every hour of the year on the outside face of the roof. without the parasol, the slab passes 45 °C on most afternoons and peaks at 60.4 °C. under the parasol it stays below 35.2 °C all year.
    numbers:
    - value: '60.4'
      unit: °C
      label: roof peak, without the parasol
    - value: '35.2'
      unit: °C
      label: roof peak, under the parasol
    interactive:
      type: surface-heatmap
      field: roof
      data: /projects/casa-castillo/data/main-house-hourly.json
      cases:
      - without the parasol
      - with the parasol
  - headline: the ceiling stops radiating
    image: /projects/casa-castillo/261220_casa-castillo_inside_v01.webp
    width: 2160
    height: 2200
    alt: 'the impact of the parasol on the inside surfaces: ceiling and floor temperature over an average day, with and without the parasol.'
    caption: the average day of the year, inside the main house. with the parasol, the ceiling is 5.5 °C cooler between 3 and 4 pm, the biggest gap of the day, and the floor 3.1 °C cooler. nights stay the same; the parasol works when the sun is up.
    numbers:
    - value: −5.5
      unit: °C
      label: ceiling at 3–4 pm
    - value: −3.1
      unit: °C
      label: floor at 3–4 pm
    interactive:
      type: average-day
      data: /projects/casa-castillo/data/main-house-hourly.json
      cases:
      - without the parasol
      - with the parasol
      surfaces:
      - field: ceiling
        label: ceiling
      - field: floor
        label: floor
  - headline: and the house gains 450 comfortable hours
    image: /projects/casa-castillo/261220_casa-castillo_comfort_v01.webp
    interactive:
      type: comfort-heatmap
      data: /projects/casa-castillo/data/main-house-hourly.json
      cases:
      - without the parasol
      - with the parasol
    width: 2160
    height: 2200
    alt: 'the impact of the parasol on comfort in the main house: two hour-by-hour charts of degrees from the comfort target, without and with the parasol.'
    caption: 'every hour of the year in the main house, against the adaptive comfort target. the parasol takes the edge off the afternoons: from 3,441 to 3,891 comfortable hours a year, with no air-conditioning and no credit for breeze.'
    numbers:
    - value: 3,441
      unit: h
      label: comfortable hours a year, without the parasol
    - value: 3,891
      unit: h
      label: comfortable hours a year, with the parasol
  - headline: a patio that can be reset
    image: /projects/casa-castillo/261220_casa-castillo_elements_v01.webp
    width: 2160
    height: 2200
    alt: 'the impact of six sliding panels on the patio: an isometric of the house and the patio frame, panels filled in position 0 and dashed in position 1.'
    caption: 'the patio has six sliding panels: four walls (e1–e4) and two roof panels (e5, e6). each one sits against the house or in the outer half of the patio, which gives 64 settings.'
    numbers:
    - value: '6'
      label: 'panels: four sliding walls, two sliding roof panels'
    - value: '64'
      label: 'settings: 2 positions per panel'
    interactive:
      type: hotspots
      spots:
      - label: e1, sliding wall
        shapes:
        - - - 59.09
            - 70.97
          - - 41.93
            - 61.24
          - - 41.93
            - 54.85
          - - 59.09
            - 64.57
        body: 'sliding wall on the line of the pool house north wall, 4.00 × 2.63 m (13.1 × 8.6 ft). it slides 4.00 m (13.1 ft): at 0 it closes the covered south bay next to the house; at 1 it stacks on the pool house north wall. daytime sun on the patio, mean of the 32 settings with e1 at each position: 522 kWh/m² at 0, 535 at 1. the 2020 file gives no material: the sun study takes the panel as opaque.'
      - label: e2, sliding wall
        shapes:
        - - - 72.93
            - 63.13
          - - 55.77
            - 53.4
          - - 55.77
            - 47.0
          - - 72.93
            - 56.73
        body: 'sliding wall across the middle of the patio, 4.00 × 2.63 m (13.1 × 8.6 ft). it slides 4.00 m (13.1 ft): at 0 it is against the house; at 1 it is in the outer half of the patio. daytime sun on the patio, mean of the 32 settings with e2 at each position: 528 kWh/m² at 0, 529 at 1. the 2020 file gives no material: the sun study takes the panel as opaque.'
      - label: e3, sliding wall
        shapes:
        - - - 78.83
            - 59.78
          - - 70.25
            - 54.92
          - - 61.67
            - 50.05
          - - 61.67
            - 43.65
          - - 78.83
            - 53.39
        body: 'sliding wall across the north half of the patio, 4.00 × 2.63 m (13.1 × 8.6 ft). it slides 4.00 m (13.1 ft): at 0 it is against the house; at 1 it is in the outer half of the patio. daytime sun on the patio, mean of the 32 settings with e3 at each position: 531 kWh/m² at 0, 526 at 1. the 2020 file gives no material: the sun study takes the panel as opaque.'
      - label: e4, sliding wall
        shapes:
        - - - 83.12
            - 57.35
          - - 74.54
            - 52.49
          - - 65.96
            - 47.62
          - - 65.96
            - 41.22
          - - 83.12
            - 50.95
        body: 'sliding wall at the north bay, 4.00 × 2.63 m (13.1 × 8.6 ft). it slides 4.00 m (13.1 ft): at 0 it is against the house; at 1 it stacks on the fixed wall of the north store. daytime sun on the patio, mean of the 32 settings with e4 at each position: 523 kWh/m² at 0, 534 at 1. the 2020 file gives no material: the sun study takes the panel as opaque.'
      - label: e5, roof panel
        shapes:
        - - - 45.79
            - 72.11
          - - 37.21
            - 67.25
          - - 28.63
            - 62.39
          - - 41.93
            - 54.85
          - - 50.51
            - 59.71
          - - 59.09
            - 64.57
        body: 'sliding roof panel over the south bay, at 5.70 m (18.7 ft), 4.00 × 6.20 m (13.1 × 20.3 ft). it slides 4.00 m (13.1 ft): at 0 it covers the patio next to the house; at 1 it sits on the pool house roof. daytime sun on the patio, mean of the 32 settings with e5 at each position: 459 kWh/m² at 0, 598 at 1. the 2020 file gives no material: the sun study takes the panel as opaque.'
      - label: e6, roof panel
        shapes:
        - - - 59.09
            - 64.57
          - - 50.51
            - 59.71
          - - 41.93
            - 54.85
          - - 55.77
            - 47.0
          - - 64.35
            - 51.86
          - - 72.93
            - 56.73
        body: 'sliding roof panel over the middle bay, at 5.70 m (18.7 ft), 4.00 × 6.45 m (13.1 × 21.2 ft). it slides 4.00 m (13.1 ft): at 0 it covers the patio next to the house; at 1 it is in the outer half of the patio. daytime sun on the patio, mean of the 32 settings with e6 at each position: 549 kWh/m² at 0, 508 at 1. the 2020 file gives no material: the sun study takes the panel as opaque.'
  - headline: all 64 settings, ranked by sun
    image: /projects/casa-castillo/261220_casa-castillo_settings_v01.webp
    interactive:
      type: patio
      data: /projects/casa-castillo/data/patio-64.json
    width: 2160
    height: 2200
    alt: 'the impact of the panel setting on sun on the patio: 64 small patio plans ranked from least to most sun, the 2020 setting framed.'
    caption: we ran every setting with the parasol in place. daytime sun on the patio ranges from 418 to 644 kWh/m² a year, against 868 with no panels. the best setting moves only e3 and e6 out. the 2020 setting (framed) lets in 479, 15% more than the best, and ranks 24th of 64.
    numbers:
    - value: '418'
      unit: kWh/m²·yr
      label: best setting
    - value: '644'
      unit: kWh/m²·yr
      label: worst setting
    - value: '479'
      unit: kWh/m²·yr
      label: 2020 setting, 24th of 64
    - value: '868'
      unit: kWh/m²·yr
      label: no panels
  method:
  - 'climate: santiago de veraguas (cantú airport) tmyx 2004–2018 weather file, the closest station to the site. site 7.80 n, 80.57 w.'
  - 'model: the main house (6.1 × 19.1 m) and the pool house, free-running with natural ventilation, simulated in energyplus through honeybee for grasshopper.'
  - 'design case: the same house with a second roof 0.30 m above the slab roof and its 1 m overhang. in both cases the house and the patio deck stand on 0.5 m stilts, and the house floor is open to the outdoor air. the 2020 design model also draws the air under the house as a ventilated plenum zone; a 2026 test run without that zone changes the house results by 0.1 °C at most, so the gains come from the parasol.'
  - 'comfort: ashrae 55 adaptive model, 90% acceptability band, still air. with the weather-file wind as air speed, as in the delivered study, the gain is 4,296 to 4,930 h.'
  - 'sun on surfaces and on the patio: cumulative sky (tregenza patches, direct sun binned per patch, isotropic diffuse, 0.2 ground reflectance) and ray casting on 0.5 m grids. patio at 0.9 m, 07–18 h.'
  - 'drawings: rhino make2d lines of the 2020 model; colors computed on the same geometry and view.'
  - 'check: in 2026 we reran the archived 2020 energyplus models (9.1) to recover the hourly results shown here, and reran the sun study (same numbers).'
  credits: 'study and graphics: entrópica. tools: energyplus, ladybug tools (honeybee, ladybug), rhino, python.'
---

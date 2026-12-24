---
title: manzil basit
slug: manzil-basit
locale: en
kind: client study
eyebrow: passive strategy study
story: what cools a room in the desert
lede: 'before any design, we tested one 6 × 9 × 3 m room against six passive strategies, one after the other, in the hot desert climate of abu dhabi. with no air-conditioning, the room went from 19.65% to 68.65% comfortable hours a year: 3.5 times more. air and water did 67% of that gain. blocking the sun did 33%.'
description: we tested six passive strategies on one room in abu dhabi. with no air-conditioning, comfortable hours went from 19.65% to 68.65% of the year.
location: abu dhabi, united arab emirates
year: 2020
typology: residential
role: passive strategy study + building performance simulation
roleNote: private client
status: concept
featured: false
order: 15
tile: /projects/manzil-basit/261221_manzil-basit_tile_v01.png
loupe: /projects/manzil-basit/261221_manzil-basit_loupe_v01.png
heroImage: /projects/manzil-basit/01.jpg
detail:
  src: /projects/manzil-basit/detail.webp
  alt: 'ai visualization of a detail of manzil basit: perforated geometric screens over a bay window, stone cladding and a deep roof overhang'
  caption: detail · ai visualization
heroCaption: ai visualization, based on the client's conceptual design
heroAlt: 'ai visualization of manzil basit, abu dhabi, based on the client''s conceptual design: two volumes under floating roof shades, with perforated screens over the glass'
metric:
  value: '3.5'
  unit: ×
  label: 'the comfortable hours of the base room: 1,721 to 6,014 h a year, same room, no air-conditioning'
  note: simulated with the abu dhabi climate. the images of the house are ai visualizations based on the client's conceptual design.
study:
  keyNumbers:
  - value: 3.5×
    label: the comfortable hours of the base room, same room, no air-conditioning
  - value: 19.65% → 68.65%
    label: share of the year inside the adaptive comfort band, base room to final room
  - value: 67%
    label: 'of the gain from air and water: open windows, felt air movement, evaporative cooling'
  - value: 33%
    label: 'of the gain from blocking the sun: orientation, window shading, double roof'
  - value: 14 °C
    label: median cooling available from evaporating water in the hours above 35 °C
  panels:
  - headline: the air is hot, but it is dry
    image: /projects/manzil-basit/261220_manzil-basit_climate_v01.webp
    interactive:
      type: climate-heatmap
      data: /projects/manzil-basit/data/room-hourly.json
    width: 2160
    height: 2200
    alt: 'the impact of heat and dry air on outdoor comfort in abu dhabi: two hour-by-hour charts of the year, felt temperature in the shade (heat stress on 50% of hours) and the cooling available from evaporating water.'
    caption: 'outdoors, half of the year carries heat stress, even in the shade. but the air is dry: in the hours above 35 °C, evaporating water can cool it by 14 °C (median). this is why evaporative cooling became the strongest move in the study.'
    numbers:
    - value: '14'
      unit: °C
      label: median wet-bulb depression in the hours above 35 °C
    - value: 50%
      label: of the year with heat stress outdoors, in the shade
  - headline: six moves, ranked
    image: /projects/manzil-basit/261220_manzil-basit_ladder_v01.webp
    width: 2160
    height: 2200
    alt: 'the impact of six passive moves on comfortable hours in one room: a step chart from 19.65% to 68.65% of the year, air and water steps in teal (67% of the gain), sun-blocking steps in light amber (33%), the loss hatched.'
    caption: 'each bar adds one move to the same room. orientation adds almost nothing (+1.11 points). window shading (+6.39) and a double roof (+8.72) block the sun. opening the windows alone loses 2.03 points: the desert air is hotter than the room. felt air movement (+13.36) and evaporative cooling (+21.45) do the most. the room ends at 68.65% comfortable hours, from 19.65%.'
    numbers:
    - value: '+21.45'
      unit: points
      label: evaporative cooling
    - value: '+13.36'
      unit: points
      label: felt air movement
    - value: '+8.72'
      unit: points
      label: double roof
    - value: '+6.39'
      unit: points
      label: window shading
    - value: −2.03
      unit: points
      label: windows open
    - value: '+1.11'
      unit: points
      label: orientation
    interactive:
      type: waterfall
      steps:
      - label: base room
        value: 19.6
      - label: orientation
        value: 20.8
        group: sun
      - label: window shading
        value: 27.1
        group: sun
      - label: double roof (1.5:1 shade, 0.30 m gap)
        value: 35.9
        group: sun
      - label: windows open (air exchange)
        value: 33.8
        group: air
      - label: felt air movement
        value: 47.2
        group: air
      - label: evaporative cooling
        value: 68.7
        group: air
      - label: all six moves
        value: 68.7
      unit: '%'
      decimals: 1
      xLabel: comfortable hours, no air-conditioning (% of the year)
      groups:
      - id: sun
        label: keep the sun out
        color: '#923719'
      - id: air
        label: move and cool the air
        color: '#59718b'
  - headline: every hour of the year, before and after
    image: /projects/manzil-basit/261220_manzil-basit_year_v01.webp
    interactive:
      type: comfort-heatmap
      data: /projects/manzil-basit/data/room-hourly.json
      cases:
      - base room
      - final room
      wipe: true
    width: 2160
    height: 2200
    alt: 'the impact of the six moves on every hour of the year: degrees from the comfort target in the base room (1,721 comfortable hours) and the final room (6,014), gray = comfortable.'
    caption: 'each column is a day, each row an hour. the base room is too hot almost every afternoon. the final room is comfortable most of the year: +4,293 comfortable hours. summer afternoons stay warm, and winter mornings now run cold, so the openings and the water need control on cool mornings.'
    numbers:
    - value: 1,721
      unit: h
      label: comfortable hours a year, base room
    - value: 6,014
      unit: h
      label: comfortable hours a year, final room
  - headline: a bigger roof shade beats a bigger air gap
    image: /projects/manzil-basit/261220_manzil-basit_roof_v01.webp
    width: 2160
    height: 2200
    alt: 'the impact of roof shade size and air gap on comfortable hours: three lines for 0.30, 0.60 and 0.90 m gaps rising from about 33% to 36% with shade size; the chosen case, 1.5:1 with a 0.30 m gap, gives 35.87%.'
    caption: 'we tested a second roof over the room: three sizes and three air gaps. making the shade 1.5 times the roof added 2.51 points. a lower air gap added 0.81 points at most. the roof works as a parasol first, as a ventilated cavity second.'
    numbers:
    - value: '+2.51'
      unit: points
      label: from a larger roof shade (1:1 to 1.5:1)
    - value: '0.81'
      unit: points
      label: most a lower air gap adds
    - value: 35.87%
      label: chosen roof
    interactive:
      type: curves
      series:
      - label: air gap 0.30 m
        color: '#fab31e'
        points:
        - - 1.0
          - 33.36
        - - 1.25
          - 35.1
        - - 1.5
          - 35.87
      - label: air gap 0.60 m
        color: '#1c1c1c'
        points:
        - - 1.0
          - 33.0
        - - 1.25
          - 34.79
        - - 1.5
          - 35.66
      - label: air gap 0.90 m
        color: '#8a8a8a'
        dash: true
        points:
        - - 1.0
          - 32.55
        - - 1.25
          - 34.38
        - - 1.5
          - 35.45
      ticks:
      - x: 1.0
        label: '1 : 1'
      - x: 1.25
        label: '1.25 : 1'
      - x: 1.5
        label: '1.5 : 1'
      yTicks:
      - 32
      - 33
      - 34
      - 35
      - 36
      yUnit: '%'
      decimals: 1
      yLabel: comfortable hours, still air (% of the year)
      xLabel: roof shade, as a share of the roof it covers
      table:
        head:
        - roof shade
        - gap 0.30 m
        - gap 0.60 m
        - gap 0.90 m
        rows:
        - - '1 : 1'
          - 33.4%
          - 33.0%
          - 32.5%
        - - '1.25 : 1'
          - 35.1%
          - 34.8%
          - 34.4%
        - - '1.5 : 1'
          - 35.9%
          - 35.7%
          - 35.5%
  - headline: with the room ventilated, more glass buys nothing
    image: /projects/manzil-basit/261220_manzil-basit_window_v01.webp
    interactive:
      type: lines
      series:
      - label: ''
        points:
        - - 30
          - 49.2
        - - 45
          - 47.83
        - - 50
          - 47.48
        - - 65
          - 47.08
        - - 80
          - 46.13
      xLabel: window-to-wall ratio
      yLabel: comfortable hours a year
      xUnit: '%'
      yUnit: '%'
      chosen:
      - 30
      - 49.2
    width: 2160
    height: 2200
    alt: 'the impact of glass area on comfortable hours in a cross-ventilated room: an almost flat line from 49.2% at 30% glass to 46.1% at 80%.'
    caption: in the 2020 ventilation study (a second model), going from 30% to 80% glass changed comfort by only −3.07 points. so the glass can follow views and daylight, not airflow.
    numbers:
    - value: −3.07
      unit: points
      label: from 30% to 80% glass
    - value: 49.20%
      label: 'chosen: 30% glass'
  method:
  - 'climate: abu dhabi international airport, iwec weather file (8,760 hours).'
  - 'model: one free-running 6 × 9 × 3 m room (heavy concrete walls, single clear glass, 40% glazing), simulated in energyplus through honeybee for grasshopper. the same model carries every step of the ladder.'
  - 'comfort: ashrae 55 adaptive model, 90% acceptability band (±2.5 °C around the target), monthly mean outdoor temperature.'
  - 'steps are cumulative: each strategy is added to the step before it, on one model. the 2020 deck mixed models between steps, so in 2026 we rebuilt the chain on one model; the 2020 roof study is reproduced exactly (1.5:1 shade, 0.30 m gap: 35.87%).'
  - 'ventilation is shown in two parts: windows open (openings equal to half the glass, always open, still air) and felt air movement (the comfort band widened by the air speed; the weather-file wind speed is used indoors, an upper bound). opening the windows alone lowers comfort: the desert air is hotter than the room for much of the year.'
  - 'evaporative cooling: 80% efficiency against the outdoor wet-bulb temperature, applied when the room air is above 29 °C. the 2020 envelope upgrade is not in the ladder: its archived model also changed the windows, the openings and the roof, so its effect cannot be isolated.'
  - 'check: in 2026 we reran the archived 2020 models (energyplus 9.1) and rebuilt the roof study and the ventilation step. all hourly results are in the sim_export folder.'
  credits: 'manzil basit. study and graphics: entrópica. tools: energyplus, ladybug tools (honeybee, ladybug), python.'
  figure:
    src: /projects/manzil-basit/02.jpg
    alt: 'ai visualization of manzil basit, based on the client''s conceptual design: a corner of the house with perforated screens over the glass, deep roof shades and a stone-clad entry volume'
    tag: ai visualization, based on the client's conceptual design
---

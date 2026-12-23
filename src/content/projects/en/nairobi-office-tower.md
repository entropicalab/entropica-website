---
title: nairobi office tower
slug: nairobi-office-tower
locale: en
eyebrow: daylight study
story: 'the same office floor, low and high: what the neighbors take'
lede: nairobi office tower is a tower of about 120 m (390 ft). its office floor at ground level stands between four towers of 61, 32, 14 and 10 m (200, 103, 44 and 34 ft). in 2022 we mapped the daylight of that floor at 12 moments of the year; in 2026 we ran a full year, and put the same floor at 64 m, above all the neighbors. high up, the median daylight doubles, from 274 to 538 lx. the light comes at the perimeter, with more glare at the glass; the middle of the floor stays dark at both heights.
description: how much daylight four neighbor towers take from a ground-level office floor in nairobi, against the same floor at 64 m, and what the high floor pays in glare.
location: nairobi, kenya
year: 2026
typology: commercial
featured: false
order: 7
loupe: /projects/nairobi-office-tower/261221_nairobi-office-tower_loupe_v01.png
map: /projects/nairobi-office-tower/261221_nairobi-office-tower_anchor_v01.png
metric:
  value: '48'
  unit: '%'
  label: sda of the floor at ground level (60% at 64 m)
study:
  keyNumbers:
  - value: 48%
    label: sda of the floor at ground level (60% at 64 m)
  - value: 274 lx
    label: median over the floor in office hours at ground level (538 lx at 64 m)
  - value: 229 lx
    label: median at 15:00 on 21 march at ground level (653 lx at 64 m)
  - value: 24%
    label: 'of the floor: above 3,000 lx for 250 office hours or more at 64 m (15% at ground level)'
  - value: 61 m (200 ft)
    label: the tallest neighbor, 70 m to the west-north-west
  panels:
  - headline: one floor, four neighbors
    image: /projects/nairobi-office-tower/261220_nairobi-office-tower_site_v01.webp
    width: 2160
    height: 2200
    alt: 'the impact of the neighbor towers on an office floor: a generic isometric of the floor at ground level and at 64 m, with the four neighbor towers.'
    caption: the office floor stands at ground level between towers of 61, 32, 14 and 10 m. the same floor at 64 m (210 ft) stands above them all.
    numbers:
    - value: '61'
      unit: m (200 ft)
      label: the tallest neighbor, 70 m to the west-north-west
  - headline: a year of daylight
    image: /projects/nairobi-office-tower/261220_nairobi-office-tower_year_v01.webp
    width: 2160
    height: 2200
    alt: 'the impact of floor height on daylight: two floor maps of the share of office hours with 300 lx, at ground level and at 64 m.'
    caption: 48% of the floor gets enough daylight (sda 300/50%) at ground level, 60% at 64 m. the gain is at the perimeter; the middle of the floor stays dark.
    numbers:
    - value: 48%
      label: 'sda: ground level'
    - value: 60%
      label: sda at 64 m
    interactive:
      type: floormaps
      data: /projects/nairobi-office-tower/data/year-maps.json
  - headline: the day, hour by hour
    image: /projects/nairobi-office-tower/261220_nairobi-office-tower_day_v01.webp
    width: 2160
    height: 2200
    alt: 'the impact of the neighbor towers on daylight through the day: six floor maps of illuminance on 21 march at 9, 12 and 15 h, at ground level and at 64 m.'
    caption: on 21 march the ground-level floor gets 229 lx at 15:00, against 653 lx at 64 m. the towers to the west block the low afternoon sky.
    numbers:
    - value: '229'
      unit: lx
      label: 15:00, ground level
    - value: '653'
      unit: lx
      label: 15:00, at 64 m
    interactive:
      type: floormaps
      data: /projects/nairobi-office-tower/data/day-maps.json
  - headline: too much light at the glass
    image: /projects/nairobi-office-tower/261220_nairobi-office-tower_glare_v01.webp
    width: 2160
    height: 2200
    alt: 'the impact of floor height on glare risk: the share of office hours above 3,000 lx against the distance from the glass, at ground level and at 64 m.'
    caption: at 64 m, 24% of the floor gets more than 3,000 lx for 250 office hours or more, against 15% at ground level. the high floor needs shading at the glass; the low floor needs light.
    numbers:
    - value: 24%
      label: 'of the floor: above 3,000 lx for 250 h, at 64 m'
    interactive:
      type: curves
      series:
      - label: ground level
        color: '#8a8a8a'
        points:
        - - 0.5
          - 22.5
        - - 1.5
          - 8.9
        - - 2.5
          - 2.3
        - - 3.5
          - 0.4
        - - 4.5
          - 0.0
        - - 5.5
          - 0.0
        - - 6.5
          - 0.0
        - - 7.5
          - 0.0
        - - 8.5
          - 0.0
      - label: at 64 m
        color: '#fab31e'
        points:
        - - 0.5
          - 31.4
        - - 1.5
          - 19.2
        - - 2.5
          - 5.4
        - - 3.5
          - 1.1
        - - 4.5
          - 0.2
        - - 5.5
          - 0.0
        - - 6.5
          - 0.0
        - - 7.5
          - 0.0
        - - 8.5
          - 0.0
      ticks:
      - x: 1
        label: '1'
      - x: 2
        label: '2'
      - x: 3
        label: '3'
      - x: 4
        label: '4'
      - x: 5
        label: '5'
      - x: 6
        label: '6'
      - x: 7
        label: '7'
      - x: 8
        label: 8 m
      yTicks:
      - 0
      - 10
      - 20
      - 30
      - 40
      yUnit: '%'
      xUnit: m
      decimals: 1
      yLabel: share of the office hours above 3,000 lx (%)
      xLabel: distance from the glass
      table:
        head:
        - distance from the glass
        - ground level
        - at 64 m
        rows:
        - - 0–1 m
          - 22.5%
          - 31.4%
        - - 1–2 m
          - 8.9%
          - 19.2%
        - - 2–3 m
          - 2.3%
          - 5.4%
        - - 3–4 m
          - 0.4%
          - 1.1%
        - - 4–5 m
          - 0.0%
          - 0.2%
        - - floor above 3,000 lx for 250 h or more
          - 15%
          - 24%
  method:
  - 'geometry: the 2022 model. one office floor of 1,222 m² (13,160 ft²), 2.9 m high, 147 partitions, 41 windows from 0.15 to 2.75 m (about 250 m² of glass, 42% of the wall), facade elements and the four neighbor towers. north as in the 2022 definition.'
  - 'two states: the floor at ground level, as in 2022, and the same floor at 64 m (210 ft), above the tallest neighbor.'
  - 'materials (assumed, no specification): walls and partitions 0.50, ceiling 0.80, floor 0.20, facade elements 0.15, neighbors 0.35, ground 0.20 reflectance; glass 0.60 visible transmittance.'
  - 'simulation: radiance 6.0a, 2-phase daylight coefficients, 577-patch sky, 6 bounces, nairobi kenyatta tmyx weather. grid 0.6 m (2 ft), 0.75 m (30 in) above the floor, 3,236 points.'
  - 'sda 300/50%: share of the floor with 300 lx for at least half of the office hours, 8:00 to 18:00 every day (3,650 h, as leed v4). glare risk: hours above 3,000 lx.'
  - 'point-in-time medians over the floor at 9 / 12 / 15 h. ground level: 21 mar 475 / 456 / 229, 21 jun 337 / 386 / 110, 21 sep 457 / 376 / 135, 21 dec 440 / 419 / 160 lx. at 64 m: 21 mar 724 / 677 / 653, 21 jun 556 / 650 / 553, 21 sep 601 / 498 / 428, 21 dec 677 / 528 / 391 lx.'
  credits: 'daylight study: entrópica.'
---

---
title: 845 boylston
slug: 845-boylston
locale: en
eyebrow: shadow study
story: 'new shadows on an old street: what the setbacks give back'
lede: 845 boylston street is an empty corner lot next to a street of houses. the design team asked how much sun a new building would take from the neighbors. in 2022 we answered with shadow pictures; in 2026 we turned the pictures into hours of sun lost, neighbor by neighbor, for every hour of the year. the setbacks version gives back most of the summer loss. in winter the sun is so low that it gives back almost nothing.
description: hours of sun a new building takes from each neighbor in brookline, and how much a setback design gives back in summer and in winter.
location: brookline, massachusetts, usa
year: 2026
typology: residential
featured: false
order: 9
loupe: /projects/845-boylston/261221_845-boylston_loupe_v01.png
map: /projects/845-boylston/261221_845-boylston_loupe_v01.png
metric:
  value: −1.5
  unit: h
  label: of sun a day in the northwest garden in winter with the first proposal (4.6 to 3.1 h)
study:
  keyNumbers:
  - value: −1.5 h
    label: of sun a day in the northwest garden in winter with the first proposal (4.6 to 3.1 h)
  - value: 9%
    label: of the winter loss given back to that garden by the setbacks version
  - value: 88%
    label: of the summer loss given back to the same garden by the setbacks version
  - value: −28%
    label: of the building volume in the setbacks version, for 22% less sun lost on the ground around the site
  - value: 17.5°
    label: 'sun height at 9:30 on 21 december: a 21 m roof shades 67 m (218 ft) of ground behind it'
  panels:
  - headline: the block today, in winter
    image: /projects/845-boylston/261218_845-boylston_today_v02.webp
    width: 2160
    height: 2200
    alt: 'the impact of the existing block on winter sun: a plan of hours of sun a day on the ground, december to february, with the empty lot, the trees and the neighbor houses.'
    caption: with the lot empty, the northwest garden gets 4.6 h of sun a day in winter. the trees and the tall buildings across boylston street already take part of it.
    numbers:
    - value: '4.6'
      unit: h
      label: 'of sun a day: northwest garden, winter, today'
  - headline: what the first proposal takes
    image: /projects/845-boylston/261218_845-boylston_first_v02.webp
    width: 2160
    height: 2200
    alt: 'the impact of the first proposal on winter sun: a plan of the hours of sun lost a day on the ground, december to february.'
    caption: a building of 21 m (69 ft) on the lot lines takes 1.5 h of sun a day from the northwest garden in winter, a third of what it has.
    numbers:
    - value: −1.5
      unit: h
      label: 'of sun a day: northwest garden, winter'
    - value: −134
      unit: h
      label: of sun in the winter, from 410 h
  - headline: summer against winter
    image: /projects/845-boylston/261218_845-boylston_seasons_v01.webp
    width: 2160
    height: 2200
    alt: 'the impact of the setbacks on sun lost by each neighbor: paired bars of hours lost, first proposal against setbacks version, in summer and in winter.'
    caption: 'the setbacks give back most of the summer loss, when the sun is high. in winter they give back little: the loss stays almost the same, and the east building loses a little more.'
    numbers:
    - value: 88%
      label: of the summer loss given back, northwest house
    - value: 9%
      label: of the winter loss given back, northwest house
    interactive:
      type: dumbbell
      cases:
      - first proposal
      - setbacks
      xUnit: ' h'
      xLabel: hours of sun lost in the season, against today
      rows:
      - label: northwest house · winter
        a: 134.1
        b: 121.6
        note: '22 m from the site. december to february: 410 h of sun today'
      - label: east building · winter
        a: 25.6
        b: 26.4
        note: '27 m from the site. december to february: 440 h of sun today'
      - label: west house · winter
        a: 21.8
        b: 19.1
        note: '55 m from the site. december to february: 483 h of sun today'
      - label: house farther west · winter
        a: 28.2
        b: 17.1
        note: '71 m from the site. december to february: 545 h of sun today'
      - label: long building north · winter
        a: 18.5
        b: 12.6
        note: '64 m from the site. december to february: 456 h of sun today'
      - label: northwest house · summer
        a: 18.1
        b: 2.3
        note: '22 m from the site. june to august: 797 h of sun today'
      - label: east building · summer
        a: 65.5
        b: 47.8
        note: '27 m from the site. june to august: 743 h of sun today'
      - label: west house · summer
        a: 5.6
        b: 0.8
        note: '55 m from the site. june to august: 977 h of sun today'
      - label: house farther west · summer
        a: 0.0
        b: 0.0
        note: '71 m from the site. june to august: 1054 h of sun today'
      - label: long building north · summer
        a: 0.0
        b: 0.0
        note: '64 m from the site. june to august: 1045 h of sun today'
  - headline: why winter is different
    image: /projects/845-boylston/261221_845-boylston_section_v02.webp
    width: 2160
    height: 2200
    alt: 'the impact of roof height on winter shadow length: a section along the sun ray from the building to the northwest house, with both roofs and their shadow lines.'
    caption: at 9:30 on 21 december the sun is 17.5° high. a roof at 21 m (69 ft) shades 67 m (218 ft) of ground behind it; at 18.5 m (61 ft) it still shades 59 m (192 ft). the garden starts at 22 m (72 ft).
    numbers:
    - value: 17.5°
      label: 'sun height: 21 december, 9:30'
    - value: '67'
      unit: m
      label: 'of shadow (218 ft): behind a 21 m roof'
    interactive:
      type: shadow-section
      section:
        sun: 17.51
        when: 9:30 on 21 december
        width: 12
        start: 21
        min: 6
        max: 24
        heights:
        - label: setbacks, 18.5 m
          h: 18.5
        - label: first proposal, 21 m
          h: 21
        zones:
        - label: garden
          from: 22
          to: 34
        - label: house
          from: 34
          to: 46
          h: 4.35
  - headline: what the setbacks cost and give
    image: /projects/845-boylston/261218_845-boylston_cost_v01.webp
    width: 2160
    height: 2200
    alt: 'the impact of the setbacks against the first proposal: bars of building volume, sun lost on the ground and winter sun lost in the northwest garden, as a share of the first proposal.'
    caption: the setbacks version gives up 28% of the building volume. it cuts the sun lost on the ground by 22%, and the winter sun lost in the northwest garden by 9%.
    numbers:
    - value: 72%
      label: of the volume of the first proposal
    - value: 78%
      label: of the sun lost on the ground, against the first proposal
    interactive:
      type: bars
      decimals: 0
      yUnit: '%'
      change: false
      yLabel: the setbacks version, as a share of the first proposal (%)
      categories:
      - label: building volume
        note: 18,911 of 26,185 m³
      - label: sun lost on the ground, whole year
        note: all ground in the view, outside the buildings
      - label: winter sun lost, northwest garden
        note: 122 of 134 h
      bars:
      - label: setbacks
        colors:
        - '#1c1c1c'
        - '#8a8a8a'
        - '#8a8a8a'
        values:
        - 72
        - 78
        - 91
      refs:
      - value: 100
        label: the first proposal
  method:
  - 'geometry: the 2022 rhino model of the block, as it is. neighbor houses are 4.3 m (14 ft) blocks; the ground is flat.'
  - 'states: the empty lot today, the first proposal (21 m, 69 ft, to the lot lines) and the setbacks version (18.5 m, 61 ft, pulled back from the lot lines, top step at 15.1 m, 50 ft).'
  - 'sun: every hour of the year with the sun above the horizon (4,397 h), boston logan tmy3 sun path. this is the sun the ground can get, before clouds.'
  - 'shadows: each building and tree is projected onto the ground along the sun ray, on a 0.5 m (1.6 ft) grid.'
  - 'trees: trunks block the sun. crowns pass 20% of it with leaves (may to october) and 60% without (november to april). typical values for deciduous trees, not measured.'
  - 'neighbors: the ground within 12 m (40 ft) of each building, not the legal lot lines. neighbors are named by position only.'
  credits: 'shadow study: entrópica.'
---

import { defineCollection, z } from 'astro:content';
import { glob } from 'astro/loaders';

// ============================================================
// projects collection, case studies
// one file per project; one file per locale per project.
// files live under <locale>/<slug>.md (e.g. en/lotus-hall.md, es/lotus-hall.md)
// the custom generateId keeps the locale prefix in the id so en/lotus-hall
// and es/lotus-hall don't collide.
// ============================================================
const projects = defineCollection({
  loader: glob({
    pattern: '**/*.{md,mdx}',
    base: './src/content/projects',
    generateId: ({ entry }) => entry.replace(/\.(md|mdx)$/, ''),
  }),
  schema: z.object({
    title: z.string(),
    slug: z.string(),
    locale: z.enum(['en', 'es']),
    eyebrow: z.string().optional(),
    lede: z.string(),
    // the study's story title (claudia's exports, 2026-12-20): shown under the
    // project name, which stays the h1
    story: z.string().optional(),
    // meta description; falls back to the lede
    description: z.string().optional(),
    location: z.string(),
    // year can be a number, a year range, or 'TBD' for new drafts
    year: z.union([z.number(), z.string()]),
    area: z.string().optional(),
    typology: z.enum(['residential', 'commercial', 'institutional', 'mixed-use']),
    role: z.string().optional(),
    roleNote: z.string().optional(),
    roleNoteUrl: z.string().url().optional(), // links the role note, e.g. a design collaborator
    status: z.string().optional(),
    // hero metric (single number that earned the project) — optional;
    // omit entirely for projects where there's no defensible proof to show.
    metric: z
      .object({
        value: z.string(),
        unit: z.string().optional(),
        label: z.string(),
        note: z.string().optional(),
      })
      .optional(),
    // photo handling
    heroImage: z.string().optional(),
    // overrides the default "<title>, tropical architecture in <location>" alt
    heroAlt: z.string().optional(),
    // short visible line under the hero, e.g. to flag a render as an ai visualization
    heroCaption: z.string().optional(),
    // portrait close-up (3:4) beside "what was asked", e.g. an ai detail image
    detail: z.object({ src: z.string(), alt: z.string(), caption: z.string().optional() }).optional(),
    // close-ups cut from the study graphics (handoff 261221 zoom-ins): a square tile for the
    // home page's other studies, and a round loupe shown over the card on /en/projects/
    tile: z.string().optional(),
    // the card and link-preview image when it is not the first panel (a lab note's message chart)
    cardImage: z.string().optional(),
    loupe: z.string().optional(),
    // a line about the loupe's cells, shown as its tooltip (e.g. cells from outside the study; brand close-ups.md)
    loupeNote: z.string().optional(),
    // the zoom-in map: on /en/projects/, in place of the image, for a study with no render (jose, 21 dec)
    map: z.string().optional(),
    gallery: z.array(z.object({ src: z.string(), tag: z.string().optional() })).optional(),
    // award badge (image path + caption) — appears next to the metric block
    award: z
      .object({
        logo: z.string(), // path to badge image, e.g. /projects/lotus-hall/award-paris-2024.png
        label: z.string(), // e.g. 'paris design awards · 2024 · cultural architecture'
        url: z.string().optional(), // optional outbound link
      })
      .optional(),
    // narrative
    brief: z.string().optional(),
    approach: z.string().optional(),
    // strategy stack, cumulative moves
    strategies: z
      .array(
        z.object({
          label: z.string(),
          body: z.string(),
          delta: z.string().optional(), // e.g. "-12%"
          note: z.string().optional(), // gray, after the body, e.g. "(design; not simulated)"
        })
      )
      .optional(),
    resultLabel: z.string().optional(),
    resultDelta: z.string().optional(),
    closingQuote: z.string().optional(),
    // simulation study, rendered by ProjectStudy.astro: key-numbers table,
    // one section per annotated graphic, method notes. graphics carry their
    // own legends, so they are shown whole (never cropped).
    study: z
      .object({
        keyNumbers: z.array(z.object({ value: z.string(), label: z.string() })).optional(),
        // optional image beside the key numbers (e.g. a visualization)
        figure: z.object({ src: z.string(), alt: z.string(), tag: z.string().optional() }).optional(),
        panels: z.array(
          z.object({
            // a second part of the study starts at this panel: a break with its own headline and story line
            part: z.object({ title: z.string(), lede: z.string().optional() }).optional(),
            headline: z.string(),
            image: z.string(), // web file (webp)
            width: z.number(),
            height: z.number(),
            alt: z.string(),
            caption: z.string(),
            numbers: z
              .array(z.object({ value: z.string(), unit: z.string().optional(), label: z.string() }))
              .optional(),
            // optional live chart drawn from the study's hourly data; the image
            // above stays as the no-js fallback (and the instagram poster)
            interactive: z
              .object({
                // comfort-heatmap / surface-heatmap: StudyHeatmap.astro
                // average-day: StudyAverageDay.astro · patio: StudyPatio.astro · sunpath: StudySunpath.astro
                // hotspots: StudyHotspots.astro (clickable regions over the drawing itself)
                // climate-heatmap / heat-heatmap: StudyHeatmap.astro (weather only; heat = utci heat stress) · lines: StudyLines.astro (points in this file)
                // bars: StudyBars.astro · dumbbell: StudyDumbbell.astro (values in this file)
                // curves: StudyCurves.astro (dense lines, e.g. a year of daily means) · waterfall: StudyWaterfall.astro (design steps)
                // shadow-section: StudyShadowSection.astro (roof height against shadow length; spec in 'section')
                // floormaps: StudyFloorMaps.astro (point-in-time floor maps, picked by date and hour)
                // sky: StudySky.astro (a window's sky: obstructions, the sun path on any day, shadow minutes)
                type: z.enum(['comfort-heatmap', 'surface-heatmap', 'climate-heatmap', 'average-day', 'patio', 'sunpath', 'hotspots', 'lines', 'bars', 'dumbbell', 'heat-heatmap', 'curves', 'waterfall', 'windrose', 'floormaps', 'shadow-section', 'sky']),
                section: z.object({ sun: z.number(), when: z.string(), width: z.number(), heights: z.array(z.object({ label: z.string(), h: z.number() })), start: z.number(), min: z.number(), max: z.number(), zones: z.array(z.object({ label: z.string(), from: z.number(), to: z.number(), h: z.number().optional() })) }).optional(),
                data: z.string().optional(), // json under public/ (all types but hotspots)
                cases: z.tuple([z.string(), z.string()]).optional(), // labels for the two cases (heatmaps, average-day)
                field: z.string().optional(), // surface-heatmap: which series, e.g. 'roof'
                wipe: z.boolean().optional(), // comfort-heatmap: a before-and-after wipe, the default view
                surfaces: z.array(z.object({ field: z.string(), label: z.string() })).optional(), // average-day
                spots: z
                  .array(
                    z.object({
                      label: z.string(),
                      shapes: z.array(z.array(z.tuple([z.number(), z.number()]))), // polygons, % of the image
                      body: z.string(),
                      model: z.string().optional(), // how the element was modelled, when it matters
                      group: z.string().optional(), // which copy of the drawing (as found, as designed…), when it shows the same parts more than once
                    })
                  )
                  .optional(), // hotspots
                series: z.array(z.object({ label: z.string(), color: z.string().optional(), dash: z.boolean().optional(), marker: z.boolean().optional(), points: z.array(z.tuple([z.number(), z.number()])) })).optional(), // lines, curves (curves: marker = points only, no line)
                xLabel: z.string().optional(),
                yLabel: z.string().optional(),
                xUnit: z.string().optional(),
                yUnit: z.string().optional(),
                chosen: z.tuple([z.number(), z.number()]).optional(), // lines: the point to mark
                xTicks: z.array(z.string()).optional(), // lines: text labels for the x values, in order
                categories: z.array(z.object({ label: z.string(), sub: z.string().optional(), note: z.string().optional() })).optional(), // bars
                bars: z.array(z.object({ label: z.string(), values: z.array(z.number()), color: z.string().optional(), colors: z.array(z.string()).optional() })).optional(), // bars: one per case (or per part, with stack)
                // a drawing beside the live chart (e.g. the plan the bars measure); bars only for now
                drawing: z.object({ image: z.string(), width: z.number(), height: z.number(), alt: z.string() }).optional(),
                stack: z.boolean().optional(), // bars: the bars of a category stack into one column
                refs: z.array(z.object({ value: z.number(), label: z.string() })).optional(), // bars, curves: reference lines
                ticks: z.array(z.object({ x: z.number(), label: z.string() })).optional(), // curves: x axis labels
                yTicks: z.array(z.number()).optional(), // curves
                xFmt: z.enum(['day', 'number']).optional(), // curves: day = x is the day of the year
                table: z.object({ head: z.array(z.string()), rows: z.array(z.array(z.string())) }).optional(), // curves: the numbers as text
                steps: z.array(z.object({ label: z.string(), value: z.number(), group: z.string().optional() })).optional(), // waterfall
                groups: z.array(z.object({ id: z.string(), label: z.string(), color: z.string(), bracket: z.boolean().optional() })).optional(), // waterfall
                unit: z.string().optional(), // waterfall
                sectors: z.array(z.string()).optional(), // windrose: directions, clockwise from north
                bins: z.array(z.object({ label: z.string(), color: z.string() })).optional(), // windrose: speed classes
                values: z.array(z.array(z.number())).optional(), // windrose: [sector][bin], % of all hours
                calm: z.number().optional(), // windrose
                decimals: z.number().optional(), // bars
                change: z.boolean().optional(), // bars: false hides the % change between the first two cases
                rows: z.array(z.object({ label: z.string(), a: z.number(), b: z.number(), note: z.string().optional() })).optional(), // dumbbell (labels: cases)
              })
              .optional(),
          })
        ),
        method: z.array(z.string()).optional(),
        credits: z.string().optional(),
      })
      .optional(),
    featured: z.boolean().default(false),
    comingSoon: z.boolean().default(false),
    // a study whose graphs are in progress: a hatched 'coming soon' card on /en/projects/
    studySoon: z.boolean().default(false),
    // a study that is a lab note, not a project (a generic building, an idea): lives in lab notes (/en/blog/<slug>/, one page each), not in the project lists
    resource: z.boolean().default(false),
    // one label on every project card and page (jose, 2026-12-24): an own study is never worded as client work
    kind: z.enum(['client study', 'own study', 'academic', 'competition entry']).optional(),
    // a project entrópica also designed: 'design + simulation' after the label (strategy, from jose, 24 dec)
    designed: z.boolean().optional(),
    // the page is a prompt for this sample report: the first panel and the method, then the report preview
    // and its email form, not the whole study (the glass box trap, jose 2026-12-24)
    report: z.enum(['bank', 'tower']).optional(),
    date: z.coerce.date().optional(),
    hidden: z.boolean().default(false), // temporarily pull a project from the site

    order: z.number().optional(),
  }),
});

// ============================================================
// blog collection, journal posts
// files live under <locale>/<slug>.md (e.g. en/why-we-simulate-first.md)
// ============================================================
const blog = defineCollection({
  loader: glob({
    pattern: '**/*.{md,mdx}',
    base: './src/content/blog',
    generateId: ({ entry }) => entry.replace(/\.(md|mdx)$/, ''),
  }),
  schema: z.object({
    title: z.string(),
    slug: z.string(),
    locale: z.enum(['en', 'es']),
    eyebrow: z.string().optional(),
    summary: z.string(),
    date: z.coerce.date(),
    author: z.string().default('josé barría'),
    heroImage: z.string().optional(),
    // how the hero fills the 16:10 frame: 'contain' shows a diagram whole; heroPosition picks what a photo's crop keeps (css object-position)
    heroFit: z.enum(['cover', 'contain']).optional(),
    heroPosition: z.string().optional(),
    // info band, mirrors the project meta band
    categories: z.array(z.string()).optional(),
    tags: z.array(z.string()).optional(),
    keywords: z.array(z.string()).optional(),
    draft: z.boolean().default(false),
    // live but out of search: noindex, and out of the sitemap (astro.config.mjs)
    noindex: z.boolean().default(false),
  }),
});

export const collections = { projects, blog };

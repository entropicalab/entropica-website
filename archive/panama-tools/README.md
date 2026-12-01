# panamá tools (archived 2026-12-01)

The renovation cost calculator (`/tools/cost-calculator`, `/en/tools/cost-calculator`) and the building permit flowchart (`/recursos/permisos-panama`, `/en/recursos/permisos-panama`). Jose archived them when the site became simulation-only. Their URLs now redirect to `/en/blog/` (astro.config.mjs).

To bring one back, move its page from `pages/` into `src/pages/` at the same path. Move its component and its data file (`costModel.ts`, `permitFees.ts`) into `src/components/` and `src/lib/`, then fix the import paths. Then remove its redirect.

Future tools (for example ASHRAE 90.1 Appendix G calculators) start fresh.

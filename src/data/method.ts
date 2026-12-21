// how a study is built: one source for the home page ("how it works") and
// /en/method/ (jose, 2026-12-21). every line here is something the study pages
// already state in their own method lists; check them before adding a claim.

// what a study can model: the question, then the tools in source style
export const scope = [
  { k: 'energy', v: 'annual energy use, peak cooling load and chiller size.', tool: 'energyplus · openstudio' },
  { k: 'comfort', v: 'indoor PMV (ASHRAE 55) and outdoor UTCI.', tool: 'energyplus · ladybug tools' },
  { k: 'sun', v: 'solar radiation on facades and roofs.', tool: 'radiance' },
  { k: 'daylight', v: 'useful daylight hours, sDA and ASE.', tool: 'radiance · climatestudio' },
  { k: 'airflow', v: 'wind around the building and air movement inside, with CFD.', tool: 'butterfly · openfoam' },
  { k: 'facade options', v: 'glass, louvers, screens and overhangs on the same building.', tool: 'rhino · grasshopper' },
];

// how every study is checked: four ticks, one line each
export const checks = [
  { b: 'a named starting point', t: 'every result says what it is compared with.' },
  { b: 'inputs written down', t: 'weather, schedules, set points and materials.' },
  { b: 'physics checks', t: 'loads and temperatures against what the building can do.' },
  { b: 'a last review', t: 'the lead modeler checks every model before it goes out.' },
];

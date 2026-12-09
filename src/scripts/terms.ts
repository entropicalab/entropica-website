// glossary tooltips: keep each tip inside the viewport (it opens centred on
// the term) and close an open tip on Escape.
const place = (term: HTMLElement) => {
  const tip = term.querySelector<HTMLElement>('.term-tip');
  if (!tip) return;
  tip.style.setProperty('--dx', '0px');
  const r = tip.getBoundingClientRect();
  const pad = 16;
  let dx = 0;
  if (r.left < pad) dx = pad - r.left;
  else if (r.right > innerWidth - pad) dx = innerWidth - pad - r.right;
  tip.style.setProperty('--dx', `${Math.round(dx)}px`);
};
document.querySelectorAll<HTMLElement>('.term').forEach((t) => {
  t.addEventListener('pointerenter', () => place(t));
  t.addEventListener('focus', () => place(t));
  t.addEventListener('keydown', (e) => { if (e.key === 'Escape') t.blur(); });
});

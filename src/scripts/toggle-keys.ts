// arrow keys move between toggle buttons (brand book 2026.2, website · toggle
// pair). a group = the buttons with aria-pressed that share a parent. left and
// right (and home, end) move the focus and press the button, as a click would.
document.addEventListener('keydown', (e) => {
  if (!['ArrowLeft', 'ArrowRight', 'Home', 'End'].includes(e.key)) return;
  if (e.altKey || e.ctrlKey || e.metaKey) return;
  const b = (e.target as HTMLElement | null)?.closest?.('button[aria-pressed]') as HTMLButtonElement | null;
  if (!b || !b.parentElement) return;
  const group = [...b.parentElement.querySelectorAll<HTMLButtonElement>(':scope > button[aria-pressed]')].filter((x) => !x.disabled && !x.hidden);
  if (group.length < 2) return;
  const i = group.indexOf(b);
  const n = e.key === 'Home' ? 0 : e.key === 'End' ? group.length - 1 : (i + (e.key === 'ArrowRight' ? 1 : -1) + group.length) % group.length;
  e.preventDefault();
  group[n].focus();
  group[n].click();
});
export {};

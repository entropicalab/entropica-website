// ============================================================
// home page motion (jose, 2026-12-09): motion only where it explains a
// result. numbers count up, bars draw, steps and checks arrive in order,
// headings rise once. everything is in the html at its final state; this
// script only plays the way in.
//
// contract (src/pages/en/index.astro):
//   <html class="motion">   set inline before the page paints, only when
//                            the visitor has not asked for reduced motion
//   [data-reveal]           gets .in the first time it is on screen
//   [data-count]            its number counts up from 0 when revealed;
//                            data-count-delay (ms) waits first
//   [data-bars]             its .btrack bars draw when revealed (css)
// ============================================================

declare global {
  interface Window { __motion?: boolean }
}

window.__motion = true;
const root = document.documentElement;

const countUp = (el: HTMLElement) => {
  const text = el.textContent ?? '';
  const m = text.match(/^(\D*?)(\d[\d,]*\.?\d*)(.*)$/s);
  if (!m) return;
  const [, pre, num, post] = m;
  const target = Number(num.replace(/,/g, ''));
  const decimals = (num.split('.')[1] ?? '').length;
  const delay = Number(el.dataset.countDelay ?? 0);
  const dur = 1100;
  const fmt = (v: number) => pre + v.toLocaleString('en-US', { minimumFractionDigits: decimals, maximumFractionDigits: decimals }) + post;
  el.textContent = fmt(0);
  setTimeout(() => {
    const t0 = performance.now();
    const step = (t: number) => {
      const k = Math.min(1, (t - t0) / dur);
      const e = 1 - Math.pow(1 - k, 3);
      el.textContent = k < 1 ? fmt(target * e) : text;
      if (k < 1) requestAnimationFrame(step);
    };
    requestAnimationFrame(step);
  }, delay);
};

if (root.classList.contains('motion') && 'IntersectionObserver' in window) {
  const io = new IntersectionObserver((entries) => {
    entries.forEach((e) => {
      if (!e.isIntersecting) return;
      const el = e.target as HTMLElement;
      el.classList.add('in');
      if (el.hasAttribute('data-count')) countUp(el);
      el.querySelectorAll<HTMLElement>('[data-count]').forEach(countUp);
      io.unobserve(el);
    });
  }, { threshold: 0.25, rootMargin: '0px 0px -6% 0px' });

  document.querySelectorAll('[data-reveal]').forEach((el) => io.observe(el));
} else {
  root.classList.remove('motion');
}

export {};

/* Font test only: keeps the chosen pair when the language changes, and scrolls with its neighbours. */
(() => {
  'use strict';
  const pair = document.documentElement.dataset.fonts;
  document.querySelectorAll('[data-lang]').forEach((a) => { a.href = `${a.getAttribute('href')}?pair=${pair}`; });
  if (parent === window) return;
  document.querySelectorAll('[data-lang]').forEach((a) => a.addEventListener('click', (e) => { e.preventDefault(); parent.postMessage({ lang: a.lang }, '*'); }));
  document.documentElement.classList.add('all');
  let told = -1;
  const tops = () => [...document.querySelectorAll('main > section')].map((s) => s.getBoundingClientRect().top + scrollY);
  // Place on the page = which section, and how far into it, because each font makes the page a different length
  addEventListener('scroll', () => {
    if (Math.abs(scrollY - told) < 3) return;
    const t = tops();
    const i = Math.max(0, t.findLastIndex((y) => y <= scrollY + 2));
    parent.postMessage({ i, into: (scrollY - t[i]) / ((t[i + 1] ?? document.body.scrollHeight) - t[i]) }, '*');
  }, { passive: true });
  addEventListener('message', ({ source, data }) => {
    if (source !== parent) return;
    if (data.go !== undefined) document.querySelector(data.go)?.scrollIntoView({ block: data.go.startsWith('.ppl') ? 'center' : 'start', behavior: 'instant' });
    if (data.i === undefined) return;
    const t = tops();
    told = Math.round(t[data.i] + data.into * ((t[data.i + 1] ?? document.body.scrollHeight) - t[data.i]));
    scrollTo(0, told);
  });
})();

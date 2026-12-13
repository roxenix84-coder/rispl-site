/* Terracotta: sunlight through leaves. Three behaviours, and the page is complete without any of them.
   Grow:   pictures uncover from the ground up, once, as they arrive.
   Breeze: scrolling or moving the pointer stirs the leaves and their shadows; they settle and stop.
   Light:  whatever you point at, or are reading, is in the sun. */
(() => {
  const $$ = (s, e = document) => [...e.querySelectorAll(s)];
  const root = document.documentElement;
  const still = matchMedia('(prefers-reduced-motion: reduce)');
  const saver = navigator.connection && navigator.connection.saveData;

  // Services: the row being read, pointed at or focused chooses the picture. Runs for everyone; it carries content.
  const box = document.querySelector('.svc');
  const rows = $$('[data-row]', box);
  const pics = $$('[data-pic]', box);
  let held = false;
  let shown = -1;
  const show = (i) => {
    if (i === shown) return;
    shown = i;
    rows.forEach((r, n) => r.classList.toggle('is-lit', n === i));
    pics.forEach((p, n) => p.classList.toggle('is-on', n === i));
  };
  const read = () => {
    if (held) return;
    const line = innerHeight * (innerWidth > 900 ? 0.48 : 0.62);
    let best = 0;
    let gap = Infinity;
    rows.forEach((r, i) => { const b = r.getBoundingClientRect(); const d = Math.abs((b.top + b.bottom) / 2 - line); if (d < gap) { gap = d; best = i; } });
    show(best);
  };
  rows.forEach((r, i) => {
    r.addEventListener('pointerenter', (e) => { if (e.pointerType === 'mouse') { held = true; show(i); } });
    r.addEventListener('focus', () => { held = true; show(i); });
    r.addEventListener('blur', () => { held = false; });
  });
  box.addEventListener('pointerleave', () => { held = false; });
  let near = false;
  new IntersectionObserver((l) => { near = l[0].isIntersecting; if (near) { pics.forEach((p) => { p.loading = 'eager'; }); read(); } }, { rootMargin: '400px' }).observe(box);
  addEventListener('scroll', () => { if (near) read(); }, { passive: true });
  show(0);

  if (still.matches) return;

  // Grow
  const grow = $$('[data-grow]').filter((e) => e.getBoundingClientRect().top > innerHeight * 0.9);
  const inView = new IntersectionObserver((l) => l.forEach((e) => {
    if (!e.isIntersecting && e.boundingClientRect.top > 0) return;
    e.target.classList.add('is-in');
    inView.unobserve(e.target);
  }), { rootMargin: '0px 0px -8% 0px' });
  grow.forEach((e) => { e.classList.add('will-grow'); inView.observe(e); });
  document.addEventListener('focusin', (e) => { const g = e.target.querySelector && e.target.querySelectorAll('.will-grow'); if (g) g.forEach((x) => x.classList.add('is-in')); });

  // Light: each statement brightens word by word as it is read
  const lines = $$('[data-light] li');
  lines.forEach((li) => {
    const words = li.textContent.split(' ');
    li.textContent = '';
    words.forEach((w, i) => { const s = document.createElement('span'); s.textContent = w; li.append(s, i < words.length - 1 ? ' ' : ''); });
    li.classList.add('reads');
  });
  const light = () => lines.forEach((li) => {
    const r = li.getBoundingClientRect();
    const t = Math.max(0, Math.min(1, (innerHeight * 0.86 - r.top) / (innerHeight * 0.34)));
    const n = Math.ceil(t * li.children.length);
    [...li.children].forEach((s, i) => s.classList.toggle('lit', i < n));
  });

  // Breeze: one spring, asleep unless something stirs it
  const leaves = $$('[data-breeze]');
  const stirred = [...leaves, ...$$('.hero-bg .wall')];
  const hero = document.querySelector('.hero');
  const end = document.querySelector('.end');
  let a = 0, v = 0, push = 0, ticking = false, last = scrollY, px = null;
  const near2 = (el) => { const r = el.getBoundingClientRect(); return r.bottom > -200 && r.top < innerHeight + 200; };
  const step = () => {
    push *= 0.86;
    v += (push - a) * 0.045;
    v *= 0.94;
    a += v;
    a = Math.max(-1, Math.min(1, a));
    const on = Math.abs(a) > 0.002 || Math.abs(v) > 0.002 || Math.abs(push) > 0.01;
    stirred.forEach((el) => el.style.setProperty('--breeze', on ? a.toFixed(4) : 0));
    if (on) requestAnimationFrame(step); else ticking = false;
  };
  const stir = (f) => {
    push = Math.max(-1.4, Math.min(1.4, push + f));
    if (!ticking) { ticking = true; requestAnimationFrame(step); }
  };
  const shadeBox = document.querySelector('.svc');
  const revBox = document.querySelector('.rev');
  const drift = (el, name) => { const r = el.getBoundingClientRect(); el.style.setProperty(name, (Math.max(-1, Math.min(1, (r.top + r.height / 2 - innerHeight / 2) / innerHeight))).toFixed(3)); };
  addEventListener('scroll', () => {
    const d = scrollY - last;
    last = scrollY;
    light();
    if (near2(hero) || near2(end)) stir(d * 0.006);
    if (!saver) [shadeBox, revBox, end].forEach((el) => near2(el) && drift(el, '--pass'));
  }, { passive: true });
  if (matchMedia('(hover: hover)').matches && leaves.length) [hero, end].forEach((el) => {
    el.addEventListener('pointermove', (e) => { if (px !== null) stir((e.clientX - px) * 0.0035); px = e.clientX; }, { passive: true });
    el.addEventListener('pointerleave', () => { px = null; });
  });
  light();
  root.classList.add('sunup');
  setTimeout(() => stir(0.9), 250);
})();

/* Hero parallax: how far the page has moved, in screens, for the CSS. */
(() => {
  const hero = document.querySelector('.hero');
  if (!hero || matchMedia('(prefers-reduced-motion:reduce)').matches) return;
  let waiting = false;
  addEventListener('scroll', () => {
    if (waiting || scrollY > innerHeight * 1.5) return;
    waiting = true;
    requestAnimationFrame(() => { waiting = false; hero.style.setProperty('--scroll', Math.min(scrollY / innerHeight, 1.5).toFixed(3)); });
  }, { passive: true });
})();

/* inner.js: the little an inner page does by itself: the header steps aside, the sun beside the page shows where you are,
   headings take the light once, drawings draw once, the sun goes down the line of a list of steps, and a page made for paper can be printed.
   The page is complete without this file. hand.js adds what the visitor's hand can do. */
(() => {
  'use strict';
  const root = document.documentElement, $ = (s, e = document) => e.querySelector(s), $$ = (s, e = document) => [...e.querySelectorAll(s)];
  const clamp = (x, a = 0, b = 1) => Math.min(b, Math.max(a, x));
  const perFrame = (fn) => { let waiting = false; return () => { if (waiting) return; waiting = true; requestAnimationFrame(() => { waiting = false; fn(); }); }; };
  const topOf = (el) => el.getBoundingClientRect().top + scrollY;
  /* parts of a screen */
  const READING_LINE = .56, MARK_LINE = .45, DEEP_AFTER = .5;
  /* pixels */
  const SCROLL_SLIP = 6, HEADER_LINE = 40, SUN = 13, RAIL_END = 14, NEAR = 200;
  const onScroll = (fn) => { addEventListener('scroll', fn, { passive: true }); addEventListener('resize', fn); fn(); };
  const under = (things, x, y) => things.some((t) => { const r = t.getBoundingClientRect(); return r.top < y && r.bottom > y && r.left <= x && r.right >= x; });

  /* The header steps aside while reading down and returns on the way up; over a dark part it turns dark */
  const header = () => {
    const top = $('[data-top]'), nights = $$('.dark,.foot'); let before = scrollY;
    top.classList.add('is-solid');
    onScroll(perFrame(() => {
      const y = scrollY, deep = y > innerHeight * DEEP_AFTER;
      top.classList.toggle('is-night', under(nights, innerWidth / 2, HEADER_LINE)); root.classList.toggle('deep', deep);
      if (Math.abs(y - before) <= SCROLL_SLIP) return;
      const down = y > before && deep; top.classList.toggle('is-away', down); root.classList.toggle('down', down); before = y;
    }));
  };

  /* The sun beside the page: how far down the page you are. It can be dragged; a plain click still goes to that part */
  const day = () => {
    const rail = $('.day'); if (!rail) return;
    const sun = $('i', rail), marks = $$('a', rail), places = marks.map((m) => $(m.getAttribute('href')) || document.body), pale = $$('.dark,.foot,.open-pic');
    const SLIP = 5, CLICK_AFTER_DRAG = 300; let here = -1, drag = null, dropped = 0;
    const long = () => rail.clientHeight - 2 * RAIL_END;
    const tops = () => places.map((p, i) => (i ? topOf(p) - innerHeight * MARK_LINE : 0));
    onScroll(perFrame(() => {
      const far = long(); if (far <= 0) return; /* not shown on this screen */
      const y = scrollY, at = tops(), box = rail.getBoundingClientRect();
      rail.classList.toggle('is-pale', under(pale, box.left + box.width / 2, innerHeight / 2));
      let n = 0; while (n < at.length - 1 && at[n + 1] <= y) n++;
      const part = n < at.length - 1 ? clamp((y - at[n]) / Math.max(1, at[n + 1] - at[n])) : 0;
      sun.style.setProperty('--sun', `${((n + part) / (at.length - 1) * far).toFixed(1)}px`);
      if (n !== here) { here = n; marks.forEach((m, i) => (i === n ? m.setAttribute('aria-current', 'true') : m.removeAttribute('aria-current'))); }
    }));
    const drop = () => { if (drag && drag.on) { dropped = performance.now(); rail.classList.remove('is-held'); } drag = null; };
    /* a pointer the browser will not let us hold (released meanwhile) simply is not a drag */
    const take = (id) => { try { rail.setPointerCapture(id); return true; } catch (e) { return false; } };
    rail.addEventListener('pointerdown', (e) => { if (e.button === 0) drag = { y: e.clientY, on: false }; });
    rail.addEventListener('pointermove', (e) => {
      if (!drag) return;
      if (e.buttons === 0) { drop(); return; }
      if (!drag.on) {
        if (Math.abs(e.clientY - drag.y) < SLIP) return;
        if (!take(e.pointerId)) { drag = null; return; }
        drag = { ...drag, on: true }; rail.classList.add('is-held');
      }
      const at = tops(), to = clamp((e.clientY - rail.getBoundingClientRect().top - RAIL_END) / long()) * (at.length - 1), n = Math.min(at.length - 2, Math.floor(to));
      scrollTo({ top: at[n] + (to - n) * (at[n + 1] - at[n]), behavior: 'instant' });
    });
    for (const end of ['pointerup', 'pointercancel', 'lostpointercapture']) rail.addEventListener(end, drop);
    rail.addEventListener('click', (e) => { if (performance.now() - dropped < CLICK_AFTER_DRAG) e.preventDefault(); }, true);
    rail.addEventListener('dragstart', (e) => e.preventDefault());
  };

  /* Headings take the light once, and drawings draw once, when they come into view */
  const lights = () => {
    if (!('IntersectionObserver' in window)) return;
    const once = (name, margin) => new IntersectionObserver((seen, watch) => seen.forEach((e) => { if (e.isIntersecting) { e.target.classList.add(name); watch.unobserve(e.target); } }), { rootMargin: margin });
    const lit = once('lit', '0px 0px -14% 0px'), drawn = once('seen', '0px 0px -26% 0px');
    $$('[data-lit]').forEach((h) => lit.observe(h)); $$('[data-seen]').forEach((d) => drawn.observe(d));
    root.classList.add('live');
  };

  /* A list of steps: the sun goes down its line as the steps are read, and each step it has passed keeps its light */
  const ways = () => {
    if (!root.classList.contains('mo')) return;
    $$('[data-way]').forEach((list) => {
      const steps = $$(':scope>li', list); list.classList.add('live');
      onScroll(perFrame(() => {
        const r = list.getBoundingClientRect(); if (r.bottom < -NEAR || r.top > innerHeight + NEAR) return;
        const at = clamp((innerHeight * READING_LINE - r.top) / r.height) * (r.height - SUN);
        list.style.setProperty('--sun', `${at.toFixed(1)}px`);
        steps.forEach((s) => s.classList.toggle('is-past', s.offsetTop + s.offsetHeight / 2 <= at + SUN));
      }));
    });
  };

  /* A page made to be shared on paper offers a button for it */
  const paper = () => $$('button[data-print]').forEach((b) => { b.hidden = false; b.addEventListener('click', () => print()); });

  /* On a phone the round "Ask us" button steps aside while a page's own buttons are in view, so it never lies on them */
  const aside = () => {
    const ask = $('[data-chat]'), own = $$('.open .calls, .talk .calls, .enq');
    if (!ask || !own.length) return;
    const seen = own.map(() => false);
    const watch = new IntersectionObserver((news) => {
      news.forEach((n) => { seen[own.indexOf(n.target)] = n.isIntersecting; });
      ask.classList.toggle('is-aside', seen.some(Boolean));
    });
    own.forEach((el) => watch.observe(el));
  };

  for (const start of [header, day, lights, ways, paper, aside]) {
    try { start(); } catch (e) { console.error('A part of the page could not start; the plain page stays.', e); }
  }
})();

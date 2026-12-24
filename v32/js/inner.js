/* RISPL v32, inner pages: openings, and one small interface per section that needs one.
   Everything here adds to a page that is already complete without it. */
(() => {
  'use strict';
  const R = window.RISPL;
  if (!R) return;
  const { $, $$, still, fine, lenis, lines, enter, START, store, own } = R;
  const phone = matchMedia('(max-width:900px)');
  const once = (el, start = START) => ({ trigger: el, start, once: true });
  const shot = (m) => $('img, video', m) || m.firstElementChild;      // the picture itself: an <img> sits inside a <picture> that has no box of its own

  /* ---------- after the form: the thank-you words are shown only in the tab that really sent that form ---------- */
  const thanks = $('template[data-sent]');
  if (thanks && store.get('rispl-sent') === thanks.dataset.sent) {
    const sec = thanks.closest('section');
    sec.replaceChildren(thanks.content.cloneNode(true));
    document.title = sec.dataset.title || document.title;
  }

  /* ---------- openings: words rise, the picture opens, thin lines draw ---------- */
  const tops = $$('.half,.flat,.art-top,.desk,.atlas.first,.talk.first');
  enter.push(() => {
    if (still || own) return;                          // on a first visit the style sheet runs these, timed to its own curtain
    tops.forEach((t) => {
      $$('[data-in-l]', t).forEach((el) => lines(el, { delay: 0.1 }));
      gsap.fromTo($$('[data-in]', t), { y: 18, opacity: 0 }, { y: 0, opacity: 1, duration: 0.95, stagger: 0.09, delay: 0.25, ease: 'power3.out', clearProps: 'transform' });
      const m = $('[data-half-m] > div', t);
      if (m) {
        gsap.fromTo(m, { clipPath: 'inset(100% 0% 0% 0%)' }, { clipPath: 'inset(0% 0% 0% 0%)', duration: 1.35, ease: 'power4.out', onComplete: () => { m.style.clipPath = 'none'; } });
        gsap.fromTo(shot(m), { scale: 1.25 }, { scale: t.matches('.face') ? 1 : 1.08, duration: 1.7, ease: 'power3.out' });   // a portrait rests at its own size, so no head is cut
      }
      gsap.fromTo($$('[data-draw] path', t), { strokeDashoffset: 1 }, { strokeDashoffset: 0, duration: 2.6, stagger: 0.04, ease: 'power2.inOut' });
      gsap.from($$('[data-map-in] .st', t), { scale: 0.6, autoAlpha: 0, transformOrigin: '50% 50%', duration: 1, stagger: 0.08, delay: 0.3, ease: 'power3.out' });
    });
  });
  if (!still) {
    if (!own) $$('[data-draw] path').forEach((p) => { p.setAttribute('pathLength', '1'); gsap.set(p, { strokeDasharray: 1, strokeDashoffset: 1 }); });
    $$('[data-half-m] > div').forEach((m) => {
      if (!own) gsap.set(m, { clipPath: 'inset(100% 0% 0% 0%)' });
      gsap.to(shot(m), { yPercent: 7, ease: 'none', scrollTrigger: { trigger: m.closest('section'), start: 'top top', end: 'bottom top', scrub: true } });
    });
    $$('[data-draw] svg').forEach((s) => gsap.to(s, { yPercent: 12, ease: 'none', scrollTrigger: { trigger: s.closest('section'), start: 'top top', end: 'bottom top', scrub: true } }));
    $$('[data-drift]').forEach((m) => gsap.fromTo(m, { yPercent: -5 }, { yPercent: 5, ease: 'none', scrollTrigger: { trigger: m.parentElement, start: 'top bottom', end: 'bottom top', scrub: true } }));
  }

  /* ---------- chapters: the picture follows the step you are reading ---------- */
  $$('[data-chap]').forEach((box) => {
    const shots = $$('.chap-s > div', box); const steps = $$('[data-shot]', box);
    const show = (step) => {
      const i = Number(step.dataset.shot);
      steps.forEach((s) => s.classList.toggle('on', s === step));
      shots.forEach((s, k) => { s.style.zIndex = k === i ? 2 : 1; s.classList.toggle('on', k === i); });
    };
    const mid = () => innerHeight / 2;                 // everything above the middle counts as read, so a fast flick cannot skip a step
    const io = new IntersectionObserver(() => show([...steps].reverse().find((s) => s.getBoundingClientRect().top < mid()) || steps[0]), { rootMargin: '99999px 0px -50% 0px' });
    steps.forEach((s) => io.observe(s));
    show(steps[0]);
  });

  if (!still) $$('.chap-b').forEach((b) => gsap.to(b, { scaleY: 1, ease: 'none', scrollTrigger: { trigger: b.parentElement, start: 'top 50%', end: 'bottom 50%', scrub: true } }));

  /* ---------- choice pills shared by three interfaces ---------- */
  const press = (pills, on) => pills.forEach((p) => { p.classList.toggle('on', p === on); p.setAttribute('aria-pressed', String(p === on)); });

  $$('[data-cmp]').forEach((box) => {                  // plans side by side; one at a time on a phone
    const pills = $$('.cmp-pick [data-plan]', box);
    pills.forEach((p) => p.addEventListener('click', () => { press(pills, p); $('.cmp-t', box).dataset.cmp = p.dataset.plan; }));
  });

  $$('[data-pick]').forEach((box) => {                 // how far apart to plant
    const pills = $$('[data-plan]', box); const panels = $$('[data-panel]', box);
    $$('.sp-m svg', box).forEach((s) => $$('circle', s).forEach((c) => { c.style.transitionDelay = `${((+c.getAttribute('cx') + +c.getAttribute('cy')) / 840) * 0.5}s`; }));
    pills.forEach((p) => p.addEventListener('click', () => { press(pills, p); panels.forEach((x) => x.classList.toggle('on', x.dataset.panel === p.dataset.plan)); }));
  });

  $$('[data-filter]').forEach((box) => {               // projects by kind
    const pills = $$('[data-kind].pill', box); const items = $$('li[data-kind]', box); const say = $('[data-count]', box);
    const pick = (p) => {
      press(pills, p);
      const seen = items.filter((li) => { li.hidden = !!p.dataset.kind && li.dataset.kind !== p.dataset.kind; return !li.hidden; });
      const grid = items[0].parentElement; if (p.dataset.kind) grid.dataset.n = seen.length; else delete grid.dataset.n;
      if (say) say.textContent = `${seen.length} ${seen.length === 1 ? 'planting' : 'plantings'}`;
      if (!still) gsap.fromTo(seen, { y: 26, opacity: 0 }, { y: 0, opacity: 1, duration: 0.7, stagger: 0.05, ease: 'power3.out', clearProps: 'transform,opacity' });
      R.remeasure();
    };
    pills.forEach((p) => p.addEventListener('click', () => pick(p)));
  });

  /* ---------- sapling checks: five points on the plant, five lines beside it ---------- */
  $$('[data-checks]').forEach((box) => {
    const spots = $$('[data-spot]', box); const rows = $$('[data-check]', box);
    const show = (i) => { spots.forEach((s, k) => s.classList.toggle('on', k === i)); rows.forEach((r, k) => r.classList.toggle('on', k === i)); if (box.dataset.at) box.dataset.at = i; };
    spots.forEach((s, i) => s.addEventListener('click', () => { show(i); R.goTo(rows[i].getBoundingClientRect().top + scrollY - innerHeight * 0.36); }));
    const io = new IntersectionObserver((list) => list.forEach((x) => { if (x.isIntersecting) show(Number(x.target.dataset.check)); }), { rootMargin: '-42% 0px -56% 0px' });
    rows.forEach((r) => io.observe(r));
    if (!still && $('.fc-o', box)) {
      gsap.from($('.fc-o img', box), { yPercent: 12, autoAlpha: 0, duration: 1.4, ease: 'power3.out', scrollTrigger: once(box) });
      gsap.from($$('.spot b', box), { scale: 0, duration: 0.7, stagger: 0.1, delay: 0.7, ease: 'back.out(2)', clearProps: 'transform', scrollTrigger: once(box) });
    }
  });

  /* ---------- the State rules: map and list move together ---------- */
  $$('[data-states]').forEach((box) => {
    const rows = $$('li[data-state]', box); const map = $$('path[data-state]', box);
    const show = (name, toggle) => {
      rows.forEach((r) => { const b = $('button', r); const on = r.dataset.state === name && !(toggle && b.getAttribute('aria-expanded') === 'true'); b.setAttribute('aria-expanded', String(on)); });
      map.forEach((p) => p.classList.toggle('on', p.dataset.state === name));
    };
    rows.forEach((r) => $('button', r).addEventListener('click', () => show(r.dataset.state, true)));
    map.forEach((p) => p.addEventListener('click', () => show(p.dataset.state)));
    show(rows[0].dataset.state);
  });

  /* ---------- drawn figures come in once ---------- */
  if (!still) {
    $$('[data-ages] i').forEach((b) => gsap.from(b, { scaleX: 0, duration: 1.1, ease: 'power3.out', clearProps: 'transform', scrollTrigger: once(b) }));
    $$('[data-bars] dd i').forEach((b) => gsap.from(b, { scaleX: 0, duration: 1.2, ease: 'power3.out', clearProps: 'transform', scrollTrigger: once(b) }));
    $$('[data-dots]').forEach((d) => gsap.from(d.children, { scale: 0, duration: 0.5, stagger: { amount: 1.1 }, ease: 'power3.out', clearProps: 'transform', scrollTrigger: once(d) }));
    $$('[data-years] li').forEach((li) => gsap.from(li, { y: 20, opacity: 0, duration: 0.8, ease: 'power3.out', clearProps: 'transform,opacity', scrollTrigger: once(li) }));
    $$('[data-trunks]').forEach((u) => {
      gsap.from($$('li', u), { y: 40, opacity: 0, duration: 1, stagger: 0.12, ease: 'power3.out', clearProps: 'transform,opacity', scrollTrigger: once(u) });
      gsap.from($$('.tr-h', u), { scale: 0, svgOrigin: '500 500', duration: 1.6, stagger: 0.18, delay: 0.6, ease: 'power3.inOut', scrollTrigger: once(u) });
    });
    $$('[data-sheet]').forEach((s) => {
      const tl = gsap.timeline({ scrollTrigger: once(s) });
      tl.from(s, { rotateX: 14, yPercent: 14, opacity: 0, transformOrigin: '50% 100%', duration: 1.3, ease: 'power3.out' })
        .from($('.sh-f', s), { opacity: 0, scale: 0.94, transformOrigin: '50% 50%', duration: 0.9, ease: 'power3.out' }, 0.5)
        .from($('.sh-x', s), { opacity: 0, duration: 0.7 }, 0.9)
        .from($$('.sh-d circle', s), { scale: 0, transformOrigin: '50% 50%', duration: 0.6, stagger: 0.09, ease: 'back.out(2.2)' }, 1)
        .from($$('li i', s), { scaleX: 0, duration: 0.8, stagger: 0.07, ease: 'power2.inOut' }, 1.1);
    });
  }

  /* ---------- guide front page: find a guide ---------- */
  $$('[data-find]').forEach((box) => {
    box.hidden = false;
    const input = $('input', box); const say = $('[data-found]', box); const none = $('[data-none]');
    const groups = $$('[data-group]').map((g) => ({ g, rows: $$('li', g).map((li) => ({ li, text: li.textContent.toLowerCase() })) }));
    input.addEventListener('input', () => {
      const words = input.value.toLowerCase().trim().split(/\s+/).filter(Boolean); let n = 0;
      groups.forEach(({ g, rows }) => {
        let here = 0;
        rows.forEach(({ li, text }) => { const ok = words.every((w) => text.includes(w)); li.hidden = !ok; if (ok) here += 1; });
        g.hidden = !here; n += here;
      });
      say.textContent = words.length ? `${n} ${n === 1 ? 'guide' : 'guides'}` : '';
      if (none) none.hidden = n > 0;
      R.remeasure();
    });
  });

  /* ---------- articles: where you are, sources, print ---------- */
  const marks = new Map($$('.toc a').map((a) => [a.getAttribute('href').slice(1), a]));
  if (marks.size) {
    const live = new Set();
    const secs = $$('[data-sec]');
    const io = new IntersectionObserver((list) => {
      list.forEach((x) => (x.isIntersecting ? live.add(x.target.id) : live.delete(x.target.id)));
      const at = secs.find((s) => live.has(s.id));
      marks.forEach((a, id) => { const on = !!at && id === at.id; a.classList.toggle('on', on); if (on) a.setAttribute('aria-current', 'location'); else a.removeAttribute('aria-current'); });
    }, { rootMargin: '-25% 0px -60% 0px' });
    secs.forEach((s) => io.observe(s));
    const toc = $('[data-toc]');
    const small = matchMedia('(max-width:1180px)');
    const fit = () => { toc.open = !small.matches; };
    fit(); small.addEventListener('change', fit);
    toc.addEventListener('click', (ev) => { if (small.matches && ev.target.closest('a')) toc.open = false; });
    $('summary', toc).addEventListener('click', (ev) => { if (!small.matches) ev.preventDefault(); });
  }
  document.addEventListener('click', (ev) => {        // runs before the scroll in rispl.js, so the list is open when it lands
    const a = ev.target.closest('a[href^="#src-"]'); const d = $('#sources');
    if (a && d) d.open = true;
  }, true);
  $$('[data-print]').forEach((b) => b.addEventListener('click', (ev) => { ev.preventDefault(); window.print(); }));
  $$('main details').forEach((d) => d.addEventListener('toggle', R.remeasure));   // the language menu lies over the page and moves nothing

})();

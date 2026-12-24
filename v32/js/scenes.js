/* RISPL v31, scroll scenes. Pinning is CSS sticky; scripts only move transforms, opacity and clips.
   Without this file, or with reduced motion, every scene is a normal stacked section. */
(() => {
  'use strict';
  if (!window.RISPL || window.RISPL.still) return;
  const { $, $$, goTo, hold, lines, enter, own, opened } = window.RISPL;
  const clamp = gsap.utils.clamp(0, 1);
  const TALL = '(min-height:561px)';              // both names: the scenes are built again when a turned screen crosses 900px
  const PINS = { wide: `(min-width:901px) and ${TALL}`, slim: `(max-width:900px) and ${TALL}` };

  /* 1 opening: the film settles, the title rises, then the next section slides over it */
  $$('[data-hero]').forEach((hero) => {
    const film = $('[data-hero-film]', hero); const text = $('[data-hero-text]', hero);
    const small = $$('[data-in]', hero); const title = $('[data-in-l]', hero);
    /* on a first visit the style sheet settles the film and raises the words, timed to its own curtain */
    if (!own) gsap.set(film, { scale: 1.12 });
    if (!own) enter.push(() => {
      gsap.to(film, { scale: 1, duration: 2.4, ease: 'power3.out' });
      if (title) lines(title, { delay: 0.12, stagger: 0.1, duration: 1.2 });
      gsap.fromTo(small, { y: 16, opacity: 0 }, { y: 0, opacity: 1, duration: 0.9, delay: 0.5, stagger: 0.1, ease: 'power3.out' });
    });
    const st = { trigger: hero, start: 'top top', end: '+=100%', scrub: true };
    gsap.to(film, { yPercent: 6, ease: 'none', scrollTrigger: st });
    if (text) gsap.to(text, { y: -60, opacity: 0, ease: 'none', scrollTrigger: { ...st, end: '+=62%' } });
    const v = $('video', hero);
    if (v) ScrollTrigger.create({ trigger: hero, start: 'top top', end: '+=100%', onLeave: () => hold(v, true), onEnterBack: () => hold(v, false) });
  });

  const mm = gsap.matchMedia();
  const PIECE_GAP = 40;                           // ms between two pieces, so a tap that comes meanwhile is answered first
  /* each scene is one piece of work. The pieces run one at a time after the opening is over, never all in one go */
  const build = (ctx) => {
    const undo = []; const todo = []; let live = true;

    /* 5 services: one stage, three objects. The ground changes with the age of the tree. */
    $$('[data-stage]').forEach((box) => todo.push(() => {
      box.classList.add('pinned');
      const pin = $('.stage-pin', box); const panels = $$('[data-panel]', box); const ticks = $$('.ticks i', box);
      const ground = ['#1f3d2b', '#33291d', '#14110d'];
      const N = panels.length; const obj = panels.map((p) => $('.obj', p)); const say = panels.map((p) => $('.stage-t', p)); const back = panels.map((p) => $('.stage-lines', p));
      const draw = panels.map((p) => $$('.rings path,.contour path', p));
      gsap.set(pin, { backgroundColor: ground[0] });
      gsap.set(draw.flat(), { strokeDasharray: 1, strokeDashoffset: 1 });
      gsap.set(back.slice(1), { opacity: 0 }); gsap.set(say.slice(1), { opacity: 0 });
      const small = innerWidth <= 900; /* on phones the picture sits above the words, so it comes in from the side */
      gsap.set(obj[1], small ? { x: innerWidth * 0.8 } : { yPercent: 150 }); gsap.set(obj[2], { xPercent: -190, rotation: -230 });
      const tl = gsap.timeline({ defaults: { ease: 'none' }, scrollTrigger: { trigger: box, start: 'top top', end: 'bottom bottom', scrub: true, onUpdate: (s) => set(Math.min(N - 1, Math.floor(s.progress * N * 0.999 + 0.02))) } });
      let at = -1;
      const set = (i) => { if (i === at) return; at = i; panels.forEach((p, k) => p.classList.toggle('on', k === i)); ticks.forEach((t, k) => t.classList.toggle('on', k === i)); };
      set(0);
      tl.to(draw[0], { strokeDashoffset: 0, duration: 0.7, stagger: 0.008 }, 0)
        .to(obj[0], { rotation: 2.5, yPercent: -4, duration: 0.8 }, 0);
      for (let i = 1; i < N; i += 1) {
        const t = i - 0.2;
        tl.to(pin, { backgroundColor: ground[i], duration: 0.4, ease: 'power1.inOut' }, t)
          .to(say[i - 1], { y: -70, opacity: 0, duration: 0.2, ease: 'power2.in' }, t - 0.06)
          .to(back[i - 1], { opacity: 0, duration: 0.25 }, t)
          .to(obj[i - 1], { yPercent: -165, duration: 0.42, ease: 'power2.in' }, t)
          .to(back[i], { opacity: 0.28, duration: 0.3 }, t + 0.12)
          .fromTo(say[i], { y: 70, opacity: 0 }, { y: 0, opacity: 1, duration: 0.26, ease: 'power2.out' }, t + 0.22)
          .to(obj[i], i === 2 ? { xPercent: 0, rotation: 0, duration: 0.55, ease: 'power2.out' } : { x: 0, yPercent: 0, duration: 0.45, ease: 'power2.out' }, t + 0.08);
        if (draw[i].length) tl.to(draw[i], { strokeDashoffset: 0, duration: 0.55, stagger: 0.01 }, t + 0.2);
        tl.to(obj[i], i === 2 ? { rotation: 14, duration: 0.3 } : { yPercent: -5, duration: 0.3 }, t + 0.65);
      }
      tl.to({}, { duration: 0.02 }, N - 0.02);
      gsap.fromTo(obj[0], { scale: 0.86 }, { scale: 1, ease: 'power2.out', scrollTrigger: { trigger: box, start: 'top bottom', end: 'top top', scrub: true } });
      const focus = (ev) => { const i = panels.findIndex((p) => p.contains(ev.target)); if (i >= 0 && i !== at) goTo(box.offsetTop + absTop(box.offsetParent) + (box.offsetHeight - innerHeight) * ((i + 0.55) / N), true); };
      box.addEventListener('focusin', focus);
      undo.push(() => { box.classList.remove('pinned'); box.removeEventListener('focusin', focus); });
    }));

    /* 6 the promise: a small window between the words opens into the whole screen */
    $$('[data-open]').forEach((box) => todo.push(() => {
      box.classList.add('pinned');
      const win = $('[data-open-win]', box); const inner = $('[data-open-in]', box); const say = $('[data-open-t]', box);
      const a = $('[data-open-a]', box); const b = $('[data-open-b]', box);
      const wide = innerWidth > 900;
      const from = wide ? 'inset(24% 34% 24% 34%)' : 'inset(29% 12% 29% 12%)';
      gsap.set(say, { opacity: 0, y: 40 });
      gsap.timeline({ defaults: { ease: 'none' }, scrollTrigger: { trigger: box, start: 'top top', end: 'bottom bottom', scrub: true } })
        .fromTo(win, { clipPath: from }, { clipPath: 'inset(0% 0% 0% 0%)', duration: 0.62, ease: 'power2.inOut' }, 0.04)
        .fromTo(inner, { scale: 1 }, { scale: 1.24, duration: 0.96, ease: 'power1.inOut' }, 0.04)
        .to(a, wide ? { x: '6vw', duration: 0.6 } : { y: '14vh', duration: 0.6 }, 0.06)
        .to(b, wide ? { x: '-6vw', duration: 0.6 } : { y: '-14vh', duration: 0.6 }, 0.06)
        .to([a, b], { opacity: 0, duration: 0.12 }, 0.68)
        .to(say, { opacity: 1, y: 0, duration: 0.14, ease: 'power2.out' }, 0.76)
        .to({}, { duration: 0.1 }, 0.9);
      gsap.fromTo([a, b], { opacity: 0 }, { opacity: 1, ease: 'none', scrollTrigger: { trigger: box, start: 'top 55%', end: 'top 10%', scrub: true } });
      undo.push(() => box.classList.remove('pinned'));
    }));

    /* 8 seed to harvest: small pictures pass through one large frame */
    $$('[data-chain]').forEach((box) => todo.push(() => {
      box.classList.add('pinned');
      const items = $$('[data-fr]', box).map((el) => ({ el, m: $('.fr-m', el), in: $('.fr-m img, .fr-m video', el), v: $('video', el), was: {} }));
      const barEl = $('[data-chain-bar]', box); const last = items.length - 1;
      const phone = innerWidth <= 900;
      const S = phone ? 0.34 : 0.27; const gap = phone ? 14 : 28;
      let W = 0; const size = () => { W = items[0].el.offsetWidth; };
      const ease = gsap.parseEase('power2.inOut');
      /* most frames stand still while one passes: write a style only when its value changed */
      const put = (o, key, value, write) => { if (o.was[key] === value) return; o.was[key] = value; write(); };
      const place = (p) => {
        const raw = p * last; const i = Math.min(last - 1, Math.floor(raw)); const f = raw - i;
        const pos = i + ease(clamp((f - 0.16) / 0.68));
        const step = (W * (1 + S)) / 2 + gap;
        items.forEach((o, k) => {
          const d = k - pos; const n = Math.abs(d); const near = Math.min(1, n);
          const x = n <= 1 ? d * step : Math.sign(d) * (step + (n - 1) * (W * S + gap));
          put(o, 'x', `translate3d(${x.toFixed(1)}px,0,0)`, () => { o.el.style.transform = o.was.x; });
          put(o, 's', (1 - (1 - S) * near).toFixed(3), () => { o.m.style.transform = `scale(${o.was.s})`; o.in.style.transform = `scale(${(1 + 0.22 * near).toFixed(3)})`; });
          put(o, 'dim', (near * 0.42).toFixed(2), () => o.el.style.setProperty('--dim', o.was.dim));
          put(o, 'say', clamp(1 - n * 3.2).toFixed(2), () => o.el.style.setProperty('--say', o.was.say));
          put(o, 'z', n < 0.5 ? '2' : '1', () => { o.el.style.zIndex = o.was.z; });
          if (o.v) hold(o.v, n > 0.7);
        });
        barEl.style.transform = `scaleX(${p.toFixed(4)})`;
      };
      size(); place(0);
      const st = ScrollTrigger.create({ trigger: box, start: 'top top', end: 'bottom bottom', onUpdate: (s) => place(s.progress), onRefresh: (s) => { size(); place(s.progress); } });
      const focus = (ev) => { if (!ev.target.matches(':focus-visible')) return; const k = items.findIndex((o) => o.el.contains(ev.target)); if (k >= 0) goTo(st.start + ((st.end - st.start) * k) / last, true); };
      box.addEventListener('focusin', focus);
      undo.push(() => {
        box.classList.remove('pinned'); box.removeEventListener('focusin', focus);
        items.forEach((o) => { [o.el, o.m, o.in].forEach((n) => n.removeAttribute('style')); o.was = {}; if (o.v) hold(o.v, false); });
      });
    }));
    todo.push(() => { ScrollTrigger.sort(); if (window.RISPL.started) ScrollTrigger.refresh(); });   // the pinned sections changed the page height: measure once more, last
    const step = () => {
      if (!live || !todo.length) return;
      ctx.add(todo.shift());                      // inside the context, so everything the piece builds is undone with it
      if (todo.length) setTimeout(step, PIECE_GAP);
    };
    const now = () => { while (live && todo.length) ctx.add(todo.shift()); };
    /* a page that opens part-way down (a link to a section, a reload) is built at once: pinning changes heights above the reader */
    if (scrollY > 0 || location.hash) now(); else opened(() => setTimeout(step, PIECE_GAP));
    return () => { live = false; undo.forEach((f) => f()); };
  };
  mm.add(PINS, build);
  addEventListener('beforeprint', () => mm.revert());   // on paper every scene is a plain section
  addEventListener('afterprint', () => mm.add(PINS, build));
  function absTop(el) { let y = 0; for (let n = el; n; n = n.offsetParent) y += n.offsetTop; return y; }

  /* footer: slides out from under the last section, the name comes up from both ends */
  const foot = $('.foot');
  if (foot) {
    gsap.fromTo($('.foot-in', foot), { yPercent: -24 }, { yPercent: 0, ease: 'none', scrollTrigger: { trigger: foot, start: 'top bottom', end: 'bottom bottom', scrub: true } });
    foot.addEventListener('focusin', (ev) => {      // the browser thinks a covered link is already in view
      if (!ev.target.matches(':focus-visible')) return;
      goTo(Math.min(document.documentElement.scrollHeight - innerHeight, absTop(foot) - 90), true);
      requestAnimationFrame(() => ev.target.scrollIntoView({ block: 'nearest' }));
    });
    gsap.from($$('.word-b span', foot), { yPercent: 40, opacity: 0, filter: 'blur(18px)', duration: 1, ease: 'power3.out', stagger: { each: 0.09, from: 'edges' }, clearProps: 'filter', scrollTrigger: { trigger: $('.word', foot), start: 'top bottom-=8%', once: true } });
  }
})();

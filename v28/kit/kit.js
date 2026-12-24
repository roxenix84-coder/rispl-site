/* kit.js: the parts all ten home pages share. Menus, the opening film, small clips, rows, arrival, quick answers.
   The film tells the page which chapter it is in: the film element gets data-now="0..7" and a 'film:chapter' event. */
(() => {
  'use strict';
  const $ = (s, e = document) => e.querySelector(s);
  const $$ = (s, e = document) => [...e.querySelectorAll(s)];
  const motion = document.documentElement.classList.contains('mo');
  const light = navigator.connection?.saveData === true;

  /* Menus: one open at a time; Escape closes and returns focus */
  const top = $('[data-top]');
  const subs = $$('.sub>button');
  const shut = (except) => subs.forEach((b) => { if (b !== except) b.setAttribute('aria-expanded', 'false'); });
  subs.forEach((b) => b.addEventListener('click', () => {
    const open = b.getAttribute('aria-expanded') !== 'true';
    shut(b);
    b.setAttribute('aria-expanded', String(open));
  }));
  document.addEventListener('click', (e) => { if (!e.target.closest('.sub')) shut(); });
  /* the page's own words for what this script says; an English page holds no list, and the English here is used */
  const WORDS = JSON.parse(document.getElementById('words')?.textContent || '{}'), say = (en) => WORDS[en] || en;
  const burger = $('[data-burger]');
  const menu = (open) => {
    top.classList.toggle('is-open', open);
    burger.setAttribute('aria-expanded', String(open));
    burger.textContent = say(open ? 'Close' : 'Menu');
  };
  burger.addEventListener('click', () => menu(!top.classList.contains('is-open')));
  top.addEventListener('click', (e) => { if (e.target.closest('.nav a[href^="#"]')) menu(false); });
  document.addEventListener('keydown', (e) => {
    if (e.key !== 'Escape') return;
    const open = subs.find((b) => b.getAttribute('aria-expanded') === 'true');
    if (open) { shut(); open.focus(); return; }
    if (top.classList.contains('is-open')) { menu(false); burger.focus(); }
  });
  const film = $('[data-film]');
  if (top.classList.contains('top--over') && film) {
    /* the header turns solid before any words reach it: early if the film scrolls away, later if the page slides over the film */
    const after = getComputedStyle(film).position === 'sticky' ? 0.88 : 0.3;   /* part of a screen */
    const solid = () => top.classList.toggle('is-solid', scrollY > innerHeight * after);
    addEventListener('scroll', solid, { passive: true });
    solid();
  }

  /* Opening film */
  if (film) {
    const STEP = 2.9, FADE = 0.6, COUNT = 8;   /* seconds; set by film/_tools/cut_film.py */
    const NAMES = ['Bare land', 'Preparing the soil', 'Young plants', 'Planting', 'Growing', 'The grove', 'Full canopy', 'Heartwood'];
    const v = $('video', film);
    const btn = $('[data-film-pp]', film);
    const marks = $$('[data-ch]');
    let held = !motion || light, seen = true, now = -1;
    const paint = () => { film.classList.toggle('is-playing', !v.paused); btn.setAttribute('aria-label', v.paused ? 'Play the film' : 'Pause the film'); };
    const run = () => { if (!held && seen && !document.hidden) v.play().catch(paint); else v.pause(); };
    const tick = () => {
      const at = Math.max(0, v.currentTime - FADE / 2);
      const n = Math.min(COUNT - 1, Math.floor(at / STEP));
      film.style.setProperty('--t', (v.currentTime / (v.duration || 23.8)).toFixed(4));
      marks.forEach((m, i) => m.style.setProperty('--p', i < n ? 1 : i > n ? 0 : Math.min(1, (at - n * STEP) / STEP).toFixed(3)));
      if (n === now) return;
      now = n;
      film.dataset.now = n;
      marks.forEach((m, i) => m.setAttribute('aria-current', String(i === n)));
      $$('[data-name]', film).forEach((e) => {   /* the chapter's name, set large or small by the page */
        e.textContent = NAMES[n];
        e.classList.remove('sw');
        void e.offsetWidth;
        e.classList.add('sw');
      });
      film.dispatchEvent(new CustomEvent('film:chapter', { detail: n, bubbles: true }));
    };
    let raf = 0;
    const loop = () => { tick(); raf = v.paused ? 0 : requestAnimationFrame(loop); };
    v.addEventListener('play', () => { paint(); if (!raf) raf = requestAnimationFrame(loop); });
    v.addEventListener('pause', paint);
    v.addEventListener('seeked', tick);
    btn.addEventListener('click', () => { held = !v.paused; run(); });
    marks.forEach((m) => m.addEventListener('click', () => { v.currentTime = Number(m.dataset.ch) * STEP + FADE; tick(); }));
    new IntersectionObserver(([e]) => { seen = e.isIntersecting; run(); }, { threshold: 0.05 }).observe(film);
    document.addEventListener('visibilitychange', run);
    paint(); tick();
  }

  /* Small clips repeat what the words beside them say; they run only while seen. data-hover: only under the pointer or focus */
  const clips = $$('[data-clip]');
  if (motion && !light) {
    const io = new IntersectionObserver((es) => es.forEach(({ target, isIntersecting }) => {
      if (isIntersecting && !target.closest('[data-hover],[data-pane],[hidden]')) target.play().catch(() => {}); else target.pause();
    }), { threshold: 0.35 });
    clips.forEach((c) => io.observe(c));
    $$('[data-hover]').forEach((box) => {
      const c = $('[data-clip]', box);
      if (!c) return;
      ['pointerenter', 'focusin'].forEach((t) => box.addEventListener(t, () => c.play().catch(() => {})));
      ['pointerleave', 'focusout'].forEach((t) => box.addEventListener(t, () => c.pause()));
    });
  }

  /* A list that runs a picture: pointing at, focusing or (data-swap="scroll") reaching an item shows its pane */
  $$('[data-swap]').forEach((box) => {
    const on = $$('[data-on]', box), panes = $$('[data-pane]', box);
    let now = null;
    const show = (k) => {
      if (k === now) return;
      now = k;
      on.forEach((o) => o.classList.toggle('is-on', o.dataset.on === k));
      panes.forEach((p) => {
        const yes = p.dataset.pane === k;
        p.classList.toggle('is-on', yes);
        const c = $('[data-clip]', p);
        if (!c) return;
        if (yes && motion && !light && c.offsetParent) c.play().catch(() => {}); else c.pause();
      });
    };
    on.forEach((o) => ['pointerenter', 'focusin'].forEach((t) => o.addEventListener(t, () => show(o.dataset.on))));
    if (box.dataset.swap === 'scroll') {
      const io = new IntersectionObserver((es) => es.forEach((e) => { if (e.isIntersecting) show(e.target.dataset.on); }), { rootMargin: '-45% 0px -45% 0px' });
      on.forEach((o) => io.observe(o));
    }
    show(on[0].dataset.on);
  });

  /* Rows */
  $$('[data-rail]').forEach((r) => {
    const w = $('.rail-w', r), bar = $('.rail-bar i', r), prev = $('[data-prev]', r), next = $('[data-next]', r);
    const paint = () => {
      const part = w.clientWidth / w.scrollWidth, max = w.scrollWidth - w.clientWidth;
      r.classList.toggle('fits', max < 4);
      bar.style.setProperty('--w', `${part * 100}%`);
      bar.style.setProperty('--x', `${max > 0 ? (w.scrollLeft / max) * (1 / part - 1) * 100 : 0}%`);
      prev.setAttribute('aria-disabled', String(w.scrollLeft < 4));
      next.setAttribute('aria-disabled', String(w.scrollLeft > max - 4));
    };
    const step = (d) => {
      const li = $$('li', w);
      const size = li[1] ? li[1].offsetLeft - li[0].offsetLeft : w.clientWidth;
      w.scrollBy({ left: d * size * Math.max(1, Math.floor(w.clientWidth / size) - 1), behavior: motion ? 'smooth' : 'auto' });
    };
    prev.addEventListener('click', () => step(-1));
    next.addEventListener('click', () => step(1));
    w.addEventListener('scroll', paint, { passive: true });
    new ResizeObserver(paint).observe(w);
  });

  /* Arrival */
  const rise = $$('[data-rv]');
  if (motion && rise.length) {
    const io = new IntersectionObserver((es) => es.forEach((e) => { if (e.isIntersecting || e.boundingClientRect.top < 0) { e.target.classList.add('in'); io.unobserve(e.target); } }), { rootMargin: '0px 0px -8% 0px' });
    rise.forEach((e) => io.observe(e));
  }

  /* Only one client video talks at a time */
  const talks = $$('video[controls]');
  talks.forEach((v) => v.addEventListener('play', () => talks.forEach((o) => { if (o !== v) o.pause(); })));

  /* Quick answers: ready answers from the pages' own words, nothing is sent anywhere */
  const chat = $('[data-chat]');
  if (chat) {
    const data = JSON.parse($('#chat-data').textContent);
    const open = $('.chat-b', chat), panel = $('.chat-p', chat), log = $('.chat-log', chat), form = $('form', chat), input = $('input', form);
    const toggle = (on) => { panel.hidden = !on; open.setAttribute('aria-expanded', String(on)); (on ? $('[data-close]', chat) : open).focus(); };
    const add = (cls, text, link) => {
      const p = document.createElement('p');
      p.className = cls;
      p.textContent = text;
      if (link) { const a = document.createElement('a'); a.href = link.u; a.textContent = link.l; p.append(a); }
      log.append(p);
      p.scrollIntoView({ block: 'nearest' });
    };
    const reply = (q, hit) => {
      add('you', q);
      if (hit) add('bot', hit.a, hit);
      else add('bot', say('I don’t have a ready answer for that. Please call or WhatsApp our team.'), { l: say('Call +91 90040 13140'), u: 'tel:+919004013140' });
    };
    const find = (q) => {
      const said = q.toLowerCase().match(/[\p{L}\p{M}\u200c\u200d]+/gu) || [];
      /* Kannada and Hindi join endings to a word, so there a word counts when it starts with a word on the list */
      const meets = (word, key) => word === key || (/[\u0900-\u0cff]/.test(key) && word.startsWith(key));
      const scored = data.map((c) => ({ c, n: said.filter((w) => c.w.split(' ').some((key) => meets(w, key))).length })).sort((x, y) => y.n - x.n);
      return scored[0].n ? scored[0].c : null;
    };
    open.addEventListener('click', () => toggle(panel.hidden));
    $('[data-close]', chat).addEventListener('click', () => toggle(false));
    chat.addEventListener('keydown', (e) => { if (e.key === 'Escape' && !panel.hidden) { e.stopPropagation(); toggle(false); } });
    $$('[data-q]', chat).forEach((b) => b.addEventListener('click', () => reply(b.textContent, data[Number(b.dataset.q)])));
    form.addEventListener('submit', (e) => {
      e.preventDefault();
      const q = input.value.trim();
      if (!q) { input.focus(); return; }
      reply(q, find(q));
      input.value = '';
    });
  }
})();

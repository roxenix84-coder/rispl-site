/* RISPL v32, shared behaviour: smooth scroll, entrances, films, header, menu, page change,
   and the small interfaces (numbers, map, reviews, blessings). Scenes are in scenes.js. */
(() => {
  'use strict';
  const root = document.documentElement;
  const still = root.classList.contains('still');
  const own = root.classList.contains('own');    // a first visit: the style sheet runs the curtain and the first screen's entrances on its own clock
  const $ = (s, c = document) => c.querySelector(s);
  const $$ = (s, c = document) => [...c.querySelectorAll(s)];
  const store = {
    get: (k) => { try { return sessionStorage.getItem(k); } catch { return null; } },
    set: (k, v) => { try { sessionStorage.setItem(k, v); } catch { /* private window: the page still works */ } },
    drop: (k) => { try { sessionStorage.removeItem(k); } catch { /* same */ } },
  };
  const fine = matchMedia('(hover:hover) and (pointer:fine)').matches;
  if (!window.gsap || !window.ScrollTrigger || !window.SplitText) { root.classList.add('shown'); return; }
  gsap.registerPlugin(ScrollTrigger, SplitText);
  gsap.config({ nullTargetWarn: false });
  ScrollTrigger.config({ ignoreMobileResize: true, autoRefreshEvents: 'visibilitychange,load,resize' });   // not on DOMContentLoaded: the page measures itself once, when the fonts are in
  root.dataset.ready = '1';
  /* after a tap changes the height of something, measure the scroll scenes again, but only once the tap has been answered on screen */
  let due = 0;
  const remeasure = () => { clearTimeout(due); due = setTimeout(() => ScrollTrigger.refresh(), 140); };

  /* ---------- scroll ---------- */
  let lenis = null;
  if (!still && window.Lenis) {
    lenis = new Lenis({ allowNestedScroll: true, anchors: false });
    lenis.on('scroll', ScrollTrigger.update);
    gsap.ticker.add((t) => lenis.raf(t * 1000));
    gsap.ticker.lagSmoothing(500, 33);
  }
  const goTo = (y, quick) => (lenis ? lenis.scrollTo(y, { duration: quick ? 0.01 : 1.2, immediate: !!quick, force: true }) : window.scrollTo({ top: typeof y === 'number' ? y : y.getBoundingClientRect().top + scrollY, behavior: 'auto' }));

  /* ---------- films: load when near, play when seen, one switch stops them all ---------- */
  const saver = navigator.connection && navigator.connection.saveData;
  let filmsOn = !still && !saver && store.get('rispl-films') !== 'off';
  const films = $$('video.film');
  const seen = new Set();
  const held = new Set();                         // films a scene keeps paused
  const tall = matchMedia('(max-aspect-ratio:4/5)').matches;
  const load = (v) => {
    if (v.src || !v.dataset.src) return;
    v.src = tall && v.dataset.tall ? v.dataset.tall : v.dataset.src;
    v.preload = 'auto';
  };
  const run = (v) => {
    if (filmsOn && seen.has(v) && !held.has(v)) { load(v); const p = v.play(); if (p) p.catch(() => {}); } else if (!v.paused) v.pause();
  };
  const PLAY = '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M7 4v16l13-8Z"/></svg>';
  const STOP = '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M6 4h4v16H6zM14 4h4v16h-4z"/></svg>';
  const paint = (b) => { b.innerHTML = filmsOn ? STOP : PLAY; b.setAttribute('aria-label', filmsOn ? 'Pause the films on this page' : 'Play the films on this page'); };
  films.forEach((v) => {
    const box = v.closest('.chain-pin,.cell,.hero,.open-pin,.reach-r,.pic,.top-film') || v.parentElement;
    const host = (box.matches('.hero') && $('.hero-in', box)) || box;   // in an opening the button sits with the words, so on a phone it stays clear of the menu
    if (host.closest('a') || $(':scope > .pz', host)) return;
    const b = document.createElement('button');
    b.type = 'button'; b.className = 'pz'; paint(b);
    b.addEventListener('click', () => {
      filmsOn = !filmsOn; store.set('rispl-films', filmsOn ? 'on' : 'off');
      $$('.pz').forEach(paint); films.forEach(run);
    });
    host.append(b);
  });
  const near = new IntersectionObserver((list) => list.forEach((x) => { if (x.isIntersecting && filmsOn) load(x.target); }), { rootMargin: '60% 0px' });
  const inView = new IntersectionObserver((list) => list.forEach((x) => { x.isIntersecting ? seen.add(x.target) : seen.delete(x.target); run(x.target); }), { threshold: 0.05 });
  films.forEach((v) => { near.observe(v); inView.observe(v); });
  const hold = (v, on) => { if (held.has(v) === on) return; on ? held.add(v) : held.delete(v); run(v); };

  /* ---------- header and menu ---------- */
  const top = $('#top');
  const menu = $('#menu');
  const burger = $('.burger');
  let last = scrollY;
  const isOpen = () => burger.getAttribute('aria-expanded') === 'true';
  const bar = () => {
    const y = scrollY;
    const line = top.classList.contains('over') ? innerHeight * 0.55 : 8;
    if (isOpen()) { last = y; return; }
    top.classList.toggle('solid', y > line);
    if (Math.abs(y - last) > 6) { top.classList.toggle('up', y > last && y > Math.max(24, line * 0.4) && !top.contains(document.activeElement)); last = y; }
  };
  addEventListener('scroll', bar, { passive: true }); bar();
  top.addEventListener('focusin', () => top.classList.remove('up'));
  const MENU_OUT = 600;                            // ms the menu takes to slide away (rispl.css)
  /* the page behind the menu: stopped, and out of reach of the keyboard and of screen readers. That touches every element of the page,
     so it follows the menu's first frame and is not part of the tap. It reads the present state, so a quick open and close ends right. */
  const behind = () => {
    const on = isOpen();
    if (lenis) on ? lenis.stop() : lenis.start();  // first: it reads the scroll place, and reading after the changes below makes the browser lay the page out twice
    $$('main,footer').forEach((n) => { n.inert = on; });
    root.style.overflow = on ? 'hidden' : '';
  };
  const openMenu = (on) => {
    burger.setAttribute('aria-expanded', String(on));
    burger.firstElementChild.textContent = on ? 'Close' : 'Menu';
    menu.hidden = !on; menu.inert = !on;           // the style sheet slides it in and out: nothing is measured or built inside the tap
    if (on) top.classList.remove('solid', 'up'); else setTimeout(() => { if (!isOpen()) bar(); }, still ? 0 : MENU_OUT);
    requestAnimationFrame(() => setTimeout(behind, 0));
  };
  burger.addEventListener('click', () => openMenu(!isOpen()));
  matchMedia('(min-width:1181px)').addEventListener('change', (ev) => { if (ev.matches && isOpen()) openMenu(false); });
  const lang = $('.lang');
  addEventListener('keydown', (ev) => {
    if (ev.key !== 'Escape') return;
    if (isOpen()) { openMenu(false); burger.focus(); }
    if (lang.open) { lang.open = false; $('summary', lang).focus(); }
  });
  document.addEventListener('click', (ev) => { if (lang.open && !lang.contains(ev.target)) lang.open = false; });

  /* ---------- pictures: a hidden one never loads by itself, so a whole section loads as it comes near ---------- */
  const LEAD_WAIT = 4000;                         // ms: the longest the later pictures wait for the first one
  const soon = new IntersectionObserver((list) => list.forEach((x) => {
    if (!x.isIntersecting) return;
    soon.unobserve(x.target);
    $$('img[loading="lazy"]', x.target).forEach((i) => { i.loading = 'eager'; });
    $$('video[data-poster]', x.target).forEach((v) => { v.poster = v.dataset.poster; });   // a film's still is fetched the same way: only when its section is near
  }), { rootMargin: '90% 0px' });
  /* only after the first-screen picture is in: on a slow line, pictures further down must not take its place in the queue */
  const lead = $('main img[fetchpriority="high"]');
  let watching = false;
  const watch = () => { if (watching) return; watching = true; $$('main section, [data-chap]').forEach((s) => soon.observe(s)); };
  if (lead && !lead.complete) { lead.addEventListener('load', watch, { once: true }); lead.addEventListener('error', watch, { once: true }); setTimeout(watch, LEAD_WAIT); } else watch();
  films.forEach((v) => { if (v.dataset.poster && !v.closest('main section, [data-chap]')) soon.observe(v.parentElement); });

  /* ---------- curtain: a short opening on the first visit, the next page's name on every change ---------- */
  const curtain = $('.curtain');
  const pageName = $('[data-name]', curtain);
  const rule = $('.curtain-page i', curtain);
  const enter = [];                               // entrances that wait for the curtain
  const waiting = [];                             // work that starts only when the opening is over, such as building the scroll scenes
  let isOpenNow = false;
  const opened = (fn) => { if (isOpenNow) fn(); else waiting.push(fn); };
  const over = () => { isOpenNow = true; waiting.splice(0).forEach((f) => f()); };
  const lift = (tl, at) => tl
    .to(curtain, { clipPath: 'inset(0% 0% 100% 0%)', duration: 0.85, ease: 'power4.inOut' }, at)
    .add(() => enter.forEach((f) => f()), `${at}+=.32`)
    .set(curtain, { visibility: 'hidden', clipPath: 'inset(100% 0% 0% 0%)' })
    .add(over);
  const opening = () => {
    store.set('rispl-seen', '1'); store.drop('rispl-go');
    if (still) { enter.forEach((f) => f()); over(); return; }
    if (root.classList.contains('first')) {
      /* the whole opening (rings, mark, words, lift) is in the style sheet and began with the first paint. It does not wait for this file.
         Here only the work that needs a script starts, once the curtain has gone. */
      const liftOff = (curtain.getAnimations ? curtain.getAnimations() : []).find((a) => a.animationName === 'c-lift');
      const after = () => { enter.forEach((f) => f()); over(); };
      if (liftOff) liftOff.finished.then(after, after); else after();
    } else if (root.classList.contains('arrive')) {
      const tl = gsap.timeline();
      tl.set(curtain, { visibility: 'visible', clipPath: 'inset(0% 0% 0% 0%)' }).set(rule, { scaleX: 1 }, 0)
        .to(pageName, { yPercent: -115, duration: 0.4, ease: 'power3.in' }, 0.18).to(rule, { autoAlpha: 0, duration: 0.3 }, 0.25);
      lift(tl, 0.38);
    } else { enter.forEach((f) => f()); over(); }
  };
  const base = new URL('../', document.currentScript ? document.currentScript.src : $('script[src*="rispl.js"]').src).href;
  const nameOf = (href) => (window.RISPL_PAGES || {})[href.replace(base, '').replace(/[?#].*$/, '').replace(/index\.html$/, '')];
  let leaving = false;
  const leave = (href) => {
    if (leaving) return; leaving = true;
    root.classList.remove('first'); root.classList.add('arrive');
    pageName.textContent = nameOf(href) || 'Royal Indian Sandalwood';
    store.set('rispl-go', '1');
    gsap.timeline({ onComplete: () => { location.href = href; } })
      .set(curtain, { visibility: 'visible', clipPath: 'inset(100% 0% 0% 0%)' }).set(pageName, { yPercent: 115 }).set(rule, { scaleX: 0, autoAlpha: 1, transformOrigin: '0 0' })
      .to(curtain, { clipPath: 'inset(0% 0% 0% 0%)', duration: 0.65, ease: 'power4.inOut' }, 0)
      .to('main', { y: -60, duration: 0.65, ease: 'power4.inOut' }, 0)
      .to(pageName, { yPercent: 0, duration: 0.5, ease: 'power3.out' }, 0.3)
      .to(rule, { scaleX: 1, duration: 0.45, ease: 'expo.inOut' }, 0.35);
  };
  addEventListener('pageshow', (ev) => {
    if (!ev.persisted) return;
    leaving = false; store.drop('rispl-go');
    if (isOpen()) openMenu(false);
    gsap.set('main', { clearProps: 'transform' }); gsap.set(curtain, { visibility: 'hidden', clipPath: 'inset(100% 0% 0% 0%)' });
  });

  /* ---------- links ---------- */
  let toast;
  const say = (text) => {
    if (!toast) { toast = document.createElement('p'); toast.className = 'toast'; toast.setAttribute('role', 'status'); document.body.append(toast); }
    toast.textContent = text; requestAnimationFrame(() => toast.classList.add('on'));
    clearTimeout(say.t); say.t = setTimeout(() => toast.classList.remove('on'), 3200);
  };
  document.addEventListener('click', (ev) => {
    const a = ev.target.closest('a');
    if (!a || ev.defaultPrevented || ev.button || ev.metaKey || ev.ctrlKey || ev.shiftKey || ev.altKey || a.target === '_blank') return;
    const raw = a.getAttribute('href') || '';
    if (a.hasAttribute('data-soon')) { ev.preventDefault(); say('This page is not ready yet.'); return; }
    if (raw.startsWith('#')) {
      const to = document.getElementById(raw.slice(1));
      if (!to) return;
      ev.preventDefault(); goTo(to); to.setAttribute('tabindex', '-1'); to.focus({ preventScroll: true }); return;
    }
    if (still || /^(tel:|mailto:)/.test(raw) || !a.href.startsWith(base)) return;
    if (a.pathname === location.pathname && a.hash) return;
    ev.preventDefault(); leave(a.href);
  });

  /* ---------- entrances: nothing is built until its element comes close, so a long page starts as fast as a short one ---------- */
  const START = 'top bottom-=12%';
  const eyes = new Map();
  /* run fn once, when el is `cut` percent of the screen above the bottom edge (a negative cut: that far below it) */
  const onSight = (el, fn, cut = 12) => {
    let eye = eyes.get(cut);
    if (!eye) {
      const jobs = new WeakMap();
      const io = new IntersectionObserver((list) => list.forEach((x) => {
        if (!x.isIntersecting && x.boundingClientRect.bottom > 0) return;      // still below the screen
        io.unobserve(x.target);
        const todo = jobs.get(x.target) || [];
        jobs.set(x.target, []);
        todo.forEach((f) => f());
      }), { rootMargin: `0px 0px ${-cut}% 0px` });
      eye = { io, jobs }; eyes.set(cut, eye);
    }
    eye.jobs.set(el, [...(eye.jobs.get(el) || []), fn]); eye.io.observe(el);
  };
  const lines = (el, opt = {}) => {
    const piece = $(':scope > .mv', el);
    if (piece) piece.replaceWith(...piece.childNodes);     // the one moving piece the style sheet uses on a first visit: lines are split from the plain title
    return SplitText.create(el, {
      type: 'lines', mask: 'lines', linesClass: 'ln', autoSplit: true,
      onSplit: (s) => { gsap.set(el, { visibility: 'visible' }); return gsap.from(s.lines, { yPercent: 108, duration: 1.1, stagger: 0.08, ease: 'power3.out', ...opt }); },
    });
  };
  const rise = { duration: 0.9, delay: 0.12, ease: 'power3.out', clearProps: 'transform' };
  const reveal = () => {
    if (still) return;
    $$('[data-l]').forEach((el) => onSight(el, () => lines(el)));
    $$('[data-t]').forEach((el) => onSight(el, () => gsap.fromTo(el, { y: 16, opacity: 0 }, { y: 0, opacity: 1, ...rise })));
    $$('[data-ts]').forEach((el) => onSight(el, () => gsap.fromTo([...el.children], { y: 18, opacity: 0 }, { y: 0, opacity: 1, ...rise, duration: 0.95, stagger: 0.09 })));
    $$('[data-rule]').forEach((el) => onSight(el, () => gsap.fromTo(el, { scaleX: 0 }, { scaleX: 1, duration: 1.2, ease: 'power2.inOut' })));
    $$('[data-pic]').forEach((el) => {
      const box = $('.pic-in', el); const m = $(':scope > img, :scope > video, :scope > picture > img', box);
      let big = false;
      onSight(el, () => {                              // most of a screen early: size it up, and give a large picture its slow drift
        big = !!m && box.offsetHeight > 420 && box.offsetWidth > 420;
        if (big) gsap.fromTo(m, { yPercent: -4.5 }, { yPercent: 4.5, ease: 'none', scrollTrigger: { trigger: el, start: 'top bottom', end: 'bottom top', scrub: true } });
      }, -70);
      onSight(el, () => {
        const open = () => {
          gsap.fromTo(box, { clipPath: 'inset(100% 0% 0% 0%)' }, { clipPath: 'inset(0% 0% 0% 0%)', duration: 1.3, ease: 'power3.out', onComplete: () => { box.style.clipPath = 'none'; } });
          if (m) gsap.fromTo(m, { scale: big ? 1.26 : 1.16 }, { scale: big ? 1.1 : 1, duration: 1.6, ease: 'power3.out' });
        };
        /* on a slow line the box used to open before its picture had come, and stood empty. Now it opens when the picture is in, or has failed */
        if (m && m.tagName === 'IMG' && !m.complete) {
          m.loading = 'eager';
          m.addEventListener('load', open, { once: true }); m.addEventListener('error', open, { once: true });
        } else open();
      });
    });
  };
  let onPaper = false;                            // laying out for paper scrolls past things: numbers must not start counting then
  addEventListener('beforeprint', () => { onPaper = true; }); addEventListener('afterprint', () => { onPaper = false; });
  const count = (el, delay = 0) => {
    const m = el.textContent.match(/^(\D*?)(\d[\d,]*(?:\.\d+)?)(.*)$/);
    if (!m || still || onPaper) return;
    if (/^\d\.\d$/.test(m[2])) return;              // a score such as 5.0 is shown at once: counted up from 0 it would read as a bad score
    const end = parseFloat(m[2].replace(/,/g, '')); const dec = (m[2].split('.')[1] || '').length; const o = { v: 0 };
    const fmt = new Intl.NumberFormat('en-IN', { minimumFractionDigits: dec, maximumFractionDigits: dec });   // made once: making one on every frame was the slowest thing in this section
    let shown = '';
    const write = () => { const s = fmt.format(o.v); if (s === shown) return; shown = s; el.textContent = m[1] + s + m[3]; };
    write();
    const run = gsap.to(o, { v: end, duration: 1.8, delay, ease: 'power2.out', onUpdate: write, onComplete: () => { el.textContent = m[0]; } });
    addEventListener('beforeprint', () => run.progress(1), { once: true });   // never print a number that is still counting
  };

  /* ---------- numbers ---------- */
  $$('[data-numbers]').forEach((box) => {
    const cells = $$('.cell', box);
    const open = (c) => {
      if (c.classList.contains('on')) return;
      cells.forEach((x) => { const on = x === c; x.classList.toggle('on', on); $('.cell-b', x).setAttribute('aria-expanded', String(on)); });
      if (innerWidth <= 900) remeasure();
    };
    cells.forEach((c) => {
      $('.cell-b', c).addEventListener('click', () => open(c));
      if (fine) c.addEventListener('mouseenter', () => open(c));
    });
    if (!still) ScrollTrigger.create({ trigger: $('.cells', box), start: 'top bottom-=20%', once: true, onEnter: () => $$('[data-n]', box).forEach((n, i) => count(n, i * 0.14)) });
  });

  /* ---------- rows beside one picture: the picture follows the row under the pointer or the keyboard ---------- */
  $$('[data-swap]').forEach((box) => {
    const rows = $$(':scope > li', box);
    const show = (r) => rows.forEach((x) => x.classList.toggle('on', x === r));
    rows.forEach((r) => { if (fine) r.addEventListener('mouseenter', () => show(r)); r.addEventListener('focusin', () => show(r)); });
    if (still || innerWidth <= 900) return;
    show(null);
    ScrollTrigger.create({ trigger: box, start: 'top bottom-=22%', once: true, onEnter: () => { if (!rows.some((r) => r.classList.contains('on'))) show(rows[0]); } });
  });

  /* ---------- map ---------- */
  $$('[data-atlas]').forEach((box) => {
    const cards = $$('[data-card]', box); const dots = $$('[data-dot]', box); const now = $('[data-now]', box);
    let at = 0;
    const show = (i) => {
      at = (i + cards.length) % cards.length;
      cards.forEach((c, k) => c.classList.toggle('on', k === at));
      dots.forEach((d, k) => { d.classList.toggle('on', k === at); d.setAttribute('aria-pressed', String(k === at)); });
      $$('.st', box).forEach((s) => s.classList.toggle('on', s.dataset.state === cards[at].dataset.state));
      now.textContent = at + 1;
    };
    /* dots stand close together, so a tap picks the one whose centre is nearest */
    const nearest = (ev) => dots.reduce((best, d, k) => {
      const r = d.getBoundingClientRect(); const far = Math.hypot(ev.clientX - r.left - r.width / 2, ev.clientY - r.top - r.height / 2);
      return far < best.far ? { k, far } : best;
    }, { k: 0, far: Infinity }).k;
    dots.forEach((d, i) => d.addEventListener('click', (ev) => show(ev.detail ? nearest(ev) : i)));
    $('[data-prev]', box).addEventListener('click', () => show(at - 1));
    $('[data-next]', box).addEventListener('click', () => show(at + 1));
    show(0);
    if (!still && !(own && box.matches('.first'))) {
      const t = { trigger: box, start: 'top bottom-=35%', once: true };
      gsap.from($$('.st', box), { scale: 0.6, autoAlpha: 0, transformOrigin: '50% 50%', duration: 0.9, stagger: 0.07, ease: 'power3.out', scrollTrigger: t });
      gsap.from($$('.dot i', box), { scale: 0, duration: 0.6, stagger: 0.06, delay: 0.5, ease: 'back.out(2.2)', clearProps: 'transform', scrollTrigger: t });
    }
  });

  /* ---------- reviews ---------- */
  $$('[data-screen]').forEach((box) => {
    const wrap = box.closest('.talk') || document; const pills = $$('.pill[data-film]', wrap);
    const poster = $('.screen-b img', box); const btn = $('.screen-b', box);
    let key = pills.length ? pills[0].dataset.film : box.dataset.only;
    const clear = () => { const v = $('video', box); if (v) { v.pause(); v.remove(); } box.classList.remove('playing'); };
    const pick = (k) => {
      key = k; clear();
      const [n, c, t] = box.getAttribute(`data-${k}`).split('|');
      $('[data-who]', box).textContent = n; $('[data-where]', box).textContent = c; $('[data-long]', box).textContent = t;
      btn.setAttribute('aria-label', `Play the film: ${n}, ${c}`);
      poster.src = `${box.dataset.root}${k}.webp`;
      if (!still) gsap.fromTo(poster, { clipPath: 'inset(0% 0% 0% 100%)', scale: 1.08 }, { clipPath: 'inset(0% 0% 0% 0%)', scale: 1, duration: 0.95, ease: 'power3.out' });
      pills.forEach((p) => { const on = p.dataset.film === k; p.classList.toggle('on', on); p.setAttribute('aria-pressed', String(on)); });
    };
    pills.forEach((p) => p.addEventListener('click', () => pick(p.dataset.film)));
    btn.addEventListener('click', () => {
      const v = document.createElement('video');
      v.src = `${box.dataset.root}${key}.mp4`; v.controls = true; v.playsInline = true; v.setAttribute('aria-label', `${$('[data-who]', box).textContent} talks about RISPL`);
      box.append(v); box.classList.add('playing'); v.focus(); const p = v.play(); if (p) p.catch(() => {});
      v.addEventListener('ended', () => { clear(); btn.focus({ preventScroll: true }); });
    });
  });

  /* ---------- blessings ---------- */
  $$('[data-blessings]').forEach((box) => {
    const items = $$('li', box); const shots = $$('.bless-r figure', box);
    const show = (i) => {
      if (items[i].classList.contains('on')) return;
      items.forEach((x, k) => { x.classList.toggle('on', k === i); $('button', x).setAttribute('aria-pressed', String(k === i)); });
      shots.forEach((f, k) => f.classList.toggle('on', k === i));
    };
    items.forEach((x, i) => $('button', x).addEventListener('click', () => show(i)));
  });

  /* ---------- language names: four scripts in the phone's own fonts. The first use of such a font costs a moment,
     so each name is set once, unseen, while the page is idle, and the menu then opens at once ---------- */
  const idle = (fn) => (window.requestIdleCallback ? requestIdleCallback(fn, { timeout: 2500 }) : setTimeout(fn, 300));
  opened(() => {
    const names = $$('.lang li[lang] span');
    if (!names.length) return;
    const box = document.createElement('span');
    box.className = 'warm'; box.setAttribute('aria-hidden', 'true'); document.body.append(box);
    let i = 0;
    const next = () => {
      if (i >= names.length) { box.remove(); return; }
      box.lang = names[i].parentElement.lang; box.textContent = names[i].textContent; i += 1;
      requestAnimationFrame(() => idle(next));       // one name a frame: the frame lays it out, the next idle moment takes the next one
    };
    idle(next);
  });

  const R = Object.assign(window.RISPL = {}, { $, $$, still, fine, lenis, goTo, hold, films, lines, count, enter, onSight, remeasure, START, store, own, opened, started: false });
  addEventListener('DOMContentLoaded', () => {
    const go = () => { reveal(); opening(); R.started = true; ScrollTrigger.refresh(); };
    let gone = false; const once = () => { if (!gone) { gone = true; go(); } };
    (document.fonts && document.fonts.ready ? document.fonts.ready : Promise.resolve()).then(once);
    setTimeout(once, 1500);
  });
})();

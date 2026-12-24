/* home-alive.js: the behaviour v19 adds to the v16 home page (look in home-alive.css).
   One idea: the pictures of the logo are windows. The film shows through them at the top of the page, and every print
   further down can open onto a real clip or photo. Runs from file:// as a classic script; nothing here is needed to read the page. */
(() => {
  'use strict';
  const $ = (s, e = document) => e.querySelector(s);
  const $$ = (s, e = document) => [...e.querySelectorAll(s)];
  const root = document.documentElement;
  const motion = matchMedia('(prefers-reduced-motion: reduce)');
  let calm = motion.matches;
  const hush = new Set();                 /* what each part does when the visitor asks for less motion while the page is open */
  const saver = Boolean(navigator.connection?.saveData) || /2g|3g/.test(navigator.connection?.effectiveType || '');
  const mouse = matchMedia('(hover: hover) and (pointer: fine)');
  const clamp = (v, a = 0, b = 1) => Math.min(b, Math.max(a, v));
  const mix = (a, b, t) => a + (b - a) * t;
  const soft = (t) => t * t * (3 - 2 * t);
  const span = (v, a, b) => clamp((v - a) / (b - a));
  const el = (tag, cls, attrs = {}) => { const n = document.createElement(tag); n.className = cls; Object.entries(attrs).forEach(([k, v]) => n.setAttribute(k, v)); return n; };

  /* ---------- One clock for everything that follows the scroll or runs for a moment. It stops when nothing moves. ---------- */
  const scenes = new Set();
  let frame = 0, last = 0;
  const tick = (now) => {
    frame = requestAnimationFrame(tick);
    const dt = last ? Math.min(50, now - last) : 16;
    last = now;
    let busy = false;
    scenes.forEach((scene) => { if (scene(dt)) busy = true; });
    if (!busy) { cancelAnimationFrame(frame); frame = 0; last = 0; }
  };
  const wake = () => { if (!frame) frame = requestAnimationFrame(tick); };
  addEventListener('scroll', wake, { passive: true });

  /* ---------- The pictures of the logo ---------- */
  const WARM = '#d0953f';
  const LOGO = 980;                       /* the logo is drawn on a 980-unit square that starts at 10,10 */
  const EYE = {                           /* a thick spot in each picture: the window opens from here */
    sun: [508, 117, 37], seed: [322, 341, 18], planter: [740, 349, 34], offer: [567, 595, 21],
    elephant: [866, 493, 23], oil: [211, 678, 33], teach: [695, 822, 42], teacher: [695, 822, 42], sapling: [579, 252, 10],
  };
  const strokes = (node) => (node?.getAttribute('d') || '').split(/(?=M)/).map((s) => s.trim()).filter(Boolean);
  const emblem = $('.emblem');
  const shape = (id) => {
    const other = { rest: ['g path', emblem], teacher: ['.sv-advice .print path'], sapling: ['.kan-pr path'] }[id];
    const node = other ? $(...other) : $(`#p-${id}`);
    const b = node.getBBox();
    return { id, node, path: new Path2D(node.getAttribute('d')), box: [b.x, b.y, b.x + b.width, b.y + b.height] };
  };

  /* The smallest place for a picture of this shape that covers the box; `high` 0..1 is the part that must stay in view */
  const cover = ([x, y, w, h], ratio, high = 0.5) => {
    const W = Math.max(w, h * ratio), H = W / ratio;
    return [x + (w - W) / 2, y + (h - H) * high, W, H];
  };
  const ready = (m) => (m.tagName === 'VIDEO' ? m.readyState >= 2 : m.complete && m.naturalWidth > 0);
  const ratioOf = (m) => (m.tagName === 'VIDEO' ? m.videoWidth / m.videoHeight : m.tagName === 'CANVAS' ? m.width / m.height : m.naturalWidth / m.naturalHeight);

  const join = (list) => list.reduce((all, s) => { all.addPath(s.path); return all; }, new Path2D());
  /* Draws the media through the pictures. view: logo units to screen (k, x, y). warm 0..1: the film turns to gold light.
     full(shape) 0..1: how far the gold has risen. The shapes are cut in one go: that is what keeps it smooth. */
  const paint = (ctx, { w, h, dpr, view, shapes, cut, media, place, full, gold, warm = 0, shade = null, deep = 1 }) => {
    const { k, x, y } = view;
    ctx.globalCompositeOperation = 'source-over';
    ctx.setTransform(dpr, 0, 0, dpr, 0, 0);
    ctx.clearRect(0, 0, w, h);
    ctx.drawImage(media, ...place);
    if (warm) {                           /* bright parts take the logo's colour, dark parts never go quite black */
      ctx.fillStyle = WARM;
      ctx.globalCompositeOperation = 'multiply';
      ctx.globalAlpha = warm;
      ctx.fillRect(0, 0, w, h);
      ctx.globalCompositeOperation = 'source-over';
      ctx.globalAlpha = warm * 0.2;
      ctx.fillRect(0, 0, w, h);
      ctx.globalAlpha = 1;
    }
    if (shade) { ctx.globalAlpha = deep; ctx.fillStyle = shade; ctx.fillRect(0, 0, w, h); ctx.globalAlpha = 1; }
    ctx.setTransform(k * dpr, 0, 0, k * dpr, x * dpr, y * dpr);
    ctx.globalCompositeOperation = 'destination-in';
    ctx.fillStyle = '#000';
    ctx.fill(cut, 'evenodd');
    if (!full) return;
    ctx.globalCompositeOperation = 'source-atop';
    shapes.forEach((s) => {
      const g = full(s);
      if (g <= 0) return;
      const [, top, , low] = s.box, tall = low - top, band = tall * 0.5, edge = low - g * (tall + band);
      const fill = ctx.createLinearGradient(0, edge, 0, edge + band);
      fill.addColorStop(0, `${gold}00`);
      fill.addColorStop(1, gold);
      ctx.fillStyle = fill;
      ctx.fill(s.path, 'evenodd');
    });
  };
  const SHARP = mouse.matches ? 2 : 1.5;  /* a phone has small pixels and a small battery */
  const fit = (canvas, w, h, most = SHARP) => {
    const dpr = Math.min(devicePixelRatio || 1, most);
    const W = Math.round(w * dpr), H = Math.round(h * dpr);
    if (canvas.width !== W || canvas.height !== H) { canvas.width = W; canvas.height = H; }
    return dpr;
  };

  /* A long, even scroll that any touch of the wheel, finger or keys takes over */
  const glide = (to, ms) => {
    const from = scrollY, start = performance.now();
    let stop = false;
    const off = () => { stop = true; };
    ['wheel', 'touchstart', 'keydown', 'pointerdown'].forEach((n) => addEventListener(n, off, { once: true, passive: true }));
    const step = (now) => {
      if (stop) return;
      const t = clamp((now - start) / ms);
      scrollTo({ top: mix(from, to, soft(t)), behavior: 'instant' });
      if (t < 1) requestAnimationFrame(step);
    };
    requestAnimationFrame(step);
  };

  /* ---------- 1. The opening ---------- */
  const opening = () => {
    const open = $('[data-opening]');
    if (!open || !emblem) return;
    const pin = $('.open-pin', open), film = $('.film-v', open), hero = $('.hero', open), text = $('.hero-tx', hero);
    const pause = $('.film-pp', open), down = $('.film-dn', open);
    const GOLD = '#96651a', CLOSED = 0.72, GILT = 0.8;       /* parts of the scroll: the paper has closed; the gold starts to rise */
    const MARK = { sun: 0.6, seed: 5.2, planter: 9.4, offer: 24.6, elephant: 18.7, oil: 22.6, teach: 11.7 };
    const tall = matchMedia('(max-aspect-ratio:4/5)').matches;
    const poster = new Image();
    poster.src = tall ? 'assets/alive/film-poster-tall.webp' : 'assets/alive/film-poster.webp';
    film.poster = poster.src;
    film.controls = false;
    pause.hidden = false;
    let stopped = calm || saver, wanted = true, seen = true;

    const label = () => {
      $('span', pause).textContent = stopped ? 'Play' : 'Pause';
      $('path', pause).setAttribute('d', stopped ? 'M8 5v14l11-7z' : 'M8 5v14M16 5v14');
    };
    const run = () => {
      if (!wanted || !seen || stopped || document.hidden) { film.pause(); return; }
      /* a browser that refuses to start it says NotAllowedError; a quick pause also ends a play(), and that is no refusal */
      film.play().catch((e) => { if (e.name === 'NotAllowedError') { stopped = true; label(); } });
    };
    pause.addEventListener('click', () => { stopped = !stopped; label(); run(); });
    document.addEventListener('visibilitychange', run);
    label();
    if ('IntersectionObserver' in window) new IntersectionObserver(([e]) => { seen = e.isIntersecting; run(); }).observe(open);
    if (calm) return;

    const canvas = el('canvas', 'open-c', { 'aria-hidden': 'true' });
    hero.after(canvas);
    const ctx = canvas.getContext('2d');
    const ORDER = ['sun', 'seed', 'planter', 'offer', 'elephant', 'oil', 'teach', 'rest'];   /* the order of Rajan's logo film */
    const shapes = ORDER.map(shape), whole = join(shapes), sun = join(shapes.slice(0, 1));
    /* Taking a picture out of a video is the dearest step, so each film picture is taken once and kept for the frames between */
    const kept = document.createElement('canvas'), keep = kept.getContext('2d', { alpha: false });
    let fresh = true;
    const media = () => {
      if (!ready(film)) return kept.width > 1 && kept.dataset.on ? kept : ready(poster) ? poster : null;
      if (!fresh && film.requestVideoFrameCallback) return kept;
      const r = ratioOf(film), w = Math.round(Math.min(film.videoWidth, Math.max(g.w, g.h * r) * g.dpr));
      if (kept.width !== w) { kept.width = w; kept.height = Math.round(w / r); }
      keep.drawImage(film, 0, 0, kept.width, kept.height);
      kept.dataset.on = '1';
      fresh = false;
      return kept;
    };
    const g = { w: 0, h: 0, dpr: 1, k: 1, x: 0, y: 0, vh: 0, travel: 1, from: 0, zoom: 1 };
    let live = false, at = '', p = -1, drawn = -1, peek = null, shown = '';

    const state = (name) => {
      if (name === at) return;
      at = name;
      open.dataset.at = name;
      wanted = name !== 'landed';
      run();
    };
    const measure = () => {
      live = innerHeight >= 480 && !calm;
      open.classList.toggle('is-live', live);
      if (!live) { delete open.dataset.at; at = ''; wanted = true; peek = null; open.classList.remove('on-paper', 'is-peek'); root.classList.remove('in-open', 'on-film'); run(); return; }
      open.style.setProperty('--tx-h', `${text.offsetHeight}px`);
      g.vh = innerHeight; g.vw = innerWidth;
      const a = pin.getBoundingClientRect(), b = emblem.getBoundingClientRect();
      g.w = a.width; g.h = a.height;
      open.style.setProperty('--pin-h', `${a.height}px`);
      g.dpr = fit(canvas, g.w, g.h, SHARP);
      g.k = b.width / LOGO;
      g.x = b.left - a.left - 10 * g.k;
      g.y = b.top - a.top - 10 * g.k;
      g.from = open.getBoundingClientRect().top + scrollY;
      g.travel = open.offsetHeight - a.height;
      g.zoom = Math.hypot(g.w, g.h) / 2 / (EYE.sun[2] * g.k) * 1.03;
      drawn = -1;
      wake();
    };

    /* Where the logo stands at this point of the scroll: from inside the sun's disc to its place beside the headline */
    const viewAt = (t) => {
      const e = soft(t), size = Math.pow(g.zoom, 1 - e);
      const home = [g.x + EYE.sun[0] * g.k, g.y + EYE.sun[1] * g.k];
      const drift = soft(clamp(t * 1.12));
      const cx = mix(g.w / 2, home[0], drift), cy = mix(g.h / 2, home[1], drift);
      const k = g.k * size;
      return { k, x: cx - EYE.sun[0] * k, y: cy - EYE.sun[1] * k };
    };
    /* The film shrinks with the paper, so the whole picture ends up inside the logo */
    const placeAt = ({ k, x, y }, m) => {
      const l = Math.max(0, x + 10 * k), t = Math.max(0, y + 10 * k);
      const r = Math.min(g.w, x + 990 * k), b = Math.min(g.h, y + 990 * k);
      return cover([l, t, Math.max(1, r - l), Math.max(1, b - t)], ratioOf(m));
    };
    /* how many logo units there are from the sun to the farthest corner: under 90 only the sun can be seen */
    const far = ({ k, x, y }) => {
      const cx = x + EYE.sun[0] * k, cy = y + EYE.sun[1] * k;
      return Math.hypot(Math.max(cx, g.w - cx), Math.max(cy, g.h - cy)) / k;
    };
    const draw = () => {
      const m = media();
      if (!m) return;
      const view = viewAt(span(p, 0, CLOSED));
      const q = span(p, GILT, 0.985) * (ORDER.length + 2);
      paint(ctx, { ...g, view, shapes, cut: far(view) < 90 ? sun : whole, media: m, place: placeAt(view, m), gold: GOLD, warm: soft(span(p, 0.48, CLOSED)), full: q > 0 ? (s) => soft(clamp((q - ORDER.indexOf(s.id)) / 3)) : null });
    };

    scenes.add((dt) => {
      if (!live) return false;
      const goal = clamp((scrollY - g.from) / g.travel);
      const before = p;
      p = p < 0 || Math.abs(goal - p) < 0.0004 ? goal : p + (goal - p) * (1 - Math.exp(-dt / 70));
      const inside = scrollY < g.from + g.travel + g.vh;
      root.classList.toggle('in-open', scrollY < g.from + g.travel + 40);
      root.classList.toggle('on-film', p < 0.035);
      open.classList.toggle('on-paper', p > 0.12);
      const near = soft(span(p, 0.5, CLOSED)).toFixed(3);
      if (near !== shown) { open.style.setProperty('--near', near); shown = near; }
      state(p <= 0.0005 ? 'film' : p < 0.9995 ? 'closing' : 'landed');
      if (at === 'closing' && inside && (p !== before || drawn !== film.currentTime)) { draw(); drawn = film.currentTime; }
      return p !== goal;
    });
    /* while the paper stands still the film keeps running inside the pictures: one drawing for each film picture */
    const follow = () => {
      fresh = true;
      if (at === 'closing' && !frame) draw(); else if (peek) peek.draw();
      film.requestVideoFrameCallback(follow);
    };
    if (film.requestVideoFrameCallback) film.requestVideoFrameCallback(follow);

    /* On the landed logo, pointing at a picture empties its gold and shows that part of the film inside it */
    const lookIn = (id) => {
      const s = shapes.find((o) => o.id === id), me = { id, g: 1, goal: 0, ok: false };
      me.draw = () => {
        const m = media(), view = { k: g.k, x: g.x, y: g.y }, [a, b, c, d] = s.box;
        if (!m || !me.ok) return;
        paint(ctx, { ...g, view, shapes: [s], cut: s.path, media: m, gold: GOLD, full: () => me.g,
          place: cover([a * g.k + g.x, b * g.k + g.y, (c - a) * g.k, (d - b) * g.k], ratioOf(m)) });
      };
      const go = () => { if (peek === me) { me.ok = true; open.classList.add('is-peek'); film.play().catch(() => {}); wake(); } };
      film.addEventListener('seeked', go, { once: true });
      film.currentTime = MARK[id];
      return me;
    };
    scenes.add((dt) => {
      if (!peek || !peek.ok) return false;
      const step = dt / (peek.goal ? 300 : 520);
      peek.g = clamp(peek.g + (peek.goal > peek.g ? step : -step));
      if (at !== 'landed') { peek = null; open.classList.remove('is-peek'); return false; }
      peek.draw();
      if (peek.g !== peek.goal) return true;
      if (peek.goal) { peek = null; open.classList.remove('is-peek'); film.pause(); }
      return false;
    });
    if (mouse.matches && !saver) {
      $$('a', emblem).forEach((a) => {
        const id = $('path', a).id.slice(2);
        const on = () => { if (at === 'landed') { peek = lookIn(id); wake(); } };
        const off = () => { if (peek?.id === id) { peek.goal = 1; if (!peek.ok) peek = null; wake(); } };
        a.addEventListener('pointerenter', on);
        a.addEventListener('pointerleave', off);
      });
    }

    const landing = () => g.from + g.travel + 1;
    let led = false;                      /* the arrow moves the focus itself, with its own slower scroll */
    down.addEventListener('click', (e) => {
      if (!live) return;
      e.preventDefault();
      glide(landing(), 2600);
      led = true;
      $('a', text).focus({ preventScroll: true });
      led = false;
    });
    hero.addEventListener('focusin', () => { if (live && !led && scrollY < g.from + g.travel * 0.98) glide(landing(), 900); });
    /* A phone's address bar and keyboard also send resizes: measure once a frame, and never while someone is typing */
    let due = 0;
    const resized = () => {
      if (innerWidth === g.vw && document.activeElement?.matches('input,textarea,select')) return;
      cancelAnimationFrame(due); due = requestAnimationFrame(measure);
    };
    hush.add(() => {
      const before = open.offsetHeight, past = scrollY >= g.from + before - innerHeight * 0.5, y = scrollY, late = p > 0.5;
      if (calm) { stopped = true; label(); }
      measure();
      if (past) scrollTo({ top: y + open.offsetHeight - before, behavior: 'instant' }); else if (late) hero.scrollIntoView({ behavior: 'instant' });
    });
    measure();
    run();
    addEventListener('resize', resized);
    addEventListener('load', measure);
    document.fonts?.ready.then(measure);
  };

  /* ---------- 2. Windows: a print opens onto the real thing and grows until the picture fills its card ---------- */
  const GROW = 1050, CLOSE = 620;         /* milliseconds */
  const moving = new Set();
  scenes.add((dt) => { moving.forEach((me) => { if (!me.step(dt)) moving.delete(me); }); return moving.size > 0; });

  /* t 0: the picture where it is printed. t 1: its thick spot covers everything up to `reach` around `to`. */
  const zoomView = (t, { k, eye, from, to, reach }) => {
    const now = k * Math.pow(Math.max(1, reach / (eye[2] * k)), t), d = soft(t);
    return { k: now, x: mix(from[0], to[0], d) - eye[0] * now, y: mix(from[1], to[1], d) - eye[1] * now };
  };
  /* Where a print stands inside a box, in the numbers the painter needs */
  const standing = (print, box, id) => {
    const vb = print.viewBox.baseVal, p = print.getBoundingClientRect(), b = box.getBoundingClientRect(), eye = EYE[id];
    const k = Math.min(p.width / vb.width, p.height / vb.height);
    const x = p.left - b.left + (p.width - vb.width * k) / 2 - vb.x * k, y = p.top - b.top + (p.height - vb.height * k) / 2 - vb.y * k;
    return { w: b.width, h: b.height, k, x, y, eye, from: [eye[0] * k + x, eye[1] * k + y], to: [b.width / 2, b.height / 2], reach: Math.hypot(b.width, b.height) / 2 * 1.05 };
  };
  const ease = (t) => 1 - Math.pow(1 - t, 2.2);
  const ahead = 'IntersectionObserver' in window ? new IntersectionObserver((list) => list.forEach((e) => {
    if (e.isIntersecting) { e.target.load?.(); ahead.unobserve(e.target); }
  }), { rootMargin: '500px 0px' }) : null;

  /* print: the svg on the card (or null: the picture opens from the middle). keep: the window stays the size of the print. */
  const makeWindow = (host, { print, id, src, high = 0.5, dark = null, keep = false, warm = 0 }) => {
    const layer = el('span', `wn${keep ? ' wn-keep' : ''}`, { 'aria-hidden': 'true' });
    const still = new Image(), film = el('video', 'wn-v', { playsinline: '', preload: 'none', tabindex: '-1' });
    const canvas = el('canvas', 'wn-c'), ctx = canvas.getContext('2d'), s = shape(id);
    film.muted = true;
    film.style.objectPosition = `50% ${high * 100}%`;
    layer.append(film, canvas, el('span', 'wn-s'));
    host.classList.add('has-wn');
    host.append(layer);
    let box = null, dpr = 1, t = 0, goal = 0, ok = false, timer = 0, following = false;
    const picture = () => (ready(film) ? film : still);
    const render = () => {
      const z = keep ? 0 : ease(span(t, 0.06, 1)), view = keep ? { k: box.k, x: box.x, y: box.y } : zoomView(z, box);
      const m = picture();
      canvas.style.opacity = span(t, 0, keep ? 1 : 0.16);
      if (print) print.style.opacity = t > 0 ? box.ink * (1 - span(t, 0, keep ? 1 : 0.16)) : '';
      paint(ctx, { w: box.w, h: box.h, dpr, view, shapes: [s], cut: s.path, media: m, place: cover(box.area, ratioOf(m), high), shade: box.shade, deep: span(z, 0.1, 0.5), warm });
      host.classList.toggle('is-wide', !keep && z > 0.42);
      layer.classList.toggle('is-full', !keep && t === 1);
    };
    /* a window that stays the size of its print is drawn again for each picture of its clip */
    const follow = () => {
      following = t > 0;
      if (!following) return;
      render();
      film.requestVideoFrameCallback(follow);
    };
    const me = {
      host,
      step(dt) {
        if (!ok) return false;
        t = clamp(t + (goal > t ? dt / GROW : -dt / CLOSE));
        render();
        if (t === 0) {
          film.pause(); layer.classList.remove('is-on'); if (print) print.style.opacity = '';
          if (goal === 0 && !mouse.matches && film.src) { film.removeAttribute('src'); film.load(); }      /* phones can only hold a few open videos */
        }
        return t !== goal;
      },
      load() { still.src = `assets/alive/${src}.webp`; },
      open(loop = true) {
        clearTimeout(timer);
        if (calm) return;
        shut(me);
        if (goal === 1) return;
        goal = 1;
        if (!still.src) me.load();
        if (!film.poster) film.poster = still.src;
        if (!film.src && !saver) film.src = `assets/alive/${src}.mp4`;
        film.loop = loop;
        const start = () => {
          if (goal !== 1) return;
          if (t === 0) {
            box = print ? standing(print, layer, id) : middle(layer, s, EYE[id]);
            const [a, b, c, d] = s.box;
            box.area = keep ? [a * box.k + box.x, b * box.k + box.y, (c - a) * box.k, (d - b) * box.k] : [0, 0, box.w, box.h];
            box.ink = print ? Number(getComputedStyle(print).opacity) : 1;
            box.shade = dark && shadeFor(ctx, dark(), box);
            dpr = fit(canvas, box.w, box.h);
          }
          ok = true;
          layer.classList.add('is-on');
          if (!saver) { if (!loop) film.currentTime = 0; film.play().catch(() => {}); }
          if (keep && !following && film.requestVideoFrameCallback) { following = true; film.requestVideoFrameCallback(follow); }
          moving.add(me); wake();
        };
        (still.complete && still.naturalWidth ? Promise.resolve() : still.decode()).then(start).catch(() => { goal = 0; });
      },
      close() { clearTimeout(timer); if (goal === 0) return; goal = 0; moving.add(me); wake(); },
      soon(ms, loop, shy = false) { clearTimeout(timer); timer = setTimeout(() => { if (!shy || !held()) me.open(loop); }, ms); },
    };
    layer.load = me.load;
    ahead?.observe(layer);
    windows.push(me);
    return me;
  };
  const windows = [];
  hush.add(() => { if (calm) shut(); });
  /* a keyboard on a phone or tablet: the focused card keeps its window */
  const held = () => document.activeElement?.matches('.has-wn:focus-visible');
  /* The same shade as .wn-s in the css, drawn inside the window while it grows: [x0, y0, x1, y1] of the card, then stops */
  const NIGHT = (a) => `rgba(25,21,17,${a})`;
  const shadeFor = (ctx, { line: [a, b, c, d], stops }, { w, h }) => {
    const fill = ctx.createLinearGradient(a * w, b * h, c * w, d * h);
    stops.forEach(([at, alpha]) => fill.addColorStop(at, NIGHT(alpha)));
    return fill;
  };
  const UP = { line: [0, 1, 0, 0], stops: [[0, 0.9], [0.42, 0.72], [0.84, 0]] }, UP_HIGH = { line: [0, 1, 0, 0], stops: [[0, 0.9], [0.3, 0.86], [0.52, 0.6], [0.8, 0]] };
  const SIDE = (right) => ({ line: right ? [1, 0, 0, 0] : [0, 0, 1, 0], stops: [[0, 0.9], [0.18, 0.9], [0.44, 0.66], [0.74, 0]] });
  const shut = (but) => windows.forEach((w) => { if (w !== but) w.close(); });
  const middle = (layer, s, eye) => {
    const b = layer.getBoundingClientRect(), [l, t, r, d] = s.box;
    const k = Math.min(b.width / (r - l), b.height / (d - t)) * 0.5;
    const x = b.width / 2 - (l + r) / 2 * k, y = b.height / 2 - (t + d) / 2 * k;
    return { w: b.width, h: b.height, k, x, y, eye, from: [eye[0] * k + x, eye[1] * k + y], to: [b.width / 2, b.height / 2], reach: Math.hypot(b.width, b.height) / 2 * 1.05 };
  };

  /* Mouse and keyboard: open while on the card. Finger: the card in the middle of the screen opens by itself, plays its
     few seconds once and rests; a tap still goes straight to the page. */
  const answers = (host, w) => {
    host.addEventListener('pointerenter', (e) => { if (e.pointerType === 'mouse') w.soon(90, true); });
    host.addEventListener('pointerleave', (e) => { if (e.pointerType === 'mouse' && !host.matches(':focus-visible')) w.close(); });
    host.addEventListener('focusin', (e) => { if (e.target.matches(':focus-visible')) w.open(true); });
    host.addEventListener('focusout', () => { if (!host.matches(':hover')) w.close(); });
    if (mouse.matches) return;
    new IntersectionObserver(([e]) => {
      if (held()) return;
      if (e.isIntersecting) w.soon(260, false, true); else w.close();
    }, { rootMargin: '-46% 0px -46% 0px' }).observe(host);
  };

  /* ---------- 3. The prints move a little, each in its own way ---------- */
  const PARTS = {                         /* class, strokes of the path, the point it turns or grows from */
    sun: [['turn', [0, 1, 2, 4, 5, 6, 7, 8], 508, 117]],
    seed: [['sprout', [2], 262, 392]],
    planter: [['lean', [1], 716, 405], ['shoot', [2], 584, 370]],
    offer: [['rest', [2], 560, 500]],
    elephant: [['lift', [1, 6, 7], 962, 540], ['lift', [2, 3, 4], 962, 540]],
    oil: [['drop', [3, 4], 120, 650], ['rise', [5], 208, 628]],
    teach: [['arm', [2], 700, 950]],
    teacher: [['arm', [0, 1, 2, 3], 700, 950]],
  };
  const SVG = 'http://www.w3.org/2000/svg';
  const g = (cls, at, kids) => {
    const n = document.createElementNS(SVG, 'g');
    if (cls) n.setAttribute('class', `lp-${cls}`);
    if (at) n.setAttribute('transform', `translate(${at})`);
    kids.forEach((k) => n.append(k));
    return n;
  };
  const line = (d, clip) => {
    const n = document.createElementNS(SVG, 'path');
    n.setAttribute('d', d); n.setAttribute('fill-rule', 'evenodd');
    if (clip) n.setAttribute('clip-path', `url(#${clip})`);
    return n;
  };
  const about = (cls, x, y, node) => g('', `${x} ${y}`, [g(cls, '', [g('', `${-x} ${-y}`, [node])])]);
  /* the two listeners are one stroke: their heads are cut at the neck so they can look up */
  const HEADS = [[392, 804, 350, 730, 90], [494.5, 830.5, 440, 752, 90]];
  const clips = () => {
    const defs = $('svg.defs defs'), box = (x, y, w, h) => `M${x} ${y}h${w}v${h}h${-w}z`;
    const add = (id, d) => { const c = document.createElementNS(SVG, 'clipPath'); c.id = id; const p = line(d); p.setAttribute('clip-rule', 'evenodd'); c.append(p); defs.append(c); };
    HEADS.forEach(([, y, l, top, w], n) => add(`lp-h${n}`, box(l, top, w, y - top + 0.8)));
    add('lp-body', box(300, 700, 400, 300) + HEADS.map(([, y, l, top, w]) => box(l, top, w, y - top - 0.8)).join(''));
  };
  const liven = (svg, id) => {
    const d = strokes(id === 'teacher' ? $('path', svg) : $(`#p-${id}`)), moved = new Set();
    const parts = PARTS[id].map(([cls, list, x, y]) => { list.forEach((n) => moved.add(n)); return about(cls, x, y, line(list.map((n) => d[n] || '').join(' '))); });
    if (id === 'teach') {
      moved.add(0);
      parts.push(line(d[0], 'lp-body'), ...HEADS.map(([x, y], n) => about(`look lp-look${n}`, x, y, line(d[0], `lp-h${n}`))));
    }
    const rest = d.filter((_, n) => !moved.has(n)).join(' ');
    svg.replaceChildren(...(rest ? [line(rest)] : []), ...parts);
    svg.classList.add('lp', 'lp-before');
    svg.dataset.pic = id;
  };
  const nameOf = (svg) => svg.dataset.pic || $('use', svg)?.getAttribute('href').replace('#p-', '') || (svg.closest('.sv-advice') ? 'teacher' : '');

  /* ---------- 4. The sections ---------- */
  const wakePrints = () => {
    clips();
    const seen = new IntersectionObserver((list) => list.forEach((e) => {
      if (e.isIntersecting) { e.target.classList.remove('lp-before'); seen.unobserve(e.target); }
    }), { threshold: 0.55 });
    $$('.bands .print,.svc .print,.pp-print,.why-pr .print,.st-pr,.pb svg').forEach((svg) => {
      liven(svg, nameOf(svg));
      if (!svg.matches('.st-pr')) seen.observe(svg);       /* the story lights its own prints, in order */
    });
  };
  const cards = () => {
    const narrow = matchMedia('(max-width:980px)');
    /* card, clip, and how high in the clip the people are (0 top, 1 bottom) */
    [['.b1 a', 'w-land', 0.3], ['.b2 a', 'w-temple', 0.55], ['.b3 a', 'w-estate', 0.6], ['.b4 a', 'w-grower', 0.5], ['#s-land a', 's-land', 0.1], ['#s-plant a', 's-plant', 0.4],
      ['#s-care a', 's-care', 0.5], ['#s-mature a', 's-mature', 0.4], ['#s-train a', 's-train', 0.3], ['#s-advice a', 's-advice', 0.3]].forEach(([css, src, high]) => {
      const host = $(css), print = $('.print', host), band = css.startsWith('.b');
      const dark = () => (narrow.matches ? (band ? UP_HIGH : UP) : band ? SIDE(/[13]/.test(css)) : css === '#s-advice a' ? SIDE(false) : UP);
      answers(host, makeWindow(host, { print, id: nameOf(print), src, high, dark }));
    });
    [['.gold', 'p-gold', 0.75], ['.prem', 'p-prem', 0.25]].forEach(([css, src, warm]) => {
      const host = $(`.plans ${css}`), print = $('.pp-print', host);
      answers(host, makeWindow(host, { print, id: nameOf(print), src, keep: true, warm }));
    });
    [['.cw-grow .ph', 'c-rajan', 'planter'], ['.cw-sci li:first-child .ph', 'c-kt', 'seed']].forEach(([css, src, id]) => {
      const host = $(css);
      answers(host, makeWindow(host, { id, src }));
    });
  };

  /* A window that the scroll itself opens: the offering onto heartwood, the drop of oil onto the Sandaura photo */
  const scrollWindow = ({ box, print, id, media, from, to, done }) => {
    const canvas = el('canvas', 'wn-c', { 'aria-hidden': 'true' }), ctx = canvas.getContext('2d'), s = shape(id);
    box.append(canvas);
    let place = null, dpr = 1, p = -1, top = 0;
    const measure = () => {
      print.style.opacity = '';
      place = standing(print, box, id);
      dpr = fit(canvas, place.w, place.h);
      top = box.getBoundingClientRect().top + scrollY;
      p = -1;
      wake();
    };
    const scene = (dt) => {
      if (!place || !ready(media)) return false;
      const y = (top - scrollY) / innerHeight;
      if (y > 1.1 || (top + place.h - scrollY) < -60) return false;
      const goal = calm ? 1 : clamp((from - y) / (from - to)), was = p;
      p = calm || p < 0 || Math.abs(goal - p) < 0.001 ? goal : p + (goal - p) * (1 - Math.exp(-dt / 90));
      if (p === was) return false;
      box.classList.toggle('is-full', p === 1);
      canvas.style.opacity = span(p, 0, 0.12);
      print.style.opacity = p > 0.03 ? '0' : '';
      if (p > 0 && p < 1) paint(ctx, { w: place.w, h: place.h, dpr, view: zoomView(soft(p), place), shapes: [s], cut: s.path, media, place: cover([0, 0, place.w, place.h], ratioOf(media)) });
      done?.(p);
      return p !== goal;
    };
    scenes.add(scene);
    if (!ready(media)) media.addEventListener('load', () => { p = -1; wake(); }, { once: true });
    new ResizeObserver(measure).observe(box);
    addEventListener('load', measure);
    document.fonts?.ready.then(measure);
    hush.add(measure);
  };
  const why = () => {
    const sec = $('.why'), box = el('div', 'why-w', { 'aria-hidden': 'true' });
    const img = el('img', 'why-i', { alt: '', width: 1400, height: 1400, srcset: 'assets/alive/heartwood-760.webp 760w, assets/alive/heartwood.webp 1400w', sizes: '(max-width:980px) 100vw, 46vw', loading: 'lazy', decoding: 'async' });
    img.src = 'assets/alive/heartwood-760.webp';
    box.append(img);
    $('.why-pr', sec).before(box);
    scrollWindow({ box, print: $('.why-pr .print', sec), id: 'offer', media: img, from: 0.72, to: 0.12 });
  };
  const picture = (cls, view, d) => {
    const n = document.createElementNS(SVG, 'svg');
    Object.entries({ viewBox: view, class: cls, 'aria-hidden': 'true' }).forEach(([k, v]) => n.setAttribute(k, v));
    n.append(line(d));
    return n;
  };
  const SAPLING = '534 204 76 170', sapling = () => strokes($('#p-planter'))[2];
  /* Kanpur: v16 had a drawn sapling here. It now opens onto the rows that were planted. */
  const kanpur = () => {
    const box = $('.pile-kan .ph'), print = picture('kan-pr', SAPLING, sapling());
    box.append(print);
    scrollWindow({ box, print, id: 'sapling', media: $('img', box), from: 0.74, to: 0.3 });
    box.classList.add('has-cover');
  };
  const shop = () => {
    const box = $('.sand-hero'), img = $('img', box);
    const print = picture('sand-drop', '40 474 281 292', strokes($('#p-oil')).join(' '));
    box.append(print);
    scrollWindow({ box, print, id: 'oil', media: img, from: 0.78, to: 0.3 });
    box.classList.add('has-drop');
  };

  /* The numbers come up out of their own ruled line, like a row coming up */
  const numbers = () => {
    const strip = $('.cloth');
    $$('dd', strip).forEach((dd, n) => { const up = el('span', 'up'); up.textContent = dd.textContent; up.style.setProperty('--n', n); dd.replaceChildren(up); });
    strip.classList.add('is-low');
    new IntersectionObserver(([e], io) => { if (e.isIntersecting) { strip.classList.remove('is-low'); io.disconnect(); } }, { threshold: 0.35 }).observe(strip);
  };

  /* The six steps are one row of plants: each is taller than the last, and they come up as the reader scrolls past */
  const row = () => {
    const strip = $('[data-path]'), list = $('ol', strip), items = $$('li', list);
    const d = sapling();
    items.forEach((li, n) => {
      const s = picture('way-p', SAPLING, d);
      s.style.setProperty('--tall', `${18 + n * 6}px`);
      li.prepend(s);
    });
    const ground = el('span', 'way-g', { 'aria-hidden': 'true' });
    list.append(ground);
    strip.classList.add('is-way');
    let p = -1, over = 0, at = [], wide = 1, top = 0, tall = 0;
    const measure = () => {
      wide = list.scrollWidth; over = Math.max(0, wide - strip.clientWidth);
      at = items.map((li) => li.offsetLeft / wide);
      const r = strip.getBoundingClientRect();
      top = r.top + scrollY; tall = r.height; p = -1; wake();
    };
    scenes.add((dt) => {
      const y = (top + tall / 2 - scrollY) / innerHeight;
      if (calm || y > 1.2 || y < -0.2) return false;
      const goal = clamp((0.9 - y) / (over ? 0.8 : 0.55)), was = p;
      p = p < 0 || Math.abs(goal - p) < 0.001 ? goal : p + (goal - p) * (1 - Math.exp(-dt / 110));
      if (p === was) return false;
      ground.style.transform = `scaleX(${p.toFixed(4)})`;
      if (over) list.style.transform = `translate3d(${(-over * soft(span(p, 0.12, 0.92))).toFixed(1)}px,0,0)`;
      items.forEach((li, n) => li.classList.toggle('is-up', p > at[n] * 0.94 + 0.02));
      return p !== goal;
    });
    hush.add(() => { strip.classList.toggle('is-way', !calm); if (calm) list.style.transform = ''; measure(); });
    new ResizeObserver(measure).observe(strip);
    addEventListener('load', measure);
    document.fonts?.ready.then(measure);
  };

  /* The story: the thread runs from the Society to RISPL to the shop, and each name lights when it arrives */
  const story = () => {
    const chain = $('.st-chain');
    if (!chain) return;
    const items = $$('li', chain);
    let p = -1, from = 0, tall = 1, at = [];
    const measure = () => { const r = chain.getBoundingClientRect(); from = r.top + scrollY; tall = r.height; at = items.map((li) => li.offsetTop / tall); p = -1; wake(); };
    scenes.add((dt) => {
      const top = from - scrollY;
      if (top > innerHeight * 1.1 || top + tall < 0) return false;
      const down = tall > innerHeight * 0.9, was = p;
      const goal = calm ? 1 : down ? clamp((innerHeight * 0.72 - top) / tall) : clamp((innerHeight * 0.9 - top) / (innerHeight * 0.55));
      p = calm || p < 0 || Math.abs(goal - p) < 0.001 ? goal : p + (goal - p) * (1 - Math.exp(-dt / 120));
      if (p === was) return false;
      chain.style.setProperty('--thread', p.toFixed(4));
      items.forEach((li, n) => {
        const lit = p > (down ? at[n] : n / items.length) + 0.03;
        if (lit) { li.classList.add('is-lit'); $('.st-pr', li).classList.remove('lp-before'); }
      });
      return p !== goal;
    });
    chain.classList.add('is-thread');
    new ResizeObserver(measure).observe(chain);
    addEventListener('load', measure);
    document.fonts?.ready.then(measure);
    hush.add(measure);
  };

  /* The form: a small plant beside the questions, taller with every answer */
  const form = () => {
    const step = $('.enq .stepn'), head = $('.enq h3');
    if (!step) return;
    const s = picture('enq-p', SAPLING, sapling());
    head.before(s);
    const show = () => s.style.setProperty('--grown', 0.4 + 0.15 * ($$('.enq .qs>.fld').findIndex((f) => !f.hidden)));
    new MutationObserver(show).observe(step, { childList: true, characterData: true, subtree: true });
    show();
  };

  /* Each part stands alone: if one cannot run, its section stays as it is written in the page and the others go on */
  const start = (part, undo) => { try { part(); } catch (e) { console.warn(`home-alive: ${part.name} is off.`, e); undo?.(); } };
  start(opening, () => { const o = $('[data-opening]'); o.classList.remove('is-live'); delete o.dataset.at; root.classList.remove('in-open', 'on-film'); });
  if (calm || !('IntersectionObserver' in window)) return;
  motion.addEventListener?.('change', () => { calm = motion.matches; hush.forEach((part) => part()); wake(); });
  const upright = () => $$('.lp-before').forEach((s) => s.classList.remove('lp-before'));
  [wakePrints, cards, why, kanpur, shop, numbers, row, story, form].forEach((part) => start(part, upright));
})();

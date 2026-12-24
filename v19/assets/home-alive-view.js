/* home-alive-view.js: the two things on the home page that open to the full screen (look in home-alive-view.css).
   Photos: a photo is lifted off the page, grows, and goes back to its own place. Drag, arrow keys or the buttons move along the row.
   Client videos: the still comes alive under the pointer; Play lets the same picture grow into a large player. */
(() => {
  'use strict';
  const $ = (s, e = document) => e.querySelector(s);
  const $$ = (s, e = document) => [...e.querySelectorAll(s)];
  const motion = matchMedia('(prefers-reduced-motion: reduce)');
  const saver = Boolean(navigator.connection?.saveData) || /2g|3g/.test(navigator.connection?.effectiveType || '');
  const mouse = matchMedia('(hover: hover) and (pointer: fine)').matches;
  const clamp = (v, a, b) => Math.min(b, Math.max(a, v));
  const OUT = 'cubic-bezier(.22,.75,.12,1)', GROW = 640, BACK = 460, STEP = 560;
  const ms = (n) => (motion.matches ? 0 : n);       /* asked each time: the visitor may change the setting */
  const el = (tag, cls, attrs = {}) => { const n = document.createElement(tag); n.className = cls; Object.entries(attrs).forEach(([k, v]) => n.setAttribute(k, v)); return n; };
  const round = (cls, label, d) => {
    const b = el('button', `vw-b ${cls}`, { type: 'button', 'aria-label': label });
    b.innerHTML = `<svg viewBox="0 0 24 24" aria-hidden="true"><path d="${d}"/></svg>`;
    return b;
  };
  const CROSS = 'M6 6l12 12M18 6L6 18';

  /* A full-screen dialog. The page behind keeps its scroll place, so nothing jumps when it opens. */
  const sheet = (label, leave) => {
    const d = el('dialog', 'vw', { 'aria-label': label }), shut = round('vw-x', 'Close', CROSS);
    d.append(el('div', 'vw-bg'));
    d.addEventListener('cancel', (e) => { e.preventDefault(); leave(); });
    d.addEventListener('wheel', (e) => e.preventDefault(), { passive: false });
    d.addEventListener('keydown', (e) => { 
      const taken = e.target.tagName === 'VIDEO' || (e.key === ' ' && e.target.closest('button'));
      if (!taken && ['PageUp', 'PageDown', 'ArrowUp', 'ArrowDown', 'Home', 'End', ' '].includes(e.key)) e.preventDefault();
    });
    shut.addEventListener('click', leave);
    document.body.append(d);
    return { d, shut };
  };
  const still = (n) => n.getAnimations().forEach((a) => a.cancel());
  /* Moves a picture between its place on the page (`from`, cropped as it is there) and its place on the sheet (`to`) */
  const placeOf = (from, to) => {
    const s = Math.max(from.width / to.width, from.height / to.height);
    const cut = [(to.height - from.height / s) / 2, (to.width - from.width / s) / 2].map((v) => `${Math.max(0, v).toFixed(2)}px`).join(' ');
    const x = from.left + from.width / 2 - to.left - to.width / 2, y = from.top + from.height / 2 - to.top - to.height / 2;
    return { transform: `translate(${x}px,${y}px) scale(${s})`, clipPath: `inset(${cut} round ${5 / s}px)` };
  };
  const HOME = { transform: 'none', clipPath: 'inset(0px 0px round 5px)' };
  const seen = (r) => r.bottom > 0 && r.top < innerHeight && r.right > 0 && r.left < innerWidth;

  /* ---------- Photos ---------- */
  const photos = () => {
    const places = $$('[data-photo]');
    if (!places.length || typeof HTMLDialogElement !== 'function') return;
    let at = 0, x = 0, sizes = [], busy = '', drag = null;       /* busy: 'out' while a photo grows, 'back' while it returns */
    const { d, shut } = sheet('Photo viewer', () => leave());
    const rail = el('div', 'vw-rail'), cap = el('p', 'vw-cap', { 'aria-live': 'polite' }), name = el('span', ''), count = el('b', '');
    const prev = round('vw-p', 'Previous photo', 'M15 5l-7 7 7 7'), next = round('vw-n', 'Next photo', 'M9 5l7 7-7 7');
    cap.append(name, count);
    const slides = places.map((b) => {
      const from = $('img', b), img = el('img', 'vw-i', { alt: from.alt, draggable: 'false', width: from.getAttribute('width'), height: from.getAttribute('height') });
      rail.append(img);
      return { b, from, img, ratio: from.getAttribute('width') / from.getAttribute('height'), most: Number(from.getAttribute('width')) };
    });
    d.append(rail, cap, shut, prev, next);

    const largest = (img) => (img.srcset ? img.srcset.split(',').pop().trim().split(' ')[0] : img.src);
    /* show what the page already has, then change to the large file when it is ready */
    const load = (n) => {
      const s = slides[n];
      if (!s || s.img.src) return;
      s.img.src = s.from.currentSrc || s.from.src;
      const big = new Image();
      big.src = largest(s.from);
      big.decode().then(() => { s.img.src = big.src; }).catch(() => { /* the smaller file stays */ });
    };
    const measure = () => {
      const small = innerWidth < 700, high = innerHeight - (small ? 190 : 176), wide = innerWidth * (small ? 0.86 : 0.74), gap = small ? 14 : 36;
      let left = 0;
      sizes = slides.map((s) => {
        const w = Math.min(high * s.ratio, wide, s.most), h = w / s.ratio;
        Object.assign(s.img.style, { width: `${w}px`, height: `${h}px`, left: `${left}px`, top: `${(small ? 84 : 72) + (high - h) / 2}px` });
        const mid = left + w / 2;
        left += w + gap;
        return mid;
      });
    };
    const goal = (n) => innerWidth / 2 - sizes[n];
    const slide = (to, time) => {
      rail.style.transition = time ? `transform ${time}ms ${OUT}` : 'none';
      rail.style.transform = `translate3d(${to}px,0,0)`;
      x = to;
    };
    const mark = (n) => {
      at = n;
      slides.forEach((s, i) => { s.img.classList.toggle('is-at', i === n); s.img.setAttribute('aria-hidden', String(i !== n)); });
      name.textContent = slides[n].b.dataset.cap;
      count.textContent = `${n + 1} of ${slides.length}`;
      prev.setAttribute('aria-disabled', String(n === 0));
      next.setAttribute('aria-disabled', String(n === slides.length - 1));
      [n, n - 1, n + 1].forEach(load);
    };
    const go = (n, time = ms(STEP)) => {
      if (busy) return;
      const to = clamp(n, 0, slides.length - 1);
      mark(to);
      slide(goal(to), time);
    };
    const open = (n) => {
      measure();
      mark(n);
      slide(goal(n), 0);
      const { b, from, img } = slides[n], start = from.getBoundingClientRect();
      d.showModal();
      shut.focus();
      b.classList.add('is-out');
      requestAnimationFrame(() => d.classList.add('is-open'));
      still(img);
      busy = 'out';
      img.animate([placeOf(start, img.getBoundingClientRect()), HOME], { duration: ms(GROW), easing: OUT }).finished.catch(() => {}).then(() => { if (busy === 'out') busy = ''; });
    };
    function leave() {
      if (busy === 'back' || !d.open) return;
      busy = 'back';
      const { b, from, img } = slides[at];
      b.scrollIntoView({ block: 'nearest', inline: 'nearest', behavior: 'instant' });
      $$('.ph.is-out').forEach((o) => o.classList.remove('is-out'));
      b.classList.add('is-out');
      const here = getComputedStyle(img), cut = here.clipPath;
      const now = { transform: here.transform, clipPath: cut === 'none' ? HOME.clipPath : cut };
      still(img);
      img.style.transform = '';
      const there = from.getBoundingClientRect(), end = seen(there) ? placeOf(there, img.getBoundingClientRect()) : { ...now, opacity: 0 };
      d.classList.remove('is-open');
      d.style.removeProperty('--dim');
      img.animate([now, end], { duration: ms(BACK), easing: 'cubic-bezier(.4,0,.1,1)', fill: 'forwards' }).finished.catch(() => {}).then(() => {
        b.classList.remove('is-out');
        d.close();
        still(img);
        busy = '';
        b.focus({ preventScroll: true });
      });
    }
    /* a browser may close the sheet by itself (a second Esc): the photo must be back on the page */
    d.addEventListener('close', () => {
      if (d.open || busy === '') return;
      $$('.ph.is-out').forEach((o) => o.classList.remove('is-out'));
      d.classList.remove('is-open', 'is-drag');
      still(slides[at].img);
      busy = ''; drag = null;
    });

    places.forEach((b, n) => { b.setAttribute('aria-haspopup', 'dialog'); b.addEventListener('click', () => open(n)); });
    prev.addEventListener('click', () => go(at - 1));
    next.addEventListener('click', () => go(at + 1));
    d.addEventListener('keydown', (e) => {
      const to = { ArrowLeft: at - 1, ArrowRight: at + 1, Home: 0, End: slides.length - 1 }[e.key];
      if (to !== undefined) { e.preventDefault(); go(to); }
    });
    addEventListener('resize', () => { if (d.open) { measure(); slide(goal(at), 0); } });

    /* Drag: sideways moves the row, down puts the photo back */
    const end = (e) => {
      if (!drag) return;
      const { way, dx, dy, speed, hit } = drag, img = slides[at].img;
      drag = null;
      d.classList.remove('is-drag');
      if (!way) {                        /* a plain click: on another photo go there, beside the photos put it back */
        if (e.type !== 'pointerup') return;
        const n = slides.findIndex((s) => s.img === hit);
        if (n < 0) leave(); else if (n !== at) go(n);
        return;
      }
      if (way === 'y') {
        if (dy > 110 || speed > 0.7) { leave(); return; }
        d.style.removeProperty('--dim');
        img.animate([{ transform: img.style.transform }, { transform: 'none' }], { duration: ms(STEP / 2), easing: OUT });
        img.style.transform = '';
        return;
      }
      const flick = Math.abs(speed) > 0.35 ? -Math.sign(speed) : 0, aim = innerWidth / 2 - x;
      const closest = sizes.reduce((best, mid, n) => (Math.abs(mid - aim) < Math.abs(sizes[best] - aim) ? n : best), 0);
      go(flick && closest === at ? at + flick : closest, ms(clamp(STEP - Math.abs(dx) * 0.3, 320, STEP)));
    };
    d.addEventListener('pointerdown', (e) => {
      if (busy || drag || e.button || e.target.closest('button')) return;
      slide(new DOMMatrix(getComputedStyle(rail).transform).m41, 0);      /* catch the row where it is */
      drag = { id: e.pointerId, hit: e.target, x0: e.clientX, y0: e.clientY, from: x, dx: 0, dy: 0, way: '', speed: 0, t: e.timeStamp, last: 0 };
      d.setPointerCapture(e.pointerId);
    });
    d.addEventListener('pointermove', (e) => {
      if (!drag || e.pointerId !== drag.id) return;
      const dx = e.clientX - drag.x0, dy = e.clientY - drag.y0;
      if (!drag.way) {
        if (Math.hypot(dx, dy) < 7) return;
        drag.way = Math.abs(dx) > Math.abs(dy) ? 'x' : 'y';
        d.classList.add('is-drag');
      }
      const v = drag.way === 'x' ? dx : dy, dt = Math.max(1, e.timeStamp - drag.t);
      Object.assign(drag, { dx, dy, speed: drag.speed * 0.4 + (v - drag.last) / dt * 0.6, t: e.timeStamp, last: v });
      if (drag.way === 'y') {
        const down = Math.max(0, dy);
        slides[at].img.style.transform = `translate(${dx * 0.4}px,${down}px) scale(${1 - Math.min(0.12, down / 2400)})`;
        d.style.setProperty('--dim', Math.max(0.35, 1 - down / 460));
        return;
      }
      const to = drag.from + dx, first = goal(0), final = goal(slides.length - 1);
      slide(to > first ? first + (to - first) * 0.3 : to < final ? final + (to - final) * 0.3 : to, 0);
    });
    d.addEventListener('pointerup', end);
    d.addEventListener('pointercancel', end);
  };

  /* ---------- Client videos ---------- */
  const CLIPS = { Shubham: 'r-shubham', Raju: 'r-raju', Venkatesh: 'r-venkatesh' };
  const preview = (card, box) => {
    const who = Object.keys(CLIPS).find((n) => $('video', box).getAttribute('aria-label').includes(n));
    if (!who || saver) return;
    const v = el('video', 'rv-p', { playsinline: '', loop: '', preload: 'none', tabindex: '-1', 'aria-hidden': 'true' });
    v.muted = true;
    $('video', box).after(v);
    v.addEventListener('playing', () => v.classList.add('is-on'));
    const on = () => {
      if (motion.matches || $('dialog[open]')) return;
      if (!v.src) v.src = `assets/alive/${CLIPS[who]}.mp4`;
      v.play().catch(() => { /* the still stays */ });
    };
    const off = () => { v.classList.remove('is-on'); v.pause(); };
    if (mouse) {
      card.addEventListener('pointerenter', on);
      card.addEventListener('pointerleave', off);
      box.addEventListener('focusin', on);
      box.addEventListener('focusout', off);
    } else {
      new IntersectionObserver(([e]) => (e.isIntersecting ? on() : off()), { rootMargin: '-35% 0px -35% 0px', threshold: 0.4 }).observe(box);
    }
  };
  const player = () => {
    const boxes = $$('.rev [data-vid]');
    if (!boxes.length || typeof HTMLDialogElement !== 'function') return;
    let busy = false, from = null, film = null;
    const { d, shut } = sheet('', () => leave());
    const stage = el('div', 'vw-film');
    d.append(stage, shut);
    const open = (box) => {
      const src = $('video', box);
      from = box;
      $$('.rv-p').forEach((v) => { v.classList.remove('is-on'); v.pause(); });
      film = el('video', '', { controls: '', playsinline: '', poster: src.poster, 'aria-label': src.getAttribute('aria-label') });
      film.src = $('source', src).src;
      film.addEventListener('error', () => {
        if (!from) return;
        const sorry = el('p', 'vw-err', { role: 'alert' });
        sorry.textContent = 'This video didn\u2019t load. Please try again later.';
        stage.replaceChildren(sorry);
        shut.focus();
      }, { once: true });
      stage.replaceChildren(film);
      d.setAttribute('aria-label', src.getAttribute('aria-label'));
      d.showModal();
      film.focus();
      requestAnimationFrame(() => d.classList.add('is-open'));
      busy = true;
      const start = box.getBoundingClientRect();
      still(stage);
      box.classList.add('is-out');
      stage.animate([placeOf(start, stage.getBoundingClientRect()), HOME], { duration: ms(GROW), easing: OUT }).finished.catch(() => {}).then(() => { busy = false; });
      film.play().catch(() => { /* the player's own Play button is there */ });
    };
    function leave() {
      if (!d.open || !from) return;
      if (busy) { still(stage); busy = false; }
      const box = from;
      from = null;
      film.pause();
      d.classList.remove('is-open');
      const there = box.getBoundingClientRect();
      stage.animate([HOME, placeOf(there, stage.getBoundingClientRect())], { duration: ms(BACK), easing: 'cubic-bezier(.4,0,.1,1)', fill: 'forwards' }).finished.catch(() => {}).then(() => {
        box.classList.remove('is-out');
        d.close();
        still(stage);
        film.removeAttribute('src');
        stage.replaceChildren();
        $('.play', box)?.focus({ preventScroll: true });
      });
    }
    d.addEventListener('close', () => {            /* closed by the browser itself */
      if (d.open || !from) return;
      from.classList.remove('is-out');
      from = null; busy = false;
      d.classList.remove('is-open');
      still(stage);
      stage.replaceChildren();
    });
    boxes.forEach((box) => {
      preview(box.closest('.rc'), box);
      /* the theme's own Play would start the small player: this one is asked first */
      box.addEventListener('click', (e) => { if (e.target.closest('.play')) { e.stopPropagation(); open(box); } }, true);
    });
    d.addEventListener('click', (e) => { if (e.target.matches('.vw-bg')) leave(); });
  };

  photos();
  if (!motion.matches && 'IntersectionObserver' in window) player();
})();

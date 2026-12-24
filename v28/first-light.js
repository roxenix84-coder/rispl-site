/* first-light.js: connects the page to the live scenes: where the visitor is, what the words do, and the small buttons. */
(() => {
  'use strict';
  const root = document.documentElement, $ = (s, e = document) => e.querySelector(s), $$ = (s, e = document) => [...e.querySelectorAll(s)];
  const clamp = (x, a = 0, b = 1) => Math.min(b, Math.max(a, x)), ramp = (x, a, b) => clamp((x - a) / (b - a)), ease = (t) => t * t * (3 - 2 * t);
  /* the page's own words for what this script says; an English page holds no list, and the English here is used */
  const WORDS = JSON.parse(document.getElementById('words')?.textContent || '{}'), say = (en) => WORDS[en] || en;
  const CHAPTERS = [[5.2, 'Seeds'], [7.3, 'Young plants'], [9.55, 'Planting'], [11.85, 'Growing'], [16.6, 'The plantation'], [19, 'Harvest'], [23.1, 'Heartwood'], [25.25, 'Sandalwood powder'], [26.85, 'Carving'], [29, '']];
  const top = $('[data-top]'), home = $('.home'), story = $('.story'), calm = $('[data-calm]'), gl = root.classList.contains('gl');
  const topOf = (el) => el.getBoundingClientRect().top + scrollY;

  /* The header steps aside while reading down and returns on the way up. The sun beside the page shows how far the day has come */
  const rail = $('.day'), sun = $('i', rail), marks = $$('a', rail), places = marks.map((m) => $(m.getAttribute('href')) || home), nights = $$('.dark,.foot');
  let before = 0, here = -1, long = rail.clientHeight - 28; addEventListener('resize', () => { long = rail.clientHeight - 28; });
  const dark = (y) => nights.some((n) => { const r = n.getBoundingClientRect(); return r.top < y && r.bottom > y; });
  const dayTops = () => places.map((p, i) => (i ? topOf(p) - innerHeight * .45 : 0));
  const follow = () => {
    const y = scrollY, H = innerHeight, tops = dayTops(), night = dark(40), pale = y < H * .9 || dark(H * .5);
    top.classList.toggle('is-solid', y > H * (gl ? .3 : .6)); top.classList.toggle('is-night', night); root.classList.toggle('deep', y > H * .5); rail.classList.toggle('is-pale', pale);
    if (Math.abs(y - before) > 6) { const down = y > before && y > H * .5; top.classList.toggle('is-away', down); root.classList.toggle('down', down); before = y; }
    let n = 0; while (n < tops.length - 1 && tops[n + 1] <= y) n++;
    const end = n < tops.length - 1 ? tops[n + 1] : tops[n] + 1, part = n < tops.length - 1 ? ramp(y, tops[n], end) : 0;
    sun.style.setProperty('--sun', `${((n + part) / (tops.length - 1) * long).toFixed(1)}px`);
    if (n !== here) { here = n; marks.forEach((m, i) => (i === n ? m.setAttribute('aria-current', 'true') : m.removeAttribute('aria-current'))); }
  };
  addEventListener('scroll', follow, { passive: true }); addEventListener('resize', follow); follow();

  /* The sun can be taken by hand: drag it along its line to travel through the day. A plain click still goes to that part of the page */
  const SLIP = 5, CLICK_AFTER_DRAG = 300; let drag = null, dropped = 0;
  const drop = () => { if (drag && drag.on) { dropped = performance.now(); rail.classList.remove('is-held'); } drag = null; };
  /* a pointer the browser will not let us hold (released meanwhile) simply is not a drag */
  const take = (id) => { try { rail.setPointerCapture(id); return true; } catch (e) { return false; } };
  rail.addEventListener('pointerdown', (e) => { if (e.button === 0) drag = { y: e.clientY, on: false }; });
  rail.addEventListener('pointermove', (e) => {
    if (!drag) return;
    if (e.buttons === 0) { drop(); return; } /* let go somewhere we did not see */
    if (!drag.on) {
      if (Math.abs(e.clientY - drag.y) < SLIP) return;
      if (!take(e.pointerId)) { drag = null; return; }
      drag = { ...drag, on: true }; rail.classList.add('is-held');
    }
    const tops = dayTops(), at = clamp((e.clientY - rail.getBoundingClientRect().top - 14) / long) * (tops.length - 1), n = Math.min(tops.length - 2, Math.floor(at));
    scrollTo({ top: tops[n] + (at - n) * (tops[n + 1] - tops[n]), behavior: 'instant' });
  });
  for (const end of ['pointerup', 'pointercancel', 'lostpointercapture']) rail.addEventListener(end, drop);
  rail.addEventListener('click', (e) => { if (performance.now() - dropped < CLICK_AFTER_DRAG) e.preventDefault(); }, true);
  rail.addEventListener('dragstart', (e) => e.preventDefault());

  /* Headings take the light once, when they come into view */
  const lit = new IntersectionObserver((es) => es.forEach((e) => { if (e.isIntersecting) { e.target.classList.add('lit'); lit.unobserve(e.target); } }), { rootMargin: '0px 0px -14% 0px' });
  $$('[data-lit]').forEach((h) => lit.observe(h));

  /* Client videos open large. Without this script the link opens the film itself */
  const cinema = $('.cinema'), film = $('video', cinema), says = $('p', cinema); let opener = null;
  $$('[data-video]').forEach((a) => a.addEventListener('click', (e) => {
    if (!cinema.showModal || e.ctrlKey || e.metaKey || e.shiftKey) return;
    e.preventDefault(); opener = a; says.textContent = ''; film.src = a.href; cinema.showModal(); film.play().catch(() => {}); // the visitor can still press play
  }));
  film.addEventListener('error', () => { if (film.getAttribute('src')) says.textContent = say('This video didn’t load. Please try again later.'); });
  $('[data-shut]', cinema).addEventListener('click', () => cinema.close());
  cinema.addEventListener('click', (e) => { if (e.target === cinema) cinema.close(); });
  cinema.addEventListener('close', () => { film.pause(); film.removeAttribute('src'); film.load(); opener?.focus(); });

  if (!gl) { $('.stage').remove(); return; }

  /* writes only when something changed */
  const last = new Map(), idOf = new WeakMap(); let ids = 0;
  const put = (el, k, v) => { if (!idOf.has(el)) idOf.set(el, ++ids); const id = k + idOf.get(el); if (last.get(id) !== v) { last.set(id, v); el.style.setProperty(k, v); } };
  const steps = $$('.step'), buttons = $$('[data-go]'), whoBox = $('.who'), panes = $('.panes'), doors = $$('[data-who]'), strips = doors.map((a) => a.parentElement);
  const track = $('[data-track]'), work = $('.work'), heart = $('.heart'), beats = $$('.beat'), word = $('[data-chapter]'), wordBox = word.parentElement, sections = $$('main>section');
  let step = 0, beat = 0, stage = null, held = false, ended = false;
  const reach = (el) => clamp((scrollY - topOf(el)) / Math.max(1, el.offsetHeight - innerHeight));
  /* If the live scenes cannot start, or the graphics chip drops them, the same page carries on with its photos, at the same place */
  const plain = (why) => {
    if (ended) return; ended = true; window.bad = String(why || 'no live scenes');
    const at = scrollY > innerHeight * .5 ? sections.find((s) => s.getBoundingClientRect().bottom > innerHeight * .4) : null;
    root.classList.remove('gl', 'gl-title', 'gl-live', 'held', 'walking'); if (stage) stage.stop(); $('.stage').remove();
    track.style.transform = ''; buttons.forEach((b) => b.setAttribute('aria-expanded', 'true')); if (at) at.scrollIntoView({ behavior: 'instant' });
  };
  matchMedia('(prefers-reduced-motion:reduce)').addEventListener('change', (e) => { if (e.matches) { root.classList.remove('mo'); plain('reduced motion'); } });
  /* a window too short for a full scene gets the plain page; a keyboard opening on a phone does not count */
  matchMedia('(max-height:519px) and (orientation:landscape)').addEventListener('change', (e) => { if (e.matches && !document.activeElement.matches('input,select,textarea')) plain('a very short window'); });

  /* services: one open at a time, by scrolling or by choosing */
  const showStep = (n) => { if (n === step) return; step = n; steps.forEach((s, i) => s.classList.toggle('is-on', i === n)); buttons.forEach((t, i) => t.setAttribute('aria-expanded', String(i === n))); };
  const goStep = (n, behavior = 'smooth') => scrollTo({ top: topOf(story) + (story.offsetHeight - innerHeight) * (n + .24) / steps.length, behavior });
  buttons.forEach((t, i) => t.addEventListener('click', () => { if (!ended) goStep(i); }));
  $('.home-tx').addEventListener('focusin', () => { if (!ended && scrollY > innerHeight * .25) scrollTo({ top: 0, behavior: 'instant' }); });
  const showBeat = (n) => { if (n === beat) return; beat = n; beats.forEach((b, i) => b.classList.toggle('is-on', i === n)); };

  /* who we help: the light walks along the strips as you scroll; the pointer or the keyboard can call it over */
  const WIDE = matchMedia('(min-width:861px)'), BIG = .46, SMALL = (1 - BIG) / 3, open = [1, 0, 0, 0]; let called = -1;
  doors.forEach((a, i) => {
    a.addEventListener('pointerenter', (e) => { if (e.pointerType === 'mouse') called = i; });
    a.addEventListener('focus', () => { if (a.matches(':focus-visible')) called = i; });
    a.addEventListener('blur', () => { called = -1; });
  });
  panes.addEventListener('pointerleave', () => { called = -1; });
  const light = (dt) => {
    const r = whoBox.getBoundingClientRect(), P = window.FL?.panes; if (!P || r.top > innerHeight * 1.1 || r.bottom < 0) return;
    const want = called >= 0 ? called : Math.min(3, Math.floor(reach(whoBox) * 4.15)), k = held ? 1 : 1 - Math.exp(-dt * 4.6), box = panes.getBoundingClientRect(), wide = WIDE.matches, size = wide ? box.width : box.height, xs = [0];
    let sum = 0; for (let i = 0; i < 4; i++) { const to = i === want ? 1 : 0; open[i] += (to - open[i]) * k; if (Math.abs(open[i] - to) < .001) open[i] = to; sum += open[i]; }
    for (let i = 0; i < 4; i++) xs.push(xs[i] + size * (SMALL + (BIG - SMALL) * open[i] / Math.max(sum, .001)));
    const fit = size / xs[4]; for (let i = 1; i < 5; i++) xs[i] *= fit;
    const rise = ease(ramp(innerHeight - r.top, innerHeight * .1, innerHeight * 1.02));
    strips.forEach((li, i) => {
      put(li, '--x', `${xs[i].toFixed(2)}px`); put(li, '--w', `${(xs[i + 1] - xs[i]).toFixed(2)}px`); put(li, '--o', ease(open[i]).toFixed(3)); li.classList.toggle('is-on', i === want);
      put(li, '--rise', wide ? `${((1 - rise) * innerHeight * (.06 + .11 * i)).toFixed(1)}px` : '0px');
    });
    Object.assign(P, { open: open.map(ease), x: wide ? xs : xs.map((x) => x + box.top), y: box.top, h: box.height, wide, rise, most: wide ? [size * BIG, box.height] : [box.width, size * BIG] });
  };

  /* before every picture */
  const BEATS = [.2, .39, .585, .835];
  const walk = $('.walk'), sunDown = $('i', walk), stops = $$('.wk', track), dots = stops.map(() => walk.appendChild(document.createElement('b')));
  let walkWide = 0;
  const ticks = () => { walkWide = walk.clientWidth; const far = track.scrollWidth - root.clientWidth, from = stops[0].parentElement.firstElementChild.offsetLeft; stops.forEach((li, i) => dots[i].style.setProperty('--t', `${(clamp((li.offsetLeft - from) / far) * 100).toFixed(2)}%`)); };
  ticks(); addEventListener('resize', ticks); document.fonts.ready.then(ticks);
  const prepare = (dt) => {
    const far = track.scrollWidth - root.clientWidth, h = reach(heart), w = reach(work), go = ramp(w, .015, .985), box = work.getBoundingClientRect(); light(dt);
    put(track, 'transform', `translate3d(${(-far * go).toFixed(1)}px,0,0)`); put(sunDown, '--go', `${(go * walkWide).toFixed(1)}px`);
    root.classList.toggle('walking', box.top < innerHeight * .25 && box.bottom > innerHeight * .75);
    showBeat(h > .135 && h < BEATS[0] ? -1 : BEATS.filter((b) => h >= b).length); showStep(Math.min(steps.length - 1, Math.floor(reach(story) * steps.length + .2)));
  };
  const phase = (p) => { const say = 1 - ramp(p, .015, .1), num = ramp(p, .86, .97); put(home, '--say', say.toFixed(3)); put(home, '--sayv', say > .3 ? 'auto' : 'none'); put(home, '--num', num.toFixed(3)); };
  track.addEventListener('focusin', (e) => {
    if (ended || !e.target.matches(':focus-visible')) return;
    const li = e.target.closest('li'), far = track.scrollWidth - innerWidth, want = clamp((li.offsetLeft - innerWidth * .2) / far);
    scrollTo({ top: topOf(work) + (.015 + want * .97) * (work.offsetHeight - innerHeight), behavior: 'instant' });
  });

  /* everything rests when the visitor pauses it, and while a chat, a client film or a large photo is open */
  let byHand = false; const chat = $('#chat-p'), boxes = $$('dialog');
  const rest = () => { held = byHand || !chat.hidden || boxes.some((d) => d.open); root.classList.toggle('held', held); if (!ended) stage?.pause(held); };
  calm.addEventListener('click', () => { byHand = !byHand; calm.setAttribute('aria-pressed', String(byHand)); rest(); });
  const openings = new MutationObserver(rest); openings.observe(chat, { attributeFilter: ['hidden'] }); boxes.forEach((d) => openings.observe(d, { attributeFilter: ['open'] }));

  const FL = window.FL || {}, L = FL.logo, small = matchMedia('(hover:none)').matches || innerWidth < 860;
  if (!FL.begin || !FL.glsl || !FL.figures || !L || !FL.scenes.who) { plain('a script is missing'); return; }
  const late = setTimeout(() => plain('too slow to start'), 14000);
  const begin = async () => FL.begin({
    canvas: $('.stage'), figures: [L.emblem, L.seed, L.planter, L.sun, L.elephant, L.teach], grains: small ? 64000 : 170000, side: small ? 1200 : 4096, film: small ? 'film-s' : 'film', before: prepare, onPhase: phase,
    onTitle: (on) => root.classList.toggle('gl-title', on && !ended),
    onFilm: (t) => { let w = ''; if (t >= 0) for (const [at, name] of CHAPTERS) if (t >= at) w = name && say(name); if (word.textContent !== w && w) word.textContent = w; wordBox.classList.toggle('is-on', !!w); },
    onReady: (ok) => { clearTimeout(late); if (ok && !ended) root.classList.add('gl-live'); else plain('the graphics chip stopped'); },
  });
  begin().then((s) => {
    clearTimeout(late);
    if (!s) { plain('no WebGL'); return; }
    if (ended) { s.stop(); return; }
    stage = window.stage = s; if (held) s.pause(true);
  }).catch((e) => { clearTimeout(late); console.error(e); plain(e); });
})();

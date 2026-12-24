/* stage.js: one fixed canvas behind the page. It reads where the visitor is and shows the scene that belongs there. */
(() => {
  'use strict';
  const FL = window.FL, clamp = (x, a = 0, b = 1) => Math.min(b, Math.max(a, x)), ramp = (x, a, b) => clamp((x - a) / (b - a));
  const ease = (t) => t * t * (3 - 2 * t), $ = (s, r = document) => r.querySelector(s);
  const PA = 2400 / 1850, SUN = [.5939, .6162];
  /* The hours of the page: colour of the light, and how clearly the trees throw their shadow */
  const LIGHT = { morning: [.988, .965, .925, .78], noon: [.996, .984, .958, .55], after: [.988, .957, .902, .72], gold: [.970, .912, .806, .66], amber: [.953, .872, .730, .66], dusk: [.36, .185, .092, 0], night: [.043, .029, .020, 0], mist: [.985, .945, .875, 0] };
  const DUSK = [[.22, [.925, .74, .50, .7]], [.46, [.72, .425, .215, .2]], [.68, [.36, .185, .092, 0]], [.86, [.135, .075, .045, 0]]];
  /* the sun going down, as far as dusk: the evening sections stay there before night comes */
  const EVENING = [[.34, [.925, .74, .50, .7]], [.74, [.72, .425, .215, .2]]];
  const DAWN = [[.16, [.125, .072, .046, 0]], [.36, [.36, .195, .105, 0]], [.58, [.75, .475, .27, 0]], [.80, [.945, .785, .575, 0]]];

  FL.begin = async ({ canvas, figures, grains, before = () => {}, onPhase = () => {}, onReady, onTitle, onFilm, side, film: filmName = 'film' }) => {
    const G = FL.create(canvas, side);
    if (!G || !G.half) return null;
    let dead = false, raf = 0;
    canvas.addEventListener('webglcontextlost', (e) => { e.preventDefault(); dead = true; cancelAnimationFrame(raf); onReady(false); });
    const { gl } = G, S = FL.glsl, root = document.documentElement;
    const P = { noise: G.program(S.noise), soft: G.program(S.soft), glare: G.program(S.glare), rays: G.program(S.rays), dawn: G.program(S.dawn), ground: G.program(S.ground), paper: G.program(S.paper), dust: G.program(S.dustF, S.dustV) };
    const air = FL.air(G), figs = FL.figures(G, figures, grains);
    const extra = Object.entries(FL.scenes).map(([name, make]) => ({ name, el: $(`[data-scene="${name}"]`), scene: make(G, air) })).filter((s) => s.el);
    const sky = Promise.all([G.picture('dawn'), G.picture('dawn-tree', true), G.picture('dawn-far', true)]);
    const [[pic, tree, far]] = await Promise.all([sky, G.ready(), document.fonts.ready]);
    if (dead || !canvas.isConnected) return null;
    const noise = G.target(512, 512, 'rgba8', 'mip', gl.REPEAT); G.pass(P.noise, noise, {}); G.mips(noise);
    const soft = G.target(256, 256, 'rgba16', 'lin', gl.REPEAT); G.pass(P.soft, soft, {});
    const heaps = figs.heap();

    const home = $('[data-scene="dawn"]'), story = $('[data-scene="story"]'), slots = [$('[data-slot="emblem"]'), $('[data-slot="figure"]')], card = $('[data-slot="card"]'), title = $('[data-title]');
    let hours = []; const prints = { state: card ? '' : 'off', pics: [] };
    const WIDE = matchMedia('(min-width:861px)'); let wide = WIDE.matches, W = 0, H = 0, scale = 1, px = 1, geo = {}, scene, glare, rayA, rayB, titleTex, titleOn = true, read = [0, 0, 1, 1], readT = [0, 0, 1, 1], view = [0, 0, 1, 1], sunQ = [0, 0];

    const layout = () => {
      const top = (el) => el.getBoundingClientRect().top + scrollY;
      geo = { home: [top(home), home.offsetHeight], story: story ? [top(story), story.offsetHeight] : [1e9, 1] };
      for (const s of extra) s.geo = [top(s.el), s.el.offsetHeight];
      /* each section holds its own light; the change happens in the empty space between two sections */
      hours = [];
      for (const el of document.querySelectorAll('[data-light]')) {
        const t = top(el), h = el.offsetHeight, light = LIGHT[el.dataset.light], past = hours[hours.length - 1], gap = Math.min(H * .2, h * .22);
        const a = t + (el.dataset.in ? Number(el.dataset.in) * H : gap), b = t + h - (el.dataset.out ? Number(el.dataset.out) * H : gap);
        if (past) { const from = past[0], turn = el.dataset.light === 'dusk' ? (past[1][1] > .5 ? EVENING : []) : past[1][1] > .5 && light[1] < .2 ? DUSK : past[1][1] < .2 && light[1] > .5 ? DAWN : []; for (const [k, c] of turn) hours.push([from + (a - from) * k, c]); }
        hours.push([a, light], [Math.max(a + 1, b), light]);
      }
    };
    const SKIES = 8, skyC = new Float32Array(SKIES * 4), skyAt = new Float32Array(SKIES);
    const lightAt = (y) => {
      let i = 0; while (i < hours.length - 1 && hours[i + 1][0] <= y) i++;
      for (let k = 0; k < SKIES; k++) { const j = Math.min(i + k, hours.length - 1), past = k ? skyAt[k - 1] + 1 : -1e6, h = hours[j] || [0, LIGHT.morning]; skyAt[k] = Math.max(past, i + k < hours.length ? h[0] - y : 1e6 + k); skyC.set(h[1], k * 4); }
      return { uSky: skyC, uAt: skyAt, uPage: y, uHour: y / Math.max(1, document.documentElement.scrollHeight - H), uLeaf: tree };
    };
    /* the photo keeps its sun clear of the title on any screen shape */
    const frame = () => {
      const asp = W / H; let w = Math.min(.86, .97 * asp / PA), h = w * PA / asp;
      if (h > .97) { h = .97; w = h * asp / PA; }
      const sx = .60 + .1 * clamp((w - .3) / .5), x = clamp(SUN[0] - sx * w, 0, 1 - w), y = clamp(.9 - .925 * h, 0, 1 - h);
      view = [x, y, x + w, y + h]; sunQ = [(SUN[0] - x) / w, (SUN[1] - y) / h];
    };
    /* the real heading stays in the page; this draws the same letters in the same place so branches can pass in front.
       Kannada and Hindi letters join, so they are drawn a whole word at a time */
    const letters = () => {
      const c = document.createElement('canvas'); c.width = canvas.width; c.height = canvas.height;
      const g = c.getContext('2d'); g.fillStyle = '#000'; g.fillRect(0, 0, c.width, c.height);
      if (title) {
        const r = document.createRange(), o = home.getBoundingClientRect().top, d = scrollY >= geo.home[0] && scrollY <= geo.home[0] + geo.home[1] - H ? 0 : o;
        [readT, read] = [title, wide ? title.nextElementSibling : title.nextElementSibling.querySelector('.lead')].map((el) => {
          r.selectNodeContents(el); const b = [...r.getClientRects()];
          return [Math.min(...b.map((x) => x.left)) / W, (Math.min(...b.map((x) => x.top)) - d) / H, Math.max(...b.map((x) => x.right)) / W, (Math.max(...b.map((x) => x.bottom)) - d) / H];
        });
      }
      if (title && titleOn) {
        const st = getComputedStyle(title), off = home.getBoundingClientRect().top; g.scale(c.width / W, c.height / H); g.fillStyle = '#fff'; g.font = `${st.fontWeight} ${st.fontSize} ${st.fontFamily}`;
        const up = g.measureText('H').fontBoundingBoxAscent, r = document.createRange(), walk = document.createTreeWalker(title, NodeFilter.SHOW_TEXT);
        const pinned = scrollY >= geo.home[0] && scrollY <= geo.home[0] + geo.home[1] - H ? 0 : off;
        const pieces = /[\u0900-\u0cff]/.test(title.textContent) ? /\S+/g : /\S/g;
        for (let n; (n = walk.nextNode());) for (const { 0: piece, index } of n.data.matchAll(pieces)) {
          r.setStart(n, index); r.setEnd(n, index + piece.length); const b = r.getBoundingClientRect(); g.fillText(piece, b.left, b.top - pinned + up);
        }
      }
      titleTex = G.texture(c, true, true, titleTex);
      onTitle(titleOn);
    };
    const size = () => {
      wide = WIDE.matches; W = canvas.clientWidth || innerWidth; H = canvas.clientHeight || innerHeight;
      const dpr = Math.min(devicePixelRatio || 1, 1.75), most = 1.75e6; px = Math.min(dpr, Math.sqrt(most / (W * H))) * scale;
      canvas.width = Math.round(W * px); canvas.height = Math.round(H * px);
      for (const t of [scene, glare, rayA, rayB]) G.free(t);
      const w = Math.round(canvas.width / 4), h = Math.round(canvas.height / 4);
      scene = G.target(canvas.width, canvas.height, 'rgba8'); glare = G.target(w, h, 'r16'); rayA = G.target(w, h, 'r16'); rayB = G.target(w, h, 'r16');
      titleOn = px >= .8; layout(); frame(); air.resize(W / H); letters();
    };

    /* the film opens inside the sunrise */
    const film = { el: null, tex: null, mix: 0, on: false, seen: -1, want: true };
    const loadFilm = async () => {
      let url = '';
      try {
        const el = document.createElement('video'); el.muted = true; el.playsInline = true; el.preload = 'auto'; el.loop = false;
        el.src = FL.local ? (url = URL.createObjectURL(await FL.blob(filmName, 'mp4'))) : FL.base + filmName + '.mp4';
        await new Promise((ok, no) => { el.onloadeddata = ok; el.onerror = () => no(new Error('film')); });
        film.el = el; film.tex = G.texture(el, false, false);
      } catch (e) { if (url) URL.revokeObjectURL(url); console.warn('The film could not be loaded; the sunrise stays.', e); }
    };

    let last = 0, T = 0, rise = 0, phase = 0, snap = true, lookX = 0, lookY = 0, wantX = 0, wantY = 0, hold = false, dawnAt = 0, pen = null;
    const slow = []; let warm = 0;

    /* how far the dust has come: 0 sunrise, 1 emblem; then, further down, one drawing for each service */
    const target = (y, inStory) => {
      const [ht, hh] = geo.home, [st, sh] = geo.story;
      if (!inStory) return ease(ramp(y, ht + (hh - H) * .08, ht + (hh - H) * .74));
      if (y < st) return 1 + ease(ramp(y, st - H * .62, st + H * .02));
      const steps = figures.length - 2, s = clamp((y - st) / (sh - H)) * (steps + 1), k = Math.min(steps, Math.floor(s)), f = s - k;
      return 2 + k + (k < steps ? ease(ramp(f, .46, 1)) : 0);
    };
    const box = (el) => { const r = el.getBoundingClientRect(); return [r.left, r.top, r.width, r.height]; };

    const drawDawn = (dt, now) => {
      rise += dt / (hold ? .8 : 6.2); const r = ease(clamp(rise)), k = 1 - Math.pow(1 - clamp(rise), 2.4);
      const sun = [SUN[0] - .05 * (1 - k) + Math.sin(T * .07) * .0015, SUN[1] + (.875 - SUN[1]) * (1 - k)];
      if (film.el && film.want) {
        const el = film.el, left = el.duration - el.currentTime;
        if (!film.on && now - dawnAt > 8500 && rise > 1) { film.on = true; el.currentTime = 5.25; el.play().catch(() => { film.want = false; }); }
        if (film.on && el.paused) el.play().catch(() => { film.want = false; });
        if (film.on && left < 2.4) { film.on = false; dawnAt = now; }
        if (!film.on && film.mix <= 0 && !el.paused) el.pause();
        film.mix = clamp(film.mix + (film.on ? dt : -dt) / 2.4);
        if (film.mix > 0 && el.readyState > 1 && el.currentTime !== film.seen) { film.seen = el.currentTime; G.texture(el, false, false, film.tex); }
        onFilm(film.mix > .5 ? el.currentTime : -1);
      }
      const asp = W / H, fa = 16 / 9, fit = asp < fa ? [asp / fa, 1] : [1, fa / asp], q = [(sun[0] - view[0]) / (view[2] - view[0]), 1 - (sun[1] - view[1]) / (view[3] - view[1])];
      G.pass(P.glare, glare, { uTree: tree, uView: view, uSun: sun, uPa: PA });
      G.pass(P.rays, rayA, { uA: glare, uAt: q, uReach: .16 }); G.pass(P.rays, rayB, { uA: rayA, uAt: q, uReach: .95 });
      G.pass(P.dawn, scene, { uNoise: noise, uPic: pic, uTree: tree, uFar: far, uRays: rayB, uTitle: titleTex, uVel: air.vel, uDye: air.dye, uFilm: film.tex || noise, uView: view, uFilmFit: [fit[0], fit[1], 0, 0],
        uSun: sun, uLook: [lookX, lookY], uT: T, uPa: PA, uRise: r, uMix: ease(film.mix), uFilmOn: film.tex ? 1 : 0, uTitleOn: titleOn ? 1 : 0, uAsp: asp, uShade: wide ? 1 : .7, uRead: read, uReadT: readT });
    };

    const drawDust = (dt, now, light, inStory) => {
      const i = inStory ? Math.max(1, Math.floor(Math.min(phase, figures.length - .0001))) : 0, f = phase - i, picture = i === 0;
      if (picture && f < .47) drawDawn(dt, now); else if (film.el && !film.el.paused) film.el.pause();
      const e = box(slots[0]), g = slots[1] ? box(slots[1]) : e, a = Math.max(0, i - 1), b = Math.min(i, figures.length - 1);
      /* the first drawing of the services is poured in from above */
      const A = i === 0 ? e : i === 1 ? [g[0] - g[2] * .2, g[1] - H * 1.15, g[2] * 1.2, g[3] * 1.2] : g, B = i === 0 ? e : g;
      const all = { uNoise: noise, uBa: A, uBb: B, uRes: [W, H], uSunQ: sunQ, uF: f, uT: T, uPicOn: picture ? 1 : 0 };
      const pa = prints.pics[Math.max(0, i - 2)], pb = prints.pics[Math.min(Math.max(0, i - 1), prints.pics.length - 1)], on = i > 0 && prints.state === 'on' && pa && pb;
      if (on) prints.show = Math.min(1, (prints.show || 0) + dt / .9);
      G.pass(P.paper, null, { ...all, ...light, uScene: scene, uFa: heaps[a], uFb: heaps[b], uDye: air.dye, uPx: Math.max(1, px), uLook: [lookX, lookY],
        uCardOn: on ? ease(prints.show) : 0, uCard: on ? box(card) : [0, 0, 1, 1], uSa: on ? pa : noise, uSb: on ? pb : noise, uSize: on ? [pa.w, pa.h, pb.w, pb.h] : [1, 1, 1, 1], uCardMix: i > 1 ? ease(ramp(f, .2, .86)) : 1 });
      if (f > .0005 && f < .9995) G.points(P.dust, null, { ...all, uPts: figs.points, uSoft: soft, uScene: scene, uVel: air.vel, uPx: px, uA: a, uB: b, uGrid: [figs.cols, Math.ceil(figs.n / figs.cols)], uGust: picture ? 1 : i === 1 ? .45 : .62 }, figs.n);
    };

    let idle = 0, odd = false, wasY = -1;
    const tick = (now) => {
      raf = requestAnimationFrame(tick);
      const dt = clamp((now - last) / 1000, 0, .05); last = now;
      before(dt);
      const y = scrollY, seen = (g) => y + H > g[0] && y < g[0] + g[1];
      for (const s of extra) if (!s.state && y + H * 2.6 > s.geo[0] && y - H * 1.6 < s.geo[0] + s.geo[1]) {
        s.state = 'loading';
        const again = () => new Promise((r) => setTimeout(r, 2500)).then(() => s.scene.load());
        s.scene.load().catch(again).then(() => { s.state = 'on'; s.el.classList.add('gl-on'); }, (e) => { s.state = 'off'; s.el.classList.add('gl-off'); console.warn('A moving scene could not load; its photo stays.', e); });
      }
      if (!prints.state && y + H * 2.4 > geo.story[0]) {
        prints.state = 'loading';
        Promise.all(card.dataset.prints.split(' ').map((n) => G.picture(n))).then((p) => { prints.pics = p; prints.state = 'on'; }, (e) => { prints.state = 'off'; console.warn('The service photos could not load; the drawings stay.', e); });
      }
      const atHome = seen(geo.home), atStory = story && seen(geo.story), dusty = atHome || atStory, live = extra.filter((s) => s.state === 'on' && seen(s.geo));
      if (!dusty) { snap = true; if (film.el && !film.el.paused) film.el.pause(); }
      /* only paper and shadows on screen: half the pictures are enough */
      const still = !dusty && !live.length; odd = !odd; if (still && y === wasY && ++idle > 20 && odd) { tick.prev = 0; return; } if (!still || y !== wasY) idle = 0; wasY = y;
      T += hold ? 0 : dt; lookX += (wantX - lookX) * (1 - Math.exp(-dt * 3)); lookY += (wantY - lookY) * (1 - Math.exp(-dt * 3));
      const light = lightAt(y), main = live.find((s) => s.geo[0] < y + H * .5) || live[0];
      if (!still && !hold) air.step(dt, main && !(dusty && y + H * .5 < main.geo[0]) ? main.scene.air : undefined);
      const span = (g) => [clamp(g[0] - y, 0, H), clamp(g[0] + g[1] - y, 0, H)], clip = (g) => { const [t, e] = span(g), low = Math.floor((H - e) * canvas.height / H), up = Math.ceil((H - t) * canvas.height / H); G.clip = [low, up - low]; };
      const full = [...live.map((s) => s.geo), ...(atHome ? [geo.home] : []), ...(atStory ? [geo.story] : [])].some((g) => g[0] <= y && g[0] + g[1] >= y + H);
      G.clip = null; if (!full) G.pass(P.ground, null, { uNoise: noise, uRes: [W, H], uT: T, ...light });
      if (dusty) { const want = target(y, atStory); phase = snap || (atStory ? phase < 1 : phase > 1) ? want : phase + (want - phase) * (1 - Math.exp(-dt * 5.5)); if (Math.abs(want - phase) < .0004) phase = want; snap = false; if (atHome) onPhase(phase); clip(atStory ? geo.story : geo.home); drawDust(dt, now, light, atStory); }
      for (const s of live) { clip(s.geo); s.scene.draw({ dt: hold ? 0 : dt, real: dt, hold, T, now, W, H, wide, px, y, light, geo: s.geo, edge: [s.geo[0] - y, s.geo[0] + s.geo[1] - y], look: [lookX, lookY], noise, vel: air.vel, dye: air.dye, pen: pen && now - pen.t < 5000 ? [pen.x, 1 - pen.y] : null, el: s.el }); }
      G.clip = null;
      /* if this machine is too slow for the full size, draw fewer pixels, never fewer ideas */
      if (++warm > 30 && tick.prev) { slow.push(now - tick.prev); if (slow.length >= 50) { const m = slow.sort((p, q) => p - q)[25]; slow.length = 0; if (m > 23 && scale > .55 && !tick.capped) {
          /* if fewer pixels did not help, the browser itself is holding the pace (battery saver): go back to full size */
          if (tick.was && m > tick.was[0] * .93) { scale = tick.was[1]; tick.capped = true; } else { tick.was = [m, scale]; scale *= m > 34 ? .72 : .86; }
          warm = 0; size();
        } } }
      tick.prev = now;
    };

    addEventListener('pointermove', (e) => {
      if (dead) return; const now = performance.now(), x = e.clientX / W, y = 1 - e.clientY / H; wantX = x * 2 - 1; wantY = y * 2 - 1;
      if (pen && !hold) { const d = Math.max(8, now - pen.t) / 1000, vx = clamp((x - pen.x) * W / H / d, -3, 3), vy = clamp((y - pen.y) / d, -3, 3), m = Math.hypot(vx, vy); if (m > .02) air.stir(x, y, vx * .32, vy * .32, .055, [Math.min(.34, m * .3), 0, vx * .09, vy * .09]); }
      pen = { x, y, t: now };
    }, { passive: true });
    let late; const again = () => { clearTimeout(late); late = setTimeout(() => { if (!dead) size(); }, 160); };
    let iw = innerWidth; addEventListener('resize', () => { if (innerWidth !== iw || matchMedia('(hover:hover)').matches) { iw = innerWidth; again(); } });
    const grown = new ResizeObserver(() => { layout(); }); grown.observe(document.body);
    document.addEventListener('visibilitychange', () => { if (document.hidden) { cancelAnimationFrame(raf); if (film.el) film.el.pause(); } else if (!dead) { cancelAnimationFrame(raf); last = performance.now(); raf = requestAnimationFrame(tick); if (film.el && film.on && !hold) film.el.play().catch(() => {}); } });

    size(); last = dawnAt = performance.now(); raf = requestAnimationFrame(tick); G.gentle = true; onReady(true);
    const net = (navigator.connection || {}).effectiveType;
    const wait = setInterval(() => { if (dead) clearInterval(wait); else if (scrollY < H * .5 && !document.hidden) { clearInterval(wait); if (!/2g|3g/.test(net || '')) loadFilm(); } }, 2500);
    return {
      /* pause or play everything that moves by itself */
      scene: (name) => (extra.find((s) => s.name === name) || {}).scene,
      pause(p) { hold = p; film.want = !p; if (film.el) { if (p) film.el.pause(); else if (film.on) film.el.play().catch(() => {}); } root.classList.toggle('held', p); },
      stop() { dead = true; grown.disconnect(); cancelAnimationFrame(raf); clearInterval(wait); if (film.el) film.el.pause(); },
      debug: () => ({ phase, scale, px, film: film.mix, time: film.el ? film.el.currentTime : -1, rise, W, H }), jump: (o) => { if (o.rise != null) rise = o.rise; if (o.dawnAt != null) dawnAt = o.dawnAt; if (o.title != null) titleOn = o.title; },
    };
  };
})();

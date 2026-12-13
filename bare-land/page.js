/* Bare land. The page is complete without this file.
   Field: yellow cords are pulled out across the land, then the day passes to dusk as you scroll.
   Cord:  the cords on the page can be plucked.
   Rise:  pictures come up from the ground line.
   Rings: the tree gets older as you read. */
(() => {
  const calm = matchMedia('(prefers-reduced-motion: reduce)').matches;
  const $$ = (s, e = document) => [...e.querySelectorAll(s)];
  const clamp = (n, a = 0, b = 1) => Math.max(a, Math.min(b, n));
  const ease = (t) => 1 - (1 - t) ** 3;

  /* ---------- the land: cords are pulled out, then the day passes as you scroll ---------- */
  const hero = document.querySelector('.hero');
  const stage = hero.querySelector('.stage');
  const land = hero.querySelector('.land-img');
  const eve = hero.querySelector('.eve');
  const canvas = hero.querySelector('canvas');
  const pen = canvas.getContext('2d');
  const PHOTO = { ratio: 2400 / 1350, at: 0.46, x: 0.455, y: 0.552 }; // x and y: where the rows of the field meet
  const PULL_MS = 1500;
  let view = { w: 0, h: 0, x: 0, y: 0 };
  let pulled = calm ? 1 : 0;

  const measure = () => {
    const { width, height } = stage.getBoundingClientRect();
    const d = Math.min(devicePixelRatio || 1, 2);
    canvas.width = width * d;
    canvas.height = height * d;
    pen.setTransform(d, 0, 0, d, 0, 0);
    const shown = Math.max(land.clientWidth, land.clientHeight * PHOTO.ratio);
    view = { w: width, h: height, x: (land.clientWidth - shown) * PHOTO.at + shown * PHOTO.x, y: shown / PHOTO.ratio * PHOTO.y };
  };
  const drawCords = () => {
    const { w, h, x, y } = view;
    pen.clearRect(0, 0, w, h);
    for (let row = -5; row <= 5; row++) {
      const start = 0.15;
      const end = start + 1.1 * ease(clamp(pulled * 1.5 - Math.abs(row + 0.5) * 0.07));
      if (end <= start) continue;
      const at = (t) => [x + (row + 0.5) * 0.235 * Math.max(w, 900) * t, y + (h - y) * t];
      const [ax, ay] = at(start);
      const [bx, by] = at(end);
      const thick = 3.6 * end;
      [[thick * 1.3, 'rgba(50,16,2,.35)'], [0, '#f3b63a']].forEach(([off, colour]) => {
        pen.fillStyle = colour;
        pen.beginPath();
        pen.moveTo(ax, ay);
        pen.lineTo(bx + thick / 2 + off, by + off * 0.4);
        pen.lineTo(bx - thick / 2 + off, by + off * 0.4);
        pen.fill();
      });
    }
  };
  const part = (n, a, b) => clamp((n - a) / (b - a));
  const day = () => {
    const r = hero.getBoundingClientRect();
    if (r.bottom < 0) return;
    const p = clamp(-r.top / Math.max(hero.offsetHeight - innerHeight, 1));
    stage.style.setProperty('--eve', eve.complete && eve.naturalWidth ? part(p, 0.12, 0.85).toFixed(3) : 0);
    stage.style.setProperty('--words', (1 - part(p, 0.2, 0.55)).toFixed(3));
    stage.classList.toggle('is-eve', p > 0.5);
  };
  const ready = () => { measure(); drawCords(); };
  addEventListener('resize', ready);
  ready();
  if (!calm) {
    const t0 = performance.now() + 250;
    const pull = (now) => {
      pulled = clamp((now - t0) / PULL_MS);
      drawCords();
      if (pulled < 1) requestAnimationFrame(pull);
    };
    requestAnimationFrame(pull);
    hero.addEventListener('focusin', () => { if (stage.classList.contains('is-eve')) scrollTo({ top: 0 }); });
  }

  /* ---------- which one are you: the picture follows what you point at ---------- */
  const links = $$('.who [data-to]');
  const panes = $$('.who-pic [data-pic]');
  const pane = (n) => panes.forEach((e) => e.classList.toggle('is-on', e.dataset.pic === n));
  links.forEach((a) => ['pointerenter', 'focus'].forEach((type) => a.addEventListener(type, () => pane(a.dataset.to))));

  /* ---------- rings and reviews ---------- */
  const why = document.querySelector('.why');
  const rings = document.querySelector('.rings');
  const circle = rings.querySelector('circle');
  const blocks = $$('.rev li');
  const move = () => {
    if (calm) return;
    day();
    const r = why.getBoundingClientRect();
    if (r.top < innerHeight && r.bottom > 0) {
      const g = rings.getBoundingClientRect();
      const n = innerWidth > 1000 ? clamp((innerHeight * 0.45 - r.top) / (r.height - innerHeight * 0.75)) : clamp((innerHeight - g.top) / (innerHeight * 0.9));
      const rad = (16 + 33.6 * n).toFixed(2);
      rings.style.setProperty('--r', rad);
      circle.setAttribute('r', rad);
    }
    const b = blocks[0].parentElement.getBoundingClientRect();
    if (b.top < innerHeight && b.bottom > 0) blocks.forEach((e, i) => e.style.setProperty('--low', (1 - ease(clamp((innerHeight - b.top) / (innerHeight * 0.6) - [0, 0.22, 0.1][i]))).toFixed(3)));
  };
  let queued = false;
  addEventListener('scroll', () => { if (!queued) { queued = true; requestAnimationFrame(() => { queued = false; move(); }); } }, { passive: true });
  addEventListener('resize', move);
  move();
  if (calm) return;

  /* ---------- rise ---------- */
  const io = new IntersectionObserver((l) => l.forEach((e) => {
    if (!e.isIntersecting && e.boundingClientRect.top > 0) return;
    e.target.classList.add('is-up');
    io.unobserve(e.target);
  }), { rootMargin: '0px 0px -12% 0px' });
  ['.ground li', '.stand li'].forEach((s) => $$(s).forEach((e, i) => {
    if (e.getBoundingClientRect().top < innerHeight) return;
    e.style.setProperty('--n', i % (innerWidth > 1000 ? 6 : 2));
    e.classList.add('will');
    io.observe(e);
  }));

  /* ---------- cords you can pluck ---------- */
  if (!matchMedia('(hover: hover)').matches) return;
  $$('.cord').forEach((el) => {
    const path = el.querySelector('path');
    let y = 0, v = 0, mx = 500, on = false, from = 0;
    const set = () => path.setAttribute('d', `M0 20Q${mx.toFixed(0)} ${(20 + y * 2).toFixed(1)} 1000 20`);
    const step = () => {
      v = (v - y * 0.22) * 0.9;
      y += v;
      on = Math.abs(y) + Math.abs(v) > 0.08;
      if (!on) y = 0;
      set();
      if (on) requestAnimationFrame(step);
    };
    document.querySelector('.who').addEventListener('pointermove', (e) => {
      const r = el.getBoundingClientRect();
      const side = Math.sign(e.clientY - r.top - r.height / 2);
      if (from && side !== from && e.clientX > r.left && e.clientX < r.right) {
        mx = clamp((e.clientX - r.left) / r.width, 0.15, 0.85) * 1000;
        v = side * 4.5;
        if (!on) { on = true; requestAnimationFrame(step); }
      }
      from = side;
    }, { passive: true });
  });
})();

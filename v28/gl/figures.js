/* figures.js: turns the drawings in RISPL's logo into heaps of powder and a landing place for every grain. */
(() => {
  'use strict';
  const FL = window.FL, SIZE = 1024, SMALL = 320;

  /* box = the part of the logo to show; every drawing sits centred in a square */
  const draw = (paths, [x, y, w, h], size, pad = .05) => {
    const c = document.createElement('canvas'); c.width = c.height = size;
    const g = c.getContext('2d', { willReadFrequently: size === SMALL });
    const k = size * (1 - 2 * pad) / Math.max(w, h);
    g.fillStyle = '#000'; g.fillRect(0, 0, size, size); g.fillStyle = '#fff';
    g.setTransform(k, 0, 0, k, size / 2 - (x + w / 2) * k, size / 2 - (y + h / 2) * k);
    for (const d of paths) g.fill(new Path2D(d), 'evenodd');
    return c;
  };

  /* grains are dealt out evenly over the drawing. They are ordered top to bottom in bands, then left to right,
     so neighbours stay neighbours from one drawing to the next and the dust moves in sheets, not as noise */
  const landings = (canvas, out, layer, n, cols, rnd) => {
    const px = canvas.getContext('2d').getImageData(0, 0, SMALL, SMALL).data, on = [];
    for (let i = 0; i < SMALL * SMALL; i++) if (px[i * 4] > 90) on.push(i);
    for (let r = 0; r * cols < n; r++) {
      const band = [];
      for (let i = r * cols; i < Math.min(n, (r + 1) * cols); i++) {
        const s = on[Math.min(on.length - 1, Math.floor((i + rnd()) / n * on.length))];
        band.push([(s % SMALL + rnd()) / SMALL, (Math.floor(s / SMALL) + rnd()) / SMALL]);
      }
      band.sort((p, q) => p[0] - q[0]);
      band.forEach((p, c) => out.set(p, (layer * n + r * cols + c) * 4));
    }
  };

  FL.figures = (G, list, count) => {
    const W = 256, H = Math.ceil(count / W), n = W * H, cols = Math.round(Math.sqrt(n * 1.6));
    let seed = 20261217;
    const rnd = () => { seed = (seed + 0x6D2B79F5) | 0; let t = Math.imul(seed ^ seed >>> 15, 1 | seed); t = t + Math.imul(t ^ t >>> 7, 61 | t) ^ t; return ((t ^ t >>> 14) >>> 0) / 4294967296; };
    const pts = new Float32Array(W * H * list.length * 4), heaps = [], P = G.program(FL.glsl.blur), J = G.program(FL.glsl.join);
    list.forEach((f, i) => landings(draw(f.paths, f.box, SMALL), pts, i, n, cols, rnd));
    const points = G.array(W, H, list.length, pts);
    return {
      n, cols, points,
      /* after the programs are ready */
      heap() {
        for (const f of list) {
          const src = G.texture(draw(f.paths, f.box, SIZE), true), one = G.target(512, 512, 'rgba8'), two = G.target(512, 512, 'rgba8');
          const out = G.target(SIZE, SIZE, 'rg8', 'mip'), d = (f.soft || 1) * 1.1 / 512;
          G.pass(P, one, { uA: src, dir: [d, 0] });
          G.pass(P, two, { uA: one, dir: [0, d] });
          G.pass(J, out, { uA: src, uB: two });
          G.mips(out); heaps.push(out);
          for (const t of [src, one, two]) G.free(t);
        }
        return heaps;
      },
    };
  };
})();

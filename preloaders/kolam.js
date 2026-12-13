/* Rice powder for the kolam: one closed line goes twice round and weaves past 25 dots, then powder is sifted into the logo. */
const makeKolam = (logo) => {
  const DOTS = 25;
  const RING = 1.2;
  const SIFTED = 95000;
  const SMALL = 512;
  const pos = [];
  const meta = [];
  let seed = 12345;
  const rnd = () => ((seed = (seed * 16807) % 2147483647) / 2147483647);
  const normal = () => Math.sqrt(-2 * Math.log(rnd() + 1e-9)) * Math.cos(TAU * rnd());
  const add = (x, y, time) => { pos.push(x, y); meta.push(time, rnd()); };
  const polar = (angle, r) => [r * Math.sin(angle), r * Math.cos(angle)];
  const line = (shape, count, from, to, width) => {
    for (let k = 0; k < count; k++) {
      const u = k / count;
      const [x, y] = shape(u);
      const [x2, y2] = shape(u + 1e-4);
      const length = Math.hypot(x2 - x, y2 - y) || 1;
      const off = normal() * width;
      add(x - ((y2 - y) / length) * off, y + ((x2 - x) / length) * off, from + u * (to - from));
    }
  };
  for (let i = 0; i < DOTS; i++) {
    const [cx, cy] = polar((i / DOTS) * TAU, RING);
    for (let k = 0; k < 240; k++) {
      const [dx, dy] = polar(rnd() * TAU, 0.021 * Math.sqrt(rnd()));
      add(cx + dx, cy + dy, 0.1 + i * 0.016);
    }
  }
  line((u) => polar(u * 2 * TAU, RING + 0.085 * Math.cos(DOTS * u * TAU)), 34000, 0.35, 1.65, 0.0062);
  line((u) => polar(-u * TAU, 1.33 + 0.11 * Math.pow(Math.abs(Math.cos((DOTS / 2) * u * TAU)), 0.7)), 22000, 1.0, 1.8, 0.0052);
  line((u) => polar(u * TAU, 1.065), 11000, 1.25, 1.8, 0.0048);

  const sheet = document.createElement('canvas');
  sheet.width = SMALL;
  sheet.height = SMALL;
  const pen = sheet.getContext('2d', { willReadFrequently: true });
  pen.drawImage(logo, 0, 0, SMALL, SMALL);
  const inside = pen.getImageData(0, 0, SMALL, SMALL).data;
  for (let found = 0, tries = 0; found < SIFTED && tries < SIFTED * 8; tries++) {
    const x = rnd();
    const y = rnd();
    if (inside[(Math.floor(y * SMALL) * SMALL + Math.floor(x * SMALL)) * 4] < 130) continue;
    const px = (x * 2 - 1) * 0.97 + normal() * 0.003;
    const py = (1 - y * 2) * 0.97 + normal() * 0.003;
    add(px, py, 1.3 + Math.hypot(px, py) * 0.75 + rnd() * 0.35);
    found += 1;
  }
  return { pos: new Float32Array(pos), meta: new Float32Array(meta), count: pos.length / 2 };
};

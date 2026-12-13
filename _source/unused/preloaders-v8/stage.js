/* Plays one loading animation over the real homepage. ?n=1..10 picks one; ?t=1.2 freezes it there (for checking). */
(() => {
  'use strict';
  const $ = (q) => document.querySelector(q);
  const params = new URLSearchParams(location.search);
  const FREEZE = params.has('t') ? Number(params.get('t')) : null;
  const MAX_DPR = 1.75;
  const SLOW_FRAME_MS = 30;
  const SLOW_RUN = 8; // this many slow frames in a row and the picture is drawn smaller
  const MAX_STEP_MS = 50; // a hiccup pauses the animation instead of skipping part of it
  const canvas = $('canvas');
  const page = $('iframe');
  const gl = canvas.getContext('webgl2', { alpha: true, premultipliedAlpha: true, antialias: false, powerPreference: 'high-performance' });
  if (!gl) { $('#name').textContent = 'This browser can’t play the animations. Please open the page in Chrome.'; return; }
  const COUNT = window.SCENES.length;
  let n = Math.min(COUNT, Math.max(1, Number(params.get('n')) || 1));
  let dpr = Math.min(devicePixelRatio || 1, MAX_DPR);
  let run = 0;

  const build = (vs, fs) => {
    const p = gl.createProgram();
    [[gl.VERTEX_SHADER, vs], [gl.FRAGMENT_SHADER, fs]].forEach(([type, src]) => {
      const sh = gl.createShader(type);
      gl.shaderSource(sh, src);
      gl.compileShader(sh);
      gl.attachShader(p, sh);
      if (!gl.getShaderParameter(sh, gl.COMPILE_STATUS)) throw new Error(gl.getShaderInfoLog(sh));
    });
    gl.bindAttribLocation(p, 0, 'a');
    gl.bindAttribLocation(p, 1, 'b');
    gl.linkProgram(p);
    if (!gl.getProgramParameter(p, gl.LINK_STATUS)) throw new Error(gl.getProgramInfoLog(p));
    const cache = {};
    return { p, u: (k) => (k in cache ? cache[k] : (cache[k] = gl.getUniformLocation(p, k))) };
  };
  const programs = {};
  const program = (i) => programs[i] || (programs[i] = build('#version 300 es\nin vec2 a;void main(){gl_Position=vec4(a,0.,1.);}', window.HEAD + window.SCENES[i].frag));

  const loadTexture = (unit, src) => new Promise((done, fail) => {
    const im = new Image();
    im.onload = () => {
      gl.activeTexture(gl.TEXTURE0 + unit);
      gl.bindTexture(gl.TEXTURE_2D, gl.createTexture());
      gl.pixelStorei(gl.UNPACK_FLIP_Y_WEBGL, unit === 0);
      gl.texImage2D(gl.TEXTURE_2D, 0, gl.RGBA, gl.RGBA, gl.UNSIGNED_BYTE, im);
      gl.generateMipmap(gl.TEXTURE_2D);
      gl.texParameteri(gl.TEXTURE_2D, gl.TEXTURE_MIN_FILTER, gl.LINEAR_MIPMAP_LINEAR);
      [gl.TEXTURE_WRAP_S, gl.TEXTURE_WRAP_T].forEach((w) => gl.texParameteri(gl.TEXTURE_2D, w, gl.CLAMP_TO_EDGE));
      done();
    };
    im.onerror = fail;
    im.src = src;
  });

  /* Kolam: one closed line that goes twice round and weaves past 25 dots, plus powder sifted into the logo */
  const TAU = Math.PI * 2;
  const DOTS = 25;
  const kolam = () => {
    const pos = [];
    const meta = [];
    const rnd = (() => { let x = 12345; return () => ((x = (x * 16807) % 2147483647) / 2147483647); })();
    const normal = () => Math.sqrt(-2 * Math.log(rnd() + 1e-9)) * Math.cos(TAU * rnd());
    const add = (x, y, time) => { pos.push(x, y); meta.push(time, rnd()); };
    const polar = (th, r) => [r * Math.sin(th), r * Math.cos(th)];
    for (let i = 0; i < DOTS; i++) {
      const [cx, cy] = polar((i / DOTS) * TAU, 1.2);
      for (let k = 0; k < 240; k++) { const q = 0.021 * Math.sqrt(rnd()); const w = rnd() * TAU; add(cx + q * Math.cos(w), cy + q * Math.sin(w), 0.1 + i * 0.016); }
    }
    const line = (fn, count, t0, t1, width) => {
      for (let k = 0; k < count; k++) {
        const u = k / count;
        const [x, y] = fn(u);
        const [x2, y2] = fn(u + 1e-4);
        const l = Math.hypot(x2 - x, y2 - y) || 1;
        const off = normal() * width;
        add(x - ((y2 - y) / l) * off, y + ((x2 - x) / l) * off, t0 + u * (t1 - t0));
      }
    };
    line((u) => polar(u * 2 * TAU, 1.2 + 0.085 * Math.cos((DOTS / 2) * u * 2 * TAU)), 34000, 0.35, 1.65, 0.0062);
    line((u) => polar(-u * TAU, 1.33 + 0.11 * Math.pow(Math.abs(Math.cos((DOTS / 2) * u * TAU)), 0.7)), 22000, 1.0, 1.8, 0.0052);
    line((u) => polar(u * TAU, 1.065), 11000, 1.25, 1.8, 0.0048);
    const raw = Uint8Array.from(atob(window.GRAINS), (c) => c.charCodeAt(0));
    const g = new Uint16Array(raw.buffer);
    for (let copy = 0; copy < 6; copy++) {
      for (let i = 0; i < g.length; i += 2) {
        const x = (g[i] / 32767 - 1) * 0.97 + normal() * 0.005;
        const y = (g[i + 1] / 32767 - 1) * 0.97 + normal() * 0.005;
        add(x, y, 1.3 + Math.hypot(x, y) * 0.75 + rnd() * 0.35);
      }
    }
    return { pos: new Float32Array(pos), meta: new Float32Array(meta), count: pos.length / 2 };
  };
  const POWDER_VS = `#version 300 es
precision highp float;in vec2 a;in vec2 b;uniform float t,s,dp;uniform vec2 R;out float al;
void main(){vec2 p=a;float l=t-b.x;float on=step(0.,l);float fall=on*(1.-smoothstep(0.,.14,l));p.y+=fall*.035;p+=fall*vec2(b.y-.5,fract(b.y*37.)-.5)*.028;
float st=2.75+(a.x+1.5)*.16+b.y*.25;float w=max(0.,t-st);p+=vec2(w*w*3.4+w*.5,(sin(a.y*5.+w*7.+b.y*6.)*.28+.35*(fract(b.y*91.)-.3))*w*1.3+w*w*.4);
al=on*(1.-smoothstep(.25,.85,w))*(.55+.45*fract(b.y*53.));gl_Position=vec4(p*s/(R*.5),0.,1.);gl_PointSize=dp*(1.0+1.15*fract(b.y*17.))*max(1.,s/(330.*dp))*(1.+w*.6);}`;
  const POWDER_FS = `#version 300 es
precision highp float;in float al;out vec4 O;void main(){float d=length(gl_PointCoord-.5);float a=al*smoothstep(.5,.3,d);O=vec4(vec3(1.,.965,.92)*a,a);}`;

  const quad = gl.createVertexArray();
  gl.bindVertexArray(quad);
  gl.bindBuffer(gl.ARRAY_BUFFER, gl.createBuffer());
  gl.bufferData(gl.ARRAY_BUFFER, new Float32Array([-1, -1, 3, -1, -1, 3]), gl.STATIC_DRAW);
  gl.enableVertexAttribArray(0);
  gl.vertexAttribPointer(0, 2, gl.FLOAT, false, 0, 0);
  gl.enable(gl.BLEND);
  gl.blendFunc(gl.ONE, gl.ONE_MINUS_SRC_ALPHA);

  let powder = null;
  const drawPowder = (t, w, h, s) => {
    if (!powder) {
      powder = { ...kolam(), prog: build(POWDER_VS, POWDER_FS), vao: gl.createVertexArray() };
      gl.bindVertexArray(powder.vao);
      [powder.pos, powder.meta].forEach((d, i) => {
        gl.bindBuffer(gl.ARRAY_BUFFER, gl.createBuffer());
        gl.bufferData(gl.ARRAY_BUFFER, d, gl.STATIC_DRAW);
        gl.enableVertexAttribArray(i);
        gl.vertexAttribPointer(i, 2, gl.FLOAT, false, 0, 0);
      });
    }
    const { prog, vao, count } = powder;
    gl.useProgram(prog.p);
    gl.bindVertexArray(vao);
    gl.uniform1f(prog.u('t'), t);
    gl.uniform1f(prog.u('s'), s);
    gl.uniform1f(prog.u('dp'), dpr);
    gl.uniform2f(prog.u('R'), w, h);
    gl.drawArrays(gl.POINTS, 0, count);
    gl.bindVertexArray(quad);
  };

  /* The homepage tells us where its own picture sits, so the logo can travel there */
  let spot = null;
  addEventListener('message', (e) => { if (e.source === page.contentWindow && e.data && e.data.hero) spot = e.data.hero; });
  const heroSpot = (w, h, s) => (spot ? [((spot.x + spot.w / 2) * dpr - w / 2) / s, (h / 2 - (spot.y + spot.w / 2) * dpr) / s, (spot.w * dpr) / 2 / s] : [0, 0, 1]);

  const draw = (t) => {
    const scene = window.SCENES[n - 1];
    const w = Math.round(canvas.clientWidth * dpr);
    const h = Math.round(canvas.clientHeight * dpr);
    if (canvas.width !== w || canvas.height !== h) { canvas.width = w; canvas.height = h; }
    const s = scene.points ? Math.min(0.335 * w, 0.31 * h) : Math.min(0.43 * w, 0.37 * h);
    const g = program(n - 1);
    gl.viewport(0, 0, w, h);
    gl.clearColor(0, 0, 0, 0);
    gl.clear(gl.COLOR_BUFFER_BIT);
    gl.useProgram(g.p);
    gl.uniform1f(g.u('t'), t);
    gl.uniform1f(g.u('s'), s);
    gl.uniform2f(g.u('R'), w, h);
    gl.uniform3f(g.u('HP'), ...heroSpot(w, h, s));
    gl.uniform1i(g.u('L'), 0);
    gl.uniform1i(g.u('W'), 1);
    gl.drawArrays(gl.TRIANGLES, 0, 3);
    if (scene.points) drawPowder(t, w, h, s);
  };

  const play = () => {
    const id = ++run;
    const scene = window.SCENES[n - 1];
    let last = 0;
    let t = 0;
    let slow = 0;
    let went = false;
    let frames = 0;
    canvas.hidden = false;
    page.src = `home.html?r=${id}#hold`;
    draw(0);
    const tick = (now) => {
      if (id !== run) return;
      frames += 1;
      if (frames < 3) { draw(0); requestAnimationFrame(tick); return; }
      const gap = last ? now - last : 0;
      last = now;
      t += Math.min(gap, MAX_STEP_MS) / 1000;
      slow = gap > SLOW_FRAME_MS ? slow + 1 : 0;
      if (slow === SLOW_RUN) { dpr = Math.max(0.6, dpr * 0.6); slow = 0; }
      if (!went && t >= scene.go) { went = true; page.contentWindow.postMessage(scene.land ? 'land' : 'go', '*'); }
      if (t >= scene.d) { canvas.hidden = true; return; }
      draw(t);
      requestAnimationFrame(tick);
    };
    requestAnimationFrame(tick);
  };

  const choose = (i) => {
    n = ((i - 1 + COUNT) % COUNT) + 1;
    const scene = window.SCENES[n - 1];
    document.querySelectorAll('[data-n]').forEach((b) => b.setAttribute('aria-current', String(Number(b.dataset.n) === n)));
    $('#name').textContent = `${n}. ${scene.name}`;
    $('#say').textContent = scene.say;
    document.title = `${n}. ${scene.name}`;
    if (FREEZE !== null) { page.src = 'home.html#hold'; draw(FREEZE); return; }
    play();
  };
  $('#list').innerHTML = window.SCENES.map((c, i) => `<button type="button" data-n="${i + 1}" aria-label="${i + 1}. ${c.name}">${i + 1}</button>`).join('');
  $('#list').addEventListener('click', (e) => { const b = e.target.closest('button'); if (b) choose(Number(b.dataset.n)); });
  $('#again').addEventListener('click', () => choose(n));
  addEventListener('keydown', (e) => { if (e.key === 'ArrowRight') choose(n + 1); if (e.key === 'ArrowLeft') choose(n - 1); });
  Promise.all([loadTexture(0, window.TEX.logo), loadTexture(1, window.TEX.words)]).then(() => choose(n));
  window.SEEK = (i, t) => { n = i; run += 1; canvas.hidden = false; draw(t); };
})();

(() => {
'use strict';
const SCENE={"end": 4.1, "go": 3.05, "hold": 2.7, "rate": 1.15, "land": false, "frag": "void main(){vec2 p=PP(); float f=fbm(p*5.)*.6+fbm(p*40.)*.4; vec3 col=mix(vec3(.33,.065,.065),vec3(.50,.12,.10),f*.5+.5*ss(2.,0.,length(p-vec2(-.7,.8))));\ncol*=.93+.12*n2(gl_FragCoord.xy*.5); col+=vec3(.5,.25,.18)*pow(max(0.,1.-length((p-vec2(-.9,.9))*vec2(.6,.8))),3.)*.35; col*=1.-.04*dot(p,p); col+=gr()*.022;\nfloat k=(t-3.0)/.95; float x=p.x*.28+.5+(fbm(p*2.5)-.5)*.5; float a=1.-ss(0.,.45,k*1.9-x); put(col,k<0.?1.:a);}\n", "powder": {"vs": "#version 300 es\nprecision highp float;in vec2 a;in vec2 b;uniform float t,s,dp;uniform vec2 R;out float al;\nvoid main(){vec2 p=a;float l=t-b.x;float on=step(0.,l);float fall=on*(1.-smoothstep(0.,.14,l));p.y+=fall*.035;p+=fall*vec2(b.y-.5,fract(b.y*37.)-.5)*.028;\nfloat st=2.75+(a.x+1.5)*.16+b.y*.25;float w=max(0.,t-st);p+=vec2(w*w*3.4+w*.5,(sin(a.y*5.+w*7.+b.y*6.)*.28+.35*(fract(b.y*91.)-.3))*w*1.3+w*w*.4);\nal=on*(1.-smoothstep(.25,.85,w))*(.55+.45*fract(b.y*53.));gl_Position=vec4(p*s/(R*.5),0.,1.);gl_PointSize=dp*(1.0+1.15*fract(b.y*17.))*max(1.,s/(330.*dp))*(1.+w*.6);}\n", "fs": "#version 300 es\nprecision highp float;in float al;out vec4 O;void main(){float d=length(gl_PointCoord-.5);float a=al*smoothstep(.5,.3,d);O=vec4(vec3(1.,.965,.92)*a,a);}\n"}};
const HEAD="#version 300 es\nprecision highp float; precision highp sampler2D;\nuniform float t,s; uniform vec2 R; uniform vec3 HP,PAPER,MAD; uniform float LAND,END; uniform sampler2D L,W,Z; out vec4 O;\nconst float TAU=6.2831853;\nconst vec3 INK=vec3(.204,.063,.059);\nfloat h1(vec2 p){p=fract(p*vec2(123.34,345.45));p+=dot(p,p+34.345);return fract(p.x*p.y);}\nfloat n2(vec2 p){vec2 i=floor(p),f=fract(p);f=f*f*f*(f*(f*6.-15.)+10.);return textureLod(Z,(i+f+.5)/256.,0.).r;}\nfloat n3(vec3 p){vec3 i=floor(p),f=fract(p);f=f*f*(3.-2.*f);vec2 v=textureLod(Z,(i.xy+vec2(37,17)*i.z+f.xy+.5)/256.,0.).rg;return mix(v.x,v.y,f.z);}\nmat2 rot(float a){float c=cos(a),s=sin(a);return mat2(c,s,-s,c);}\nfloat fbm(vec2 p){float v=0.,a=.5;for(int i=0;i<5;i++){v+=a*n2(p);p=rot(.6)*p*2.03+7.1;a*=.5;}return v;}\nfloat ss(float a,float b,float x){return clamp((x-a)/(b-a),0.,1.)*clamp((x-a)/(b-a),0.,1.)*(3.-2.*clamp((x-a)/(b-a),0.,1.));}\nfloat ease(float x){x=clamp(x,0.,1.);return x<.5?4.*x*x*x:1.-pow(-2.*x+2.,3.)/2.;}\nfloat out3(float x){x=clamp(x,0.,1.);return 1.-pow(1.-x,3.);}\nfloat ED(vec2 p){float d=(textureLod(L,p*.5+.5,0.).r-.5)*.24;return min(d,1.-length(p));}\nfloat EL(vec2 p,float b){float d=(textureLod(L,p*.5+.5,max(0.,log2(b*300.))).r-.5)*.24;return min(d,1.-length(p));}\nfloat M(vec2 p){float w=.8/s;return ss(-w,w,ED(p));}\nfloat gr(){return (h1(gl_FragCoord.xy+floor(t*24.))-.5);}\nvec2 PP(){return (gl_FragCoord.xy-.5*R)/s;}\nfloat ML(vec2 p,float k){float z=mix(1.,HP.z,k);vec2 q=(p-HP.xy*k)/z;float w=.8/(s*z);return ss(-w,w,ED(q));}\nfloat keep(float m){return m*mix(1.-ss(END-.6,END-.05,t),1.,LAND);}\nvoid put(vec3 c,float a){O=vec4(clamp(c,0.,1.)*a,a);}\n";
const LOGO="data:image/webp;base64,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";
const WORDS="";
const TEST=true;
/* Plays one preloader, then gets out of the way. build.py adds SCENE, HEAD and the pictures it needs above this code.
   The page is always there underneath. If anything goes wrong, the preloader simply doesn't appear. */
const root = document.documentElement;
const MAX_DPR = 1.75;
const MIN_DPR = 0.6;
const SLOW_FRAME_MS = 40;
const SLOW_RUN = 8; // this many slow frames in a row: draw smaller; still slow: stop
const MAX_STEP_MS = 50; // a hiccup pauses the animation instead of skipping part of it
const MAX_WAIT_MS = 2500; // longest we hold the animation for a page that is still loading
const FADE_MS = 250;
const TAU = Math.PI * 2;

const canvas = document.createElement('canvas');
const skipButton = document.createElement('button');
const landing = document.querySelector('[data-preloader-land]');
const events = new AbortController();
let gl = null;
let dpr = Math.min(devicePixelRatio || 1, MAX_DPR);
let released = false;
let finished = false;
let pageReady = false;

/* Hand the page back. With land, the logo is already where the page's own picture is, so that picture shouldn't animate in again. */
const release = (land) => {
  if (released) return;
  released = true;
  canvas.style.pointerEvents = 'none';
  skipButton.remove();
  root.classList.toggle('pl-land', Boolean(land));
  root.classList.remove('pl', 'pl-on');
};
const finish = () => {
  if (finished) return;
  finished = true;
  clearTimeout(window.plTimer);
  release(false);
  events.abort();
  canvas.remove();
  const loser = gl && gl.getExtension('WEBGL_lose_context');
  if (loser) loser.loseContext();
};
const skip = () => {
  if (finished || released) return;
  release(false);
  canvas.style.transition = `opacity ${FADE_MS}ms`;
  canvas.style.opacity = '0';
  setTimeout(finish, FADE_MS);
};

const startProgram = (vs, fs) => {
  const program = gl.createProgram();
  const shaders = [[gl.VERTEX_SHADER, vs], [gl.FRAGMENT_SHADER, fs]].map(([type, source]) => {
    const shader = gl.createShader(type);
    gl.shaderSource(shader, source);
    gl.compileShader(shader);
    gl.attachShader(program, shader);
    return shader;
  });
  gl.bindAttribLocation(program, 0, 'a');
  gl.bindAttribLocation(program, 1, 'b');
  gl.linkProgram(program);
  return { program, shaders };
};
const finishProgram = ({ program, shaders }) => {
  if (!gl.getProgramParameter(program, gl.LINK_STATUS)) throw new Error(shaders.map((s) => gl.getShaderInfoLog(s)).join('\n'));
  const places = new Map();
  return { program, at: (name) => { if (!places.has(name)) places.set(name, gl.getUniformLocation(program, name)); return places.get(name); } };
};
/* Lets the graphics chip prepare without freezing the page */
const whenBuilt = (started) => new Promise((done) => {
  const ext = gl.getExtension('KHR_parallel_shader_compile');
  const poll = () => (!ext || started.every(({ program }) => gl.getProgramParameter(program, ext.COMPLETION_STATUS_KHR)) ? done() : setTimeout(poll, 16));
  poll();
});
const loadImage = (src) => new Promise((done, fail) => {
  const image = new Image();
  image.onload = () => done(image);
  image.onerror = () => fail(new Error('preloader picture'));
  image.src = src;
});
const setTexture = (unit, image, flip) => {
  gl.activeTexture(gl.TEXTURE0 + unit);
  gl.bindTexture(gl.TEXTURE_2D, gl.createTexture());
  gl.pixelStorei(gl.UNPACK_FLIP_Y_WEBGL, flip);
  gl.pixelStorei(gl.UNPACK_COLORSPACE_CONVERSION_WEBGL, gl.NONE);
  gl.texImage2D(gl.TEXTURE_2D, 0, gl.RGBA, gl.RGBA, gl.UNSIGNED_BYTE, image);
  gl.generateMipmap(gl.TEXTURE_2D);
  gl.texParameteri(gl.TEXTURE_2D, gl.TEXTURE_MIN_FILTER, gl.LINEAR_MIPMAP_LINEAR);
  [gl.TEXTURE_WRAP_S, gl.TEXTURE_WRAP_T].forEach((way) => gl.texParameteri(gl.TEXTURE_2D, way, gl.CLAMP_TO_EDGE));
};
/* Random dots the pictures use for grain and swirls. Green is red moved along, so one look-up gives two layers. */
const setNoise = (unit) => {
  const size = 256;
  let seed = 7;
  const red = Uint8Array.from({ length: size * size }, () => { seed = (Math.imul(seed, 1664525) + 1013904223) >>> 0; return seed >>> 24; });
  const dots = new Uint8Array(size * size * 2);
  red.forEach((value, i) => {
    dots[i * 2] = value;
    dots[i * 2 + 1] = red[(((Math.floor(i / size) + 17) % size) * size) + ((i + 37) % size)];
  });
  gl.activeTexture(gl.TEXTURE0 + unit);
  gl.bindTexture(gl.TEXTURE_2D, gl.createTexture());
  gl.pixelStorei(gl.UNPACK_FLIP_Y_WEBGL, false);
  gl.texImage2D(gl.TEXTURE_2D, 0, gl.RG8, size, size, 0, gl.RG, gl.UNSIGNED_BYTE, dots);
  [gl.TEXTURE_MIN_FILTER, gl.TEXTURE_MAG_FILTER].forEach((name) => gl.texParameteri(gl.TEXTURE_2D, name, gl.LINEAR));
};
const addPoints = (slot, data) => {
  gl.bindBuffer(gl.ARRAY_BUFFER, gl.createBuffer());
  gl.bufferData(gl.ARRAY_BUFFER, data, gl.STATIC_DRAW);
  gl.enableVertexAttribArray(slot);
  gl.vertexAttribPointer(slot, 2, gl.FLOAT, false, 0, 0);
};

const colour = (value, spare) => {
  const found = /rgba?\(([\d.]+),\s*([\d.]+),\s*([\d.]+)(?:,\s*([\d.]+))?/.exec(value || '');
  return found && found[4] !== '0' ? found.slice(1, 4).map((x) => x / 255) : spare;
};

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
const run = async () => {
  gl = canvas.getContext('webgl2', { alpha: true, premultipliedAlpha: true, antialias: false, failIfMajorPerformanceCaveat: true, powerPreference: 'high-performance' });
  if (!gl) throw new Error('no graphics');
  const started = [startProgram('#version 300 es\nin vec2 a;void main(){gl_Position=vec4(a,0.,1.);}', HEAD + SCENE.frag)];
  if (SCENE.powder) started.push(startProgram(SCENE.powder.vs, SCENE.powder.fs));
  const [logo, words] = await Promise.all([loadImage(LOGO), WORDS ? loadImage(WORDS) : null, whenBuilt(started)]);
  const [main, powder] = started.map(finishProgram);
  setTexture(0, logo, true);
  if (words) setTexture(1, words, false);
  setNoise(2);

  const quad = gl.createVertexArray();
  gl.bindVertexArray(quad);
  addPoints(0, new Float32Array([-1, -1, 3, -1, -1, 3]));
  gl.enable(gl.BLEND);
  gl.blendFunc(gl.ONE, gl.ONE_MINUS_SRC_ALPHA);
  let grains = null;
  if (powder) {
    grains = { ...makeKolam(logo), vao: gl.createVertexArray() };
    gl.bindVertexArray(grains.vao);
    addPoints(0, grains.pos);
    addPoints(1, grains.meta);
    gl.bindVertexArray(quad);
  }
  const paper = colour(getComputedStyle(document.body).backgroundColor, [0.965, 0.902, 0.859]);
  const ink = colour(landing && getComputedStyle(landing).fill, [0.498, 0.102, 0.133]);

  const draw = (t) => {
    const w = Math.max(1, Math.round(innerWidth * dpr));
    const h = Math.max(1, Math.round(innerHeight * dpr));
    if (canvas.width !== w || canvas.height !== h) { canvas.width = w; canvas.height = h; }
    const size = powder ? Math.min(0.335 * w, 0.31 * h) : Math.min(0.43 * w, 0.37 * h);
    const box = landing && landing.getBoundingClientRect();
    const spot = box && box.width ? [((box.x + box.width / 2) * dpr - w / 2) / size, (h / 2 - (box.y + box.height / 2) * dpr) / size, (box.width * dpr) / 2 / size] : [0, 0, 1];
    gl.viewport(0, 0, w, h);
    gl.clearColor(0, 0, 0, 0);
    gl.clear(gl.COLOR_BUFFER_BIT);
    gl.useProgram(main.program);
    gl.uniform1f(main.at('t'), t);
    gl.uniform1f(main.at('s'), size);
    gl.uniform2f(main.at('R'), w, h);
    gl.uniform3f(main.at('HP'), ...spot);
    gl.uniform1f(main.at('LAND'), box && box.width ? 1 : 0);
    gl.uniform1f(main.at('END'), SCENE.end);
    gl.uniform3f(main.at('PAPER'), ...paper);
    gl.uniform3f(main.at('MAD'), ...ink);
    gl.uniform1i(main.at('L'), 0);
    gl.uniform1i(main.at('W'), 1);
    gl.uniform1i(main.at('Z'), 2);
    gl.drawArrays(gl.TRIANGLES, 0, 3);
    if (!grains) return;
    gl.useProgram(powder.program);
    gl.bindVertexArray(grains.vao);
    gl.uniform1f(powder.at('t'), t);
    gl.uniform1f(powder.at('s'), size);
    gl.uniform1f(powder.at('dp'), dpr);
    gl.uniform2f(powder.at('R'), w, h);
    gl.drawArrays(gl.POINTS, 0, grains.count);
    gl.bindVertexArray(quad);
  };
  if (TEST) window.plDraw = (t) => { finished = true; draw(t); };

  draw(0);
  if (!root.classList.contains('pl')) { finish(); return; } // took too long: the page is already showing
  clearTimeout(window.plTimer);
  canvas.setAttribute('aria-hidden', 'true');
  canvas.className = 'pl-canvas';
  skipButton.className = 'pl-skip';
  skipButton.type = 'button';
  skipButton.textContent = 'Skip';
  skipButton.setAttribute('aria-label', 'Skip the opening animation');
  document.body.prepend(canvas, skipButton);
  listen();
  play(draw);
};

const listen = () => {
  const signal = events.signal;
  skipButton.addEventListener('click', skip, { signal });
  canvas.addEventListener('click', skip, { signal });
  ['wheel', 'touchmove'].forEach((name) => addEventListener(name, skip, { signal, passive: true }));
  addEventListener('keydown', (e) => { if (!['Shift', 'Control', 'Alt', 'Meta', 'Tab'].includes(e.key) && e.target !== skipButton) skip(); }, { signal });
  document.addEventListener('focusin', (e) => { if (e.target !== skipButton) skip(); }, { signal });
  document.addEventListener('visibilitychange', () => { if (document.hidden) finish(); }, { signal });
  canvas.addEventListener('webglcontextlost', finish, { signal });
  const picture = document.querySelector('img[fetchpriority=high]');
  const pictureReady = !picture || picture.complete ? null : new Promise((done) => ['load', 'error'].forEach((name) => picture.addEventListener(name, done, { once: true })));
  Promise.all([document.fonts ? document.fonts.ready : null, pictureReady]).then(() => { pageReady = true; });
};

const play = (draw) => {
  let last = 0;
  let t = 0;
  let slow = 0;
  let waited = 0;
  const tick = (now) => {
    if (finished) return;
    const gap = last ? now - last : 0;
    last = now;
    slow = gap > SLOW_FRAME_MS ? slow + 1 : 0;
    if (slow >= SLOW_RUN) {
      if (dpr <= MIN_DPR) { skip(); return; }
      dpr = Math.max(MIN_DPR, dpr * 0.6);
      slow = 0;
    }
    const step = Math.min(gap, MAX_STEP_MS);
    const holding = t >= SCENE.hold && !pageReady && waited < MAX_WAIT_MS;
    if (holding) waited += step; else t += (step / 1000) * SCENE.rate;
    if (t > 0.35 && !released) root.classList.add('pl-on');
    if (t >= SCENE.go) release(SCENE.land && landing);
    if (t >= SCENE.end) { finish(); return; }
    draw(t);
    requestAnimationFrame(tick);
  };
  requestAnimationFrame(tick);
};

if (root.classList.contains('pl')) run().catch((error) => { if (TEST) console.error(error); finish(); });
})();

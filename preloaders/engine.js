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

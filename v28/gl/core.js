/* core.js: the small WebGL2 toolbox behind the moving scenes. Nothing here knows about the page. */
(() => {
  'use strict';
  const FL = window.FL = { scenes: {} };
  const waiting = {};
  window.FLPACK = (name, data) => { if (waiting[name]) waiting[name](data); };

  /* On a web server the plain files are used. Opened from a folder, browsers refuse to hand local files to WebGL,
     so the same pictures are read from small scripts instead. */
  const local = FL.local = location.protocol === 'file:';
  const base = FL.base = new URL('.', document.currentScript.src).href;   // this folder, whatever page asks
  const viaScript = (name) => new Promise((ok, no) => {
    const s = document.createElement('script');
    const t = setTimeout(() => no(new Error('timed out: ' + name)), 30000);
    waiting[name] = (d) => { clearTimeout(t); delete waiting[name]; s.remove(); typeof d === 'string' && d.startsWith('data:') ? ok(d) : no(new Error('not a picture: ' + name)); };
    s.onerror = () => { clearTimeout(t); delete waiting[name]; s.remove(); no(new Error('missing: ' + name)); };
    s.src = base + 'pack/' + name + '.js';
    document.head.append(s);
  });
  FL.blob = async (name, ext) => {
    const r = await fetch(local ? await viaScript(name) : base + name + '.' + ext);
    if (!r.ok) throw new Error('missing: ' + name);
    return r.blob();
  };

  const VS = `#version 300 es
  out vec2 v; void main(){ vec2 p=vec2(gl_VertexID==1?3.:-1.,gl_VertexID==2?3.:-1.); v=p*.5+.5; gl_Position=vec4(p,0.,1.);} `;
  const HEAD = `#version 300 es
  precision highp float; precision highp int; precision highp sampler2D; precision highp sampler2DArray;
  in vec2 v; out vec4 o;
  `;

  /* side: the largest picture this screen needs */
  FL.create = (canvas, side = 4096) => {
    const gl = canvas.getContext('webgl2', { alpha: false, antialias: false, depth: false, stencil: false, powerPreference: 'high-performance', preserveDrawingBuffer: false });
    if (!gl) return null;
    const half = gl.getExtension('EXT_color_buffer_float') || gl.getExtension('EXT_color_buffer_half_float');
    const par = gl.getExtension('KHR_parallel_shader_compile');
    const vao = gl.createVertexArray();
    gl.bindVertexArray(vao);
    const G = { gl, half: !!half, canvas };

    const shader = (type, src) => { const s = gl.createShader(type); gl.shaderSource(s, src); gl.compileShader(s); return s; };
    const programs = [];
    /* fs alone = a full-screen pass; with vs = points */
    G.program = (fs, vs) => {
      const p = gl.createProgram();
      const a = shader(gl.VERTEX_SHADER, vs || VS), b = shader(gl.FRAGMENT_SHADER, vs ? fs : HEAD + fs);
      gl.attachShader(p, a); gl.attachShader(p, b); gl.linkProgram(p);
      const P = { p, a, b, u: null };
      programs.push(P);
      return P;
    };
    const finish = (P) => {
      if (!gl.getProgramParameter(P.p, gl.LINK_STATUS)) throw new Error((gl.getShaderInfoLog(P.a) || '') + (gl.getShaderInfoLog(P.b) || '') + (gl.getProgramInfoLog(P.p) || ''));
      P.u = {};
      const n = gl.getProgramParameter(P.p, gl.ACTIVE_UNIFORMS);
      for (let i = 0; i < n; i++) {
        const d = gl.getActiveUniform(P.p, i), name = d.name.replace('[0]', '');
        P.u[name] = { at: gl.getUniformLocation(P.p, d.name), type: d.type, many: d.size > 1 };
      }
    };
    /* wait for the driver without blocking the page */
    G.ready = async () => {
      for (const P of programs) {
        while (par && !gl.isContextLost() && !gl.getProgramParameter(P.p, par.COMPLETION_STATUS_KHR)) await new Promise((r) => setTimeout(r, 12));
        if (!P.u) finish(P);
      }
    };

    let unit = 0;
    const set = (d, x) => {
      const { at, type, many } = d;
      if (x && x.tex) { gl.activeTexture(gl.TEXTURE0 + unit); gl.bindTexture(x.kind || gl.TEXTURE_2D, x.tex); gl.uniform1i(at, unit++); return; }
      if (type === gl.FLOAT) { many ? gl.uniform1fv(at, x) : gl.uniform1f(at, x); return; }
      if (type === gl.INT || type === gl.BOOL) { gl.uniform1i(at, x); return; }
      if (type === gl.INT_VEC2) gl.uniform2iv(at, x);
      else if (type === gl.FLOAT_VEC2) gl.uniform2fv(at, x);
      else if (type === gl.FLOAT_VEC3) gl.uniform3fv(at, x);
      else if (type === gl.FLOAT_VEC4) gl.uniform4fv(at, x);
    };
    G.use = (P, uniforms) => {
      gl.useProgram(P.p); unit = 0;
      for (const k in uniforms) { const d = P.u[k]; if (d && uniforms[k] != null) set(d, uniforms[k]); }
    };
    G.to = (target) => {
      gl.bindFramebuffer(gl.FRAMEBUFFER, target ? target.fb : null);
      gl.viewport(0, 0, target ? target.w : canvas.width, target ? target.h : canvas.height);
      /* when two scenes share the screen, each draws only its own part */
      if (!target && G.clip) { gl.enable(gl.SCISSOR_TEST); gl.scissor(0, G.clip[0], canvas.width, G.clip[1]); } else gl.disable(gl.SCISSOR_TEST);
    };
    G.pass = (P, target, uniforms) => { G.to(target); G.use(P, uniforms); gl.drawArrays(gl.TRIANGLES, 0, 3); };
    G.points = (P, target, uniforms, n) => {
      G.to(target); G.use(P, uniforms);
      gl.enable(gl.BLEND); gl.blendFunc(gl.ONE, gl.ONE_MINUS_SRC_ALPHA);
      gl.drawArrays(gl.POINTS, 0, n); gl.disable(gl.BLEND);
    };

    /* a sheet of cells x rows small squares, so pictures can bend */
    G.sheet = (P, uniforms, cells, rows) => {
      G.to(null); G.use(P, uniforms);
      gl.enable(gl.BLEND); gl.blendFunc(gl.ONE, gl.ONE_MINUS_SRC_ALPHA);
      gl.drawArrays(gl.TRIANGLES, 0, cells * rows * 6); gl.disable(gl.BLEND);
    };

    const params = (kind, filter, wrap) => {
      gl.texParameteri(kind, gl.TEXTURE_MIN_FILTER, filter === 'mip' ? gl.LINEAR_MIPMAP_LINEAR : filter === 'near' ? gl.NEAREST : gl.LINEAR);
      gl.texParameteri(kind, gl.TEXTURE_MAG_FILTER, filter === 'near' ? gl.NEAREST : gl.LINEAR);
      gl.texParameteri(kind, gl.TEXTURE_WRAP_S, wrap || gl.CLAMP_TO_EDGE);
      gl.texParameteri(kind, gl.TEXTURE_WRAP_T, wrap || gl.CLAMP_TO_EDGE);
    };
    const F = { rgba8: [gl.RGBA8, gl.RGBA, gl.UNSIGNED_BYTE], r8: [gl.R8, gl.RED, gl.UNSIGNED_BYTE], rg8: [gl.RG8, gl.RG, gl.UNSIGNED_BYTE],
      rg16: [gl.RG16F, gl.RG, gl.HALF_FLOAT], r16: [gl.R16F, gl.RED, gl.HALF_FLOAT], rgba16: [gl.RGBA16F, gl.RGBA, gl.HALF_FLOAT] };
    G.target = (w, h, f = 'rgba8', filter = 'lin', wrap) => {
      const fmt = F[!half && f.endsWith('16') ? 'rgba8' : f], tex = gl.createTexture(), fb = gl.createFramebuffer();
      gl.bindTexture(gl.TEXTURE_2D, tex);
      gl.texImage2D(gl.TEXTURE_2D, 0, fmt[0], w, h, 0, fmt[1], fmt[2], null);
      params(gl.TEXTURE_2D, filter, wrap);
      gl.bindFramebuffer(gl.FRAMEBUFFER, fb);
      gl.framebufferTexture2D(gl.FRAMEBUFFER, gl.COLOR_ATTACHMENT0, gl.TEXTURE_2D, tex, 0);
      gl.clearColor(0, 0, 0, 0); gl.clear(gl.COLOR_BUFFER_BIT);
      return { tex, fb, w, h };
    };
    /* some drivers promise these formats and cannot draw into them */
    for (const f of ['r16', 'rg16', 'rgba16']) { const t = G.target(4, 4, f), ok = gl.checkFramebufferStatus(gl.FRAMEBUFFER) === gl.FRAMEBUFFER_COMPLETE; gl.deleteTexture(t.tex); gl.deleteFramebuffer(t.fb); if (!ok) G.half = false; }
    G.free = (t) => { if (t) { gl.deleteTexture(t.tex); if (t.fb) gl.deleteFramebuffer(t.fb); } };
    G.mips = (t) => { gl.bindTexture(gl.TEXTURE_2D, t.tex); gl.generateMipmap(gl.TEXTURE_2D); };
    G.swap = (w, h, f) => { const s = { a: G.target(w, h, f), b: G.target(w, h, f), flip() { [s.a, s.b] = [s.b, s.a]; } }; return s; };
    /* grey = one channel is enough (outlines, distances) */
    G.texture = (src, grey, mip = true, old) => {
      const t = old || { tex: gl.createTexture() };
      const f = grey ? F.r8 : F.rgba8;
      gl.bindTexture(gl.TEXTURE_2D, t.tex);
      gl.pixelStorei(gl.UNPACK_ALIGNMENT, 1);
      gl.texImage2D(gl.TEXTURE_2D, 0, f[0], f[1], f[2], src);
      if (!old) params(gl.TEXTURE_2D, mip ? 'mip' : 'lin');
      if (mip) gl.generateMipmap(gl.TEXTURE_2D);
      t.w = src.width || src.videoWidth; t.h = src.height || src.videoHeight;
      return t;
    };
    G.array = (w, h, layers, data) => {
      const tex = gl.createTexture(), kind = gl.TEXTURE_2D_ARRAY;
      gl.bindTexture(kind, tex);
      gl.texImage3D(kind, 0, gl.RGBA32F, w, h, layers, 0, gl.RGBA, gl.FLOAT, data);
      params(kind, 'near');
      return { tex, kind, w, h };
    };
    /* pictures wait in line and go to the graphics chip in strips, one strip a frame, so loading never makes the page stumble */
    const STRIP = 4.5e5; /* pixels in one strip */
    let line = Promise.resolve();
    const fit = (bmp) => {
      const k = side / Math.max(bmp.width, bmp.height); if (k >= .95) return bmp;
      const c = document.createElement('canvas'); c.width = Math.round(bmp.width * k); c.height = Math.round(bmp.height * k);
      const g = c.getContext('2d'); g.imageSmoothingQuality = 'high'; g.drawImage(bmp, 0, 0, c.width, c.height); return c;
    };
    const breath = () => new Promise((r) => requestAnimationFrame(() => setTimeout(r, 0)));
    const pour = async (src, grey) => {
      const w = src.width, h = src.height, f = grey ? F.r8 : F.rgba8, t = { tex: gl.createTexture(), w, h }, rows = Math.max(16, Math.floor(STRIP / w));
      gl.bindTexture(gl.TEXTURE_2D, t.tex); gl.texStorage2D(gl.TEXTURE_2D, 1 + Math.floor(Math.log2(Math.max(w, h))), f[0], w, h); params(gl.TEXTURE_2D, 'mip');
      for (let y = 0; y < h; y += rows) {
        await breath();
        gl.bindTexture(gl.TEXTURE_2D, t.tex); gl.pixelStorei(gl.UNPACK_ALIGNMENT, 1); gl.pixelStorei(gl.UNPACK_SKIP_ROWS, y);
        gl.texSubImage2D(gl.TEXTURE_2D, 0, 0, y, w, Math.min(rows, h - y), f[1], f[2], src);
        gl.pixelStorei(gl.UNPACK_SKIP_ROWS, 0);
      }
      await breath(); G.mips(t); return t;
    };
    G.gentle = false; /* true once the page is on show; before that, speed matters more */
    G.picture = (name, grey) => FL.blob(name, 'webp')
      .then((b) => createImageBitmap(b, { premultiplyAlpha: 'none', colorSpaceConversion: 'none' }))
      .then((bmp) => {
        const job = line.then(breath).then(async () => { const small = fit(bmp), t = G.gentle ? await pour(small, grey) : G.texture(small, grey); if (small !== bmp) { t.w = bmp.width; t.h = bmp.height; small.width = 0; } return t; }).finally(() => bmp.close());
        line = job.catch(() => {}); return job;
      });
    return G;
  };

  /* Moving air. The pointer stirs it; mist, dust and smoke ride on it. */
  FL.air = (G) => {
    const { gl } = G, S = FL.glsl.air;
    const P = Object.fromEntries(Object.entries(S).map(([k, src]) => [k, G.program(src)]));
    let vel, dye, prs, div, size = [0, 0], stirs = [];
    return {
      resize(aspect) {
        const h = 96, w = Math.max(44, Math.round(h * aspect)), dh = 300, dw = Math.round(dh * aspect);
        if (w === size[0] && h === size[1]) return;
        size = [w, h];
        for (const s of [vel, dye, prs]) if (s) { G.free(s.a); G.free(s.b); }
        G.free(div);
        vel = G.swap(w, h, 'rg16'); prs = G.swap(w, h, 'r16'); div = G.target(w, h, 'r16'); dye = G.swap(dw, dh, 'rgba16');
      },
      /* x,y 0..1 from the bottom left; vx,vy in screens per second; c = what to put in the air */
      stir(x, y, vx, vy, r = .06, c = [0, 0, 0, 0]) { if (stirs.length < 10) stirs.push({ at: [x, y], push: [vx, vy], r, c }); },
      step(dt, o = {}) {
        if (!G.half) return;
        const asp = size[0] / size[1], px = [1 / size[0], 1 / size[1]], fade = o.fade == null ? .5 : o.fade, hold = o.hold == null ? 1.1 : o.hold;
        for (const s of stirs) {
          G.pass(P.splat, vel.b, { uA: vel.a, at: s.at, c: [s.push[0], s.push[1], 0, 0], r: s.r, asp }); vel.flip();
          if (s.c.some(Boolean)) { G.pass(P.splat, dye.b, { uA: dye.a, at: s.at, c: s.c, r: s.r, asp }); dye.flip(); }
        }
        stirs = [];
        G.pass(P.curl, vel.b, { uA: vel.a, px, dt, k: o.curl || 9, asp, buoy: o.buoy || 0, uDye: dye.a, wind: o.wind || [0, 0] }); vel.flip();
        G.pass(P.div, div, { uA: vel.a, px, asp });
        G.pass(P.fade, prs.b, { uA: prs.a, k: .7 }); prs.flip();
        for (let i = 0; i < 12; i++) { G.pass(P.prs, prs.b, { uA: prs.a, uB: div, px }); prs.flip(); }
        G.pass(P.grad, vel.b, { uA: vel.a, uB: prs.a, px, asp }); vel.flip();
        G.pass(P.move, vel.b, { uA: vel.a, uV: vel.a, dt, k: 1 / (1 + hold * dt), asp }); vel.flip();
        G.pass(P.move, dye.b, { uA: dye.a, uV: vel.a, dt, k: 1 / (1 + fade * dt), asp }); dye.flip();
      },
      get vel() { return vel.a; }, get dye() { return dye.a; },
    };
  };
})();

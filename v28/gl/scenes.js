/* scenes.js: the live scenes further down the page. Each one loads its pictures only when the visitor comes near. */
(() => {
  'use strict';
  const FL = window.FL, { NOISE, FILM, SKY } = FL.glsl;
  const clamp = (x, a = 0, b = 1) => Math.min(b, Math.max(a, x)), ramp = (x, a, b) => clamp((x - a) / (b - a)), ease = (t) => t * t * (3 - 2 * t);
  const follow = (a, b, dt, k) => a + (b - a) * (1 - Math.exp(-dt * k));

  /* shared: where a scene meets the page it fades into the light of that hour */
  const TOP = NOISE + FILM + SKY + `
  uniform sampler2D uVel,uDye; uniform vec2 uRes,uEdge,uLook; uniform float uT,uPx;
  vec2 cover(vec2 q, vec2 box, vec2 pic, vec2 at){ float a=box.x/box.y,b=pic.x/pic.y; vec2 s=a>b?vec2(1.,b/a):vec2(a/b,1.); return q*s+(1.-s)*at; }
  vec3 meet(vec3 c, vec2 px, float up, float down){ float n=(n3(px/uRes.y*vec2(.5,1.1)+vec2(uT*.01,0.))-.5)*.34, a=(px.y-uEdge.x)/up, b=(uEdge.y-px.y)/down;
    a+=n*smoothstep(0.,.4,a); b+=n*smoothstep(0.,.4,b); return mix(skyAt(px.y).rgb,c,smoothstep(0.,1.,a)*smoothstep(0.,1.,b)); }
  float grainy(){ return (hash(gl_FragCoord.xy+fract(uT)*61.)-.5)*.022; }
  `;
  /* the words themselves, not their boxes */
  const wordsAt = (el) => { const r = document.createRange(), b = [...el.children].flatMap((x) => { r.selectNodeContents(x); return [...r.getClientRects()]; }); return [Math.min(...b.map((x) => x.left)), Math.min(...b.map((x) => x.top)), Math.max(...b.map((x) => x.right)), Math.max(...b.map((x) => x.bottom))]; };
  const common = (c) => ({ uNoise: c.noise, uVel: c.vel, uDye: c.dye, uRes: [c.W, c.H], uEdge: c.edge, uLook: c.look, uT: c.T, uPx: c.px, ...c.light });

  /* 1. Who we help: four strips of land side by side. The morning light goes from one to the next and the strip it stands on opens */
  FL.panes = { open: [1, 0, 0, 0], x: [0, 0, 0, 0, 0], y: 0, h: 1, wide: true, rise: 1 };
  FL.scenes.who = (G) => {
    const P = G.program(TOP + `
    uniform sampler2D uP0,uP1,uP2,uP3,uD0,uD1,uD2,uD3; uniform vec4 uBox; uniform float uX[5]; uniform vec4 uLit,uRise; uniform vec4 uS01,uS23,uF01,uF23; uniform vec2 uMost; uniform float uWide;
    vec3 look(int i, vec2 u, vec2 gx, vec2 gy){ return i==0?textureGrad(uP0,u,gx,gy).rgb:i==1?textureGrad(uP1,u,gx,gy).rgb:i==2?textureGrad(uP2,u,gx,gy).rgb:textureGrad(uP3,u,gx,gy).rgb; }
    float deep(int i, vec2 u){ return i==0?textureLod(uD0,u,0.).r:i==1?textureLod(uD1,u,0.).r:i==2?textureLod(uD2,u,0.).r:textureLod(uD3,u,0.).r; }
    void main(){ vec2 px=vec2(v.x,1.-v.y)*uRes; float t=uWide>.5?px.x:px.y; int i=t<uX[1]?0:t<uX[2]?1:t<uX[3]?2:3; vec3 page=ground(px,uRes,uT);
      float a=uX[i], b=uX[i+1], up=uRise[i]; vec4 r=uWide>.5?vec4(a,uBox.y+up,b,uBox.y+uBox.w):vec4(uBox.x,a+up,uBox.x+uBox.z,b+up);
      if(px.y<r.y||px.y>r.w||px.x<r.x||px.x>r.z){ o=vec4(page,1.); return; }
      vec2 size=i==0?uS01.xy:i==1?uS01.zw:i==2?uS23.xy:uS23.zw, at=i==0?uF01.xy:i==1?uF01.zw:i==2?uF23.xy:uF23.zw; float lit=uLit[i];
      float k=max(uMost.x/size.x,uMost.y/size.y)*(1.07-.03*lit); vec2 full=size*k, mid=(r.xy+r.zw)*.5, half_=(r.zw-r.xy)*.5; vec2 c0=clamp(at,half_/full+.012,1.-half_/full-.012); vec2 u=c0+(px-mid)/full;
      vec2 look_=uLook*vec2(.020,-.013)*(.5+.5*lit); float far=deep(i,u); for(int j=0;j<3;j++) far=deep(i,u-look_*(far-.45)); u-=look_*(far-.45); u+=texture(uVel,v).xy*vec2(-.008,.011);
      vec3 p=lin(look(i,clamp(u,0.,1.),vec2(1./full.x,0.)/uPx,vec2(0.,1./full.y)/uPx)); float L=dot(p,vec3(.3,.59,.11)); vec2 q=(px-r.xy)/(r.zw-r.xy);
      /* the light comes in from the left, like a door being opened */
      float n=n3(px/uRes.y*.7); float in_=smoothstep(0.,1.,lit*1.7-q.x*.55-(1.-q.y)*.12-(n-.5)*.16);
      vec3 cold=mix(vec3(L),p,.72)*vec3(.40,.385,.40), warm=p*vec3(1.22,1.06,.90)+vec3(1.,.72,.38)*L*.16*(1.-q.y); vec3 c=mix(cold,warm,in_);
      float bank=smoothstep(.46,.82,n3(px/uRes.y*vec2(.5,1.3)+vec2(uT*.014,0.)-texture(uVel,v).xy*.05))*smoothstep(.7,.2,far)*smoothstep(.1,.6,q.y); c=mix(c,vec3(.80,.58,.36)*(.35+.65*in_),bank*.30*(1.-min(texture(uDye,v).r,1.)));
      float foot=uWide>.5?mix(smoothstep(.40,.96,q.y),smoothstep(.34,.78,q.y)*mix(1.,.72,smoothstep(.5,1.,q.x)),lit):mix(smoothstep(-.1,.86,q.y)*.94,smoothstep(.16,.66,q.y),lit); c*=mix(1.,mix(.20,.15,in_),foot); c=srgb(film(c*1.22)); o=vec4(c+grainy(),1.); }`);
    const names = ['land', 'temple', 'farm', 'grow'], at = [[.62, .46], [.53, .42], [.66, .36], [.47, .34]]; let pics = null;
    return {
      load: () => Promise.all(names.map((n) => Promise.all([G.picture('who-' + n), G.picture('who-' + n + '-far', true)]))).then((p) => { pics = p; }),
      draw(c) {
        const w = FL.panes, p = pics.map((x) => x[0]), d = pics.map((x) => x[1]), up = c.hold ? 0 : 1 - w.rise;
        G.pass(P, null, { ...common(c), uP0: p[0], uP1: p[1], uP2: p[2], uP3: p[3], uD0: d[0], uD1: d[1], uD2: d[2], uD3: d[3], uBox: [0, w.y, c.W, w.h], uX: w.x, uLit: w.open, uWide: w.wide ? 1 : 0, uMost: w.most,
          uRise: w.wide ? [0, 1, 2, 3].map((i) => up * c.H * (.06 + .11 * i)) : [0, 0, 0, 0],
          uS01: [p[0].w, p[0].h, p[1].w, p[1].h], uS23: [p[2].w, p[2].h, p[3].w, p[3].h], uF01: [...at[0], ...at[1]], uF23: [...at[2], ...at[3]] });
      },
    };
  };

  /* 2. Heartwood: the cut face of a real log, lit by the lamp in the visitor's hand. Each fact lights the part of the wood it speaks about */
  FL.scenes.heart = (G) => {
    const P = G.program(TOP + `
    uniform sampler2D uPic,uCut,uFar; uniform vec2 uLog,uLamp,uSize,uMid; uniform float uZoom,uGlow,uRim,uYears,uDim,uReadOn; uniform vec4 uRead;
    float L(vec2 u,float l){ return dot(textureLod(uPic,u,l).rgb,vec3(.3,.59,.11)); }
    void main(){ vec2 px=vec2(v.x,1.-v.y)*uRes; vec2 d=(px-uLog)/uZoom; vec2 u=d/uSize+uMid; u-=uLook*vec2(.006,-.005)*(textureLod(uFar,u,0.).r-.6);
      vec3 c=vec3(.0065,.0048,.0034); vec2 lp=(px-uLamp)/uRes.y; float near=length(lp);
      float haze=n3(px/uRes.y*vec2(.5,.8)+uT*.012+texture(uVel,v).xy*.05); c+=vec3(.16,.085,.03)*exp(-near*2.6)*(.25+haze*.5)*.42;
      vec2 gx=dFdx(u), gy=dFdy(u); vec2 inside=step(vec2(0.),u)*step(u,vec2(1.)); float cut=smoothstep(.12,.88,texture(uCut,u).r)*inside.x*inside.y;
      if(cut>.002){ vec3 p=lin(textureGrad(uPic,u,gx,gy).rgb); vec2 e=vec2(1.2)/vec2(textureSize(uPic,0)); float lod=clamp(-log2(uZoom*1.2),0.,3.);
        vec2 g=vec2(L(u+vec2(e.x,0.),lod)-L(u-vec2(e.x,0.),lod),L(u+vec2(0.,e.y),lod)-L(u-vec2(0.,e.y),lod))*2.6; e*=4.; g+=vec2(L(u+vec2(e.x,0.),2.6)-L(u-vec2(e.x,0.),2.6),L(u+vec2(0.,e.y),2.6)-L(u-vec2(0.,e.y),2.6))*1.5;
        vec3 n=normalize(vec3(-g,1.)); vec3 to=vec3(-lp,.34); float dist=length(to); to/=dist; float lam=max(dot(n,to),0.)/(1.+dist*dist*5.5); vec3 hf=normalize(to+vec3(0.,0.,1.)); float spec=pow(max(dot(n,hf),0.),46.)/(1.+dist*dist*7.);
        float wob=(n3(u*2.6)-.5)*.09, r=length((u-vec2(.43,.45))*vec2(1.,uSize.y/uSize.x))+wob; float core=1.-smoothstep(.10,.44,r); float side=1.-smoothstep(.60,.97,textureLod(uCut,u,5.2).r);
        vec3 w=p*vec3(1.22,.88,.62)*(lam*2.9+.03+uRim*.05)*mix(1.,.24+.76*core,uGlow)*mix(1.,.45+.8*side,uRim)+vec3(1.,.70,.36)*spec*.14;
        w+=p*vec3(1.35,.66,.22)*uGlow*core*core*(.50+.12*sin(uT*.6)); w+=p*vec3(1.75,1.02,.46)*side*uRim*(.95+.1*sin(uT*.7));
        /* years: the rings are lit one after another, from the heart outwards */
        float front=uYears*.54, ring=.5+.5*cos(r*190.+g.x*30.); float done=smoothstep(front+.004,front-.012,r)*step(.002,uYears); w+=p*vec3(1.6,.86,.34)*done*pow(ring,3.)*.62; w+=p*vec3(2.1,1.25,.56)*exp(-pow((r-front)*58.,2.))*step(.002,uYears)*(1.-smoothstep(.93,1.,uYears))*1.25;
        float fl=texture(uNoise,u*7.3).a; float tw=step(.9966,fl)*pow(.5+.5*sin(uT*2.+fl*9000.),6.); w+=vec3(1.,.74,.36)*tw*lam*2.6*core*1.6;
        c=mix(c,w,cut); }
      c*=1.-uDim*.80; c+=vec3(.10,.048,.016)*uDim*exp(-length((px-uLog)/uRes.y)*2.4);
      { vec2 b=max(uRead.xy-px,px-uRead.zw); float w=1.-smoothstep(0.,uRes.y*.5,length(max(b,0.))); c*=1.-.80*w*w*(3.-2.*w)*uReadOn; }
      c=srgb(film(c*1.15)); c=meet(c,px,uRes.y*.22,uRes.y*.22); o=vec4(c+grainy(),1.); }`);
    let t, lx = null, ly = 0, p = 0, box = null;
    return {
      load: () => Promise.all([G.picture('heart'), G.picture('heart-cut', true), G.picture('heart-far', true)]).then((x) => { t = x; }),
      draw(c) {
        const want = clamp((c.y - c.geo[0]) / Math.max(1, c.geo[1] - c.H)); p = follow(p, want, c.real, 6); if (Math.abs(p - want) > .6) p = want;
        const wide = c.wide, k = ease(ramp(p, .05, .22)), last = ease(ramp(p, .80, .92)), fit = wide ? Math.min(c.H * .92, c.W * .54) : Math.min(c.W * .9, c.H * .42), zoom = Math.exp(Math.log(wide ? 3 : 2.8) * (1 - k)) * (1 + last * .42);
        const size = [fit * t[0].w / t[0].h, fit], at = [c.W * (.5 - (wide ? .205 : 0) * k * (1 - last)), c.H * (.5 - (wide ? -.005 : .235) * k * (1 - last))];
        const drift = [c.W * (wide ? .64 - .14 * last - .26 * k * (1 - last) + .10 * Math.sin(c.T * .31) : .5 + .15 * Math.sin(c.T * .31)), c.H * (.44 + .16 * Math.cos(c.T * .23))], to = c.pen ? [c.pen[0] * c.W, c.pen[1] * c.H] : drift;
        if (lx == null) [lx, ly] = to; lx = follow(lx, to[0], c.real, 4.5); ly = follow(ly, to[1], c.real, 4.5);
        const rim = ease(ramp(p, .21, .28)) * (1 - ease(ramp(p, .40, .46))), glow = ease(ramp(p, .41, .49));
        const at_ = wordsAt(c.el.querySelector(wide ? (p < .5 ? '.beat-0' : '.budget') : '.beat.is-on') || c.el.querySelector('.beat-0')); box = box && !wide ? box.map((v, i) => follow(v, at_[i], c.real, 5)) : at_;
        G.pass(P, null, { ...common(c), uPic: t[0], uCut: t[1], uFar: t[2], uMid: [.43 + .095 * k, .45 + .04 * k], uLog: at, uLamp: [lx, ly], uSize: size, uZoom: zoom, uGlow: glow, uRim: rim, uYears: ramp(p, .60, .80), uDim: last,
          uRead: box, uReadOn: wide ? 1 - ease(ramp(p, .15, .22)) + ease(ramp(p, .77, .84)) * .72 : 1 });
      },
    };
  };

  /* 3. Our work: prints that bend a little as they travel */
  FL.scenes.work = (G) => {
    const floor = G.program(TOP + `void main(){ vec2 px=vec2(v.x,1.-v.y)*uRes; o=vec4(ground(px,uRes,uT)+grainy()*.5,1.); }`);
    const VS = `#version 300 es
    precision highp float; uniform vec4 uBox; uniform vec2 uRes; uniform float uPull; uniform ivec2 uCells; out vec2 q;
    void main(){ int c=gl_VertexID/6, k=gl_VertexID%6; ivec2 a=ivec2(c%uCells.x,c/uCells.x)+ivec2(k==1||k==2||k==4?1:0,k==2||k==4||k==5?1:0); vec2 m=vec2(84.)/uBox.zw; q=vec2(a)/vec2(uCells)*(1.+2.*m)-m;
      vec2 p=uBox.xy+q*uBox.zw; float x=p.x/uRes.x-.5; p.y+=(q.y-.5)*uBox.w*(-abs(uPull)*.15*(1.-4.*x*x)); p.x+=sin(clamp(q.y,0.,1.)*3.14159)*uPull*uRes.x*.032;
      gl_Position=vec4(p.x/uRes.x*2.-1.,1.-p.y/uRes.y*2.,0.,1.); }`;
    const FS = `#version 300 es
    precision highp float; precision highp sampler2D; in vec2 q; out vec4 o; uniform sampler2D uPic,uNext; uniform vec4 uBox; uniform vec4 uSizes; uniform float uShow,uPull,uLater,uFoot; ` + TOP + `
    void main(){ vec2 sc=vec2(gl_FragCoord.x,gl_FragCoord.y)/(uRes*uPx); vec2 px=q*uBox.zw; float fine=texelFetch(uNoise,ivec2(mod(gl_FragCoord.xy,512.)),0).a;
      /* a soft shadow under the print, a clean edge */
      vec2 d=abs(px-uBox.zw*.5)-uBox.zw*.5, e=abs(px-uBox.zw*.5-vec2(12.,28.))-uBox.zw*.5+vec2(10.,12.); float out_=length(max(e,0.))+min(max(e.x,e.y),0.); float shadow=(1.-smoothstep(-26.,40.,out_))*.30*uShow;
      float a=1.-smoothstep(-.6,.6,max(d.x,d.y)); vec2 at=vec2(clamp(.5+(uBox.x+uBox.z*.5-uRes.x*.5)/uRes.x*.5,0.,1.),.5); vec2 vel=texture(uVel,sc).xy; vec2 z=(q-at)/1.1+at+vel*vec2(-.02,.02); float s=uPull*.010;
      vec2 u=cover(z,uBox.zw,uSizes.xy,at); vec3 c=vec3(texture(uPic,u+vec2(s,0.)).r,texture(uPic,u).g,texture(uPic,u-vec2(s,0.)).b);
      if(uLater>0.){ vec2 w=cover(z,uBox.zw,uSizes.zw,at); float n=n3(q*vec2(.5,.4)+.31)*.85+(1.-q.y)*.12; float m=uLater*1.3-.15, k=smoothstep(-.10,.10,m-n); vec3 e=texture(uNext,w).rgb; float seam=smoothstep(.3,0.,abs(m-n))*step(uLater,.999); c=mix(c,e,k); c=mix(c,vec3(.98,.86,.64),seam*.72); }
      float n=n3(q*vec2(.7,.5)+uBox.z*.001); float k=smoothstep(-.12,.02,uShow*1.3-.12-n-(fine-.5)*.06); float seam=smoothstep(.24,0.,uShow*1.3-.12-n)*step(uShow,.999); c=mix(c,vec3(.97,.86,.66),seam*.85);
      c*=1.-.62*uFoot*smoothstep(.68,1.,q.y)*smoothstep(.15,.6,q.x); float all=a*k; vec3 sh=vec3(.16,.10,.05); float sa=shadow*(1.-all); o=vec4((c+grainy())*all+sh*sa,all+sa); }`;
    const print = G.program(FS.replace(/in vec2 v; out vec4 o;/g, ''), VS); let pics = {}, boxes = [], names = [], pull = 0, last = null, shown = [];
    return {
      load() { const el = document.querySelector('[data-scene="work"]'); boxes = [...el.querySelectorAll('[data-print]')]; names = [...new Set(boxes.flatMap((b) => [b.dataset.print, b.dataset.later].filter(Boolean)))]; shown = boxes.map(() => 0); return Promise.all(names.map((n) => G.picture(n).then((t) => { pics[n] = t; }))); },
      draw(c) {
        const r = boxes.map((b) => b.getBoundingClientRect()), x = r[0].left; if (last == null) last = x;
        const speed = clamp((x - last) / c.W / Math.max(.008, c.real), -2.4, 2.4); last = x; pull = follow(pull, c.hold ? 0 : speed * .42, c.real, 7);
        G.pass(floor, null, common(c));
        r.forEach((b, i) => {
          if (b.right < -120 || b.left > c.W + 120 || b.bottom < -60 || b.top > c.H + 60) return;
          if (b.left < c.W * 1.04) shown[i] = c.hold ? 1 : clamp(shown[i] + c.dt / .85);
          const el = boxes[i], one = pics[el.dataset.print], two = pics[el.dataset.later]; let later = 0;
          if (two) { later = ease(ramp(c.W * .5 - (b.left + b.width / 2), -c.W * (el.dataset.from || .2), -c.W * (el.dataset.to || -.02))); el.parentElement.style.setProperty('--later', later.toFixed(3)); }
          G.sheet(print, { ...common(c), uBox: [b.left, b.top, b.width, b.height], uPull: pull, uCells: [20, 12], uPic: one, uNext: two || one, uSizes: [one.w, one.h, (two || one).w, (two || one).h], uShow: ease(shown[i]), uLater: later, uFoot: two ? 1 : 0 }, 20, 12);
        });
      },
    };
  };

  /* 4. Sandaura: scent you can see, rising from the bottle. Real moving air; the visitor's hand stirs it */
  FL.scenes.scent = (G, air) => {
    const P = G.program(TOP + `
    uniform sampler2D uPic,uFar; uniform vec4 uBox; uniform float uWide,uDown;
    void main(){ vec2 px=vec2(v.x,1.-v.y)*uRes; vec2 q=(px-uBox.xy)/uBox.zw; vec4 dy=texture(uDye,v); vec2 vel=texture(uVel,v).xy; vec2 k=uLook*vec2(.012,-.008); float far=textureLod(uFar,clamp(q,0.,1.),0.).r;
      /* the wall carries on past the photo */
      /* past the plant the photo melts into its own wall, out of focus, with the leaves' shadows still on it */
      float past=uWide>.5?smoothstep(.60,.97,q.x+(n3(px/uRes.y*.8)-.5)*.22):0.; vec2 u=clamp(q-k*(far-.4)+vel*vec2(-.006,.006)*min(dy.g,1.),0.,1.);
      vec3 c=past<1.?lin(textureLod(uPic,u,past*5.).rgb):vec3(0.); if(past>0.){ vec2 e=vec2(.10+clamp((q.x-.6)*.34,0.,.5),q.y*.52+.04); vec3 wall=vec3(0.); for(int i=0;i<8;i++){ float a=float(i)*2.4+.6; wall+=lin(textureLod(uPic,e+vec2(cos(a),sin(a)*.66)*.035*sqrt((float(i)+.5)/8.),3.4).rgb); } c=mix(c,wall/8.*vec3(.92,.72,.66),past); }
      float shade=uWide>.5?mix(1.,.15,smoothstep(.40,.74,px.x/uRes.x+(n3(px/uRes.y*.5)-.5)*.12)):mix(1.,.14,smoothstep(.50,.74,px.y/uRes.y)); c*=vec3(1.02,.94,.88)*shade; c=c*c*.5+c*.66;
      vec2 w=px/uRes.y; float f1=n3(w*vec2(1.3,.5)-vel*.20+vec2(0.,uT*.05)), f2=n3(w*vec2(2.6,.9)-vel*.36+vec2(f1*.35,uT*.085)); float fold=1.-abs(f1+f2-1.)*3.4; float thread=pow(clamp(fold,0.,1.),2.2)*smoothstep(.02,.35,dy.g); float body=1.-exp(-dy.g*.9);
      vec3 lit=mix(vec3(1.0,.60,.36),vec3(1.2,.98,.74),thread); c=mix(c,lit,clamp(thread*.72*body+body*.27,0.,.85)*mix(.5,1.,shade));
      float glint=step(.9975,texelFetch(uNoise,ivec2(mod(gl_FragCoord.xy*.5-vec2(0.,uT*14.),512.)),0).a)*dy.g; c+=vec3(1.,.75,.4)*glint*.5; c*=1.-uDown*.80;
      c=srgb(film(c*1.18)); c=meet(c,px,uRes.y*.42,uRes.y*.42); o=vec4(c+grainy(),1.); }`);
    let t;
    return {
      air: { buoy: 1.5, curl: 15, fade: .22, hold: .35 },
      load: () => Promise.all([G.picture('scent'), G.picture('scent-far', true)]).then((x) => { t = x; }),
      draw(c) {
        const wide = c.wide, h = wide ? Math.max(c.H * 1.14, c.W * .46 * 1.5) : c.W * 1.5, w = h / 1.5, box = wide ? [0, (c.H - h) * .9, w, h] : [0, Math.min(0, c.H * .62 - h), w, h];
        const top = [box[0] + w * .415, box[1] + h * .535], sway = Math.sin(c.T * .9) * .004 + Math.sin(c.T * 2.3) * .002;
        air.stir(top[0] / c.W + sway, 1 - top[1] / c.H, Math.sin(c.T * .7) * .006, .02, .012, [0, c.dt * 7.5, 0, 0]);
        G.pass(P, null, { ...common(c), uPic: t[0], uFar: t[1], uBox: box, uWide: wide ? 1 : 0, uDown: ease(ramp(-c.edge[0] / c.H, .10, .58)) });
      },
    };
  };

  /* 5. The same field an hour later: full light, the mist still lying on it */
  FL.scenes.mist = (G) => {
    const P = G.program(TOP + `
    uniform sampler2D uPic,uTree,uFar; uniform vec2 uSize,uSunAt; uniform float uWide;
    float bank(vec2 p,float far,float z,float y,float tall,vec2 f,float t,vec2 push){ float behind=smoothstep(z+.05,z-.05,far); float n=n3(p*f+vec2(t,t*.13)-push)*.65+n3(p*f*2.3+vec2(t*1.7,-t*.2)-push)*.4; float e=(p.y-y)/tall; return behind*exp(-e*e)*smoothstep(.32,.78,n); }
    void main(){ vec2 q=vec2(v.x,1.-v.y), px=q*uRes; vec2 p=cover(q,uRes,uSize,vec2(uWide>.5?.5:.30,.35)); if(uWide>.5) p=(p-vec2(1.,.62))/1.17+vec2(1.,.62); float far=textureLod(uFar,p,0.).r; p+=uLook*.009*(far-.3); vec2 vel=texture(uVel,v).xy; float clear=min(texture(uDye,v).r,1.); float tr=textureLod(uTree,p,2.).r;
      p+=((vec2(n3(p*1.1+uT*.03),n3(p*.9+9.-uT*.03))-.5)*.006+(texture(uNoise,p*3.4+uT*.05).gb-.5)*.0015+vel*vec2(-.003,.004))*tr*smoothstep(.95,.5,p.y);
      vec3 c=lin(texture(uPic,p).rgb)*vec3(1.30,1.06,.74)*1.30; float tree=texture(uTree,p).r; far=max(far,tree*.2); vec3 lit=vec3(1.16,.93,.62); float sun=length((q-uSunAt)*vec2(uRes.x/uRes.y,1.)); c+=vec3(1.,.70,.34)*(exp(-sun*2.1)*.55+exp(-sun*7.)*.8)*(1.-tree*.72); vec2 pu=vel*vec2(.07,-.07); float t=uT*.012;
      c=mix(c,lit,.07); c=mix(c,lit,bank(p,far,.1,.58,.2,vec2(.5,1.4),t,pu)*.7*(1.-clear*.5)); c=mix(c,lit,bank(p,far,.4,.74,.18,vec2(.7,1.9),-t*1.5+.3,pu*1.7)*.7*(1.-clear)); c=mix(c,lit*1.02,bank(p,far,1.3,.97,.24,vec2(.4,1.2),t*2.2+.5,pu*2.6)*.85*(1.-clear));
      float nn=(n3(px/uRes.y*.6)-.5)*.2; c=mix(c,lit*.98,uWide>.5?.42*smoothstep(.38,.62,q.x+nn):.74*smoothstep(.30,.56,(px.y-uEdge.x)/uRes.y+nn)); c=srgb(film(c*.98)); c=meet(c,px,uRes.y*.40,1.); o=vec4(c+grainy(),1.); }`);
    let t;
    return {
      load: () => Promise.all([G.picture('mist'), G.picture('mist-tree', true), G.picture('mist-far', true)]).then((x) => { t = x; }),
      draw(c) { G.pass(P, null, { ...common(c), uPic: t[0], uTree: t[1], uFar: t[2], uSize: [t[0].w, t[0].h], uSunAt: c.wide ? [.30, .30] : [.42, .22], uWide: c.wide ? 1 : 0 }); },
    };
  };
})();

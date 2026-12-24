/* shaders.js: light, mist, powder and moving air. All of it is computed live from RISPL's photos and the drawings in its logo. */
(() => {
  'use strict';
  const NOISE = `
  uniform sampler2D uNoise;
  float n3(vec2 p){ return dot(texture(uNoise,p).rgb,vec3(.55,.3,.15)); }
  float hash(vec2 p){ vec3 q=fract(vec3(p.xyx)*.1031); q+=dot(q,q.yzx+33.33); return fract((q.x+q.y)*q.z); }
  `;
  /* The same two rules decide when a spot lets go of its dust and when the dust has landed; the grains and the surface both use them */
  const WHEN = `
  float burnAt(vec2 q, vec2 sun, float asp){ vec2 d=(q-sun)*vec2(asp,1.); return clamp((length(d)/length(vec2(asp,1.))*1.05+(n3(q*vec2(asp,1.)*.55)-.5)*.5),0.,1.); }
  float leaveAt(vec2 q){ return clamp(q.x*.72+(1.-q.y)*.12+(n3(q*1.7)-.5)*.55+.08,0.,1.); }
  float landAt(vec2 q){ return clamp(.5+(n3(q*2.3+.37)-.5)*1.5+(hash(floor(q*700.))-.5)*.07,0.,1.); }
  `;
  /* The light of the day. The page is one long sky: every section has its hour, and the light moves from one to the next.
     uSky = colour and how strong the tree shadows are; uAt = where on the screen that light stands */
  const SKY = `
  uniform vec4 uSky[8]; uniform float uAt[8]; uniform float uPage,uHour; uniform sampler2D uLeaf;
  vec4 skyAt(float y){ vec4 c=uSky[0]; for(int i=1;i<8;i++) c=mix(c,uSky[i],smoothstep(uAt[i-1],uAt[i],y)); return c; }
  /* tree shadows: two sets of crowns, each fading in and out as the page moves, so no seam and no mirror is ever seen */
  float leaves(vec2 px, vec2 res, float u, float t){ float s=0., y=(px.y+uPage*.42)/res.y/.92; vec2 w=vec2(n3(vec2(t*.02,.3))-.5,n3(vec2(.7,t*.017))-.5)*.03+(n3(px/res.y*.5+t*.02)-.5)*.010;
    for(int k=0;k<2;k++){ float a=y+float(k)*.5, f=fract(a), h=fract(sin((floor(a)*2.+float(k))*12.9898)*437.585), g=sin(3.14159*f); float z=min(.36,.62*res.y/res.x), x=px.x/res.y*z, all=res.x/res.y*z; vec2 p=vec2((h>.5?x:all-x)+.02+fract(h*7.)*(.70-all)+uHour*.03,.45+f*.43)+w; s+=g*g*(textureLod(uLeaf,p,1.2).r*.6+textureLod(uLeaf,p+vec2(.008,.005),2.6).r*.4); }
    return s; }
  vec3 ground(vec2 px, vec2 res, float t){ vec4 s=skyAt(px.y); float u=min(res.x,res.y*1.9);
    float fib=n3(px*.0011)*.5+texture(uNoise,px*vec2(.0021,.0105)).b*.5, fine=texelFetch(uNoise,ivec2(mod(px,512.)),0).a; vec3 c=s.rgb*(1.-((fib-.5)*.035+(fine-.5)*.014)*smoothstep(.05,.6,s.g));
    if(s.w>.004){ float leaf=leaves(px,res,u,t); c*=mix(vec3(1.),vec3(.905,.845,.755),leaf*s.w); c+=vec3(.012,.006,-.008)*(1.-leaf)*s.w; }
    return c; }`;
  const FILM = `/* behind words, only what is too bright for reading is brought down, with no visible box */
  vec3 calm(vec3 c, vec2 p, vec4 b, float soft, float most){ vec2 d=max(b.xy-p,p-b.zw); float w=1.-smoothstep(0.,soft,length(max(d,0.))); float l=max(dot(c,vec3(.2126,.7152,.0722)),1e-4); float k=mix(1.,most*(1.-exp(-l/most))/l,w); /* a yellow sky goes amber in the shade, not olive */ return c*k*mix(vec3(1.),vec3(1.22,.74,.62),smoothstep(0.,.62,1.-k)*smoothstep(.35,.75,1.-min(c.r,min(c.g,c.b))/max(max(c.r,max(c.g,c.b)),1e-4)))*mix(vec3(1.),vec3(1.42,.92,.46),smoothstep(0.,.6,1.-k)*min(c.r,min(c.g,c.b))/max(max(c.r,max(c.g,c.b)),1e-4)); }
  vec3 film(vec3 x){ return clamp((x*(2.51*x+.03))/(x*(2.43*x+.59)+.14),0.,1.); }
  vec3 lin(vec3 c){ return c*c*(c*.305+.695)+.0125*c*(1.-c); } vec3 srgb(vec3 c){ return pow(max(c,0.),vec3(1./2.2)); }`;

  /* a tile of soft noise in four sizes; alpha = white noise */
  const noise = `
  float h(vec2 p, float per){ p=mod(p,per); vec3 q=fract(vec3(p.xyx+per*.37)*.1031); q+=dot(q,q.yzx+33.33); return fract((q.x+q.y)*q.z); }
  float vn(vec2 p, float per){ vec2 i=floor(p),f=fract(p); f=f*f*f*(f*(f*6.-15.)+10.); return mix(mix(h(i,per),h(i+vec2(1,0),per),f.x),mix(h(i+vec2(0,1),per),h(i+vec2(1),per),f.x),f.y); }
  void main(){ vec4 c=vec4(0.); float a=.5,s=0.; for(int k=0;k<3;k++){ float m=exp2(float(k)); c.r+=a*vn(v*4.*m,4.*m); c.g+=a*vn(v*11.*m+3.,11.*m); c.b+=a*vn(v*27.*m+7.,27.*m); s+=a; a*=.5; }
    o=vec4((c.rgb/s-.5)*1.5+.5,h(floor(v*512.),512.)); }`;

  /* smooth eddies: which way the wind turns at every spot */
  const soft = `
  float h(vec2 p, float per){ p=mod(p,per); vec3 q=fract(vec3(p.xyx+1.7)*.1031); q+=dot(q,q.yzx+33.33); return fract((q.x+q.y)*q.z); }
  float vn(vec2 p, float per){ vec2 i=floor(p),f=fract(p); f=f*f*f*(f*(f*6.-15.)+10.); return mix(mix(h(i,per),h(i+vec2(1,0),per),f.x),mix(h(i+vec2(0,1),per),h(i+vec2(1),per),f.x),f.y); }
  float s(vec2 p){ return vn(p*5.,5.)*.62+vn(mat2(1.,1.,-1.,1.)*p*5.+2.5,10.)*.38; }
  void main(){ float e=.004; o=vec4(s(v+vec2(0.,e))-s(v-vec2(0.,e)),s(v-vec2(e,0.))-s(v+vec2(e,0.)),0.,0.)/(2.*e); }`;

  /* mound = the drawing, and how high the powder is heaped inside it */
  const blur = `uniform sampler2D uA; uniform vec2 dir;
  void main(){ float c=0.,w=0.; for(int i=-9;i<=9;i++){ float k=exp(-float(i*i)/30.); c+=texture(uA,v+dir*float(i)).r*k; w+=k; } o=vec4(c/w); }`;
  const join = `uniform sampler2D uA,uB; void main(){ o=vec4(texture(uA,v).r,texture(uB,v).r,0.,1.); }`;

  const glare = `uniform sampler2D uTree; uniform vec4 uView; uniform vec2 uSun; uniform float uPa;
  void main(){ vec2 p=mix(uView.xy,uView.zw,vec2(v.x,1.-v.y)); float d=length((p-uSun)*vec2(1.,1./uPa)); float m=textureLod(uTree,p,1.).r; float g=(1.-m)*smoothstep(.845,.81,p.y); o=vec4(g*g*(exp(-d*10.)*.8+smoothstep(.026,.016,d)*6.5)); }`;
  const rays = `uniform sampler2D uA; uniform vec2 uAt; uniform float uReach;
  void main(){ vec2 s=(uAt-v)*uReach/12.; vec2 p=v; float a=0.,w=1.,t=0.; for(int i=0;i<12;i++){ a+=textureLod(uA,p,0.).r*w; t+=w; p+=s; w*=.9; } o=vec4(a/t); }`;

  const dawn = NOISE + FILM + `
  uniform sampler2D uPic,uTree,uFar,uRays,uTitle,uVel,uDye,uFilm; uniform vec4 uView,uFilmFit; uniform vec2 uSun,uLook; uniform float uT,uPa,uRise,uMix,uTitleOn,uAsp,uFilmOn,uShade; uniform vec4 uRead,uReadT;
  float bank(vec2 p,float far,float z,float y,float tall,vec2 f,float t,vec2 push){
    float behind=smoothstep(z+.05,z-.05,far); float n=n3(p*f+vec2(t,t*.13)-push); float n2=n3(p*f*2.3+vec2(t*1.7,-t*.2)-push*1.6);
    float e=(p.y-y)/tall; return behind*exp(-e*e)*smoothstep(.34,.8,n*.65+n2*.4); }
  void main(){
    vec2 q=vec2(v.x,1.-v.y); vec2 p=mix(uView.xy,uView.zw,q);
    vec2 vel=texture(uVel,v).xy; float clear=min(texture(uDye,v).r,1.);
    vec2 look=uLook*.011; float far=textureLod(uFar,p,0.).r; far=textureLod(uFar,p+look*(far-.3),0.).r; p+=look*(far-.3);
    float tree0=textureLod(uTree,p,2.).r;
    vec2 sway=vec2(n3(p*vec2(1.1,.7)+uT*.035)-.5, n3(p*.9+9.-uT*.03)-.5)*.0065*smoothstep(.93,.58,p.y)*tree0;
    sway+=(texture(uNoise,p*3.4+uT*.06).gb-.5)*.0016*tree0*smoothstep(.92,.64,p.y)+vel*vec2(1./uAsp,-1.)*.004*tree0;
    p+=sway;
    vec3 pic=lin(texture(uPic,p).rgb); float tree=texture(uTree,p).r; far=max(far,tree*.12);
    float L=dot(pic,vec3(.3,.59,.11)); vec2 sd=(p-uSun)*vec2(1.,1./uPa); float d=length(sd);
    float r=uRise; float near=exp(-d*4.2), wide=exp(-d*1.7);
    vec3 night=L*vec3(.085,.075,.105)+vec3(.004,.0035,.006);
    vec3 day=pic*pic*vec3(1.5,1.02,.62)*(.28+.9*wide+1.1*near)+pic*vec3(.10,.062,.034);
    vec3 c=mix(night,day,r);
    /* a sun behind the branches, not in front of them */
    float gap=(1.-tree)*smoothstep(.845,.805,p.y); float disc=smoothstep(.0192,.0168,d); vec3 gold=mix(vec3(1.,.36,.08),vec3(1.,.72,.36),r);
    float up=smoothstep(.885,.79,uSun.y);
    c+=gold*gap*(disc*7.+exp(-d*34.)*.85*(.4+.6*r)+exp(-d*8.)*.10*r)*up;
    c+=gold*tree*exp(-d*20.)*.22*up;                               /* light wrapping round the leaves */
    float ray=texture(uRays,v).r; c+=vec3(1.,.47,.13)*pow(ray,1.25)*(.30+.22*r)*up*(1.-disc*gap);
    /* four banks of mist, each behind or in front of real trees */
    vec2 pu=vel*vec2(.06,-.06); float t=uT*.011; vec3 lit=mix(vec3(.05,.046,.06),mix(vec3(.2,.105,.048),vec3(.95,.5,.2),near*.8+wide*.3),r*.92+.06)*(1.+ray*.7);
    float m1=bank(p,far,.07,.83,.085,vec2(.5,1.9),t,pu), m2=bank(p,far,.3,.885,.07,vec2(.7,2.1),-t*1.4+.3,pu*1.6);
    c=mix(c,lit,m1*.62*(1.-clear*.5)); c=mix(c,lit*.95,m2*.6*(1.-clear*.8));
    /* the title stands behind the near branches and in front of the far trees */
    vec2 tq=q-uLook*vec2(.002,-.002); float ink=texture(uTitle,tq).r*uTitleOn; float halo=textureLod(uTitle,tq,5.).r*uTitleOn;
    float front=tree*smoothstep(.3,.5,far);
    c*=1.-.42*min(halo*1.6,1.)*(1.-ink); c*=1.-uShade*smoothstep(.62,.05,q.x)*smoothstep(.1,.5,q.y)*.5;
    vec3 cream=mix(vec3(.62,.56,.5),vec3(1.5,1.32,1.02),smoothstep(.12,.8,r))*(1.+near*.5+ray*.35); c=mix(c,cream,ink*(1.-front*.40));
    float m3=bank(p,far,.75,.935,.075,vec2(.55,2.2),t*2.1+.6,pu*2.4), m4=bank(p,far,1.3,1.0,.09,vec2(.42,1.4),-t*2.6+.1,pu*3.);
    c=mix(c,lit*.8,m3*.55*(1.-clear)); c=mix(c,lit*.55,m4*.62*(1.-clear));
    c=film(c*1.04);
    /* the mist closes over the sunrise and opens on the film */
    if(uMix>.001){ vec2 fq=(q-.5)*uFilmFit.xy*.95+.5; float n=n3(p*vec2(.8,1.1)+uT*.01)+(1.-q.y)*.12; n+=(1.-smoothstep(0.,.9,d*1.2))*-.12; float k=smoothstep(-.075,.075,uMix*1.34-.17-n); vec2 push=(vec2(n3(p*1.3+3.),n3(p*1.3+6.))-.5)*.05*(1.-k);
      vec3 f=texture(uFilm,fq+push+vel*vec2(-.012,.012)).rgb; f=lin(f); f*=f*.35+.75; f*=1.-(.22+.5*smoothstep(.8,.05,q.x)*uShade); f*=1.-.35*min(halo*1.4,1.); f=mix(f,vec3(1.1),ink*.97); f=film(f*1.2);
      float seam=k*(1.-k)*4.; c=mix(c,f,k*uFilmOn); c+=vec3(1.,.74,.45)*seam*.16*uFilmOn; }
    { vec2 m=vec2(uAsp,1.), y=q; vec4 b=uRead*m.xyxy; if(uAsp<1.) b.y+=.05; vec3 low=calm(calm(c,y*m,vec4(-1.,-1.,9.,uReadT.w-.05),.24,.22),y*m,b,uAsp>1.?.2:.11,uAsp>1.?.135:.080); c=mix(low,c,min(ink*1.4,1.)*(1.-front*.40*(1.-uMix))); }
    vec2 vg=q-.5; c*=1.-dot(vg,vg)*.5; c*=mix(.82,1.,smoothstep(0.,.2,q.y));
    o=vec4(srgb(c)+(hash(gl_FragCoord.xy+fract(uT)*61.)-.5)*.022,1.); }`;

  const POWDER = `
  /* sandalwood powder on paper, lit low from the left. f: r = drawing, g = heap */
  vec4 powder(sampler2D f, vec4 box, vec2 px, float part, float grain, float fine, float dens){
    float lod=clamp(log2(float(textureSize(f,0).x)/max(box.z*dens,1.)),0.,4.);
    vec2 q=(px-box.xy)/box.zw; if(any(lessThan(q,vec2(-.02)))||any(greaterThan(q,vec2(1.02)))) return vec4(0.);
    vec2 e=1.6/box.zw; vec2 c=textureLod(f,q,lod).rg; float m=c.r*.72+c.g*.28;
    float rag=(fine-.5)*.62+(grain-.5)*.34; float on=smoothstep(.44,.58,m+rag*(1.-c.g*.8))*part;
    on=max(on,step(.9935,fine)*smoothstep(.02,.4,textureLod(f,q,4.2).r)*part*.85);
    if(on<.003) return vec4(0.);
    float hx=textureLod(f,q+vec2(e.x,0.),lod).g-textureLod(f,q-vec2(e.x,0.),lod).g, hy=textureLod(f,q+vec2(0.,e.y),lod).g-textureLod(f,q-vec2(0.,e.y),lod).g;
    vec2 a=px*.0072; float lump=n3(a), lx=n3(a+vec2(.009,0.)), ly=n3(a+vec2(0.,.009));
    vec3 n=normalize(vec3(-vec2(hx,hy)*5.2-vec2(lx-lump,ly-lump)*2.4-(vec2(fine,fract(fine*37.))-.5)*1.15,1.));
    float l=max(dot(n,normalize(vec3(-.6,-.62,.78))),0.);
    vec3 col=mix(vec3(.50,.315,.135),vec3(.815,.605,.335),smoothstep(.18,.74,l)); col=mix(col,vec3(.965,.865,.665),smoothstep(.72,1.,l)*.9);
    col*=.965+.07*grain; col+=vec3(1.,.82,.5)*step(.9965,fine)*.35;
    return vec4(col,on); }
  float shade(sampler2D f, vec4 box, vec2 px){ vec2 q=(px-vec2(7.,9.)-box.xy)/box.zw; vec2 g=smoothstep(vec2(-.06),vec2(.04),q)*smoothstep(vec2(1.06),vec2(.96),q); return textureLod(f,q,3.6).r*g.x*g.y; }
  `;

  const ground = NOISE + SKY + `
  uniform vec2 uRes; uniform float uT; void main(){ vec2 px=vec2(v.x,1.-v.y)*uRes; o=vec4(ground(px,uRes,uT)+(hash(gl_FragCoord.xy+fract(uT)*61.)-.5)*.012,1.); }`;

  const paper = NOISE + WHEN + POWDER + SKY + FILM + `
  uniform sampler2D uScene,uFa,uFb,uDye,uSa,uSb; uniform vec4 uBa,uBb,uCard,uSize; uniform vec2 uRes,uSunQ,uLook; uniform float uF,uT,uPicOn,uPx,uCardOn,uCardMix;
  vec2 cover(vec2 q, vec2 box, vec2 pic, vec2 at){ float a=box.x/box.y,b=pic.x/pic.y; vec2 s=a>b?vec2(1.,b/a):vec2(a/b,1.); return q*s+(1.-s)*at; }
  void main(){
    vec2 px=vec2(v.x,1.-v.y)*uRes, q=px/uRes; float asp=uRes.x/uRes.y;
    vec4 dy=texture(uDye,v); px-=dy.ba*vec2(1.,-1.)*uRes.y*.05;
    float fine=texelFetch(uNoise,ivec2(mod(gl_FragCoord.xy/uPx*1.,512.)),0).a, grain=texture(uNoise,px/310.).b;
    vec3 c=ground(px,uRes,uT);
    /* the photo lies on the paper as a print; the drawing is poured over its corner */
    if(uCardOn>.001){ vec2 k=(px-uCard.xy)/uCard.zw, d=abs(px-uCard.xy-uCard.zw*.5)-uCard.zw*.5, e=abs(px-uCard.xy-uCard.zw*.5-vec2(12.,30.))-uCard.zw*.5+vec2(10.,12.); float out_=length(max(e,0.))+min(max(e.x,e.y),0.); c*=1.-vec3(.30,.38,.46)*(1.-smoothstep(-26.,40.,out_))*.62*uCardOn;
      float inside=step(max(d.x,d.y),0.); if(inside>0.){ vec2 z=(k-.5)/1.07+.5+uLook*vec2(-.008,.006); vec2 ga=vec2(1.)/uCard.zw; vec3 a=textureGrad(uSa,cover(z,uCard.zw,uSize.xy,vec2(.5)),vec2(ga.x,0.),vec2(0.,ga.y)).rgb, b=textureGrad(uSb,cover(z,uCard.zw,uSize.zw,vec2(.5)),vec2(ga.x,0.),vec2(0.,ga.y)).rgb;
        float n=n3(k*vec2(.55,.7)+.2)*.8+fine*.06; float m=smoothstep(-.06,.06,uCardMix*1.24-.12-n); float seam=smoothstep(.15,0.,abs(uCardMix*1.24-.12-n))*step(.001,uCardMix)*step(uCardMix,.999); vec3 s=mix(a,b,m); s=mix(s,mix(vec3(.72,.5,.25),vec3(.97,.85,.62),fine),seam*.8); c=mix(c,s,uCardOn); } }
    float gone=uF>=0.?1.-smoothstep(-.015,.02,uF-leaveAt((px-uBa.xy)/uBa.zw)*.45):1.; if(uPicOn>.5) gone=0.;
    float come=smoothstep(-.02,.03,uF-(.56+.4*landAt((px-uBb.xy)/uBb.zw)));
    float sa=gone>0.?shade(uFa,uBa,px)*(1.-smoothstep(.1,.45,uF)):0., sb=shade(uFb,uBb,px)*smoothstep(.6,.98,uF)*mix(.3,1.,come);
    c*=1.-vec3(.3,.36,.44)*min(sa+sb,1.)*.75;
    vec4 a=gone>0.?powder(uFa,uBa,px,gone,grain,fine,uPx):vec4(0.), b=come>0.?powder(uFb,uBb,px,come,grain,fine,uPx):vec4(0.);
    c=mix(c,a.rgb,a.a); c=mix(c,b.rgb,b.a);
    if(uPicOn>.5){ float at=burnAt(q,uSunQ,asp)*.45; float e0=at-uF, e=e0+(fine-.5)*.026+(grain-.5)*.02; vec3 s=texture(uScene,v).rgb; float edge=smoothstep(0.,.02,uF);
      /* loose powder hanging in the light behind the edge */
      vec2 w=px/uRes.y; vec2 wp=vec2(n3(w*.5+uT*.012+uF*.5),n3(w*.5+7.3-uT*.01-uF*.4))-.5; float veil=smoothstep(.36,.78,n3(w*vec2(.62,.8)+wp*.9+uF*.55)*.7+n3(w*1.9+wp*1.6-uF*.8)*.36);
      float reach=exp(min(e0,0.)*9.)*(1.-smoothstep(.45,.9,uF)); vec3 dust=mix(vec3(.80,.585,.325),vec3(.985,.86,.62),veil); c=mix(c,dust,clamp(veil*reach*1.1+exp(min(e0,0.)*42.)*.55,0.,.94)*edge);
      vec3 pow1=mix(vec3(.70,.47,.22),vec3(1.,.87,.6),fine); s=mix(s,pow1*(.55+.75*dot(s,vec3(.3,.6,.1))),smoothstep(.075,.0,e)*edge*.92); s+=vec3(1.,.78,.42)*exp(-max(e0,0.)*16.)*.16*edge;
      float keep=smoothstep(-.003,.003,e); if(uF<.0005) keep=1.; c=mix(c,s,keep); }
    o=vec4(c,1.); }`;

  /* every grain: where it starts, the wind that takes it, where it comes to rest. No state is stored, so scrolling back runs it backwards */
  const dustV = `#version 300 es
  precision highp float; precision highp int; precision highp sampler2D; precision highp sampler2DArray;
  uniform sampler2DArray uPts; uniform sampler2D uScene,uVel,uSoft; ` + NOISE + WHEN + `
  uniform vec4 uBa,uBb; uniform vec2 uRes,uSunQ; uniform float uF,uT,uPicOn,uPx,uGust; uniform int uA,uB; uniform vec2 uGrid;
  out vec4 col; out float soft;
  uvec3 pcg(uvec3 x){ x=x*1664525u+1013904223u; x.x+=x.y*x.z; x.y+=x.z*x.x; x.z+=x.x*x.y; x^=x>>16u; x.x+=x.y*x.z; x.y+=x.z*x.x; x.z+=x.x*x.y; return x; }
  void main(){
    int W=textureSize(uPts,0).x; ivec2 at=ivec2(gl_VertexID%W,gl_VertexID/W); vec3 r=vec3(pcg(uvec3(gl_VertexID,7,19)))/4294967295.;
    float asp=uRes.x/uRes.y; vec2 home,q; float lag; vec3 c0;
    if(uPicOn>.5){ q=(vec2(gl_VertexID%int(uGrid.x),gl_VertexID/int(uGrid.x))+r.xy)/uGrid; home=q*uRes; lag=burnAt(q,uSunQ,asp); c0=textureLod(uScene,vec2(q.x,1.-q.y),0.).rgb*1.12+.03; }
    else { q=texelFetch(uPts,ivec3(at,uA),0).xy; home=uBa.xy+q*uBa.zw; lag=leaveAt(q); c0=mix(vec3(.55,.32,.11),vec3(.86,.62,.3),r.y); }
    vec2 g=texelFetch(uPts,ivec3(at,uB),0).xy; vec2 goal=uBb.xy+g*uBb.zw;
    float s=lag*.45, land=.56+.4*landAt(g); float t=clamp((uF-s)/max(land-s,.05),0.,1.);
    float e=t*t*(3.-2.*t); e=mix(e,1.-pow(1.-t,2.2),.45); float air=sin(3.14159*t); float big=step(.985,r.z);
    vec2 p=mix(home,goal,e);
    vec2 mid=uBb.xy+uBb.zw*.5, rel=p-mid; float spin=air*(1.25+.06*r.x)*uGust*(1.1-.5*smoothstep(.1,.9,length(rel)/uRes.y)); rel=mat2(cos(spin),-sin(spin),sin(spin),cos(spin))*rel; p=mid+rel;
    vec2 w=p/uRes.y; float tt=uT*.022+uF*.55; float amp=air*uGust;
    mat2 turn=mat2(1.,0.,0.,1.); const mat2 R=mat2(.737,.676,-.676,.737);
    for(int i=0;i<4;i++){ float k=.26*exp2(float(i)*.9); turn=R*turn; w+=transpose(turn)*textureLod(uSoft,turn*w*k+tt*(1.+float(i)*.35)+float(i)*.37,0.).xy*amp*(.085/(1.+float(i)*.42)); }
    p=w*uRes.y; p+=(r.xy-.5)*air*uRes.y*.012*(1.+big*9.); p.y-=air*uRes.y*.03*r.z;
    vec2 vel=texture(uVel,vec2(p.x/uRes.x,1.-p.y/uRes.y)).xy; p+=vel*vec2(1.,-1.)*uRes.y*.16*air;
    float flash=pow(.5+.5*sin(uT*(1.5+4.*r.x)+r.y*40.),12.);
    float alpha=smoothstep(0.,.03,t)*(1.-smoothstep(.95,1.,t)); if(uF<.0005||uF>.9995) alpha=0.;
    float size=mix(1.1,2.3,r.z*r.z)*(1.+air*.5); if(big>.5) size=mix(5.,15.,r.x)*air+1.; alpha*=big>.5?.2:mix(.72,1.,r.y);
    vec3 gold=mix(vec3(.60,.35,.12),vec3(.93,.70,.36),r.x*.6+flash*.6); col=vec4(mix(c0,gold,smoothstep(.04,.42,t))+flash*vec3(.28,.2,.08)*air,alpha); soft=big;
    if(alpha<.004){ gl_Position=vec4(9.); gl_PointSize=0.; return; }
    gl_Position=vec4(p.x/uRes.x*2.-1.,1.-p.y/uRes.y*2.,0.,1.); gl_PointSize=max(size*uPx,1.); }`;
  const dustF = `#version 300 es
  precision highp float; in vec4 col; in float soft; out vec4 o;
  void main(){ float d=length(gl_PointCoord-.5)*2.; float a=col.a*(soft>.5?smoothstep(1.,.2,d):smoothstep(1.05,.55,d)); o=vec4(col.rgb*a,a); }`;

  const AIR = `uniform sampler2D uA,uB,uV,uDye; uniform vec2 px,at,wind; uniform vec4 c; uniform float r,asp,dt,k,buoy;
  `;
  const air = {
    splat: AIR + `void main(){ vec2 d=(v-at)*vec2(asp,1.); o=texture(uA,v)+c*exp(-dot(d,d)/(r*r)); }`,
    curl: AIR + `float w(vec2 q){ return (texture(uA,q+vec2(px.x,0.)).y-texture(uA,q-vec2(px.x,0.)).y)-(texture(uA,q+vec2(0.,px.y)).x-texture(uA,q-vec2(0.,px.y)).x); }
      void main(){ float C=w(v); vec2 g=vec2(abs(w(v+vec2(0.,px.y)))-abs(w(v-vec2(0.,px.y))),abs(w(v-vec2(px.x,0.)))-abs(w(v+vec2(px.x,0.)))); g/=length(g)+1e-4; vec2 u=texture(uA,v).xy+g*C*k*dt+wind*dt; u.y+=buoy*texture(uDye,v).g*dt; o=vec4(clamp(u,-3.,3.),0.,1.); }`,
    div: AIR + `void main(){ float l=texture(uA,v-vec2(px.x,0.)).x,R=texture(uA,v+vec2(px.x,0.)).x,b=texture(uA,v-vec2(0.,px.y)).y,t=texture(uA,v+vec2(0.,px.y)).y; vec2 u=texture(uA,v).xy; if(v.x<px.x)l=-u.x; if(v.x>1.-px.x)R=-u.x; if(v.y<px.y)b=-u.y; if(v.y>1.-px.y)t=-u.y; o=vec4(.5*(R-l+t-b)); }`,
    fade: AIR + `void main(){ o=texture(uA,v)*k; }`,
    prs: AIR + `void main(){ o=vec4((texture(uA,v-vec2(px.x,0.)).x+texture(uA,v+vec2(px.x,0.)).x+texture(uA,v-vec2(0.,px.y)).x+texture(uA,v+vec2(0.,px.y)).x-texture(uB,v).x)*.25); }`,
    grad: AIR + `void main(){ vec2 g=vec2(texture(uB,v+vec2(px.x,0.)).x-texture(uB,v-vec2(px.x,0.)).x,texture(uB,v+vec2(0.,px.y)).x-texture(uB,v-vec2(0.,px.y)).x); o=vec4(texture(uA,v).xy-g*.5,0.,1.); }`,
    move: AIR + `void main(){ o=texture(uA,v-dt*texture(uV,v).xy/vec2(asp,1.))*k; }`,
  };

  window.FL.glsl = { NOISE, FILM, SKY, ground, noise, soft, blur, join, glare, rays, dawn, paper, dustV, dustF, air };
})();

/* Ten loading animations. Each is a small drawing program for the graphics chip: t = seconds, output = colour + how much of the page shows through. */
window.HEAD = `#version 300 es
precision highp float; precision highp sampler2D;
uniform float t,s; uniform vec2 R; uniform vec3 HP; uniform sampler2D L,W; out vec4 O;
const float TAU=6.2831853;
const vec3 PAPER=vec3(.965,.902,.859),MAD=vec3(.498,.102,.133),IND=vec3(.122,.165,.333),INK=vec3(.204,.063,.059);
float h1(vec2 p){p=fract(p*vec2(123.34,345.45));p+=dot(p,p+34.345);return fract(p.x*p.y);}
float h3(vec3 p){p=fract(p*.3183099+.1);p*=17.;return fract(p.x*p.y*p.z*(p.x+p.y+p.z));}
float n2(vec2 p){vec2 i=floor(p),f=fract(p);f=f*f*f*(f*(f*6.-15.)+10.);return mix(mix(h1(i),h1(i+vec2(1,0)),f.x),mix(h1(i+vec2(0,1)),h1(i+vec2(1,1)),f.x),f.y);}
float n3(vec3 p){vec3 i=floor(p),f=fract(p);f=f*f*(3.-2.*f);return mix(mix(mix(h3(i),h3(i+vec3(1,0,0)),f.x),mix(h3(i+vec3(0,1,0)),h3(i+vec3(1,1,0)),f.x),f.y),mix(mix(h3(i+vec3(0,0,1)),h3(i+vec3(1,0,1)),f.x),mix(h3(i+vec3(0,1,1)),h3(i+vec3(1,1,1)),f.x),f.y),f.z);}
mat2 rot(float a){float c=cos(a),s=sin(a);return mat2(c,s,-s,c);}
float fbm(vec2 p){float v=0.,a=.5;for(int i=0;i<5;i++){v+=a*n2(p);p=rot(.6)*p*2.03+7.1;a*=.5;}return v;}
float ss(float a,float b,float x){return clamp((x-a)/(b-a),0.,1.)*clamp((x-a)/(b-a),0.,1.)*(3.-2.*clamp((x-a)/(b-a),0.,1.));}
float ease(float x){x=clamp(x,0.,1.);return x<.5?4.*x*x*x:1.-pow(-2.*x+2.,3.)/2.;}
float out3(float x){x=clamp(x,0.,1.);return 1.-pow(1.-x,3.);}
float ED(vec2 p){float d=(textureLod(L,p*.5+.5,0.).r-.5)*.24;return min(d,1.-length(p));}
float EL(vec2 p,float b){float d=(textureLod(L,p*.5+.5,max(0.,log2(b*300.))).r-.5)*.24;return min(d,1.-length(p));}
float M(vec2 p){float w=.8/s;return ss(-w,w,ED(p));}
float gr(){return (h1(gl_FragCoord.xy+floor(t*24.))-.5);}
vec2 PP(){return (gl_FragCoord.xy-.5*R)/s;}
float ML(vec2 p,float k){float z=mix(1.,HP.z,k);vec2 q=(p-HP.xy*k)/z;float w=.8/(s*z);return ss(-w,w,ED(q));}
void put(vec3 c,float a){O=vec4(clamp(c,0.,1.)*a,a);}
`;
window.SCENES = [
{ name: 'Sandalwood paste', say: 'A stick is rubbed round and round on a wet stone, the way chandan is made every morning. The paste spreads until it becomes the page.', d: 3.55, go: 3.48, land: true, frag: `
float N,phi;
float H(vec2 p){
  vec2 q=p-.05*vec2(sin(t*9.),cos(t*9.))*(1.-ss(1.6,2.2,t));
  float r=length(q),a=atan(q.y,q.x)/TAU; vec2 cs=q/max(r,1e-3);
  float rag=(n3(vec3(r*30.,cs*2.6))-.5)*.16+(fbm(q*4.)-.5)*.16;
  const float c=.36,w=.34; float f0=a+max(ceil((r+rag-w)/c-a),ceil(-a));
  float rc=.36*(f0-a)+.36*a; float d=max(phi-f0-.05*fbm(q*9.),r<.5?phi-(r+rag*.7)*2.4:-9.); if(d<0.)return 0.;
  float st=n3(vec3(r*46.,cs*1.7))*.6+n3(vec3(r*120.,cs*4.))*.4;
  float th=mix(.12+.75*st,.78+.2*st,ss(.5,1.7,d))*ss(0.,.03,d);
  th+=.55*exp(-d*9.);
  float e=ED(p); th*=1.-ss(-.004,.006,e);
  th+=.22*exp(-pow((e+.011)*130.,2.))*ss(0.,.3,d);
  return th;}
void main(){vec2 p=PP(); N=length(R)/(2.*s)/.36+2.; phi=N*pow(clamp(t/2.15,0.,1.),1.55)-.02;
  float e=2./s,h=H(p),hx=H(p+vec2(e,0)),hy=H(p+vec2(0,e)); vec2 g=vec2(hx-h,hy-h);
  float sp=n2(gl_FragCoord.xy*.5)*.5+n2(gl_FragCoord.xy*.17)*.5, big=fbm(p*1.3);
  vec3 stone=mix(vec3(.13,.095,.085),vec3(.235,.175,.15),sp*.55+big*.45);
  stone+=vec3(.16,.12,.10)*pow(max(0.,1.-length(p-vec2(-.9,1.1))*.45),2.)*(.5+.5*sp);
  float k=ss(2.15,2.75,t);
  float lit=dot(g,vec2(-.62,.78));
  vec3 paste=mix(vec3(.86,.70,.54),vec3(.955,.86,.765),ss(.1,.95,h));
  paste+=lit*1.25*(1.-k); paste+=pow(max(0.,lit*2.6),3.)*.25*(1.-k);
  float al=ss(.04,.42,h);
  vec3 col=mix(stone*(1.-.35*ss(0.,.1,h)),paste,al);
  float ld=ease((t-2.6)/.85),ml=ML(p,ld); vec3 fin=mix(PAPER,MAD,ml); col=mix(col,fin,k);
  col+=gr()*.02*(1.-k); put(col,max(1.-ss(2.95,3.45,t),ml));}` },

{ name: 'Incense smoke', say: 'One incense stick. Its smoke drifts up, gathers into the logo, then clears and leaves the page behind.', d: 4, go: 3.0, frag: `
vec2 curl(vec2 p){float e=.04;float a=n2(p),b=n2(p+vec2(e,0)),c=n2(p+vec2(0,e));return vec2(c-a,a-b)/e;}
void main(){vec2 p0=PP(),p=(p0-vec2(0,.14))*1.16; float A=(1.-ease((t-.15)/1.75))+ss(2.35,3.5,t)*.9;
  vec2 q=p; float f=1.1,am=.34; for(int i=0;i<6;i++){q+=curl(q*f+vec2(float(i)*7.,-t*(.55+.12*f)))*am*(A+.018); f*=1.75; am*=.5;}
  q.y+= (1.-ease((t-.15)/1.75))*.55 - ss(2.35,3.5,t)*.5;
  float w=.010+.075*A; float fr=-1.5+3.4*out3((t-.25)/1.6); float d=ss(-w,w,EL(q,.004+.03*A)); d*=mix(1.,.25+1.1*fbm(q*3.+3.),clamp(A*1.4,0.,1.)); d*=ss(fr+.1,fr-.9,p.y)*(.80+.40*fbm(p*vec2(5.,3.)-vec2(0,t*.9)));
  float glow=ss(-.10,.05,EL(q,.03))*.07*ss(1.,2.,t);
  float top=-1.5+2.6*out3(t/1.0), y=p.y+1.42;
  float x=p.x+sin(p.y*3.2-t*4.2)*.10*y*.6+sin(p.y*7.-t*7.)*.035*y+(n2(vec2(p.y*2.,t*1.3))-.5)*.3*ss(.2,1.5,y);
  float wd=.010+.021*y*y; float rb=exp(-pow(x/wd,2.))+.55*exp(-pow((x+.10*y*sin(p.y*4.-t*3.))/(wd*.7),2.));
  rb*=ss(0.,.06,y)*ss(top,top-.5,p.y)*mix(.75,.16,ss(0.,2.,y))*(1.-.75*ss(.9,1.9,t));
  float smoke=clamp(d*.92+glow+rb,0.,1.3);
  vec3 bg=mix(vec3(.055,.07,.165),vec3(.12,.135,.28),exp(-dot(p,p)*.55));
  vec2 em=p-vec2(0,-1.42); float ed=length(em*vec2(1.,.8));
  bg+=vec3(1.,.36,.12)*(.05/(ed*ed*9.+.05))*.35*(.85+.15*sin(t*13.));
  float stick=ss(.010,.006,abs(em.x))*ss(.01,-.01,em.y); bg=mix(bg,vec3(.33,.16,.10),stick);
  vec3 warm=mix(vec3(1.,.80,.68),vec3(.90,.89,.95),ss(-1.2,.5,p.y));
  vec3 col=mix(bg,warm,clamp(smoke,0.,1.)*.95);
  col=mix(col,vec3(1.,.55,.2),ss(.028,.012,length(em*vec2(1.,.55)-vec2(0,.005))));
  col+=gr()*.025;
  float k=(t-2.75)/1.15; float fog=fbm(q*1.15+vec2(0,-t*.5))*.8+fbm(p*2.6-vec2(0,t*.7))*.35+p0.y*.10; float ed2=fog-mix(-.1,1.35,ease(k)*step(0.,k));
  float a=k<=0.?1.:ss(-.06,.22,ed2); col=mix(col,mix(vec3(.97,.91,.87),warm,.4),k<=0.?0.:ss(.5,.05,ed2)*ss(0.,.25,k));
  put(col,a);}` },

{ name: 'A drop of oil', say: 'A drop of sandalwood oil falls on still water. The ripple brings the logo up, then the oil opens like a lens onto the page.', d: 3.5, go: 2.6, frag: `
float ht(vec2 p){float T=max(0.,t-.5),r=length(p),fr=T*1.9; float h=sin(r*24.-T*19.)*exp(-r*.9)*exp(-T*1.05)*ss(fr,fr-.35,r)*ss(0.,.1,T);
  float T2=max(0.,t-2.3); h+=sin(r*20.-T2*22.)*exp(-T2*1.6)*ss(T2*2.6,T2*2.6-.5,r)*step(.001,T2)*.8;
  return h+.10*(n2(p*1.7+t*.35)-.5);}
void main(){vec2 p=PP(); float e=.008,h=ht(p); vec2 g=vec2(ht(p+vec2(e,0))-h,ht(p+vec2(0,e))-h)/e;
  float T=max(0.,t-.5); vec2 q=p+g*.0042; float r=length(p);
  vec3 bg=mix(vec3(.985,.925,.87),vec3(.925,.755,.62),ss(0.,2.6,length(p-vec2(-.8,.9))));
  float sl=dot(g,vec2(-.6,.8)); bg*=1.+sl*.035; bg+=vec3(.10,.08,.06)*pow(max(0.,.5+sl*.06),4.);
  
  float seen=ss(T*1.75,T*1.75-.5,r)*step(.001,T);
  float ee=ED(q),m=ss(-1./s,1./s,ee)*seen;
  vec2 eg=vec2(ED(q+vec2(.006,0))-ee,ED(q+vec2(0,.006))-ee)/.006;
  float bead=ss(0.,.028,ee); vec2 nrm=eg*(1.-bead)+g*.10;
  float sh=dot(nrm,normalize(vec2(-.6,.8)));
  vec3 oil=mix(vec3(.56,.17,.03),vec3(.90,.47,.10),clamp(.45+.55*bead+.35*sh+.3*(fbm(q*2.+t*.3)-.5),0.,1.));
  oil+=vec3(1.,.80,.5)*pow(max(0.,-sh),3.)*.75; oil+=vec3(.35,.2,.05)*pow(max(0.,sh),2.)*.6;
  float sw=ss(-.03,.0,ED(q+vec2(-.012,.016)))*seen*(1.-m); vec3 col=mix(bg,bg*vec3(.72,.55,.46),sw*.75);
  col=mix(col,oil,m);
  col+=vec3(1.,.82,.6)*pow(max(0.,dot(normalize(vec3(-g*.055,1.)),normalize(vec3(-.42,.6,.68)))),38.)*.85;
  float F=clamp(t/.5,0.,1.),dr=mix(.55,.085,F*F),bl=mix(.35,.012,F);
  float dd=length(p)-dr, dm=ss(bl,-bl,dd)*(1.-ss(.5,.62,t))*ss(0.,.12,t);
  vec3 dc=mix(vec3(.52,.16,.02),vec3(.96,.58,.14),ss(-dr,dr,(p.x*.6-p.y*.8)))+vec3(1)*ss(dr*.3,0.,length(p-vec2(-dr*.35,dr*.4)))*.8; col=mix(col,bg*vec3(.74,.58,.5),ss(bl+.12,-.05,length(p-vec2(.07,-.10)*(.4+2.2*(1.-F*F)))-dr)*(1.-ss(.5,.62,t))*.55*ss(0.,.12,t)); col=mix(col,dc,dm);
  col+=gr()*.02;
  float k=ease((t-2.45)/1.0)*step(2.45,t);
  if(k>0.){float mx=length(R)/(2.*s)+.4; float wob=.03*sin(atan(p.y,p.x)*5.+t*6.)*(1.-k); float q2=r+wob-k*mx;
    float rim=ss(-.16*min(1.,k*mx*3.),0.,q2); vec3 rc=mix(vec3(.95,.60,.2),vec3(1.,.95,.8),pow(rim,3.));
    float ra=ss(-.16,0.,q2)*.8*(.4+.6*rim); if(q2>0.)O=vec4(clamp(mix(col,rc,ss(.05,0.,q2)),0.,1.),1.);else O=vec4(rc*ra,ra); return;}
  put(col,1.);}` },

{ name: 'First light', say: 'Sunrise on a terracotta wall. The logo arrives as sunlight through a carved screen, stretched and soft, then sharp. Then the whole wall fills with light.', d: 3.6, go: 2.85, frag: `
float leaf(vec2 p,float b){float l=.30;float u=clamp(p.x/l,0.,1.);float w=.062*sin(u*3.14159)*(1.1-.4*u);float d=max(abs(p.y)-w,max(-p.x,p.x-l));return ss(b,-b,d);}
float branch(vec2 p,float b,float sw){p=rot(sw)*p;p.y+=p.x*p.x*.12;float m=ss(b,-b,max(abs(p.y)-.008,max(-p.x,p.x-1.9)));for(int i=0;i<9;i++){float x=.18+float(i)*.2;float sgn=mod(float(i),2.)*2.-1.;vec2 q=rot(-sgn*(.75+.12*sin(float(i)*2.3))-sw*.8)*(p-vec2(x,0));m=max(m,leaf(q/(1.15-.05*float(i)),b));}return m;}
void main(){vec2 p=PP(); float e=out3(t/1.95); e=mix(e,1.,ss(1.7,2.1,t)); float lo=1.-e;
  vec2 q=p; q-=lo*vec2(-.75,.42); q.x-=lo*(q.y+.8)*.95; q.y*=1.-lo*.42; q*=1.+lo*.12;
  float b=mix(.006,.085,lo)+.012*lo*(q.y+1.); float m=ss(-b,b,EL(q,b*.35));
  float sway=.03*sin(t*1.6)+.10*lo; vec2 hf=.5*R/s;
  float lv=max(branch(rot(2.5)*(p-vec2(hf.x*1.05,hf.y*1.1))/1.75,.045,sway),branch(rot(-.72)*(p-vec2(-hf.x*1.08,hf.y*1.02))/1.6,.06,-sway*1.2));
  lv=max(lv,.8*branch(rot(.75)*(p-vec2(-hf.x*1.1,-hf.y*1.1))/1.5,.08,sway));
  float amb=ss(-1.6,1.4,dot(p,vec2(-.5,.5))+.2+e*.5);
  float pl=fbm(p*34.)*.5+fbm(p*vec2(5.,9.)+3.)*.5; float relief=n2(gl_FragCoord.xy*.45)-.5;
  vec3 shade=mix(vec3(.36,.145,.095),vec3(.60,.275,.18),amb*.65*(.45+.55*e)+.12); vec3 lit=mix(vec3(1.,.55,.30),vec3(1.,.80,.62),e);
  float lum=m*mix(.55,1.,ss(0.,.5,t))*ss(0.,.45,t);
  float bounce=ss(-.10,.06,EL(q,.05))*.06*e;
  float soft=amb*.38*e*(1.-lv*.85);
  vec3 col=shade*(.9+.2*pl)*(1.-lv*.28)+lit*soft*.35; col=mix(col,lit*(.93+.10*pl),lum*(1.-lv*.5)*.96); col+=lit*bounce*(1.-m);
  col*=1.+relief*.07;
  float k=ss(2.35,2.95,t+.28*(1.-length(p-vec2(-1.2,1.1))*.35));
  col=mix(col,col+lit*.9*k*(1.-k)*2.,.6); col=mix(col,PAPER,k);
  col+=gr()*.02*(1.-k); put(col,1.-ss(2.95,3.55,t));}` },

{ name: 'Dyed cloth', say: 'The logo is drawn on plain cloth in wax. Indigo climbs the threads and colours everything but the wax, then the cloth lifts off the page.', d: 3.9, go: 3.0, frag: `
vec2 vor(vec2 p){vec2 i=floor(p),f=fract(p);float a=9.,b=9.;for(int y=-1;y<2;y++)for(int x=-1;x<2;x++){vec2 g=vec2(x,y);float d=length(g+vec2(h1(i+g),h1(i+g+31.))*.9-f);if(d<a){b=a;a=d;}else b=min(b,d);}return vec2(a,b);}
void main(){vec2 p=PP(); float hy=.5*R.y/s; float k=ease((t-2.7)/1.15)*step(2.7,t); float lift=k*(2.*hy+.9);
  float fold=sin(p.x*3.1+1.3+t*1.2)+.55*sin(p.x*7.3-t*1.7); vec2 q=p; q.y-=lift+fold*.06*ss(0.,.3,k); q.x+=fold*.02*k;
  float da=q.y+hy+.02;
  vec2 px=q*s; float th=3.2*max(1.,s/330.); vec2 tc=px/th; float over=step(0.,sin(tc.x*3.14159)*sin(tc.y*3.14159));
  float weave=mix(abs(cos(tc.x*1.5708)),abs(cos(tc.y*1.5708)),over);
  float yarn=.5*(n2(vec2(floor(tc.x),px.y*.012))+n2(vec2(px.x*.012,floor(tc.y)+50.)));
  vec3 cloth=vec3(1.,.935,.865)*(.91+.09*weave)*(.96+.08*yarn);
  float e=pow(clamp((t-.1)/2.0,0.,1.),.82); float cap=(n2(vec2(px.x*.5/th,q.y*1.2+9.))-.5)*.05+(fbm(q*1.1+3.)-.5)*1.5+(fbm(q*5.)-.5)*.22;
  float front=mix(-hy-.5,hy+.75,e); float d=front-q.y+cap*(1.-.2*e);
  float wet=ss(0.,.75,d); float dye=wet*(.86+.22*(fbm(q*3.3+4.)-.5))+ss(-.02,.10,d)*(1.-wet)*.30+ss(-.4,.02,d)*(1.-wet)*.10+.10*exp(-pow((d-.05)*22.,2.));
  float ee=ED(q); float wax=ss(-.006,.004,ee+(n2(px*.35)-.5)*.004); vec2 v=vor(q*13.+fbm(q*6.)*1.2); float crack=ss(.055,.0,v.y-v.x)*ss(.42,.62,n2(q*4.+2.));
  dye*=1.-wax*(1.-.55*crack); dye+=wet*.22*exp(-pow((ee+.014)*75.,2.));
  vec3 red=mix(vec3(.34,.44,.68),vec3(.115,.155,.36),ss(.1,.95,dye));
  vec3 col=mix(cloth,cloth*red*1.16,clamp(dye*1.15,0.,1.)); col=mix(col,cloth*vec3(1.,.93,.84),wax*.35*(1.-ss(.0,.6,d)));
  float fs=cos(p.x*3.1+1.3+t*1.2)+.6*cos(p.x*7.3-t*1.7); col*=1.+.17*fs*ss(0.,.35,k); col*=1.-.25*ss(.14,0.,da)*ss(0.,.1,k);
  col*=1.-.015*dot(p,p); col+=gr()*.02;
  float a=ss(0.,2./s,da); float sh=(1.-a)*ss(-.45,0.,da)*.34*ss(0.,.1,k); if(k<=0.){a=1.;sh=0.;}
  O=vec4(clamp(col,0.,1.)*a+INK*sh*.4,a+sh);}` },

{ name: 'Through the carved screen', say: 'A carved screen with the homepage already behind it. Light comes through the logo, and you go in through the sun.', d: 3.6, go: 1.4, frag: `
const vec2 C=vec2(.0162,.7829);
void main(){vec2 p0=PP(); float k=ease((t-2.05)/1.4)*step(2.05,t); float Z=exp(k*log(60.*max(1.,length(R)/s/2.)));
  vec2 p=p0/Z+C*(1.-1./Z); float w=.9/(s*Z);
  float e=ED(p); float disc=.0775-length(p-C); float ee=e; if(Z>1.6)ee=mix(e,max(disc,min(e,.02)),ss(1.6,3.,Z)); if(Z>5.)ee=disc>-.03?max(disc,e-.004):e;
  float m=ss(-w,w,ee);
  float dc=length(p-C); float lt=ss(0.,.55,t*2.1-.35-dc*.85); float open=ss(1.25,2.0,t+.15*(1.-dc));
  vec3 base=mix(vec3(.085,.11,.24),vec3(.045,.055,.14),ss(.0,1.7,length(p0-vec2(-.5,.7))));
  float grain=fbm(vec2(p.x*70.,p.y*5.+fbm(p*3.)*1.5)); base*=.80+.38*grain;
  vec2 g=vec2(ED(p+vec2(.004,0))-e,ED(p+vec2(0,.004))-e)/.004; vec2 tosun=normalize(C-p+1e-4);
  float edge=ss(-.022/sqrt(Z),0.,ee)*(1.-m); float fc=dot(g,tosun);
  base=mix(base,base*.45,edge*.9*ss(.1,-.6,fc)); base+=vec3(1.,.58,.36)*edge*ss(-.1,1.,-fc)*lt*.75;
  float ray=0.; vec2 dp=(p-C)/26.; vec2 x=p-dp*h1(gl_FragCoord.xy); float dec=1.; for(int i=0;i<24;i++){x-=dp; ray+=ss(-.004,.004,ED(x))*dec*ss(0.,.55,t*2.1-.35-length(x-C)*.85); dec*=.955;}
  ray*=.05*(1.-ss(2.4,3.,t));
  vec3 light=mix(vec3(1.,.50,.26),vec3(1.,.90,.80),ss(.4,1.5,t));
  vec3 panel=base+light*ray*.42*mix(1.,.6,open)+light*lt*.16*ss(-.12,.0,EL(p,.04)); panel+=gr()*.02;
  vec3 hole=mix(vec3(.03,.035,.09),light*(.86+.14*ss(1.4,0.,dc)),lt);
  float ha=1.-open; vec3 pm=panel*(1.-m)+hole*ha*m; float a=(1.-m)+ha*m;
  O=vec4(clamp(pm,0.,1.),a)*(1.-ss(3.25,3.55,t));}` },

{ name: 'From the air', say: 'You start just above a few sandalwood trees in red earth. Rise, and the whole plantation turns out to be our logo.', d: 3.9, go: 3.83, land: true, frag: `
const float G=.0262;
vec4 crown(vec2 p,float grow){ vec2 gp=p/G; vec4 r=vec4(0); float sh=0.; float row=floor(gp.y);
  for(int y=-1;y<2;y++)for(int x=-1;x<2;x++){ float ry=row+float(y); float off=mod(ry,2.)*.5; vec2 id=vec2(floor(gp.x-off)+float(x),ry); float h=h1(id+3.7); vec2 c=vec2(id.x+.5+off,id.y+.5)+(vec2(h,h1(id+9.1))-.5)*.16; vec2 w=c*G;
    float in_=ss(-.004,.004,ED(w)); float rad=mix(.20,mix(.16,.60+.10*h,in_),clamp(grow*1.5-h*.5,0.,1.)); rad=mix(rad,mix(.07,.82,in_),ss(.9,1.,grow)*.6);
    vec2 d=gp-c; float an=atan(d.y,d.x),l=length(d); float lob=rad*(.90+.05*sin(an*5.+h*40.)+.22*(fbm(normalize(d+1e-4)*2.6+h*90.)-.5)+.16*(n2(d*13.+h*70.)-.5));
    vec2 d2=d-vec2(.16,-.20)*rad*1.6; sh=max(sh,ss(lob*1.08,lob*.72,length(d2)));
    float a=ss(lob,lob-.05-.02/(s*G/60.),l); if(a>r.a){ float lf=fbm(d*9.+h*40.); float dome=dot(d/max(rad,.01),vec2(-.55,.75)); float clump=n2(d*16.+h*70.); float leafy=n2(d*34.+h*20.); r=vec4(.46+.36*dome+.6*(lf-.5)+.32*(clump-.5)+.22*(leafy-.5),h,0.,a);} }
  r.b=sh; return r;}
void main(){vec2 p0=PP(); float e=ease((t-.15)/2.15); float z=exp(mix(log(.075),0.,e)); vec2 c0=vec2(-.20,-.69); vec2 p=rot(.35*(1.-e))*(p0*z)+c0*(1.-e)*(1.-e*.2);
  float grow=clamp((t-.05)/1.7,0.,1.);
  vec4 c=crown(p,grow); float fa=fbm(p*6.),fb=fbm(p*60.),fc=n2(p*520.);
  vec3 soil=mix(vec3(.64,.27,.145),vec3(.83,.43,.26),fa*.6+fb*.4)*(.88+.22*fc); float fur=sin(p.y/G*TAU+fb*1.4)*.5+.5; soil*=.86+.17*fur; soil*=.93+.14*n2(p*160.);
  vec3 col=mix(soil,soil*vec3(.36,.30,.34),c.b*.85);
  vec3 gl=mix(vec3(.05,.135,.07),vec3(.47,.58,.22),clamp(c.r,0.,1.)); gl=mix(gl,gl*vec3(1.15,1.,.85),c.g); col=mix(col,gl,c.a);
  float cl=ss(.52,.75,fbm(p0*.9+vec2(t*.10,0.)))*(.28*e); col*=1.-cl*.6; col*=1.-.03*dot(p0,p0); col+=gr()*.02;
  float k=ss(0.,.45,(t-2.4)*4.4-length(p0)); float ld=ease((t-2.95)/.85),ml=ML(p0,ld); col=mix(col,mix(PAPER,MAD,ml),k); put(col,max(1.-ss(3.3,3.8,t),ml));}` },

{ name: 'Morning kolam', say: 'Rice powder on a red floor. One unbroken line loops round every dot, the logo is sifted into the middle, and a breeze carries it all away.', d: 4.1, go: 3.05, points: true, frag: `
void main(){vec2 p=PP(); float f=fbm(p*5.)*.6+fbm(p*40.)*.4; vec3 col=mix(vec3(.33,.065,.065),vec3(.50,.12,.10),f*.5+.5*ss(2.,0.,length(p-vec2(-.7,.8))));
  col*=.93+.12*n2(gl_FragCoord.xy*.5); col+=vec3(.5,.25,.18)*pow(max(0.,1.-length((p-vec2(-.9,.9))*vec2(.6,.8))),3.)*.35; col*=1.-.04*dot(p,p); col+=gr()*.022;
  float k=(t-3.0)/.95; float x=p.x*.28+.5+(fbm(p*2.5)-.5)*.5; float a=1.-ss(0.,.45,k*1.9-x); put(col,k<0.?1.:a);}` },

{ name: 'One tree, many names', say: 'The word for sandalwood melts from one script into the next: Kannada, Hindi, Tamil, Telugu, Malayalam, English. It ends as our logo.', d: 4.05, go: 3.98, land: true, frag: `
float wd(vec2 p,int i,float sc){ vec2 u=p*sc; vec2 v=vec2(u.x*.5+.5,.5-u.y*2.); if(v.x<0.||v.x>1.||v.y<0.||v.y>1.){float o=max(max(-v.x,v.x-1.)*2.,max(-v.y,v.y-1.)*.5); return -.088-o;} float y=(float(i)+clamp(v.y,.004,.996))/8.; return (textureLod(W,vec2(v.x,y),0.).r-.5)*.176/sc;}
float shape(vec2 p,int i){ if(i>5)return ED(p); float sc=i==1?.60:((i==2||i==5)?.82:.70); return wd(p,i,sc/(R.x>R.y?1.95:1.10));}
vec3 bgc(int i){return i==0?vec3(.42,.075,.11):i==1?vec3(.10,.145,.33):i==2?vec3(.55,.19,.09):i==3?vec3(.07,.235,.18):i==4?vec3(.30,.09,.24):i==5?vec3(.42,.075,.11):PAPER;}
vec3 fgc(int i){return i==0?vec3(1.,.77,.66):i==1?vec3(1.,.64,.42):i==2?vec3(1.,.87,.74):i==3?vec3(.95,.80,.45):i==4?vec3(1.,.68,.70):i==5?vec3(.985,.93,.88):MAD;}
void main(){vec2 p=PP(); float st=.46,x=max(0.,t-.05)/st; int i=int(min(floor(x),6.)); float f=x-float(i); if(i>=6){f=0.;}
  float m=ss(.52,1.,f); int j=min(i+1,6); float bl=.085*sin(m*3.14159);
  vec2 wb=vec2(n2(p*3.+t*2.)-.5,n2(p*3.+9.-t*2.)-.5)*bl*1.1; vec2 q=p+wb; float da=shape(q*(1.+m*.10),i),db=shape(q*(1.1-.10*m),j);
  float w=.75/s+bl*.75; float fa=ss(-w,w,da)*(1.-m)+ss(-w,w,db)*m; float th=.5-.17*sin(m*3.14159); float aw=max(fwidth(fa)*.8,.012); float a=ss(th-aw,th+aw,fa);
  a*=ss(0.,.12,t);
  float edge=length(p)/(length(R)/(2.*s)); float wv=m*1.25+.05*(n2(p*2.5+t)-.5)*step(.001,m); float bm=ss(-1.5/s,1.5/s,(wv-edge)*step(.001,m)-.0005)*step(.001,m); vec3 bg=mix(bgc(i),bgc(j),bm),fg=mix(fgc(i),fgc(j),m);
  vec3 col=mix(bg,fg,a); float lst=i>=6?1.:(i==5?m:0.); col+=gr()*.02*(1.-lst); if(i>=6){float ld=ease((t-3.15)/.85),ml=ML(p,ld); col=mix(PAPER,MAD,ml); put(col,max(1.-ss(3.5,3.95,t),ml));return;} put(col,1.);}` },

{ name: 'Inlay', say: 'The pictures in our logo, cut like coloured inlay and turning as one pattern across the whole screen. They click round, once, into place.', d: 3.7, go: 3.63, land: true, frag: `
vec3 pal(float i){ i=floor(i*8.); return i<1.?vec3(.93,.60,.44):i<2.?vec3(.97,.73,.36):i<3.?vec3(.95,.80,.70):i<4.?vec3(.86,.33,.24):i<5.?vec3(.97,.88,.80):i<6.?vec3(.66,.16,.20):i<7.?vec3(.92,.52,.30):vec3(.93,.68,.58);}
vec2 fold(vec2 q){q=mod(q+1.,4.);return abs(q-2.)-1.;}
void main(){vec2 p=PP(); float w=TAU/16.; float turn=out3(t/2.1)*2.2; vec2 x=rot(turn*.5)*p; float r=length(x),a=mod(atan(x.y,x.x),2.*w); a=abs(a-w);
  vec2 k=r*vec2(cos(a),sin(a)); float sc=mix(1.25,.82,out3(t/2.)); vec2 q=rot(turn)*(k*sc)+vec2(.30*cos(turn*1.3),.45*sin(turn*.9+.5)); vec2 q2=fold(q);
  float e=ED(q2),aw=1./s*sc; float m=ss(-aw,aw,e); float id=textureLod(L,q2*.5+.5,0.).g;
  float rg=r*1.65+.15*cos(a*2.); vec3 bg=mix(vec3(.085,.115,.265),vec3(.36,.055,.095),step(1.,mod(floor(rg),2.)));
  vec3 col=mix(bg,pal(id),m);
  col*=1.-.35*ss(.012,.0,abs(e))*(1.-m); col*=.93+.10*fbm(q2*vec2(6.,40.));
  col*=ss(0.,.25,t+.1-r*.02);
  float sw=ease((t-1.55)/1.0); float an=mod(.25-atan(p.y,p.x)/TAU,1.); float sd=(sw*1.02-an)*TAU*length(p); float fa=ss(-1./s,1./s,sd)*step(.001,sw);
  float ld=ease((t-2.75)/.85),me=ML(p,ld); float eid=textureLod(L,p*.5+.5,0.).g; float fk=ss(0.,.05,(t-2.35)*4.2-length(p)); vec3 tb=mix(vec3(.085,.115,.265),PAPER,fk); vec3 tf=mix(pal(eid),MAD,fk);
  vec3 tc=mix(tb,tf,me); col*=1.-.55*ss(-.22,0.,sd)*(1.-fa)*step(.001,sw);
  col=sw>.999?tc:mix(col,tc,fa); col+=gr()*.02*(1.-fk); put(col,t>2.6?max(1.-ss(3.1,3.6,t),me):1.);}` },
];

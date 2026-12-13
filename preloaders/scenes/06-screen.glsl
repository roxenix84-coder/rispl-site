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
  O=vec4(clamp(pm,0.,1.),a)*(1.-ss(3.25,3.55,t));}

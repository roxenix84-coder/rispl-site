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
  col+=gr()*.02*(1.-k); put(col,1.-ss(2.95,3.55,t));}

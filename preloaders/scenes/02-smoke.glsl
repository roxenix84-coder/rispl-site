vec2 curl(vec2 p){float e=.04;float a=n2(p),b=n2(p+vec2(e,0)),c=n2(p+vec2(0,e));return vec2(c-a,a-b)/e;}
void main(){vec2 p0=PP(),p=(p0-vec2(0,.14))*1.16; float A=(1.-ease((t-.15)/1.75))+ss(2.35,3.5,t)*.9;
  vec2 q=p; float f=1.1,am=.34; for(int i=0;i<6;i++){q+=curl(q*f+vec2(float(i)*7.,-t*(.55+.12*f)))*am*(A+.018); f*=1.75; am*=.5;}
  q.y+= (1.-ease((t-.15)/1.75))*.55 - ss(2.35,3.5,t)*.5;
  float w=.010+.075*A; float fr=-1.5+3.4*out3((t-.25)/1.6); float d=ss(-w,w,EL(q,.004+.03*A)); d*=mix(1.,.25+1.1*fbm(q*3.+3.),clamp(A*1.4,0.,1.)); d*=ss(.4,1.15,t)*ss(fr+.1,fr-.9,p.y)*(.80+.40*fbm(p*vec2(5.,3.)-vec2(0,t*.9)));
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
  put(col,a);}

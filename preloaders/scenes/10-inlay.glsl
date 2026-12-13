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
  col=sw>.999?tc:mix(col,tc,fa); col+=gr()*.02*(1.-fk); put(col,t>2.6?max(1.-ss(3.32,3.65,t),keep(me)):1.);}

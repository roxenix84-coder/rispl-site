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
  put(col,1.);}

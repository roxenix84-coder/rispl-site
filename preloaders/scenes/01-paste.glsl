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
  col+=gr()*.02*(1.-k); put(col,max(1.-ss(3.18,3.5,t),keep(ml)));}

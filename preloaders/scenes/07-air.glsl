const float G=.0212;
vec4 crown(vec2 p,float grow){ vec2 gp=p/G; vec4 r=vec4(0); float sh=0.; float row=floor(gp.y);
  for(int y=-1;y<2;y++)for(int x=-1;x<2;x++){ float ry=row+float(y); float off=mod(ry,2.)*.5; vec2 id=vec2(floor(gp.x-off)+float(x),ry); float h=h1(id+3.7); vec2 c=vec2(id.x+.5+off,id.y+.5)+(vec2(h,h1(id+9.1))-.5)*.16; vec2 w=c*G;
    float in_=ss(-.004,.004,ED(w)); float rad=mix(.20,mix(.16,.60+.10*h,in_),clamp(grow*1.5-h*.5,0.,1.)); rad=mix(rad,mix(.07,.82,in_),ss(.9,1.,grow)*.6);
    vec2 d=gp-c; float an=atan(d.y,d.x),l=length(d); float lob=rad*(.90+.05*sin(an*5.+h*40.)+.22*(fbm(normalize(d+1e-4)*2.6+h*90.)-.5)+.16*(n2(d*13.+h*70.)-.5));
    vec2 d2=d-vec2(.16,-.20)*rad*1.6; sh=max(sh,ss(lob*1.08,lob*.72,length(d2)));
    float a=ss(lob,lob-.05-.02/(s*G/60.),l); if(a>r.a){ float lf=fbm(d*9.+h*40.); float dome=dot(d/max(rad,.01),vec2(-.55,.75)); float clump=n2(d*16.+h*70.); float leafy=n2(d*34.+h*20.); r=vec4(.46+.36*dome+.6*(lf-.5)+.32*(clump-.5)+.22*(leafy-.5),h,0.,a);} }
  r.b=sh; return r;}
void main(){vec2 p0=PP(); float e=ease((t-.15)/2.15); float z=exp(mix(log(.062),0.,e)); vec2 c0=vec2(-.20,-.69); vec2 p=rot(.35*(1.-e))*(p0*z)+c0*(1.-e)*(1.-e*.2);
  float grow=clamp((t-.05)/1.7,0.,1.);
  vec4 c=crown(p,grow); float fa=fbm(p*6.),fb=fbm(p*60.),fc=n2(p*520.);
  vec3 soil=mix(vec3(.64,.27,.145),vec3(.83,.43,.26),fa*.6+fb*.4)*(.88+.22*fc); float fur=sin(p.y/G*TAU+fb*1.4)*.5+.5; soil*=.86+.17*fur; soil*=.93+.14*n2(p*160.);
  vec3 col=mix(soil,soil*vec3(.36,.30,.34),c.b*.85);
  vec3 gl=mix(vec3(.05,.135,.07),vec3(.47,.58,.22),clamp(c.r,0.,1.)); gl=mix(gl,gl*vec3(1.15,1.,.85),c.g); col=mix(col,gl,c.a);
  float cl=ss(.52,.75,fbm(p0*.9+vec2(t*.10,0.)))*(.28*e); col*=1.-cl*.6; col*=1.-.03*dot(p0,p0); col+=gr()*.02;
  float k=ss(0.,.45,(t-2.4)*4.4-length(p0)); float ld=ease((t-2.95)/.85),ml=ML(p0,ld); col=mix(col,mix(PAPER,MAD,ml),k); put(col,max(1.-ss(3.52,3.85,t),keep(ml)));}

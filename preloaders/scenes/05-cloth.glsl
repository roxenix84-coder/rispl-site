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
  O=vec4(clamp(col,0.,1.)*a+INK*sh*.4,a+sh);}

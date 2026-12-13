void main(){vec2 p=PP(); float f=fbm(p*5.)*.6+fbm(p*40.)*.4; vec3 col=mix(vec3(.33,.065,.065),vec3(.50,.12,.10),f*.5+.5*ss(2.,0.,length(p-vec2(-.7,.8))));
  col*=.93+.12*n2(gl_FragCoord.xy*.5); col+=vec3(.5,.25,.18)*pow(max(0.,1.-length((p-vec2(-.9,.9))*vec2(.6,.8))),3.)*.35; col*=1.-.04*dot(p,p); col+=gr()*.022;
  float k=(t-3.0)/.95; float x=p.x*.28+.5+(fbm(p*2.5)-.5)*.5; float a=1.-ss(0.,.45,k*1.9-x); put(col,k<0.?1.:a);}

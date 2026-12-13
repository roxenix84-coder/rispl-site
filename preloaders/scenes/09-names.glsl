float wd(vec2 p,int i,float sc){ vec2 u=p*sc; vec2 v=vec2(u.x*.5+.5,.5-u.y*2.); if(v.x<0.||v.x>1.||v.y<0.||v.y>1.){float o=max(max(-v.x,v.x-1.)*2.,max(-v.y,v.y-1.)*.5); return -.088-o;} float y=(float(i)+clamp(v.y,.004,.996))/8.; return (textureLod(W,vec2(v.x,y),0.).r-.5)*.176/sc;}
float shape(vec2 p,int i){ if(i>5)return ED(p); float sc=i==1?.60:(i==2?.82:i==5?(R.x>R.y?.82:1.):.70); return wd(p,i,sc/(R.x>R.y?1.95:1.10));}
vec3 bgc(int i){return i==0?vec3(.42,.075,.11):i==1?vec3(.10,.145,.33):i==2?vec3(.55,.19,.09):i==3?vec3(.07,.235,.18):i==4?vec3(.30,.09,.24):i==5?vec3(.42,.075,.11):PAPER;}
vec3 fgc(int i){return i==0?vec3(1.,.77,.66):i==1?vec3(1.,.64,.42):i==2?vec3(1.,.87,.74):i==3?vec3(.95,.80,.45):i==4?vec3(1.,.68,.70):i==5?vec3(.985,.93,.88):MAD;}
void main(){vec2 p=PP(); float st=.46,x=max(0.,t-.05)/st; int i=int(min(floor(x),6.)); float f=x-float(i); if(i>=6){f=0.;}
  float m=ss(.52,1.,f); int j=min(i+1,6); float bl=.085*sin(m*3.14159);
  vec2 wb=vec2(n2(p*3.+t*2.)-.5,n2(p*3.+9.-t*2.)-.5)*bl*1.1; vec2 q=p+wb; float da=shape(q*(1.+m*.10),i),db=shape(q*(1.1-.10*m),j);
  float w=.75/s+bl*.75; float fa=ss(-w,w,da)*(1.-m)+ss(-w,w,db)*m; float th=.5-.17*sin(m*3.14159); float aw=max(fwidth(fa)*.8,.012); float a=ss(th-aw,th+aw,fa);
  a*=ss(0.,.12,t);
  float edge=length(p)/(length(R)/(2.*s)); float wv=m*1.25+.05*(n2(p*2.5+t)-.5)*step(.001,m); float bm=ss(-1.5/s,1.5/s,(wv-edge)*step(.001,m)-.0005)*step(.001,m); vec3 bg=mix(bgc(i),bgc(j),bm),fg=mix(fgc(i),fgc(j),m);
  vec3 col=mix(bg,fg,a); float lst=i>=6?1.:(i==5?m:0.); col+=gr()*.02*(1.-lst); if(i>=6){float ld=ease((t-3.15)/.85),ml=ML(p,ld); col=mix(PAPER,MAD,ml); put(col,max(1.-ss(3.68,4.,t),keep(ml)));return;} put(col,1.);}

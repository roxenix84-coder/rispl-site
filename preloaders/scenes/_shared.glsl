#version 300 es
precision highp float; precision highp sampler2D;
uniform float t,s; uniform vec2 R; uniform vec3 HP,PAPER,MAD; uniform float LAND,END; uniform sampler2D L,W,Z; out vec4 O;
const float TAU=6.2831853;
const vec3 INK=vec3(.204,.063,.059);
float h1(vec2 p){p=fract(p*vec2(123.34,345.45));p+=dot(p,p+34.345);return fract(p.x*p.y);}
/* soft noise read from a small picture of random dots (Z): much quicker to prepare than working it out */
float n2(vec2 p){vec2 i=floor(p),f=fract(p);f=f*f*f*(f*(f*6.-15.)+10.);return textureLod(Z,(i+f+.5)/256.,0.).r;}
float n3(vec3 p){vec3 i=floor(p),f=fract(p);f=f*f*(3.-2.*f);vec2 v=textureLod(Z,(i.xy+vec2(37,17)*i.z+f.xy+.5)/256.,0.).rg;return mix(v.x,v.y,f.z);}
mat2 rot(float a){float c=cos(a),s=sin(a);return mat2(c,s,-s,c);}
float fbm(vec2 p){float v=0.,a=.5;for(int i=0;i<5;i++){v+=a*n2(p);p=rot(.6)*p*2.03+7.1;a*=.5;}return v;}
float ss(float a,float b,float x){return clamp((x-a)/(b-a),0.,1.)*clamp((x-a)/(b-a),0.,1.)*(3.-2.*clamp((x-a)/(b-a),0.,1.));}
float ease(float x){x=clamp(x,0.,1.);return x<.5?4.*x*x*x:1.-pow(-2.*x+2.,3.)/2.;}
float out3(float x){x=clamp(x,0.,1.);return 1.-pow(1.-x,3.);}
float ED(vec2 p){float d=(textureLod(L,p*.5+.5,0.).r-.5)*.24;return min(d,1.-length(p));}
float EL(vec2 p,float b){float d=(textureLod(L,p*.5+.5,max(0.,log2(b*300.))).r-.5)*.24;return min(d,1.-length(p));}
float M(vec2 p){float w=.8/s;return ss(-w,w,ED(p));}
float gr(){return (h1(gl_FragCoord.xy+floor(t*24.))-.5);}
vec2 PP(){return (gl_FragCoord.xy-.5*R)/s;}
float ML(vec2 p,float k){float z=mix(1.,HP.z,k);vec2 q=(p-HP.xy*k)/z;float w=.8/(s*z);return ss(-w,w,ED(q));}
/* the travelling logo stays until it has landed; with nowhere to land it fades out instead */
float keep(float m){return m*mix(1.-ss(END-.6,END-.05,t),1.,LAND);}
void put(vec3 c,float a){O=vec4(clamp(c,0.,1.)*a,a);}

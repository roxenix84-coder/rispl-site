#version 300 es
precision highp float;in vec2 a;in vec2 b;uniform float t,s,dp;uniform vec2 R;out float al;
void main(){vec2 p=a;float l=t-b.x;float on=step(0.,l);float fall=on*(1.-smoothstep(0.,.14,l));p.y+=fall*.035;p+=fall*vec2(b.y-.5,fract(b.y*37.)-.5)*.028;
float st=2.75+(a.x+1.5)*.16+b.y*.25;float w=max(0.,t-st);p+=vec2(w*w*3.4+w*.5,(sin(a.y*5.+w*7.+b.y*6.)*.28+.35*(fract(b.y*91.)-.3))*w*1.3+w*w*.4);
al=on*(1.-smoothstep(.25,.85,w))*(.55+.45*fract(b.y*53.));gl_Position=vec4(p*s/(R*.5),0.,1.);gl_PointSize=dp*(1.0+1.15*fract(b.y*17.))*max(1.,s/(330.*dp))*(1.+w*.6);}
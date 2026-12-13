#version 300 es
precision highp float;in float al;out vec4 O;void main(){float d=length(gl_PointCoord-.5);float a=al*smoothstep(.5,.3,d);O=vec4(vec3(1.,.965,.92)*a,a);}
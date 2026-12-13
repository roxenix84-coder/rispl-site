import sys,cv2,numpy as np
o=sys.argv[1];rng=np.random.default_rng(5)
N=1400;R=690;src=cv2.imread('v3/homepages-v5/shared/img/rings-2400.webp').astype(np.float32)
cx,cy,r=1160,823,760
t=cv2.resize(src[cy-r:cy+r,cx-r:cx+r],(N,N),interpolation=cv2.INTER_AREA)
t=t*np.array([.98,1.0,1.08],np.float32)*1.06
yy,xx=np.mgrid[0:N,0:N].astype(np.float32);d=np.hypot(xx-N/2,yy-N/2)
nz=lambda s,k:cv2.GaussianBlur(rng.normal(0,1,(N,N)).astype(np.float32),(0,0),s)*k
wob=nz(22,9)
disc=np.clip((R-d+wob*.5)/1.6,0,1)
E=np.load(o+'/emb.npy').astype(np.uint8)*255;D=1190
e=cv2.flip(cv2.resize(E,(D,D),interpolation=cv2.INTER_AREA),1)/255.
emb=np.zeros((N,N),np.float32);q=(N-D)//2;emb[q:q+D,q:q+D]=e
field=np.clip((622-d)/1.5,0,1)
h=1-field*(1-emb)
hs=cv2.GaussianBlur(h,(0,0),1.5)
L=(-.6,-.8)
gx=cv2.Sobel(hs,cv2.CV_32F,1,0,ksize=3);gy=cv2.Sobel(hs,cv2.CV_32F,0,1,ksize=3)
light=np.clip(gx*L[0]*-1+gy*L[1]*-1,-1.2,1.2)
light=np.clip(light,-1,1)
# depth: several shifted copies cast a soft shadow down-right
sh=np.zeros_like(h)
for k in range(1,15):sh=np.maximum(sh,np.roll(np.roll(h,k,0),int(k*.75),1)*(1-k/20))
sh=cv2.GaussianBlur(np.clip(sh-h,0,1),(0,0),1.6)
# gouge marks in the cut part: short chisel strokes
g=cv2.GaussianBlur(rng.normal(0,1,(N,N)).astype(np.float32),(0,0),sigmaX=1.5,sigmaY=9)
M=cv2.getRotationMatrix2D((N/2,N/2),34,1);g=cv2.warpAffine(g,M,(N,N),borderMode=cv2.BORDER_REFLECT);g=g/g.std()
cut=1-hs
tone=1-.33*cut+.05*g*cut-.52*sh*cut+.34*light
tone*=1.07-.16*((xx+yy)/(2*N))           # light falls from upper left
edge=np.clip((d-(R-26))/26,0,1);tone*=1-.35*edge*np.clip((xx+yy-N)/N+.35,0,1)+.0
tone+=.22*edge*np.clip((N-xx-yy)/N,0,1)
img=t*np.clip(tone,.1,1.45)[...,None]
mott=np.clip(.80+nz(5,1.3)+nz(1.2,.28),.2,.97);grain=t.mean(2)/t.mean()
w=np.clip(field*hs**3*mott*np.clip(1.9-.9*grain,.4,1.1),0,.97)[...,None]
ink=np.array([34,26,132],np.float32)
img=img*(1-w)+ink*(.86+.5*light+.1*nz(1,1))[...,None]*w
# thickness of the block: side wall seen below right
T=26;out=np.zeros((N+60,N+60,4),np.float32)
side=src[200:200+N,0:N]*.42*np.array([.9,.95,1.1])
for k in range(T,0,-1):
    a=disc[...,None];y=8+int(k*1.0);x=8+int(k*.55)
    reg=out[y:y+N,x:x+N];sd=np.dstack([t*(.36+.2*(1-k/T)),disc*255]);reg[:]=reg*(1-a)+sd*a
a=disc[...,None];reg=out[8:8+N,8:8+N];reg[:]=reg*(1-a)+np.dstack([np.clip(img,0,255),np.full((N,N),255,np.float32)])*a
out=np.clip(out,0,255).astype(np.uint8);cv2.imwrite(o+'/block.png',out)
A=out[...,3:]/255.;bg=np.full((*out.shape[:2],3),(203,218,241));cv2.imwrite(o+'/block_prev.jpg',bg*(1-A)+out[...,:3]*A)

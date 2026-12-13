import sys,cv2,numpy as np,potrace,json
from PIL import Image,ImageFilter
o=sys.argv[1];b=np.load(o+'/emb.npy');n,lab,st,ce=cv2.connectedComponentsWithStats(b,8)
G={'sun':[1,2,6,8,9,12,13,15,17],'seed':[11,14,16,19],'planter':[4,18,20,21],'offer':[25,31],'elephant':[29,32,34,38,39],'oil':[33,35,36,37,40],'teach':[42,44,46,53]}
used=sum(G.values(),[]);G['orn']=[i for i in range(1,n) if i not in used and st[i,4]>=40]
f=lambda p:f'{p.x/2.025:.1f} {p.y/2.025:.1f}'
out={}
G['sprig']=[21];G['drop']=[24];G['advise']=[44,53]
for k,ids in G.items():
    m=np.isin(lab,ids)
    d=''
    for c in potrace.Bitmap(m).trace(turdsize=20,alphamax=1.1,opttolerance=.5):
        d+='M'+f(c.start_point)
        for s in c.segments:
            d+=('L'+f(s.c)+'L'+f(s.end_point)) if s.is_corner else ('C'+f(s.c1)+' '+f(s.c2)+' '+f(s.end_point))
        d+='Z'
    x=np.concatenate([st[i,[0,1]][None] for i in ids]).min(0);y=np.concatenate([(st[i,[0,1]]+st[i,[2,3]])[None] for i in ids]).max(0)
    out[k]={'d':d,'box':[round(float(v)/2.025) for v in (*x,*y)]};print(k,len(d),out[k]['box'],flush=True)
json.dump(out,open(o+'/emb.json','w'))

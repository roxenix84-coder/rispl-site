import sys,cv2,numpy as np
from PIL import Image
o=sys.argv[1]
a=np.array(Image.open('RISPL-MEDIA/08-old-website-and-intake/2026-11-23/admin/src/assets/logo_black.png').convert('RGBA'))[:,:,3]
a=a[165:840,430:1105]
k=3;up=cv2.resize(a,None,fx=k,fy=k,interpolation=cv2.INTER_CUBIC);up=cv2.GaussianBlur(up,(0,0),1.6)
b=(up>127).astype(np.uint8);np.save(o+'/emb.npy',b)
n,lab,st,ce=cv2.connectedComponentsWithStats(b,8)
im=cv2.cvtColor(255-b*110,cv2.COLOR_GRAY2BGR)
for i in range(1,n):
    if st[i,4]<40:continue
    cv2.putText(im,str(i),(int(ce[i][0])-18,int(ce[i][1])+12),0,1.2,(0,0,220),3)
cv2.imwrite(o+'/comp.png',im);print(n,b.shape)

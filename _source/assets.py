"""Crops the photos for the v7 homepage from RISPL's originals, writing a contact sheet to the folder you name. Run: python assets.py <folder>"""
import sys,math,json,glob,pathlib
import numpy as np
from PIL import Image,ImageOps
HERE=pathlib.Path(__file__).resolve().parent;D=str(HERE.parent/'shared/img')+'/';R=str(HERE.parents[2]/'RISPL-MEDIA')+'/'
F=sys.argv[1];P=R+'01-originals-from-rispl/PROJECTS/'
def L(p): return ImageOps.exif_transpose(Image.open(p)).convert('RGB')
def save(im,n,ws,q=66):
    for w in ws:
        w=min(w,im.width);im.resize((w,round(im.height*w/im.width)),Image.LANCZOS).save(f'{D}{n}-{w}.webp',quality=q,method=6)
    print(n,im.size)
def ar(im,a,cx=.5,cy=.5):
    w,h=im.size
    if w/h>a: nw=h*a;x=(w-nw)*cx;return im.crop((round(x),0,round(x+nw),h))
    nh=w/a;y=(h-nh)*cy;return im.crop((0,round(y),w,round(y+nh)))
K=P+'Tamil Nadu Sri Kanchi Kamakoti Peetam/Photos and Videos/20250707_'
KF=lambda d:sorted(glob.glob(P+f'Karnataka Karnashree Farms/*{d}*.jp*g'))
W=[('v-kanchi1',ar(L(K+'101423.jpg'),.8,.5,.75)),('v-kanchi2',ar(L(K+'101237.jpg'),.8,.5,.45)),('v-kanchi3',ar(L(K+'101233.jpg'),.8,.5,.85)),
('v-saptha1',ar(L(P+'Sapta Venture/IMG_20250816_162250.jpg'),1.5,.6)),('v-saptha2',ar(L(P+'Sapta Venture/IMG-20250821-WA0012.jpg'),.75)),
('v-kumb1',ar(L(P+'Kumbakonam/20260825_084529.jpg'),1.5,.4)),('v-kumb2',ar(L(P+'Kumbakonam/20260825_084453.jpg'),.75,.5,.8)),
('v-odisha1',ar(L(P+'Odisha/IMG_20251125_140936.jpg'),1.5,.4)),('v-odisha2',ar(L(P+'Odisha/IMG_20251124_080500.jpg'),.75,.5,.6)),
('v-karna1',ar([i for i in map(L,KF('2025-09-22')) if i.width>i.height][0],1.5)),('v-karna2',ar(L(KF('2025-10-09')[-1]),.75,.5,.35))]
out=[]
for n,im in W: save(im,n,[480,720] if im.width<im.height else [640,1280]); out.append(im.resize((round(300*im.width/im.height),300)))
s=Image.new('RGB',(1800,1220));x=y=0
for im in out:
    if x+im.width>1800:x=0;y+=305
    s.paste(im,(x,y));x+=im.width+5
s.save(F+'/photos.jpg')

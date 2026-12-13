"""Makes ../textures.js: the logo and the word for sandalwood in six scripts, as distance maps the animations read.
Run from the SandleWood folder: python v3/homepages-v8/preloaders/_source/textures.py"""
import base64, io, pathlib, json
import cv2, numpy as np
from PIL import Image
from playwright.sync_api import sync_playwright
HERE = pathlib.Path(__file__).resolve().parent
ROOT = HERE.parents[3]
EMB = json.loads((ROOT/'v3/homepages-v8/_source/emb.json').read_text())
WORDS = [('kannada','ಶ್ರೀಗಂಧ'),('devanagari','चंदन'),('tamil','சந்தனம்'),('telugu','శ్రీగంధం'),('malayalam','ചന്ദനം'),('latin','Sandalwood')]

def sdf(mask, spread):
    m = (mask > 127).astype(np.uint8)
    d = cv2.distanceTransform(m, cv2.DIST_L2, 5) - cv2.distanceTransform(1-m, cv2.DIST_L2, 5)
    return np.clip(127.5 + d/spread*127.5, 0, 255).astype(np.float32)

def uri(arr):
    b = io.BytesIO(); Image.fromarray(arr).save(b, 'PNG', optimize=True)
    return 'data:image/png;base64,' + base64.b64encode(b.getvalue()).decode()

with sync_playwright() as p:
    br = p.chromium.launch(channel='chrome'); pg = br.new_page(viewport={'width':2000,'height':2000})
    # logo, and which picture each part belongs to
    parts = ['orn','sun','seed','planter','offer','elephant','oil','teach']
    svg = lambda ks: '<body style="margin:0;background:#000"><svg width=2000 height=2000 viewBox="10 10 980 980" fill="#fff">' + ''.join(f'<path fill-rule=evenodd d="{EMB[k]["d"]}"/>' for k in ks) + '</svg>'
    def shot():
        return np.array(Image.open(io.BytesIO(pg.screenshot())).convert('L'))
    pg.set_content(svg(parts)); full = shot()
    best = None; ids = None
    for i,k in enumerate(parts):
        pg.set_content(svg([k])); d = cv2.distanceTransform(255-(shot()>127).astype(np.uint8)*255, cv2.DIST_L2, 5)
        ids = np.where(d < best, i, ids) if best is not None else np.zeros_like(d)
        best = np.minimum(best, d) if best is not None else d
    D = cv2.resize(sdf(full, 120), (1024,1024), interpolation=cv2.INTER_AREA)
    I = cv2.resize(ids.astype(np.float32)*32+16, (1024,1024), interpolation=cv2.INTER_NEAREST)
    logo = np.dstack([D, I, D]).astype(np.uint8)
    # centre disc of the sun
    pg.set_content(svg(['sun'])); s = (shot()>127).astype(np.uint8)
    n, lab, st, ce = cv2.connectedComponentsWithStats(s)
    b = 1+np.argmax([st[i,2]*0 + st[i,4] for i in range(1,n)])
    print('sun', ce[b]/2000, st[b,2:4]/4000)
    # words
    fam = {'kannada':'Anek Kannada','devanagari':'Anek Devanagari','tamil':'Anek Tamil','telugu':'Anek Telugu','malayalam':'Anek Malayalam','latin':'Anek Latin'}
    link = 'https://fonts.googleapis.com/css2?' + '&'.join('family='+f.replace(' ','+')+':wdth,wght@100,700' for f in fam.values())
    rows = []
    pg.set_viewport_size({'width':2048,'height':512})
    pg.set_content(f'<link rel=stylesheet href="{link}"><body style="margin:0;background:#000;color:#fff">' + ''.join(f'<span style="font:700 100px {fam[k]!r}">{w}</span>' for k,w in WORDS)); pg.wait_for_timeout(2500)
    print(pg.evaluate("[...document.fonts].filter(f=>f.status=='loaded').map(f=>f.family)"))
    for k,w in WORDS:
        pg.evaluate("""([f,w])=>{document.body.innerHTML='<div style="width:2048px;height:512px;display:grid;place-items:center"><span id=x style="white-space:nowrap;line-height:1"></span></div>';x.textContent=w;x.style.fontFamily="'"+f+"'";x.style.fontWeight=700;let z=300;x.style.fontSize=z+'px';z*=Math.min(1.12,1750/x.offsetWidth);x.style.fontSize=z+'px'}""",[fam[k],w]); pg.wait_for_timeout(400)
        m = shot(); ys,xs = np.where(m>127); cx,cy = (xs.min()+xs.max())/2,(ys.min()+ys.max())/2
        m = cv2.warpAffine(m, np.float32([[1,0,1024-cx],[0,1,256-cy]]), (2048,512))
        rows.append(cv2.resize(sdf(m, 90), (1024,256), interpolation=cv2.INTER_AREA))
    words = np.vstack(rows+[np.zeros((512,1024),np.float32)]).astype(np.uint8)
    br.close()
Image.fromarray(words).save(HERE/'words-check.png'); Image.fromarray(logo).save(HERE/'logo-check.png')
out = f'window.TEX={json.dumps({"logo":uri(logo),"words":uri(words)})};'
# rice-powder points inside the logo
ys,xs = np.where(full>200); r = np.random.default_rng(3); k = r.choice(len(xs), 15000, replace=False)
pts = np.column_stack([xs[k]/1000-1, 1-ys[k]/1000]); q = np.clip((pts+1)*32767,0,65535).astype('<u2')
out += f'window.GRAINS="{base64.b64encode(q.tobytes()).decode()}";'
(HERE.parent/'textures.js').write_text(out); print(len(out))

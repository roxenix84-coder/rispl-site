"""Copies the finished homepage to ../home.html, so its stamp waits until the loading animation is done."""
import pathlib
import re

HERE = pathlib.Path(__file__).resolve().parents[1]
WAIT = """<style>.hold .block,.hold .emblem{animation-play-state:paused!important}.hold .block{visibility:hidden}
.landed .emblem,.landed .block{animation:none!important}.landed .block{transition:opacity .6s}.landed.hold .block{opacity:0}</style>
<script>(()=>{if(!location.hash.startsWith('#hold'))return;const h=document.documentElement;h.classList.add('hold');
const tell=()=>{const e=document.querySelector('.emblem');if(!e)return;const r=e.getBoundingClientRect();parent.postMessage({hero:{x:r.x,y:r.y,w:r.width}},'*')};
addEventListener('DOMContentLoaded',tell);addEventListener('load',tell);addEventListener('resize',tell);
addEventListener('message',e=>{if(e.data==='go')h.classList.remove('hold');if(e.data==='land'){h.classList.add('landed');requestAnimationFrame(()=>h.classList.remove('hold'))}})})()</script>"""

page = (HERE.parent / 'production/index.html').read_text(encoding='utf-8')
page = re.sub(r'<meta http-equiv="?Content-Security-Policy"?[^>]*>', '', page, flags=re.I)
page = re.sub(r'(?<![\w/.])assets/', '../production/assets/', page)
page = page.replace('</head>', WAIT + '</head>', 1)
(HERE / 'home.html').write_text(page, encoding='utf-8')

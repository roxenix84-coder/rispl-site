"""The ten opening animations: puts one into the homepage, and all ten into ../preloaders/ to compare."""
import base64
import json
import pathlib
import re

DIR = pathlib.Path(__file__).resolve().parents[1] / 'preloaders'
SCENES = json.loads((DIR / 'scenes/scenes.json').read_text(encoding='utf-8'))
OLD_START = "<script>document.documentElement.classList.add('js')</script>"


def start(design: str, live: bool) -> str:
    """Live: plays on a visitor's first visit only, never for people saving data, on a slow connection, or following a link to a part of the page.
    Review copies: plays every time the page opens, so it can be looked at. Each design remembers its own visits.
    Neither plays for people who turned motion off. Adding ?preloader plays it again. If it hasn't started within 2.5 seconds, the page shows without it."""
    key = f'rispl-preloader-{design}'
    first_visit = (f"if(!again&&((n.saveData||/2g|3g/.test(n.effectiveType))||localStorage.getItem('{key}')))return;"
                   f"localStorage.setItem('{key}','1')") if live else ''
    return ("<script>(d=>{const c=d.classList,again=location.search.includes('preloader'),n=navigator.connection||{};c.add('js');"
            "try{if(matchMedia('(prefers-reduced-motion: reduce)').matches)return;if(!again&&location.hash)return;"
            f"{first_visit}}}catch(e){{return}}"
            "c.add('pl');window.plTimer=setTimeout(()=>c.remove('pl'),2500)})(document.documentElement)</script>")


def scene(slug: str) -> dict:
    return next(s for s in SCENES if s['slug'] == slug)


def glsl(name: str) -> str:
    text = re.sub(r'/\*.*?\*/', '', (DIR / 'scenes' / name).read_text(encoding='utf-8'), flags=re.S)
    return '\n'.join(line.strip() for line in text.splitlines() if line.strip()) + '\n'


def picture(name: str) -> str:
    return 'data:image/webp;base64,' + base64.b64encode((DIR / 'img' / name).read_bytes()).decode()


def script(slug: str, test: bool = False) -> str:
    s = scene(slug)
    data = {k: s[k] for k in ('end', 'go', 'hold', 'rate', 'land')} | {'frag': glsl(s['file'])}
    if s['powder']:
        data['powder'] = {'vs': glsl('powder.vert.glsl'), 'fs': glsl('powder.frag.glsl')}
    logo = picture('logo-parts.webp' if slug == 'inlay' else 'logo.webp')
    parts = {'SCENE': data, 'HEAD': glsl('_shared.glsl'), 'LOGO': logo, 'WORDS': picture('words.webp') if s['words'] else '', 'TEST': test}
    consts = ''.join(f'const {k}={json.dumps(v)};\n' for k, v in parts.items())
    kolam = (DIR / 'kolam.js').read_text(encoding='utf-8') if s['powder'] else ''
    code = (DIR / 'engine.js').read_text(encoding='utf-8')
    return f"(() => {{\n'use strict';\n{consts}{code.replace('const run = async', kolam + 'const run = async', 1)}}})();\n"


def css(slug: str) -> str:
    return f':root{{--pl-start:{scene(slug)["start"]}}}' + (DIR / 'preloader.css').read_text(encoding='utf-8')


def add_to_page(page: str, file: str, design: str, live: bool) -> str:
    tag = f'{start(design, live)}\n<script src="{file}" defer></script>'
    if OLD_START in page:
        return page.replace(OLD_START, tag, 1)
    if '<script>' not in page:
        raise ValueError('the page has no starting script to add the preloader to')
    return page.replace('<script>', f'{tag}\n<script>', 1)  # the page's own starting script stays as well


def make_preview(page: str) -> None:
    """One copy of the finished homepage per animation, for choosing. These are not published."""
    for folder in ('pages', 'dist'):
        (DIR / folder).mkdir(exist_ok=True)
    for s in SCENES:
        slug = s['slug']
        (DIR / f'dist/{slug}.js').write_text(script(slug, test=True), encoding='utf-8')
        p = re.sub(r'assets/preloader\.\w+\.js', f'../dist/{slug}.js', page)
        p = re.sub(r'(?<![\w/.])assets/', '../../production/assets/', p)
        p = p.replace('</head>', f'<style>:root{{--pl-start:{s["start"]}!important}}</style></head>', 1)
        (DIR / f'pages/{slug}.html').write_text(p, encoding='utf-8')
    (DIR / 'list.js').write_text('window.PRELOADERS=' + json.dumps([{k: s[k] for k in ('slug', 'name', 'say')} for s in SCENES], ensure_ascii=False) + ';\n', encoding='utf-8')

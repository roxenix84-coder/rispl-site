"""Builds the other three homepages: ../terracotta, ../bare-land and ../treetops. Run: python designs.py

The words, menu, form and section order come from block_print.py, so every design always says the same thing.
Only the pictures and layout differ here.
"""
import pathlib
import re

import block_print as bp
from block_print import ARW, I, NUM, OUT, PPL, REV, SVC, WHO, WORDS, WORK, pic, shot

ROOT = pathlib.Path(__file__).resolve().parents[1]
V5 = ROOT.parent / 'homepages-v5'
PAGE = bp.page


def piece(start: str, end: str) -> str:
    """A part of the Block Print page, word for word."""
    i = PAGE.index(start)
    return PAGE[i:PAGE.index(end, i) + len(end)]


HEADER = piece('<a class="skip"', '</header>')
FORM = piece('<form class="enq"', '</form>')
PLANS = re.findall(r'<li><h3>(?:Gold|Premium).*?</li>', PAGE)
PLANS_END = piece('<div class="plans-end">', '</div>')
WHY_LEAD = piece('<p class="lead">Sandalwood is one', '</p>')
WHY_POINTS = re.findall(r'<li>(Your land\..*?|The value is.*?|It takes patience.*?)</li>', PAGE)
WHY_LINK = piece('<a class="link" href="/learn/is-sandalwood-farming-worth-it/">', '</a>')
QUOTE = piece('<figure class="quote">', '</figure>')
SSI = piece('<a class="ssi"', '</a>')
LEARN = piece('<section class="learn">', '</section>')
SAND_TX = piece('<div class="sand-tx">', '</a></div>')
OR = piece('<p class="or">', '</p>')
TEAM = f'<div class="row-head"><h2>The people behind your plantation</h2><a class="link" href="/about/people/">Meet the team {ARW}</a></div>'
ACTS = '<div class="acts"><a class="btn" href="#talk">Tell us about your land</a><a class="link" href="/our-work/">See our work</a></div>'
H1 = '<h1>From bare land to mature sandalwood, with one team</h1>'
LEAD = '<p class="lead">Everything for sandalwood in one place: land checks, planting, care, training and expert advice.</p>'
LIGHT_LOGO = ('logo-dark.webp', 'logo-light.webp')

numbers = ''.join(f'<div><dt>{t}</dt><dd>{n}</dd></div>' for n, t in NUM)
words = ''.join(f'<li>{w}</li>' for w in WORDS)
STRIP = f'<div class="strip" data-strip><div class="strip-in"><ul>{words}</ul><ul aria-hidden="true">{words}</ul></div><button type="button" hidden>Pause</button></div>'
plans = ''.join(PLANS)
points = ''.join(f'<li>{p}</li>' for p in WHY_POINTS)
reviews = ''.join(f'<li><blockquote><p>“{q}”</p></blockquote><p class="by"><b>{n}</b>{", " + c if c else ""}</p></li>' for q, n, c in REV)


def photo(name, alt, sizes, widths, w, h, cls=''):
    img = pic(name, sizes, widths, w, h, alt)
    return img.replace('<img ', f'<img class="{cls}" ') if cls else img


def portrait(key, name):
    return f'<img src="{I}cut-{key}-624.webp" width="624" height="624" alt="Portrait of {name}" loading=lazy decoding=async>'


def person(key, name, role, line):
    return f'<h3>{name}</h3><p class="role">{role}</p><p>{line}</p>'


def who_photo(n, ws, w, h, alt, sizes):
    return pic(n, sizes, ws, w, h, alt)


def work_rows(kanpur_extra=''):
    """Every project with all of its photos, then the one without photos."""
    rows = [f'<li class="w-{k}"><div class="phs" role="group" aria-label="Photos of {t}">{"".join(shot(*x) for x in ph)}</div><div class="cap"><h3><a href="/our-work/">{t}</a></h3><p>{d}</p></div></li>' for k, t, d, ph in WORK]
    kanpur = f'<li class="w-c"><a href="/our-work/"><h3>Kanpur, Uttar Pradesh</h3><p>10 acres, planted in 2023. The owner later planted more.</p></a>{kanpur_extra}</li>'
    return ''.join([rows[0], kanpur, *rows[1:]])


def price(p):
    return f'<span class="price">{p}</span>' if p else ''


SVC_PHOTOS = {
    'land': ('land-check', (640, 1200), 1200, 1600, 'Workers on freshly prepared red land'),
    'plant': ('carrying-plants', (640, 1200), 1200, 2133, 'A worker lifting sandalwood plants out of their crates'),
    'care': ('young-trees', (800, 1600), 1600, 1200, 'Young trees in prepared red earth'),
    'mature': ('heartwood-tape', (800, 1600), 1600, 900, 'Hands measuring the heartwood of a cut log with a tape'),
    'train': ('training-talk', (800, 1600), 1600, 1200, 'A speaker leading a sandalwood training session'),
    'advice': ('grove-talk', (800, 1600), 1600, 1340, 'A man explaining to a small group of people among the trees'),
}


def page(folder, v5_folder, main, *, light_logo=False, credit=''):
    old = (V5 / v5_folder / 'index.html').read_text(encoding='utf-8')
    head = old[:old.index('</head>')]
    head = head.replace('<script src="../shared/site.js" defer></script>', '<script src="../shared/app.js" defer></script>')
    head = head.replace('<link rel="stylesheet" href="style.css">', '<link rel="stylesheet" href="../shared/parts.css">\n<link rel="stylesheet" href="style.css">')
    # if the script that runs the fall never arrives, show the ordinary page instead
    # Preload exactly the picture the page will use, so nothing is fetched twice
    head = head.replace('imagesizes="(max-width:700px) 470vw, (max-width:1000px) 313vw, 136vw"', 'imagesizes="(max-width:700px) 240vw, 125vw"')
    head = head.replace('href="../shared/img/film-800.webp" imagesrcset="../shared/img/film-800.webp 800w, ../shared/img/film-1600.webp 1600w" imagesizes="100vw"', 'href="../shared/img/film-1600.webp"')
    head = head.replace("d.add('falls')})", "d.add('falls'),setTimeout(()=>window.fallReady||d.remove('falls'),4000)})")
    header = HEADER.replace(*LIGHT_LOGO) if light_logo else HEADER
    foot = bp.foot.replace('</p></div>\n    <div class="f-links">', f'</p>{credit}</div>\n    <div class="f-links">') if credit else bp.foot
    assert not credit or credit in foot
    html = f'{head}</head>\n<body class="{folder}">\n{header}\n<main id="main">{main}</main>\n{foot}'
    (ROOT / folder / 'index.html').write_text(html, encoding='utf-8', newline='\n')
    print(folder, len(html))


# ---------------------------------------------------------------- Terracotta
def terracotta():
    who = ''.join(f'<li class="c{i}"><a href="/who-we-help/{u}/"><span class="ph" data-grow style="--i:{i}">{who_photo(n, ws, w, h, a, "(max-width:700px) 92vw, 48vw")}</span><span class="cap"><b>{t}</b><span>{d}</span></span></a></li>' for i, (u, n, ws, w, h, a, t, d) in enumerate(WHO))
    rows = ''.join(f'<li id="{i}"><a href="/services/{u}/" data-row><span class="n">{n}</span><span class="d">{d} {price(pr)}</span>{ARW}</a></li>' for i, c, _, n, u, d, pr in SVC)
    pics = ''.join(photo(SVC_PHOTOS[c][0], '', '(max-width:1000px) 100vw, 38vw', SVC_PHOTOS[c][1], *SVC_PHOTOS[c][2:4]).replace('<img ', f'<img data-pic="{k}"{" class=is-on" if k == 0 else ""} ') for k, (_, c, *_) in enumerate(SVC))
    ppl = ''.join(f'<li><span class="sun" data-grow>{portrait(k, n)}</span>{person(k, n, r, d)}</li>' for k, n, r, d in PPL)
    wall = lambda n, small, big, w, h, extra='': f'<img src="{I}{n}-{big}.webp" srcset="{I}{n}-{small}.webp {small}w, {I}{n}-{big}.webp {big}w" sizes="100vw" width="{w}" height="{h}" alt="" {extra}>'
    main = f'''
  <section class="hero">
    <div class="hero-bg">{wall('hero-wall', 1200, 2400, 2400, 1440, 'class="wall" fetchpriority=high')}</div>
    <img src="{I}hero-leaf-2400.webp" srcset="{I}hero-leaf-1200.webp 1200w, {I}hero-leaf-2400.webp 2400w" sizes="(max-width:700px) 190vw, 110vw" width="2400" height="1440" alt="" class="leaf" data-breeze>
    <div class="wrap hero-in">{H1}{LEAD}{ACTS}</div>
  </section>

  <section class="proof" aria-label="RISPL in numbers">
    <div class="wrap proof-in"><dl>{numbers}</dl>
      <figure data-grow>{photo('planting-hands', 'A woman planting in red soil, along a marked line', '(max-width:700px) 65vw, 28vw', (640, 1200), 1200, 2133)}</figure>
    </div>
    {STRIP}
  </section>

  <section class="who wrap"><h2>Which one are you?</h2><ul class="who-grid">{who}</ul></section>

  <section class="svc"><div class="wrap svc-in">
    <div class="svc-list"><h2>Everything your sandalwood needs</h2><ul>{rows}</ul></div>
    <div class="svc-pics" aria-hidden="true">{pics}</div>
  </div></section>

  <section class="plans wrap"><h2>Choose how you want to plant</h2><ul>{plans}</ul>{PLANS_END}</section>

  <section class="why wrap" id="why">
    <div class="why-pics"><span class="ph a" data-grow>{photo('wood-heart', 'Freshly cut sandalwood with the yellow heartwood showing at its centre', '(max-width:1000px) 90vw, 44vw', (640, 1200), 1200, 964)}</span><span class="ph b" data-grow style="--i:2">{photo('wood-logs', 'Cut and numbered sandalwood logs stacked on a truck', '(max-width:1000px) 60vw, 30vw', (800, 1600), 1600, 720)}</span></div>
    <div class="why-tx"><h2>Sandalwood on land you own</h2>{WHY_LEAD}<ul data-light>{points}</ul>{WHY_LINK}</div>
    {QUOTE}
  </section>

  <section class="work wrap"><h2>See what we’ve planted</h2><ul>{work_rows()}</ul><a class="link" href="/our-work/">See all our projects {ARW}</a></section>

  <section class="rev">
    <div class="rev-bg">{wall('hero-wall', 1200, 2400, 2400, 1440, 'class="wall" loading=lazy decoding=async')}</div>
    <div class="wrap"><h2>What our clients say</h2><div class="pass" aria-hidden="true"></div><ul>{reviews}</ul><a class="link" href="/about/reviews/">See all reviews {ARW}</a></div>
  </section>

  <section class="ppl"><div class="wrap">{TEAM}<ul class="ppl-grid">{ppl}</ul>{SSI}</div></section>

  {LEARN}

  <section class="sand" id="sandaura"><div class="wrap">
    <div class="sand-pic" data-grow>{photo('sa-03', 'A Sandaura perfume bottle held in front of a terracotta wall', '(max-width:1000px) 92vw, 45vw', (900, 1733), 1733, 2600)}</div>
    {SAND_TX}
  </div></section>

  <section class="talk end" id="talk">
    <div class="hero-bg">{wall('end-wall', 1000, 2000, 2000, 1080, 'class="wall" loading=lazy decoding=async')}</div>
    <img src="{I}end-leaf-2000.webp" srcset="{I}end-leaf-1000.webp 1000w, {I}end-leaf-2000.webp 2000w" sizes="(max-width:700px) 120vw, 70vw" width="2000" height="1080" alt="" class="leaf" loading=lazy decoding=async data-breeze>
    <div class="wrap"><div class="talk-tx"><h2>Ready to talk?</h2><p class="lead">Share a few details and our team will call you.</p>{OR}</div>{FORM}</div>
  </section>
'''
    leaf = '<p class="credit">Leaf photo: P Jeganathan, <a href="https://creativecommons.org/licenses/by/4.0/">CC BY 4.0</a>.</p>'
    page('terracotta', '1-terracotta', main, credit=leaf)


# ---------------------------------------------------------------- Bare land
CORD = '<span class="cord" aria-hidden="true"><svg viewBox="0 0 1000 40" preserveAspectRatio="none"><path d="M0 20Q500 20 1000 20" vector-effect="non-scaling-stroke"/></svg></span>'


def bare_land():
    owner = ('landowners', 'owner-land', [640, 1200], 1200, 1494, 'A man looking out over bare land at sunrise', *WHO[0][6:])
    people = [owner, *WHO[1:]]
    who = ''.join(f'<li><a href="/who-we-help/{u}/" data-to="{i}"><span class="ph">{who_photo(n, ws, w, h, a, "104px")}</span><span class="tx"><b>{t}</b><span class="d">{d}</span></span>{ARW}</a>{CORD}</li>' for i, (u, n, ws, w, h, a, t, d) in enumerate(people))
    panes = ''.join(f'<div data-pic="{i}"{" class=is-on" if i == 0 else ""}>{who_photo(n, ws, w, h, "", "(max-width:1000px) 1px, 70vw")}</div>' for i, (u, n, ws, w, h, *_) in enumerate(people))
    ground = {'land': ('ground0', (500, 1000), 1000, 1250, 'Freshly cleared red land'), **{k: SVC_PHOTOS[k] for k in ('plant', 'care', 'mature', 'train', 'advice')}}
    svc = ''.join(f'<li id="{i}" style="--i:{k}"><a href="/services/{u}/"><span class="ph">{pic(ground[c][0], "(max-width:700px) 50vw, (max-width:1000px) 60vw, 40vw", ground[c][1], *ground[c][2:])}</span><span class="tx"><h3>{n}</h3><span>{d}</span>{price(pr)}{ARW}</span></a></li>' for k, (i, c, _, n, u, d, pr) in enumerate(SVC))
    ppl = ''.join(f'<li>{portrait(k, n)}<div>{person(k, n, r, d)}</div></li>' for k, n, r, d in PPL)
    land = lambda n, extra: f'<img src="{I}{n}-2400.webp" srcset="{I}{n}-1200.webp 1200w, {I}{n}-2400.webp 2400w" sizes="(max-width:700px) 240vw, 125vw" width="2400" height="1350" alt="" {extra}>'
    main = f'''
  <section class="hero" data-field><div class="stage">
    {land('land', 'class="land-img" fetchpriority=high')}
    {land('landeve', 'class="land-img eve" loading=lazy decoding=async')}
    <canvas aria-hidden="true"></canvas>
    <div class="wrap sky">{H1}{LEAD}{ACTS}</div>
  </div></section>
  <section class="proof" aria-label="RISPL in numbers"><div class="wrap"><dl>{numbers}</dl></div>{STRIP}</section>

  <section class="who wrap" data-swap>
    <div class="who-tx"><h2>Which one are you?</h2>{CORD}<ul>{who}</ul></div>
    <div class="who-pic" aria-hidden="true">{panes}</div>
  </section>

  <section class="svc"><div class="wrap"><h2>Everything your sandalwood needs</h2></div><ul class="ground">{svc}</ul></section>

  <section class="plans wrap"><h2>Choose how you want to plant</h2><ul>{plans}</ul>{PLANS_END}</section>

  <section class="why" id="why"><div class="wrap why-in">
    <div class="ring-col"><div class="rings">{photo('rings', 'Close view of the growth rings inside a tree trunk', '(max-width:1000px) 100vw, 62vw', (900, 2400), 2400, 1594)}<svg viewBox="0 0 100 100" aria-hidden="true"><circle cx="50" cy="50" r="49.6"/></svg></div></div>
    <div class="why-tx"><h2>Sandalwood on land you own</h2>{WHY_LEAD}<ul>{points}</ul>{WHY_LINK}</div>
  </div>{QUOTE}</section>

  <section class="work"><div class="wrap"><h2>See what we’ve planted</h2><ul>{work_rows()}</ul><a class="link" href="/our-work/">See all our projects {ARW}</a></div></section>

  <section class="rev"><div class="wrap row-head"><h2>What our clients say</h2><a class="link" href="/about/reviews/">See all reviews {ARW}</a></div><ul>{reviews}</ul></section>

  <section class="ppl"><div class="wrap">{TEAM}</div><div class="stand"><ul class="wrap">{ppl}</ul></div><div class="base"><div class="wrap">{SSI}</div></div></section>

  {LEARN}

  <section class="sand" id="sandaura">{photo('sa-dark', 'A dark gift box with sandalwood and two small bottles of oil in a beam of light', '100vw', (900, 2400), 2400, 1600, 'sand-img')}<div class="wrap">{SAND_TX}</div></section>

  <section class="talk end" id="talk">{land('landeve', 'class="land-img" loading=lazy decoding=async')}
    <div class="wrap"><div class="talk-tx"><h2>Ready to talk?</h2><p class="lead">Share a few details and our team will call you.</p>{OR}</div>{FORM}</div>
  </section>
'''
    page('bare-land', '4-bare-land', main, credit='<p class="credit">Tree ring photo: James St. John, <a href="https://creativecommons.org/licenses/by/2.0/">CC BY 2.0</a>.</p>')


# ---------------------------------------------------------------- Treetops
def treetops():
    who = ''.join(f'<li class="c{i}"><a href="/who-we-help/{u}/"><span class="ph">{who_photo(n, ws, w, h, a, "(max-width:1000px) 130vw, 90vw" if w > h else "(max-width:1000px) 60vw, 44vw")}</span><b>{t}</b><span class="d">{d}</span></a></li>' for i, (u, n, ws, w, h, a, t, d) in enumerate(WHO))
    svc = ''.join(f'<li id="{i}"><a href="/services/{u}/"><h3>{n}</h3><span class="ph">{pic(SVC_PHOTOS[c][0], "(max-width:700px) 40vw, 18vw", SVC_PHOTOS[c][1], *SVC_PHOTOS[c][2:])}</span><span class="d">{d} {price(pr)}</span>{ARW}</a></li>' for i, c, _, n, u, d, pr in SVC)
    ppl = ''.join(f'<li><span class="ph">{portrait(k, n)}</span><div>{person(k, n, r, d)}</div></li>' for k, n, r, d in PPL)
    main = f'''
  <section class="fall"><div class="drop">
    <div class="hero" data-film>
      <div class="film"><video muted loop playsinline preload="none" poster="{I}film-1600.webp" data-src="{I}treetops.mp4" aria-hidden="true" tabindex="-1"></video></div>
      <div class="wrap hero-in">{H1}<div class="hero-row">{LEAD}{ACTS}</div></div>
      <button class="film-btn" type="button" hidden>Pause film</button>
    </div>
    <img class="crown ca" src="{I}crown-a.webp" width="1600" height="900" alt="" aria-hidden="true" decoding="async">
    <img class="crown cb" src="{I}crown-b.webp" width="1400" height="788" alt="" aria-hidden="true" decoding="async">
    <div class="floor" role="group" aria-label="RISPL in numbers"><img src="{I}trunks-1600.webp" srcset="{I}trunks-800.webp 800w, {I}trunks-1600.webp 1600w" sizes="(max-width:700px) 385vw, (max-width:1000px) 256vw, 112vw" width="1600" height="900" alt="" class="floor-img" decoding=async><div class="wrap"><dl>{numbers}</dl></div></div>
  </div></section>
  <section class="band" aria-label="What we do for you">{STRIP}</section>

  <section class="who"><h2 class="wrap">Which one are you?</h2><ul>{who}</ul></section>

  <section class="svc"><div class="wrap"><h2>Everything your sandalwood needs</h2><ul>{svc}</ul></div></section>

  <section class="plans"><h2 class="wrap">Choose how you want to plant</h2><ul>{plans}</ul><div class="wrap">{PLANS_END}</div></section>

  <section class="why" id="why">
    <div class="wrap"><h2>Sandalwood on land you own</h2><div class="why-in">{WHY_LEAD}<ul>{points}</ul>{WHY_LINK}</div></div>
    <div class="why-pic">{photo('wood-heart', 'Freshly cut sandalwood with the yellow heartwood showing at its centre', '(max-width:1000px) 100vw, 52vw', (640, 1200), 1200, 964)}</div>
    {QUOTE}
  </section>

  <section class="work"><div class="wrap row-head"><h2>See what we’ve planted</h2><a class="link" href="/our-work/">See all our projects {ARW}</a></div><ul>{work_rows()}</ul></section>

  <section class="rev"><img src="{I}canopy-2048.webp" srcset="{I}canopy-900.webp 900w, {I}canopy-2048.webp 2048w" sizes="100vw" width="2048" height="1365" alt="" class="rev-img" loading=lazy decoding=async><div class="wrap"><h2>What our clients say</h2><ul>{reviews}</ul><a class="link" href="/about/reviews/">See all reviews {ARW}</a></div></section>

  <section class="ppl"><div class="wrap">{TEAM}</div><ul class="ppl-grid">{ppl}</ul><div class="wrap">{SSI}</div></section>

  {LEARN}

  <section class="sand" id="sandaura">{SAND_TX}
    <div class="sand-pic p1">{photo('sa-hand', 'A hand holding a Sandaura perfume bottle among green leaves', '(max-width:1000px) 49vw, 33vw', (900, 1733), 1733, 2600)}</div>
    <div class="sand-pic p2">{photo('sa-dark2', 'A dark gift box with sandalwood and two small bottles of oil', '(max-width:1000px) 100vw, 72vw', (900, 2400), 2400, 1600)}</div>
  </section>

  <section class="talk end" id="talk"><div class="wrap"><div class="talk-tx"><h2>Ready to talk?</h2><p class="lead">Share a few details and our team will call you.</p>{OR}</div>{FORM}</div></section>
'''
    page('treetops', '6-treetops', main, light_logo=True, credit='<p class="credit">Forest canopy photo: Pablo Jimenez, CC0.</p>')


if __name__ == '__main__':
    terracotta()
    bare_land()
    treetops()

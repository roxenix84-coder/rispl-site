"""Our Work, and a page for every project."""
import block_print as bp
from kit import ARW, more, page_top, photos, prnt, shot, talk, trail

HUB = ('Our Work', '/our-work/')
PLAY = '<svg class="play" viewBox="0 0 48 48" aria-hidden="true"><circle cx="24" cy="24" r="23"/><path d="M19 15l15 9-15 9z"/></svg>'
CHECK = ('Land Suitability Check', '/services/land-suitability-check/')
PLANT = ('Sandalwood Planting', '/services/sandalwood-planting/')
LAND, TEMPLE, BUILDER = 'land', 'temple', 'builder'

# one line each: what the project is, what they wanted, what we did, how it's going, films (YouTube id, length), photos
PROJECTS = [
    dict(slug='kanchi-kamakoti-peetam', name='Sri Kanchi Kamakoti Peetam', state='Tamil Nadu', kind=TEMPLE, card='10 acres on the Peetam’s land',
         facts=[('Land', '10 acres'), ('Planted', '2025'), ('For', 'A religious institution')], wanted='The Peetam wished to grow sandalwood on its own land.',
         did=['Planned and planted 10 acres', 'Brought the plants, the labour and a technical team'], now='The Peetam has room to plant more.', used=[PLANT], films=[('R-wgV3fQRlU', '4:34'), ('hHYDEG2g6vo', '6:00')],
         pics=[('v-kanchi1', .8, 'People planting a sandalwood plant in a pit ringed with flowers'), ('v-kanchi2', .8, 'A planting ceremony among tall trees'), ('v-kanchi3', .8, 'A prayer beside flower-ringed planting pits')],
         title='Sri Kanchi Kamakoti Peetam Sandalwood Plantation | RISPL', desc='Ten acres of sandalwood planted for Sri Kanchi Kamakoti Peetam in Tamil Nadu, on the Peetam’s own land.'),
    dict(slug='kanpur', name='Kanpur', state='Uttar Pradesh', kind=LAND, card='10 acres, planted in 2023',
         facts=[('Land', '10 acres'), ('Planted', '2023'), ('For', 'A landowner')], wanted='A doctor wanted to know if sandalwood would grow on family land.',
         did=['Tested the soil and studied the site', 'Designed the plantation', 'Planted 10 acres'], now='After a year of good growth, the owner planted more.', used=[CHECK, PLANT], films=[('abRTQZYOf0w', '3:04')],
         pics=[('f-kanpur1', .5625, 'Water running between rows of newly planted sandalwood'), ('f-kanpur3', .5625, 'Young trees growing under a cloudy sky'), ('f-kanpur2', .5625, 'A freshly watered row of young sandalwood')],
         title='Kanpur: Sandalwood Plantation in Uttar Pradesh | RISPL', desc='A doctor in Kanpur wanted to know if sandalwood would grow on family land. We tested the soil and planted 10 acres.'),
    dict(slug='saptha-ventures', name='Saptha Ventures', state='Andhra Pradesh', kind=BUILDER, card='A 40-acre plantation, planned under a formal agreement',
         facts=[('Land', '40 acres planned'), ('For', 'A developer')], wanted='A large sandalwood plantation, done with scientific guidance.',
         did=['Signed a formal agreement to develop 40 acres', 'Started with a first phase of 10 acres'], now='', used=[PLANT], films=[('g_qrkGHCkRk', '0:42')],
         pics=[('v-saptha1', 1.5, 'Rows of young plants laid out on site'), ('v-saptha2', .75, 'Workers planting along a line on red earth')],
         title='Saptha Ventures: Sandalwood Plantation in Andhra Pradesh | RISPL', desc='A 40-acre sandalwood plantation in Andhra Pradesh, planned under a formal agreement and started with a first phase of 10 acres.'),
    dict(slug='karnashree-farms', name='Karnashree Farms', state='Karnataka', kind=BUILDER, card='300-plot villa project',
         facts=[('Project', '300 villa plots'), ('For', 'A developer')], line='Sandalwood and other trees planned around 300 villa plots in Karnataka.', used=[PLANT], films=[('ZPSMzR07umY', '0:57')],
         pics=[('v-karna1', 1.5, 'A line of young trees on red land at dusk'), ('v-karna2', .75, 'A worker watering a newly planted sandalwood plant')],
         title='Karnashree Farms: Sandalwood for Villas in Karnataka | RISPL', desc='Sandalwood and other trees planned around 300 villa plots at Karnashree Farms, Karnataka.'),
    dict(slug='kalinga-farms', name='Kalinga Farms', state='Odisha', kind=LAND, card='5-acre pilot',
         facts=[('Land', '5 acres'), ('For', 'A landowner')], line='A 5-acre pilot in Odisha, with our support from start to finish.', used=[PLANT], films=[('AUkg-kla0WY', '0:42'), ('5UJyJ730THk', '2:19')],
         pics=[('v-odisha2', .75, 'A worker dipping a young plant’s roots in water'), ('v-odisha1', 1.5, 'Three men standing on cleared land ringed by trees')],
         title='Kalinga Farms: Sandalwood Plantation in Odisha | RISPL', desc='A 5-acre sandalwood pilot at Kalinga Farms in Odisha, with RISPL’s support from start to finish.'),
    dict(slug='kumbakonam', name='Kumbakonam', state='Tamil Nadu', kind=TEMPLE, card='Temple planting, 2026',
         facts=[('Planted', '2026'), ('For', 'A temple')], line='A temple planting in Tamil Nadu, 2026.', used=[PLANT], films=[],
         pics=[('v-kumb2', .75, 'Three men holding a sandalwood plant beside a pit ringed with flowers'), ('v-kumb1', 1.5, 'A group blessing young sandalwood plants before planting')],
         title='Kumbakonam: Temple Sandalwood Planting in Tamil Nadu | RISPL', desc='Photos from a temple sandalwood planting in Kumbakonam, Tamil Nadu, in 2026.'),
    dict(slug='madanapalle', name='Madanapalle', state='Andhra Pradesh', kind=LAND, card='5 acres',
         facts=[('Land', '5 acres'), ('For', 'A landowner')], line='5 acres of sandalwood in Andhra Pradesh.', used=[PLANT], films=[('6MpCIop3gYI', '1:06')],
         pics=[('f-madanapalle1', .5625, 'Two men settling a young plant into red soil while others watch'), ('f-madanapalle3', .5625, 'A man watering a young plant as another looks on'), ('f-madanapalle2', .5625, 'A machine digging a trench in red soil')],
         title='Madanapalle: Sandalwood Plantation in Andhra Pradesh | RISPL', desc='Five acres of sandalwood planted in Madanapalle, Andhra Pradesh. See the photos and the film.'),
    dict(slug='mysore', name='Mysore', state='Karnataka', kind=LAND, card='A young IT professional’s plantation',
         facts=[('For', 'A landowner')], line='A young IT professional wanted good plants and modern methods. We planted to that plan.', used=[PLANT], films=[('RvrmzA7YfLg', '0:48')],
         pics=[('f-mysore1', .5625, 'A row of young sandalwood plants in red soil'), ('f-mysore2', .5625, 'Young plants in lines on sloping land'), ('f-mysore3', .5625, 'A young tree with a belt of taller trees behind it')],
         title='Mysore: Sandalwood Plantation in Karnataka | RISPL', desc='A young IT professional in Mysore wanted good sandalwood plants and modern methods. We planted to that plan.'),
    dict(slug='chandan-vatika', name='Chandan Vatika, Kanpur', state='Uttar Pradesh', kind=LAND, card='A private sandalwood farm',
         facts=[('For', 'A landowner')], line='A private sandalwood farm in Kanpur, planted with our technical support.', used=[PLANT], films=[('LRlbCN7oelc', '0:43'), ('4XmF89d-oE8', '2:05')],
         pics=[('f-vatika1', .5625, 'A man bending to plant a young sandalwood plant'), ('f-vatika3', .5625, 'Freshly ploughed rows, ready to plant'), ('f-vatika2', .5625, 'A digger levelling sandy land')],
         title='Chandan Vatika: Sandalwood Farm in Kanpur | RISPL', desc='Chandan Vatika, a private sandalwood farm in Kanpur, Uttar Pradesh, planted with RISPL’s technical support.'),
    dict(slug='udupi', name='Udupi', state='Karnataka', kind=LAND, card='Where our CEO first planted sandalwood',
         facts=[('For', 'Our CEO')], line='Where Rajan B Shetty first planted sandalwood, before leading RISPL.', used=[], films=[('QqhUs9iswVo', '0:37')],
         pics=[('f-udupi1', .5625, 'Young trees in lines under palm trees'), ('f-udupi3', .5625, 'Young plants growing beside coconut trees'), ('f-udupi2', .5625, 'Rows of young trees on red soil')],
         title='Udupi: Rajan B Shetty’s First Sandalwood Planting | RISPL', desc='The land in Udupi, Karnataka, where Rajan B Shetty first planted sandalwood, before leading RISPL.'),
    dict(slug='shirdi', name='Shirdi', state='Maharashtra', kind=TEMPLE, card='Charitable project',
         facts=[('For', 'A temple')], line='A priest wanted sandalwood on temple land. We surveyed it, donated plants and shared a planting plan.', used=[], films=[('yOZWRreGeWc', '0:59')],
         pics=[('f-shirdi3', .5625, 'A group of people talking on dry farmland during a site survey'), ('f-shirdi2', .5625, 'People meeting inside a temple hall')],
         title='Shirdi: A Charitable Sandalwood Project in Maharashtra | RISPL', desc='A priest in Shirdi wanted sandalwood on temple land. We surveyed it, donated plants and shared a planting plan.'),
]
SIZES = {'kanchi-kamakoti-peetam': 'w-40', 'kanpur': 'w-20'}


def full_name(p):
    return f'{p["name"]}, {p["state"]}'


def card(p):
    size = SIZES.get(p['slug'], 'w-12' if p['pics'][0][0].startswith('f-') else 'w-30')
    pics = p['pics'] if size != 'w-12' else p['pics'][:1]
    pics = p['pics'][:2] if size == 'w-20' else pics
    return f'<li class="{size}" data-kind="{p["kind"]}">{photos("Photos of " + full_name(p), *pics)}<h3><a href="/our-work/{p["slug"]}/">{full_name(p)}</a></h3><p>{p["card"]}</p></li>'


KINDS = [('all', 'All'), (LAND, 'Landowners'), (TEMPLE, 'Temples, maths and trusts'), (BUILDER, 'Developers')]
hub = f'''<main id="main" class="our-work">
  <section class="seen"><div class="wrap">
    {trail('Our Work')}
    <h1>See what we’ve planted</h1>
    <p class="lead">Real projects, on real land. Find one like yours.</p>
    <dl><div><dt>projects</dt><dd>11</dd></div><div><dt>States</dt><dd>6</dd></div><div><dt>acres</dt><dd>50+</dd></div></dl>
  </div></section>
  <section class="work all"><div class="wrap"><h2 class="vh">Our projects</h2>
    <div class="pick" role="group" aria-label="Show projects for" data-pick hidden>{''.join(f'<button type="button" data-show="{k}" aria-pressed="{"true" if k == "all" else "false"}">{t}</button>' for k, t in KINDS)}</div>
    <ul>{''.join(map(card, PROJECTS))}</ul>
    <p class="safe">To help keep the trees safe, we don’t share exact locations.</p>
  </div></section>
  <section class="rev"><div class="wrap">
    <h2>What our clients say</h2>
    <ul>{bp.rev}</ul>
    {more('See all reviews', '/about/reviews/')}
  </div></section>
  {talk()}
</main>'''


def film(p):
    if not p['films']:
        return ''
    one = len(p['films']) == 1
    links = ''.join(f'<li><a href="https://youtu.be/{i}">{PLAY}<span><b>{"Watch the film" if one else "Watch part " + str(n)}</b><span>{t}</span></span></a></li>' for n, (i, t) in enumerate(p['films'], 1))
    return f'<ul class="films">{links}</ul>'


def project(p, after):
    facts = ''.join(f'<div><dt>{a}</dt><dd>{b}</dd></div>' for a, b in p['facts'])
    if 'wanted' in p:
        parts = [('What they wanted', f'<p>{p["wanted"]}</p>'), ('What we did', f'<ul>{"".join(f"<li>{d}</li>" for d in p["did"])}</ul>')]
        parts += [('How it’s going', f'<p>{p["now"]}</p>')] if p['now'] else []
        story = f'<section class="story"><div class="wrap">{"".join(f"<div><h2>{a}</h2>{b}</div>" for a, b in parts)}</div></section>'
    else:
        story = f'<section class="story short"><div class="wrap"><p class="big say">{p["line"]}</p></div></section>'
    used = f'<div><h2>Services used</h2><p>{"".join(more(n, u) for n, u in p["used"])}</p></div>' if p['used'] else ''
    thumb = shot(*after['pics'][0])
    return f'''<main id="main" class="project">
  <section class="pj-top"><div class="wrap">
    <div>{trail(p['name'], HUB)}<h1>{p['name']}</h1><p class="lead">{p['state']}</p></div>
    <dl>{facts}</dl>
  </div></section>
  <section class="pj-ph n{len(p['pics'])}">{photos('Photos of ' + full_name(p), *p['pics'])}</section>
  {story}
  <section class="more-of"><div class="wrap">{film(p)}{used}<p class="safe">To help keep the trees safe, we don’t share exact locations.</p></div></section>
  <a class="other" href="/our-work/{after['slug']}/">{thumb}<span class="other-tx"><span>See another project</span><b class="big">{full_name(after)} {ARW}</b></span></a>
  {talk(heading='Have land like this? Tell us about it')}
</main>'''


PAGES = [{'path': '/our-work/', 'name': 'Our Work', 'title': 'Our Sandalwood Plantations Across India | RISPL', 'desc': 'See sandalwood plantations we’ve planned and planted for landowners, temples, maths, trusts and builders across India.', 'main': hub, 'crumbs': []}]
PAGES += [{'path': f'/our-work/{p["slug"]}/', 'name': p['name'], 'title': p['title'], 'desc': p['desc'], 'crumbs': [HUB], 'main': project(p, PROJECTS[(i + 1) % len(PROJECTS)])} for i, p in enumerate(PROJECTS)]

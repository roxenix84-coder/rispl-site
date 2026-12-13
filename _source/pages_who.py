"""Who We Help: five pages, one for each kind of visitor."""
from kit import more, next_step, page_top, photos, pic, prnt, symbol, talk
from pages_services import tree

# ------------------------------------------------------------------ Landowners: a plant grows as each worry is answered
DOUBTS = [('Will it grow on my land?', 'We’ll visit, test your soil and tell you honestly.', 'Land Suitability Check', '/services/land-suitability-check/'),
          ('Who does the work?', 'We plant it and train your caretaker. We can look after it every year too.', 'Sandalwood Planting', '/services/sandalwood-planting/'),
          ('Who owns the trees?', 'You do. Our fee pays for our work.', 'Ownership and fees', '/about/ownership-and-fees/'),
          ('How long will it take?', 'Plan for 15 to 30 years or more. Sandalwood suits people who think long term.', 'Is it worth it?', '/learn/is-sandalwood-farming-worth-it/'),
          ('What about theft?', 'It’s a real worry. We can help you set up security.', 'Plantation Care', '/services/plantation-care/')]
landowners = f'''<main id="main" class="landowners">
  <section class="over">
    <div class="ph">{pic('ourland', '100vw', [800, 1200, 1600, 2400], 2400, 1350, 'Red farmland prepared for planting, with a line of trees behind', False)}</div>
    <div class="over-tx">{page_top('Landowners', (), 'Grow sandalwood on your land', 'You have the land. We have the scientists, the plants and the people to plant it and look after it.', 'Tell us about your land', 'bare')}</div>
  </section>
  <section class="doubts wrap" aria-labelledby="doubts-h">
    <h2 id="doubts-h">What you may be wondering</h2>
    <ol>{''.join(f'<li data-see style="--n:{i}">{prnt("sprig")}<h3 class="big">{q}</h3><div><p>{a}</p>{more(l, u)}</div></li>' for i, (q, a, l, u) in enumerate(DOUBTS, 1))}</ol>
  </section>
  <section class="family"><div class="wrap">
    <div><h2>Deciding with your family or CA?</h2><p class="lead">Send them Ownership and fees. It’s one page, and it’s easy to print.</p></div>
    <a class="sheet" href="/about/ownership-and-fees/"><span class="sheet-in"><b class="big">Who owns what, and what you pay for</b><i></i><i></i><i></i><i></i><i></i><u>Ownership and fees</u></span></a>
  </div></section>
  <section class="proof one"><div class="wrap">
    {photos('Photos of Kanpur, Uttar Pradesh', ('f-kanpur1', .5625, 'Water running between rows of newly planted sandalwood'), ('f-kanpur3', .5625, 'Young trees growing under a cloudy sky'))}
    <div class="proof-tx"><h3>Kanpur, Uttar Pradesh</h3><p class="lead">A doctor planted 10 acres with us in 2023, then planted more.</p>{more('See the Kanpur project', '/our-work/kanpur/')}
    <blockquote><p>“Post my training, I opted for my Sandalwood plantation of 10 acres at Mysore. Their plant quality and genetics are too good.”</p></blockquote><p class="by"><b>Vishweshwar Badgeri</b><span>Mysore</span></p></div>
  </div></section>
  {next_step('Every State has its own rules', 'See your State', '/sandalwood-farming/', 'seed', 'dark')}
  {talk()}
</main>'''


# ------------------------------------------------------------------ Temples: the flower rings around the planting pits
def rings():
    """The flower rings people lay around a sandalwood pit, as a print."""
    out = []
    for r, n, size, cls in ((150, 20, 46, 'a'), (215, 30, 44, 'b'), (278, 40, 42, 'a'), (338, 50, 38, 'c')):
        petals = ''.join(f'<use href="#y-drop" x="{-size / 2:g}" y="{-r - size:g}" width="{size}" height="{size}" transform="rotate({360 / n * i:.1f})"/>' for i in range(n))
        out.append(f'<g class="{cls}">{petals}</g>')
    return f'<svg class="rings" viewBox="-390 -390 780 780" aria-hidden="true"><defs>{symbol("drop")}{symbol("sprig")}</defs>{"".join(out)}<use class="s" href="#y-sprig" x="-62" y="-118" width="124" height="236"/></svg>'


TEMPLE_STEPS = ['We visit and check the land.', 'We write a proposal your trustees can review and discuss.', 'We plant, and train the people who’ll look after the grove.', 'We can care for the trees every year.']
temples = f'''<main id="main" class="temples">
  {page_top('Temples, maths and trusts', (), 'A sandalwood grove for your temple, math or trust', 'Sandalwood has been part of worship for generations. We help temples, maths and trusts grow it on their own land.', 'Tell us about your land', 'top-photo top-left', f'<div class="ph">{pic("v-kanchi3", "(max-width:800px) 100vw, 46vw", [480, 720], 720, 900, "A prayer beside flower-ringed planting pits", False)}</div>')}
  <section class="ringed"><div class="wrap">
    <div data-see class="ring-box">{rings()}</div>
    <div><h2>How we help</h2><ol>{''.join(f'<li>{s}</li>' for s in TEMPLE_STEPS)}</ol></div>
  </div></section>
  <section class="trustees"><div class="wrap"><h2>Before your trustees decide</h2>
    <p class="big say">The land and the trees stay with the trust.</p>
    <p class="lead">The proposal covers the plan, the costs, who does what, and any approvals your trust may need to ask for.</p>{more('Ownership and fees', '/about/ownership-and-fees/')}</div></section>
  <section class="wide-proof"><div class="ph">{pic('w-kumbakonam', '100vw', [900, 1800], 1800, 1014, 'A temple group seated on marble steps around a young sandalwood plant')}</div>
    <div class="wrap duo"><div><h3>Sri Kanchi Kamakoti Peetam, Tamil Nadu</h3><p>The Peetam wanted sandalwood on its own land. We planted 10 acres.</p>{more('See the Kanchi project', '/our-work/kanchi-kamakoti-peetam/')}</div><div><h3>A temple in Shirdi, Maharashtra</h3><p>A charitable project. We surveyed the land, donated plants and shared a planting plan.</p>{more('See the Shirdi project', '/our-work/shirdi/')}</div></div>
  </section>
  {next_step('Planning a community project?', 'For companies and NGOs', '/who-we-help/companies-and-ngos/', 'teach')}
  {talk('Plan a project', mark='offer')}
</main>'''


# ------------------------------------------------------------------ Real estate: site plans
def spr(x, y, s=34):
    return f'<use href="#y-sprig" x="{x - s / 2:g}" y="{y - s:g}" width="{s}" height="{s}"/>'


def villas():
    o = ['<path class="road" d="M210 0V340M0 170H420"/>']
    for x in (0, 100, 244, 344):
        for y in (4, 80, 200, 276):
            o.append(f'<rect class="plot" x="{x}" y="{y}" width="76" height="60"/><rect class="house" x="{x + 10}" y="{y + 18}" width="28" height="26"/>{spr(x + 58, y + 50, 40)}')
    return ''.join(o)


def farm():
    o = []
    for col in range(3):
        for row in range(2):
            x, y = col * 144, row * 176
            o.append(f'<rect class="plot" x="{x}" y="{y}" width="132" height="164"/>')
            o += [spr(x + 24 + i * 28, y + 42 + j * 37, 32) for i in range(4) for j in range(4)]
    return ''.join(o)


def estate():
    path = 'M-10 300C70 300 70 210 150 210S240 110 320 110S390 60 430 40'
    spots = [(40, 250), (84, 190), (28, 170), (120, 160), (70, 110), (176, 150), (226, 90), (150, 92), (20, 70), (100, 50), (280, 60), (200, 40), (130, 290), (200, 270), (250, 220), (300, 280), (340, 210), (390, 260), (290, 180), (380, 160), (360, 320), (240, 330), (160, 340), (410, 110)]
    return f'<path class="road" d="{path}"/><rect class="house" x="330" y="16" width="56" height="38"/>' + ''.join(spr(x, y, 44) for x, y in spots)


def plan(inner):
    return f'<svg class="plan" viewBox="-4 -4 428 348" aria-hidden="true">{inner}</svg>'


KINDS = [(villas, 'Villas and gated homes', 'Sandalwood on plots, avenues and shared land.'), (estate, 'Estates and resorts', 'A sandalwood grove your guests can walk through.')]
BUILD = ['Survey the site and mark where sandalwood can grow.', 'Plan the planting, in phases if you need it.', 'Plant sandalwood with the right helper plants.', 'Look after the trees under a yearly contract.']
BUYERS = [('Who owns each tree?', 'Whoever owns the land it stands on.'), ('Will it make money?', 'We don’t promise returns.'), ('How long will it take?', 'Plan for 15 to 30 years or more.'), ('Who looks after it?', 'We can, under a yearly contract.')]
builders = f'''<main id="main" class="builders">
  {page_top('Real estate and builders', (), 'Make sandalwood part of your project', 'Building villas, selling farmland or running an estate? We plan, plant and look after the sandalwood. Your team gets on with the project.', 'Tell us about your project', 'top-photo', f'<div class="ph">{pic("w-karnashree-v7", "(max-width:800px) 100vw, 46vw", [480, 720], 720, 1280, "Painting a RISPL boundary stone", False)}</div>')}
  <section class="kinds"><svg width="0" height="0" aria-hidden="true">{symbol('sprig')}</svg><div class="wrap"><h2>Pick your project</h2>
    <ul>{''.join(f'<li>{plan(f())}<h3>{t}</h3><p>{d}</p></li>' for f, t, d in KINDS)}</ul></div></section>
  <section class="does"><div class="wrap"><h2>What we do</h2><ol>{''.join(f'<li class="big">{b}</li>' for b in BUILD)}</ol></div></section>
  <section class="buyers"><div class="wrap"><div><h2>What your buyers will ask</h2>{prnt('advise')}</div><dl>{''.join(f'<div><dt class="big">{q}</dt><dd>{a}</dd></div>' for q, a in BUYERS)}</dl></div></section>
  <section class="work wrap trio"><h2>Projects like yours</h2><ul>
    <li>{photos('Photos of Saptha Ventures, Andhra Pradesh', ('v-saptha1', 1.5, 'Rows of young plants laid out on site'))}<h3><a href="/our-work/saptha-ventures/">Saptha Ventures, Andhra Pradesh</a></h3><p>A 40-acre sandalwood plantation, planned under a formal agreement.</p></li>
    <li>{photos('Photos of Karnashree Farms, Karnataka', ('v-karna1', 1.5, 'A line of young trees on red land at dusk'))}<h3><a href="/our-work/karnashree-farms/">Karnashree Farms, Karnataka</a></h3><p>Sandalwood and other trees for a 300-plot villa project.</p></li>
    <li>{photos('Photos of Kalinga Farms, Odisha', ('v-odisha1', 1.5, 'Three men standing on cleared land ringed by trees'))}<h3><a href="/our-work/kalinga-farms/">Kalinga Farms, Odisha</a></h3><p>A 5-acre pilot on the owner’s land.</p></li></ul></section>
  {next_step('What planting costs', 'See Gold and Premium', '/services/sandalwood-planting/', 'planter')}
  {talk('Plan a project', 'Tell us about your project')}
</main>'''

# ------------------------------------------------------------------ Growers: say what's wrong, go straight there
CHOICES = [('My trees look unwell', 'We’ll find out why and tell you what to do.', 'Plantation Care', '/services/plantation-care/'),
           ('I want someone to look after them', 'Our team can care for them under a yearly contract.', 'Plantation Care', '/services/plantation-care/'),
           ('I want to know if they’re mature', 'We’ll check how much heartwood has formed.', 'Tree Maturity Check', '/services/tree-maturity-check/'),
           ('I’m worried about theft', 'We can help you set up security.', 'How to protect sandalwood from theft', '/learn/guides/protect-sandalwood-from-theft/'),
           ('I want to learn to do it myself', 'Join a two-day training.', 'Sandalwood Training', '/services/training/'),
           ('I just have a question', 'Ask one of our scientists.', 'Expert Advice', '/services/expert-advice/')]
growers = f'''<main id="main" class="growers">
  <section class="beside">
    <div class="ph">{pic('young-trees', '(max-width:1000px) 100vw, 42vw', [800, 1600], 1600, 1200, 'Young trees standing in rows on red soil', False)}</div>
    <div class="beside-tx">{page_top('Sandalwood growers', (), 'Already growing sandalwood?', 'Whether your trees are two years old or twenty, we’ll help you understand how they’re doing and what to do next.', 'Tell us about your trees', 'bare')}
      <h2>What do you need?</h2>
      <ul class="choose">{''.join(f'<li><a href="{u}"><b class="big">{q}</b><span>{a}</span><u>{l}</u></a></li>' for q, a, l, u in CHOICES)}</ul>
      <p><a class="link" href="/learn/guides/why-young-sandalwood-plants-die/">Why do young sandalwood plants die, and how do you save them?</a></p>
    </div>
  </section>
  <section class="pair alike"><div class="wrap">
    <div><h2>Age alone won’t tell you what a tree holds</h2><p class="lead">In one study of 20 watered trees chosen by researchers at 15 years, heartwood ranged from 5 to 30 kg a tree. In another, at 16 years, the average was under 6 kg, and some trees held almost none.</p></div>
    <div class="pair-fig" data-see role="img" aria-label="Two drawings of a cut trunk. The first has a small dark centre, 5 kg of heartwood. The second is mostly dark centre, 30 kg."><div aria-hidden="true">{tree(5)}<p><b>5 kg</b> heartwood</p></div><div aria-hidden="true">{tree(30)}<p><b>30 kg</b> heartwood</p></div></div>
  </div></section>
  {next_step('Wondering when to harvest?', 'How long sandalwood takes', '/learn/guides/how-long-sandalwood-takes/', 'elephant', 'dark')}
  {talk('Care for my trees', 'Tell us about your trees', mark='sun')}
</main>'''

# ------------------------------------------------------------------ Companies and NGOs: four tiles, like printed cloth
GIVE = [('seed', 'Check if it’ll work', 'We study the soil, climate and water first.'), ('teach', 'Train local farmers', 'Planting, watering, pests and long-term care.'), ('advise', 'Keep visiting', 'Our experts return to guide the farmers.'), ('sprig', 'Show what was done', 'A dated record of what was planted, for your report.')]
ngos = f'''<main id="main" class="ngos">
  {page_top('Companies and NGOs', (), 'Sandalwood for CSR and community projects', 'We help companies and NGOs plan sandalwood projects, plant them and train the farmers who’ll look after them.', 'Tell us about your project', 'top-photo', f'<div class="ph">{pic("planting-hands", "(max-width:800px) 100vw, 46vw", [640, 1200], 1200, 2133, "A woman pressing soil around a newly planted sandalwood plant", False)}</div>')}
  <section class="tiles" aria-labelledby="tiles-h"><div class="wrap"><h2 id="tiles-h">What we do</h2></div><ul>{''.join(f'<li data-see>{prnt(k)}<h3 class="big">{t}</h3><p>{d}</p></li>' for k, t, d in GIVE)}</ul></section>
  <section class="proof one"><div class="wrap">
    {photos('Photos of Shirdi, Maharashtra', ('f-shirdi3', .5625, 'A group of people talking on dry farmland during a site survey'), ('f-shirdi2', .5625, 'People meeting inside a temple hall'))}
    <div class="proof-tx"><h2>A charitable project in Shirdi</h2><p class="lead">We surveyed the land, donated plants and shared a planting plan.</p>{more('See the Shirdi project', '/our-work/shirdi/')}</div>
  </div></section>
  {next_step('Are you a temple or a trust?', 'For temples and trusts', '/who-we-help/temples-maths-and-trusts/', 'offer', 'dark')}
  {talk('Plan a project', 'Tell us about your project', mark='teach')}
</main>'''


def page(name, slug, title, desc, main):
    return {'path': f'/who-we-help/{slug}/', 'name': name, 'title': title, 'desc': desc, 'main': main, 'crumbs': []}


PAGES = [
    page('Landowners', 'landowners', 'Grow Sandalwood on Your Land: For Landowners | RISPL', 'Have land and thinking about sandalwood? We test your soil, plant it and look after it, led by sandalwood scientists.', landowners),
    page('Temples, maths and trusts', 'temples-maths-and-trusts', 'Sandalwood Plantation for Temples, Maths and Trusts | RISPL', 'We help temples, maths and trusts grow sandalwood on their land, from the first visit to a proposal for trustees, planting and care.', temples),
    page('Real estate and builders', 'real-estate', 'Sandalwood for Real Estate, Villas and Farmland | RISPL', 'We plan, plant and look after sandalwood for builders, villa projects and managed farmland.', builders),
    page('Sandalwood growers', 'sandalwood-growers', 'Help for Sandalwood Growers | RISPL', 'Already have sandalwood trees? Get help with tree health, maintenance, security, heartwood checks and training.', growers),
    page('Companies and NGOs', 'companies-and-ngos', 'CSR Tree Plantation with Sandalwood | RISPL', 'Sandalwood CSR projects for companies and NGOs: land checks, planting, farmer training and regular expert visits.', ngos),
]

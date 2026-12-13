"""Services, and the six services."""
import math

from kit import ARW, EMB, I, more, next_step, pic, prnt, talk, trail

HUB = ('Services', '/services/')


def top(name, aka, intro, button, cls, extra, mark=''):
    small = f'<p class="aka">{aka}</p>' if aka else ''
    return f'''<section class="top {cls}">
    <div class="top-tx">{trail(name, HUB)}<h1>{name}</h1>{small}<p class="lead">{intro}</p><a class="btn" href="#talk">{button}</a></div>
    {extra}
  </section>'''


def facts(*items):
    rows = ''.join(f'<div><dt>{t}</dt><dd>{d}</dd></div>' for t, d in items)
    return f'<section class="facts"><dl class="wrap">{rows}</dl></section>'


# ------------------------------------------------------------------ Services
STAGES = [('land-suitability-check', 'seed', 'I have land', 'Land Suitability Check', 'Find out if sandalwood will grow well on your land.'),
          ('sandalwood-planting', 'planter', 'I’m ready to plant', 'Sandalwood Planting', 'We plan it, bring the plants and plant your land.'),
          ('plantation-care', 'sun', 'My trees are growing', 'Plantation Care', 'We help keep your trees healthy as they grow.'),
          ('tree-maturity-check', 'elephant', 'My trees are older', 'Tree Maturity Check', 'Find out how much heartwood your trees have formed.')]
ASKS = [('training', 'teach', 'I want to learn', 'Sandalwood Training', 'Learn to grow sandalwood from people who study it.'),
        ('expert-advice', 'advise', 'I need answers', 'Expert Advice', 'Ask a sandalwood scientist before you decide.')]


def card(u, mark, say, name, d):
    return f'<li><a href="/services/{u}/">{prnt(mark)}<div><h2 class="big">{say}</h2><h3>{name}</h3><p>{d}</p></div></a></li>'


hub = f'''<main id="main" class="hub">
  <section class="start">
    <div class="start-tx">{trail('Services')}<h1>Where are you starting?</h1><p class="lead">Choose what fits. Not sure? Start with a Land Suitability Check.</p></div>
    <ul class="stages">{''.join(card(*c) for c in STAGES)}</ul>
    <ul class="asks">{''.join(card(*c) for c in ASKS)}</ul>
  </section>
  <section class="fit">
    <div class="ph">{pic('trunks', '(max-width:800px) 100vw, 50vw', [800, 1600], 1600, 900, 'Tall trees growing in straight rows')}</div>
    <div class="fit-tx"><h2>How it fits together</h2>
      <ol><li><b>Check</b> We visit your land and test the soil.</li><li><b>Plant</b> We plant sandalwood with the plants it needs.</li><li><b>Care</b> We look after the trees as they grow.</li><li><b>Mature</b> We check how much heartwood has formed.</li></ol>
      <div class="not"><h3>What don’t you offer?</h3><p>Our services don’t include government permits and paperwork, or harvesting.</p></div>
    </div>
  </section>
  {talk()}
</main>'''

# ------------------------------------------------------------------ Land Suitability Check
land = f'''<main id="main" class="land">
  {top('Land Suitability Check', 'Also called a land assessment', 'Find out if sandalwood will grow well on your land, before you spend on planting. We visit, test the soil and give you our advice in writing.', 'Tell us about your land', 'top-photo', f'<div class="ph">{pic("land-check", "(max-width:800px) 100vw, 46vw", [640, 1200], 1200, 1600, "A young plant tied to a stake on ploughed red land, with a rope measuring out the rows", False)}</div>')}
  <section class="dig" aria-labelledby="dig-h">
    <div class="dig-top wrap"><h2 id="dig-h">What we check</h2>{prnt('planter')}</div>
    <ul>
      <li class="site"><div class="wrap"><h3 class="big">Site</h3><p>The land and what surrounds it</p></div></li>
      <li class="soil"><div class="wrap"><h3 class="big">Soil</h3><p>Type, fertility, pH and drainage</p></div>{prnt('seed')}</li>
      <li class="water"><div class="wrap"><h3 class="big">Water</h3><p>What your land has for young trees</p><p class="tip">Sandalwood likes soil that drains well. Standing water is a problem.</p></div><div class="drops" aria-hidden="true"></div></li>
    </ul>
  </section>
  <section class="told wrap">
    <div><h2>What you get</h2><p class="lead">Clear written advice: whether sandalwood suits your land, and what to do next.</p><p>You decide what happens next.</p></div>
    <p class="big say">If your land isn’t right for sandalwood, we’ll tell you.</p>
  </section>
  {facts(('Who it’s for', 'Anyone with land who hasn’t planted sandalwood yet. Family, partners and trustees are welcome to join the visit.'), ('The fee', 'This is a paid visit. We’ll tell you the fee before you book.'), ('Where we’ve done it', 'In Kanpur, we tested the soil before planting 10 acres.'))}
  {next_step('Land looks good?', 'See Sandalwood Planting', '/services/sandalwood-planting/', 'planter')}
  {talk('Check my land', mark='seed')}
</main>'''

# ------------------------------------------------------------------ Sandalwood Planting
BRING, US, YOU = 'We bring', 'We do it', 'You'
ROWS = [('Sandalwood plants, helper plants, our fertiliser', BRING, BRING), ('Moving plants to your land', YOU, US), ('Unloading at your land', YOU, US), ('Digging and machines', YOU, US),
        ('Planting', 'Your workers. We plant half an acre with them first.', 'Our trained team'), ('Our team stays', 'Up to two days', 'Until planting is done'),
        ('Our team’s travel, food and stay', 'You pay', 'We pay'), ('Land, water, power, fencing', YOU, YOU)]


def cell(plan, text):
    ours = ' class="ours"' if text in (BRING, US, 'Our trained team', 'Until planting is done', 'We pay') else ''
    return f'<td{ours} role="cell"><span class="on-phone">{plan}</span><span>{text}</span></td>'


table = ''.join(f'<tr role="row"><th scope="row" role="rowheader">{a}</th>{cell("Gold", g)}{cell("Premium", p)}</tr>' for a, g, p in ROWS)
STEPS = ['We check your land', 'You choose a plan', 'We bring the plants', 'They’re planted together with helper plants', 'Your caretaker learns what to do']

planting = f'''<main id="main" class="planting">
  {top('Sandalwood Planting', '', 'Two ways to plant sandalwood on your land. Plant it yourself with our help, or let our team do it all.', 'Tell us about your land', 'top-cloth', prnt('planter'))}
  <section class="plans" aria-labelledby="plans-h"><div class="wrap">
    <h2 id="plans-h">Choose how you want to plant</h2>
    <ul>
      <li><h3>Gold</h3><p class="amt"><b>₹1.3 lakh</b> an acre</p><p>We bring the plants and show your team how to plant them.</p><p><b>Good if</b> you have your own workers.</p><p class="min">5 acres or more</p></li>
      <li><h3>Premium</h3><p class="amt"><b>₹1.8 lakh</b> an acre</p><p>We bring the plants, the machines and the people. Our team does the planting.</p><p><b>Good if</b> you want it done for you.</p><p class="min">5 acres or more</p></li>
    </ul>
    <p class="plans-end">You’ll get the full price in writing before any work starts.</p>
    <p class="plans-end"><a class="link" href="/learn/guides/sandalwood-farming-cost-per-acre/">What one acre costs, line by line</a></p>
  </div></section>
  <section class="side" aria-labelledby="side-h"><div class="wrap">
    <h2 id="side-h">Who does what</h2>
    <table role="table" aria-labelledby="side-h"><thead role="rowgroup"><tr role="row"><td role="cell"></td><th scope="col" role="columnheader">Gold</th><th scope="col" role="columnheader">Premium</th></tr></thead><tbody role="rowgroup">{table}</tbody></table>
    <p class="note"><b>Gold, please note:</b> Transport, machines, workers and our trainer’s travel, food and stay are extra.</p>
  </div></section>
  <section class="steps"><div class="wrap">
    <div><h2>What happens</h2><ol>{''.join(f'<li>{s}</li>' for s in STEPS)}</ol></div>
    <div class="steps-ph"><div class="ph">{pic('sorting-plants', '(max-width:800px) 50vw, 25vw', [640, 1200], 1200, 2133, 'Workers unloading young sandalwood plants and setting them in rows')}</div><div class="ph">{pic('planting-hands', '(max-width:800px) 50vw, 25vw', [640, 1200], 1200, 2133, 'A woman pressing soil around a newly planted sandalwood plant')}</div></div>
  </div></section>
  <section class="roots" aria-labelledby="roots-h"><div class="wrap">
    <div><h2 id="roots-h">Why helper plants?</h2><p class="lead">Sandalwood takes water and minerals from the roots of plants beside it. They’re called host plants. Without good ones, it struggles.</p></div>
    <figure role="img" aria-label="A drawing of a sandalwood plant and a helper plant. Under the soil, their roots join."><div class="ground"><span class="nm">Sandalwood</span><span class="nm">Helper plant</span>{prnt('sprig')}{prnt('sprig')}</div>
      <svg class="under" viewBox="0 0 600 240" aria-hidden="true"><g class="a"><path d="M170 0C172 60 160 110 168 236"/><path d="M166 0C160 60 108 78 70 190"/><path d="M162 0C140 50 70 50 22 108"/><path d="M174 0C184 70 232 96 250 212"/><path d="M178 0C200 56 262 74 330 128"/><path class="f" d="M118 92C104 120 112 150 104 190M66 62C48 72 34 66 10 76M212 92C206 130 220 150 206 196M240 68C262 62 280 66 296 60"/></g><g class="b"><path d="M430 0C428 60 440 120 430 220"/><path d="M434 0C442 60 492 80 528 188"/><path d="M438 0C458 46 530 50 578 100"/><path d="M426 0C416 70 366 100 352 206"/><path d="M422 0C398 54 340 70 270 122"/><path class="f" d="M484 88C500 118 490 150 500 192M536 60C554 70 566 64 590 72M386 96C392 126 378 150 392 190M362 68C342 60 330 64 312 54"/></g><g class="j"><ellipse cx="300" cy="104" rx="15" ry="10" transform="rotate(-28 300 104)"/></g></svg></figure>
  </div></section>
  <section class="proof"><div class="wrap">
    <div class="phs" role="group" aria-label="Photos of Sri Kanchi Kamakoti Peetam, Tamil Nadu">{''.join(f'<span class="ph" style="--a:.8">{pic(n, "(max-width:800px) 60vw, 23vw", [480, 720], 720, 900, a)}</span>' for n, a in (('v-kanchi1', 'People planting a sandalwood plant in a pit ringed with flowers'), ('v-kanchi2', 'A planting ceremony among tall trees'), ('v-kanchi3', 'A prayer beside flower-ringed planting pits')))}</div>
    <div class="proof-tx"><p class="lead">For Sri Kanchi Kamakoti Peetam, we planted 10 acres in Tamil Nadu.</p>{more('See our work', '/our-work/')}
    <blockquote><p>“Their team ensured proper spacing, quality saplings, and overall good planning.”</p></blockquote><p class="by"><b>Macha Bindhu</b></p></div>
  </div></section>
  {next_step('After planting', 'See Plantation Care', '/services/plantation-care/', 'sun', 'dark')}
  {talk('Plant sandalwood')}
</main>'''

# ------------------------------------------------------------------ Plantation Care
CARE = ['Watering', 'Weeding', 'Pruning', 'Support for young trees', 'Soil health', 'Pests and disease', 'Growth records']
care = f'''<main id="main" class="care">
  {top('Plantation Care', 'Also called plantation maintenance', 'Sandalwood takes years to grow. With a yearly contract, our team looks after your trees and keeps a record of how they’re doing.', 'Tell us about your trees', 'top-photo', f'<div class="ph">{pic("v-karna2", "(max-width:800px) 100vw, 46vw", [480, 720], 720, 960, "A worker watering a newly planted sandalwood plant", False)}</div>')}
  <section class="tend"><div class="wrap" data-see><h2>What we look after</h2><ul>{''.join(f'<li class="big">{c}</li>' for c in CARE)}</ul>{prnt('sun')}</div></section>
  <section class="why-care"><div class="wrap"><p class="big say">Poor spacing, wrong host plants and bad pruning can all hold trees back. Found early, many can be fixed.</p></div></section>
  <section class="help wrap"><h2>What you get</h2>
    <p class="lead">Regular care, a record of your trees’ growth and help when something goes wrong.</p>
    <dl><div><dt>Spotted a problem?</dt><dd>Our experts can help by phone or online, or visit your land.</dd></div><div><dt>Worried about theft?</dt><dd>We can help you set up security for your plantation.</dd></div><div><dt>Prefer to do it yourself?</dt><dd>We can simply advise you. <a href="/services/expert-advice/">Expert Advice</a></dd></div></dl>
  <p><a class="link" href="/learn/guides/why-young-sandalwood-plants-die/">Why do young sandalwood plants die, and how do you save them?</a></p>
  <p><a class="link" href="/learn/guides/sandalwood-farming-cost-per-acre/">What one acre costs, line by line</a></p></section>
  {facts(('Who it’s for', 'Anyone with growing sandalwood, whether we planted it or not.'), ('The fee', 'You pay a yearly fee. We’ll quote it after learning about your trees.'))}
  {next_step('Trees 10 years or older?', 'See Tree Maturity Check', '/services/tree-maturity-check/', 'elephant', 'dark')}
  {talk('Care for my trees', 'Tell us about your trees', mark='sun')}
</main>'''

# ------------------------------------------------------------------ Tree Maturity Check


def trunk_edge(size, turn):
    """A slightly uneven circle, as a tree grows."""
    points = []
    for i in range(60):
        a = i * math.tau / 60
        r = size * (1 + .05 * math.sin(2 * a + turn) + .028 * math.sin(3 * a + turn * 2) + .01 * math.sin(7 * a))
        points.append(f'{120 + r * math.cos(a):.1f} {120 + r * math.sin(a):.1f}')
    return f'M{"L".join(points)}Z'


def tree(kg):
    """The end of a trunk. The dark middle is drawn to scale: its area follows the kilos."""
    return f'<svg viewBox="0 0 240 240" aria-hidden="true"><path class="sap" d="{trunk_edge(106, 1 if kg < 10 else 2.2)}"/><path class="heart" d="{trunk_edge(88 * (kg / 30) ** .5, 1.4 if kg < 10 else 2.5)}"/></svg>'


LOOK = [('measuring', [640, 1200], 1200, 675, 'Size', 'The tree’s shape and trunk', 'Hands measuring around a tree trunk with a tape'),
        ('heartwood-tape', [800, 1600], 1600, 900, 'Heartwood', 'Whether it has formed, and how far it reaches', 'Hands measuring the heartwood on a cut sandalwood log')]
mature = f'''<main id="main" class="mature">
  {top('Tree Maturity Check', 'Also called a heartwood assessment', 'A sandalwood tree’s value is in its heartwood, the scented wood at its centre. We check whether heartwood has formed where we sample, and roughly how far it reaches there, so you know what we found where we sampled.', 'Tell us about your trees', 'top-photo wood', f'<div class="ph">{pic("wood-heart", "(max-width:800px) 100vw, 54vw", [640, 1200], 1200, 964, "The cut end of a sandalwood log, pale at the edge and darker at the centre", False)}</div>')}
  <section class="look wrap"><h2>What we check</h2><ul>{''.join(f'<li><div class="ph">{pic(n, "(max-width:800px) 100vw, 32vw", ws, w, h, a)}</div><h3>{t}</h3><p>{d}</p></li>' for n, ws, w, h, t, d, a in LOOK)}<li><div class="ph">{pic('wood-logs', '(max-width:800px) 100vw, 32vw', [800, 1600], 1600, 720, 'Sandalwood logs stacked and numbered')}</div><h3>Quality</h3><p>Colour, scent, texture and density</p></li></ul></section>
  <section class="pair"><div class="wrap">
    <div><h2>Two trees of the same age can be very different</h2><p class="lead">In one study of 20 watered trees chosen by researchers at 15 years, heartwood ranged from 5 to 30 kg a tree. In another, at 16 years, the average was under 6 kg, and some trees held almost none.</p></div>
    <div class="pair-fig" data-see role="img" aria-label="Two drawings of a cut trunk. The first has a small dark centre, 5 kg of heartwood. The second is mostly dark centre, 30 kg."><div aria-hidden="true">{tree(5)}<p><b>5 kg</b> heartwood</p></div><div aria-hidden="true">{tree(30)}<p><b>30 kg</b> heartwood</p></div></div>
  </div></section>
  <p class="wrap"><a class="link" href="/learn/guides/how-long-sandalwood-takes/">How long does sandalwood take to grow, and when does it have heartwood?</a></p>
  <section class="told wrap"><div><h2>What you get</h2></div><p class="big say">A clear report on your trees’ heartwood, so you can decide what to do next.</p></section>
  {facts(('Who it’s for', 'Owners of older sandalwood trees, usually 10 years or more.'), ('The fee', 'This is a paid service. We’ll tell you the fee before you book.'))}
  {next_step('I want to learn', 'See Sandalwood Training', '/services/training/', 'teach')}
  {talk('Check how mature my trees are', 'Tell us about your trees', mark='elephant')}
</main>'''

# ------------------------------------------------------------------ Sandalwood Training
TOPICS = ['How sandalwood grows', 'How to choose and prepare land', 'How to care for young trees', 'How to manage pests and weeds', 'How to prune and thin', 'How to plan your budget and understand the market']
training = f'''<main id="main" class="training">
  {top('Sandalwood Training', '', 'Learn to grow sandalwood in two days, in the classroom and in the field, from people who have studied it for years.', 'Join a training', 'top-wide', f'<div class="ph">{pic("training-talk", "100vw", [800, 1600], 1600, 1200, "A sandalwood training session, with a speaker addressing growers", False)}</div>{prnt("teach")}')}
  <section class="syllabus"><div class="wrap"><div data-see><h2>What you’ll learn</h2>{prnt('teach')}</div><ul>{''.join(f'<li>{t}</li>' for t in TOPICS)}</ul></div></section>
  <section class="teacher"><div class="wrap">
    <div class="ph"><img src="{I}p-chandrashekar-640.webp" width="640" height="640" alt="Portrait of Dr K T Chandrashekar" loading=lazy decoding=async></div>
    <div><p class="big">Taught by Dr K T Chandrashekar and the RISPL team.</p>{more('Our people', '/about/people/')}</div>
    <div class="date"><h2>Next training</h2><p>No date yet. Leave your number and we’ll tell you when the next one opens.</p><a class="btn" href="#talk">Join a training</a></div>
  </div></section>
  <section class="voice"><div class="wrap"><blockquote><p class="big">“We felt like we can grow the Sandalwood in a very confident manner.”</p></blockquote><p class="by"><b>Prajwal M B</b><span>Training participant</span></p></div></section>
  {facts(('Who it’s for', 'Landowners, growers and caretakers.'), ('The fee', 'This is a paid training. We’ll tell you the fee before you book.'))}
  {next_step('I need answers', 'See Expert Advice', '/services/expert-advice/', 'advise', 'dark')}
  {talk('Join a training', 'Join a training', mark='teach')}
</main>'''

# ------------------------------------------------------------------ Expert Advice
ASK = ['“Is sandalwood right for my land?”', '“How do I protect my trees from theft?”', '“What’s wrong with my trees?”', '“Should our trust or project plant sandalwood?”']
WISE = [('chandrashekar', 'Dr K T Chandrashekar', 'Over 30 years in sandalwood anatomy and forest botany'), ('ravikumar', 'G Ravikumar', 'Over 30 years in forest chemistry, with 31 research works')]
advice = f'''<main id="main" class="advice">
  {top('Expert Advice', 'Also called sandalwood consultancy', 'Have a question about sandalwood? Speak with our scientists before you make a big decision.', 'Ask an expert', 'top-cloth indigo', prnt('advise'))}
  <section class="ask"><div class="wrap"><h2>What you can ask</h2><ul>{''.join(f'<li class="big">{q}</li>' for q in ASK)}</ul></div></section>
  <section class="how"><div class="wrap">
    <div><h2>Talk by phone, by video or in person</h2><p class="lead">Need to convince a board or partners? Ask us for a written proposal.</p></div>
    <ul>{''.join(f'<li><div class="ph"><img src="{I}p-{k}-640.webp" width="640" height="640" alt="Portrait of {n}" loading=lazy decoding=async></div><h3>{n}</h3><p>{d}</p></li>' for k, n, d in WISE)}</ul>
  </div></section>
  <section class="voice"><div class="wrap"><blockquote><p class="big">“Their technical knowledge and support made the entire process smooth.”</p></blockquote><p class="by"><b>Bunny Sudhagoni</b></p></div></section>
  {facts(('Who it’s for', 'Families, trusts, developers and sandalwood growers who want advice without taking a full service.'), ('The fee', 'Advice sessions are paid. We’ll tell you the fee before you book.'))}
  {next_step('Ready to look at your land?', 'See Land Suitability Check', '/services/land-suitability-check/', 'seed')}
  {talk('Get expert advice', 'Ask an expert', mark='advise')}
</main>'''


def page(name, slug, title, desc, main):
    return {'path': f'/services/{slug}/', 'name': name, 'title': title, 'desc': desc, 'main': main, 'crumbs': [HUB], 'service': True}


PAGES = [
    {'path': '/services/', 'name': 'Services', 'title': 'Sandalwood Farming and Plantation Services | RISPL', 'desc': 'Land checks, sandalwood planting, plantation care, heartwood assessment, training and expert advice, all from one team.', 'main': hub, 'crumbs': []},
    page('Land Suitability Check', 'land-suitability-check', 'Sandalwood Land Suitability Check | RISPL', 'Find out if your land suits sandalwood. We visit, test the soil, check the water and give you written advice.', land),
    page('Sandalwood Planting', 'sandalwood-planting', 'Sandalwood Planting on Your Land: Plans and Prices | RISPL', 'Plant sandalwood from ₹1.3 lakh an acre. See what’s included in our Gold and Premium plans, and what you’ll need.', planting),
    page('Plantation Care', 'plantation-care', 'Sandalwood Tree Maintenance and Pruning | RISPL', 'Yearly care for sandalwood trees: watering, pruning, pest control and growth records from people who know sandalwood.', care),
    page('Tree Maturity Check', 'tree-maturity-check', 'Sandalwood Tree Maturity and Heartwood Check | RISPL', 'Find out how much heartwood your sandalwood trees have formed, with a check by sandalwood specialists.', mature),
    page('Sandalwood Training', 'training', 'Sandalwood Farming Training in India | RISPL', 'A two-day sandalwood training for landowners, growers and caretakers, with practical field sessions.', training),
    page('Expert Advice', 'expert-advice', 'Sandalwood Farming Advice from Experts | RISPL', 'Speak with sandalwood scientists about your land, trees or project, by phone, by video or in person.', advice),
]

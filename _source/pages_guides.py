"""Learn: eight short guides, each with its own drawing, and four articles."""
from kit import ARW, more, next_step, photos, pic, prnt, shot, talk, trail
from kit import I
from pages_services import planting, tree
import article_rules
import guide_ask
import guide_care
import guide_cost
import crore_page
import guide_crore
import guide_hosts
import guide_howlong
import guide_legal
import guide_myths
import guide_redwhite
import guide_soil
import guide_spike
import guide_theft
import guide_young
import learn_articles

HUB = ('Learn', '/learn/')
G = '/learn/guides/'
A = '/learn/articles/'
ROOTS = planting[planting.index('<figure role="img"'):planting.index('</figure>') + 9]


def part(head, body):
    return f'<section><h2>{head}</h2><div>{body}</div></section>'


def p(text):
    return f'<p>{text}</p>'


def ul(*items):
    return f'<ul>{"".join(f"<li>{i}</li>" for i in items)}</ul>'


def guide(slug, crumb, h1, short, drawing, parts, after, title, desc, cls=''):
    """after: what the next step asks, its name, its address, its picture."""
    q, n, u, mark = after
    main = f'''<main id="main" class="guide {cls}">
  <section class="gd-top"><div class="wrap">{trail(crumb, HUB)}<h1>{h1}</h1><p class="lead">{short}</p></div></section>
  {drawing}
  <div class="gd wrap">{''.join(parts)}</div>
  {next_step(q, n, u, mark, 'dark')}
  {talk()}
</main>'''
    return {'headline': h1, 'path': G + slug + '/', 'name': crumb, 'title': title, 'desc': desc, 'main': main, 'crumbs': [HUB]}


def figure(cls, label, inner):
    return f'<figure class="dw {cls}" data-see role="img" aria-label="{label}"><div class="wrap" aria-hidden="true">{inner}</div></figure>'


# ---- 4. young trees: the same plant at five ages
row = ''.join(f'<span style="--h:{h}">{prnt("sprig")}</span>' for h in (14, 18, 23, 34, 48, 66, 84, 100))

# ---- 6. two trees
two = f'<div><div class="cutt">{tree(24)}</div><b class="big">Sandalwood</b><span>Valued for its scent</span></div><div class="red"><div class="cutt">{tree(24)}</div><b class="big">Red sandalwood</b><span>Valued for its red wood</span></div>'

# ---- 7. mature: one trunk, five things to look at
lens = f'<div class="cutt">{tree(17)}</div><ul>' + ''.join(f'<li>{x}</li>' for x in ('Size and shape', 'Colour', 'Scent', 'Density', 'Oil')) + '</ul>'

# ---- 8. eight questions, to print or keep
ASK8 = ['Who owns the land and the trees?', 'What does the fee cover, and what costs extra?', 'Who’ll visit my land, and how often?', 'What happens if young plants die?', 'Which host plants will you use, and why?', 'Can I see a plantation you’ve planted?', 'What are the rules in my State?', 'Are you promising me a return?']
eight = f'<section class="eight"><div class="wrap"><ol>{"".join(f"<li><span>{q}</span></li>" for q in ASK8)}</ol><button class="btn" type="button" data-print hidden>Print this page</button></div></section>'

GUIDES = [
    guide(*guide_howlong.ARGS),
    guide(*guide_theft.ARGS),
    guide(*guide_hosts.args(ROOTS)),
    guide(*guide_care.ARGS),
    guide(*guide_soil.ARGS),
    guide(*guide_redwhite.ARGS),
    guide('when-is-sandalwood-mature', 'When is a tree mature?', 'When is a sandalwood tree mature?', 'When it has formed enough heartwood. You can’t tell from its age or size alone.',
          figure('lens', 'A drawing of a cut trunk with a dark heart, and five things to look at: size and shape, colour, scent, density and oil.', lens),
          [part('What to look at', p('Whether heartwood is there and how wide it is, which a core can show, then its colour and scent. Oil needs a lab.')),
           part('Why check first?', p('Once a tree is cut, you can’t undo it. A check helps you decide whether to wait.')),
           part('The longer answer', p(f'<a href="{G}how-long-sandalwood-takes/">How long does sandalwood take to grow, and when does it have heartwood?</a> covers the stages, why trees differ, how a core sample is taken and what “mature” means in law.'))],
          ('Find out about your trees', 'Book a Tree Maturity Check', '/services/tree-maturity-check/', 'elephant'), 'When Is a Sandalwood Tree Mature? | RISPL', 'You can’t tell from age or size alone. What shows that a sandalwood tree has formed enough heartwood.'),
    guide(*crore_page.ARGS),
    guide(*guide_legal.ARGS),
    guide(*guide_young.ARGS),
    guide(*guide_spike.ARGS),
    guide(*guide_cost.ARGS),
    guide(*guide_ask.ARGS),
    guide(*guide_myths.ARGS),
]


# ------------------------------------------------------------------ Articles
def article(slug, crumb, h1, opening, middle, after, title, desc, cls=''):
    q, n, u, mark = after
    main = f'''<main id="main" class="article {cls}">
  <section class="gd-top"><div class="wrap">{trail(crumb, HUB)}<h1>{h1}</h1><p class="lead">{opening}</p></div></section>
  {middle}
  {next_step(q, n, u, mark, 'dark')}
  {talk()}
</main>'''
    return {'path': A + slug + '/', 'name': crumb, 'title': title, 'desc': desc, 'main': main, 'crumbs': [HUB]}


WHEN = [('2022', '2022', 'Karnataka let growers sell to any buyer, with permission.'), ('2025', 'June 2025', 'The Centre published model rules for cutting trees on farmland. Each State decides whether to use them.'), ('2025', 'October 2025', 'Kerala’s Assembly is reported to have passed a Bill letting owners sell sandalwood through the forest department. We couldn’t confirm it is in force.'),
        ('2026', 'February 2026', 'The Union Budget named sandalwood for focused cultivation. It was not a scheme or a subsidy.'), ('2026', 'March 2026', 'A news report says Kerala changed its sandalwood rules, including for rituals and medicine. We haven’t read them. Tamil Nadu released a policy planning easier rules.')]
timeline = f'''<section class="when"><ol>{''.join(f'<li data-see><b class="big">{d}</b><p>{t}</p></li>' for _, d, t in WHEN)}</ol></section>
  <section class="told wrap"><div><h2>What hasn’t changed</h2></div><div><p class="big say">You’ll still need permission to cut and move sandalwood in the States whose rules we’ve been able to read.</p><p><a class="link" href="/sandalwood-farming/karnataka/">Karnataka’s dates and who may buy: the Karnataka page</a></p></div></section>'''
kanchi = f'''<section class="pj-ph n3">{photos('Photos of Sri Kanchi Kamakoti Peetam, Tamil Nadu', ('v-kanchi1', .8, 'People planting a sandalwood plant in a pit ringed with flowers'), ('v-kanchi2', .8, 'A planting ceremony among tall trees'), ('v-kanchi3', .8, 'A prayer beside flower-ringed planting pits'))}</section>
  <section class="told wrap"><div><h2>What we did</h2></div><div><p class="big say">We brought the plants, the labour and a technical team, and planted 10 acres.</p><p class="go">{more('See the project', '/our-work/kanchi-kamakoti-peetam/')}</p></div></section>'''
kanpur = f'''<section class="pj-ph n3">{photos('Photos of Kanpur, Uttar Pradesh', ('f-kanpur1', .5625, 'Water running between rows of newly planted sandalwood'), ('f-kanpur3', .5625, 'Young trees growing under a cloudy sky'), ('f-kanpur2', .5625, 'A freshly watered row of young sandalwood'))}</section>
  <section class="told wrap"><div><h2>What happened next</h2></div><div><p class="big say">We tested the soil, designed the plantation and planted it. A year later, the doctor planted more.</p><p class="go">{more('See the project', '/our-work/kanpur/')}</p></div></section>'''


def wise(k, name, knows, bio):
    return f'<li><span class="ph"><img src="{I}p-{k}-640.webp" width="640" height="640" alt="Portrait of {name}" loading=lazy decoding=async></span><div><h2>{name}</h2><p class="big say">{knows}</p><p class="lead">{bio}</p></div></li>'


pairs = f'''<section class="wise"><ul>{wise('chandrashekar', 'Dr K T Chandrashekar', 'Knows the tree.', 'Over 30 years in sandalwood anatomy and forest botany')}{wise('ravikumar', 'G Ravikumar', 'Knows the oil inside it.', 'Over 30 years in forest chemistry, with 31 research works')}</ul></section>'''

ARTICLES = [
    article(*article_rules.ARGS),
    article('kanchi-peetam-plantation', 'Ten acres for Kanchi Peetam', 'Ten acres of sandalwood for Sri Kanchi Kamakoti Peetam', 'When the Peetam wanted to grow sandalwood on its own land in Tamil Nadu, it asked RISPL to help.', learn_articles.kanchi(),
            ('Have temple or trust land?', 'For temples, maths and trusts', '/who-we-help/temples-maths-and-trusts/', 'orn'), 'Ten Acres of Sandalwood for Kanchi Peetam | RISPL', 'How RISPL planted ten acres of sandalwood for Sri Kanchi Kamakoti Peetam, on its own land in Tamil Nadu.', 'long hl-g'),
    article('kanpur-doctor-plantation', 'Why a Kanpur doctor came back', 'Why a Kanpur doctor planted sandalwood twice', 'In 2023, a doctor in Kanpur had 10 acres and a question: would sandalwood grow there?', learn_articles.kanpur(),
            ('Wondering about your land?', 'Land Suitability Check', '/services/land-suitability-check/', 'seed'), 'Why a Kanpur Doctor Planted Sandalwood Twice | RISPL', 'A doctor in Kanpur asked if sandalwood would grow on 10 acres. A year after planting, the doctor planted more.', 'hl-g'),
    article('meet-our-scientists', 'Meet our scientists', 'Meet the two scientists behind RISPL', 'Between them, they’ve spent decades studying sandalwood.', learn_articles.scientists(pairs),
            ('See the whole team', 'Our people', '/about/people/', 'teach'), 'Meet the Scientists Behind RISPL | RISPL', 'Dr K T Chandrashekar knows the sandalwood tree. G Ravikumar knows the oil inside it.', 'hl-g'),
]
PAGES = GUIDES + ARTICLES

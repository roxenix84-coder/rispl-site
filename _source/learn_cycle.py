"""Learn: Sandalwood basics and Seed to heartwood, as visual guides. The words are the pages' own (the four stages, the seven stages); this module only lays them out.
Kit: v3/learn-build/VISUAL-PATTERN.md. CSS: block-print/inner_lifecycle.css (lc- classes)."""
from kit import ARW, more, next_step, pic, prnt, talk, trail
from pages_services import tree
from vg import cards, glance, index, wide

HUB = ('Learn', '/learn/')
G = '/learn/guides/'
HOWLONG = G + 'how-long-sandalwood-takes/'
OUT = ARW.replace('arw"', 'arw up"')


def stepper(label, steps, more_links=None, dark=False):
    """A life-cycle step-through. steps: (picture key, title, line, tail line). more_links: {step number: link html}.
    Script adds Previous / Next and marks the step; without script the picture strip, every step and every link are shown."""
    def art(k):
        return f'<span class="print cut">{tree(30)}</span>' if k == 'tree' else prnt(k)
    n = len(steps)
    big = ''.join(f'<li>{art(k)}</li>' for k, *_ in steps)
    flow = ''.join(f'<li class="hl-lift"><b>{t}</b><span>{d}</span>' + (f'<span class="lc-we">{w}</span>' if w else '') + '</li>' for _k, t, d, w in steps)
    links = ''.join(f'<li data-for="{i}">{h}</li>' for i, h in (more_links or {}).items())
    return (f'<figure class="dw hl-fig lc{" lc-dark" if dark else ""}" data-see data-steps aria-label="{label}" style="--n:{n}"><div class="wrap">'
            f'<div class="lc-stage" aria-hidden="true"><ol class="lc-big">{big}</ol></div>'
            f'<ol class="lc-track" aria-hidden="true">{"<li><i></i></li>" * n}</ol>'
            '<div class="hl-ctl" hidden><button type="button" class="hl-btn" data-prev>Previous step</button>'
            f'<output class="hl-count">1 / {n}</output><button type="button" class="hl-btn" data-next>Next step</button></div>'
            f'<ol class="hl-flow lc-flow">{flow}</ol>' + (f'<ul class="lc-more">{links}</ul>' if links else '') + '</div></figure>')


def shell(kind, crumb, h1, lead, drawing, parts, tail):
    return (f'<main id="main" class="guide long crore-g {kind} hl-g">'
            f'<section class="gd-top"><div class="wrap">{trail(crumb, HUB)}<h1>{h1}</h1><p class="lead">{lead}</p></div></section>'
            f'{drawing}<div class="gd wrap">{"".join(parts)}</div>{tail}</main>')


# ------------------------------------------------------------------ Sandalwood basics
FOUR = [('seed', 'Check', 'Find out if your soil, water and site suit sandalwood.', 'Land Suitability Check', '/services/land-suitability-check/'),
        ('planter', 'Plant', 'Sandalwood can’t thrive alone. It’s planted with host plants that help feed it.', 'Sandalwood Planting', '/services/sandalwood-planting/'),
        ('sun', 'Care', 'Water, weed, prune and watch for pests. The first years matter most.', 'Plantation Care', '/services/plantation-care/'),
        ('elephant', 'Mature', 'Reports of when heartwood starts run from about the 4th to the 13th year. It differs from tree to tree.', 'Tree Maturity Check', '/services/tree-maturity-check/')]
BASICS_LEAD = 'Check your land, plant sandalwood with the right host plants, care for it as it grows, and be ready to wait 15 to 30 years or more.'
BASICS_GLANCE = glance('bs-gl', '', [('4', 'stages: check, plant, care, mature', True), ('4th to 13th year', 'when heartwood is first reported. It differs from tree to tree.', False),
                                     ('15 to 30+', 'years to be ready to wait, or more', True)], long=True)
BASICS_INDEX = index((('what', 'What it is'), ('stages', 'The four stages'), ('before', 'Before you begin')))
BEFORE = [('/sandalwood-farming/', 'Check the rules in your State'), ('/learn/is-sandalwood-farming-worth-it/', 'Know the risks'),
          (HOWLONG, 'How long does sandalwood take to grow, and when does it have heartwood?'), ('/services/training/', 'Learn in person')]


def basics():
    stages = stepper('The four stages', [(k, t, d, '') for k, t, d, _n, _u in FOUR], {i: more(n, u) for i, (_k, _t, _d, n, u) in enumerate(FOUR, 1)})
    photo = ('<figure class="hl-photo lc-photo">' + pic('heartwood-tape', '(max-width:800px) 100vw, 46vw', [800, 1600], 1600, 900, 'Hands measuring the heartwood on a cut sandalwood log', False) + '</figure>')
    parts = [wide('What is sandalwood?', '<p>Indian sandalwood is the fragrant tree known as chandan or srigandha. Its value is in the heartwood, the scented wood at the centre.</p>'
                  '<p>It isn’t the same as red sandalwood (rakta chandan), which is a different tree.</p>' + photo, 'what'),
             wide('The four stages', stages, 'stages'),
             wide('Before you begin', cards(*[f'<a href="{u}">{t} {ARW}</a>' for u, t in BEFORE], cls='hl-pts lc-before'), 'before')]
    tail = next_step('Follow one tree', 'From seed to heartwood', '/learn/seed-to-heartwood/', 'offer', 'dark') + talk(mark='seed')
    return shell('lc-g', 'Sandalwood basics', 'How to start sandalwood farming', BASICS_LEAD, BASICS_GLANCE, parts, tail)


# ------------------------------------------------------------------ Seed to heartwood
LIFE = [('sun', 'The land', 'Before anything, we test the soil. Sandalwood likes land that drains well.', 'We do this.'),
        ('seed', 'The seed', 'Good seeds are chosen and raised in a nursery until they’re strong young plants.', 'We do this.'),
        ('planter', 'The planting', 'Sandalwood can’t live alone. We plant it beside helper plants that share food through their roots.', 'We do this, or show you how.'),
        ('sprig', 'The growing years', 'The tree needs water when young, healthy helpers, and protection from theft.', 'We can look after it.'),
        ('tree', 'The heartwood', 'Reports of when scented wood starts to form at the centre run from about the 4th to the 13th year. Some trees form a lot. Some form very little.', 'We can check how much.'),
        ('elephant', 'The harvest', 'Experts suggest waiting 15 to 30 years or more. Your State’s rules decide when and how the trees can be cut.', ''),
        ('oil', 'The wood and the oil', 'The heartwood becomes carvings, oil and the paste used in prayer.', '')]
JOURNEY_GLANCE = glance('jn-gl', '', [('7', 'stages, from the land to the oil', True), ('4th to 13th year', 'when scented wood is first reported to form at the centre', False),
                                      ('15 to 30+', 'years experts suggest waiting, or more', True)], long=True)


def journey():
    sandaura = f'<a class="link" href="https://sandaura.co.in/">See sandalwood products at Sandaura {OUT}</a>'
    life = stepper('The life of a sandalwood tree', LIFE, {7: sandaura}, dark=True)
    parts = [wide('The life of a sandalwood tree', life + f'<p><a class="link" href="{HOWLONG}">How long does sandalwood take to grow, and when does it have heartwood? {ARW}</a></p>', 'life')]
    tail = next_step('Start with your land', 'See Land Suitability Check', '/services/land-suitability-check/', 'seed') + talk(mark='seed')
    return shell('lc-g jn-g', 'Seed to heartwood', 'The life of a sandalwood tree', 'From a small seed to the wood people treasure. It takes patience.', JOURNEY_GLANCE, parts, tail)

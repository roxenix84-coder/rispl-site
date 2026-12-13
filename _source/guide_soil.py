"""Learn guide: best soil for sandalwood, as a visual guide (rollout, 12 Dec 2026). Pattern: v3/learn-build/VISUAL-PATTERN.md.
Lines are the page's own earlier text, or sourced lines already on this site (the Karnataka page, the host-plant guide). Where we have no source for a soil, the card says so."""
from guide_crore import p, part
from kit import prnt
from vg import cards, glance, index, src_details, wide

SOILS = ['Red', 'Sandy', 'Loamy', 'Laterite']
SOIL = ('<ul>' + ''.join(f'<li><span>{s}</span></li>' for s in SOILS)
        + '</ul>')
FIGURE = ('<figure class="dw soils" data-see role="img" aria-label="Four soils named in the sources we read: red, sandy, loamy and laterite.">'
          f'<div class="wrap" aria-hidden="true">{SOIL}</div></figure>')

LEAD = 'Soil that drains well. The sources we read name red, sandy, loamy and laterite soils. We found no reliable pH range.'

GLANCE = glance('hl-gl', '', [
    ('No firm pH', 'We found no reliable pH range for sandalwood. A soil test shows yours.', False),
    ('4 soils', 'are named in the sources we read, if they drain: red, sandy, loamy and laterite.', False),
    ('Not wet', 'Land where water stands can damage the roots.', False)])

SHORT = ('<section class="short-ans wrap" id="short-answer"><h2>The short answer</h2>'
         + cards('Soil that drains well.', 'Red, sandy, loamy and laterite soils are named in the sources we read.', 'We found no reliable pH range, so get a soil test.', cls='hl-facts')
         + '<p class="upd">Last checked 13 December 2026. The sources are at the end of the page.</p></section>')

# ---------------------------------------------------------------- soil cards: only what a source on this site says; otherwise we say we have nothing
SUITS = 'Named in the sources we read, if it drains well.'
CARDS = [
    ('Red', 'IWST says sandalwood normally grows in sandy or stony red soils, but a wide range of soil types are inhabited. In our match of the thesis’s regional wording to Karnataka’s zones, the dry east and south have red, well-drained soil.'),
    ('Sandy', 'IWST names sandy or stony red soils. We found no source that says more about sandy soil.'),
    ('Loamy', 'The 2023 Dharwad thesis describes sandalwood as thriving in red ferruginous loam, but adapting to other soils. A 2024 review abstract says it flourishes on well-drained loamy soil.'),
    ('Laterite', 'In Karnataka’s hills the thesis’s wording gives lateritic gravelly soil, and on the coast laterite, less fertile (our match). The same review abstract says it also grows on laterite soil, but not waterlogged ground. We found no host trial on laterite soils.'),
]
SOIL_CARDS = '<ul class="hl-cards so-cards">' + ''.join(f'<li class="hl-lift"><b>{n}</b><span>{SUITS}</span><span class="so-n">{t}</span></li>' for n, t in CARDS) + '</ul>'

# ---------------------------------------------------------------- Karnataka zones, as a picker (the Karnataka page's own table)
ZONES = [('Eastern Dry', 'Bengaluru Urban and Rural, Ramanagara, Kolar, Chikkaballapura, part of Tumakuru', 'Red, well-drained'),
         ('Southern Dry', 'Mysuru, Chamarajanagar, Mandya, parts of Tumakuru and Hassan', 'Red, well-drained'),
         ('Central Dry', 'Chitradurga, parts of Davanagere, Tumakuru, Chikkamagaluru and Hassan', 'Not stated for this zone'),
         ('Northern Dry', 'Koppal, Gadag, Bagalkot, Vijayapura, Ballari, parts of Belagavi, Dharwad, Davanagere and Raichur', 'Black, in the north-west, rich in clay'),
         ('Southern and North Transition', 'Hassan, Shivamogga, Haveri, parts of Mysuru, Belagavi, Dharwad and Davanagere', 'Not stated for these zones'),
         ('Hilly and Coastal', 'Uttara Kannada, Kodagu, Udupi, Dakshina Kannada, parts of Shivamogga and Chikkamagaluru', 'Lateritic gravelly in the hills; laterite, less fertile, on the coast')]
ZONE_HEADS = ('Districts (as the thesis lists them)', 'Soil (our match from the thesis’s regional wording)')


def zones_figure():
    tabs = ''.join(f'<button type="button" class="hl-btn" aria-pressed="false" data-tab="so-z{i}">{z[0]}</button>' for i, z in enumerate(ZONES))
    panels = ''.join(f'<li id="so-z{i}" class="so-zp"><b>{z[0]}</b><dl>' + ''.join(f'<div><dt>{h}</dt><dd>{c}</dd></div>' for h, c in zip(ZONE_HEADS, z[1:])) + '</dl></li>' for i, z in enumerate(ZONES))
    return ('<figure class="dw hl-fig so-zones" data-see data-tabs aria-labelledby="so-z-cap"><div class="wrap">'
            '<p class="hl-cap" id="so-z-cap"><b>Pick a zone in Karnataka</b><span>Tap a zone to see the soil we matched to it. One survey’s wording, not a soil map.</span></p>'
            f'<div class="hl-tabs" role="group" aria-labelledby="so-z-cap" hidden>{tabs}</div><ol class="hl-panels">{panels}</ol></div></figure>')


# ---------------------------------------------------------------- how to check: two steps
STEPS = [('Test the drainage', 'Dig a hole, fill it with water and see if it drains.'), ('Get a soil test', 'Then get a proper soil test.')]
CHECK_FIG = ('<figure class="dw hl-fig so-steps" data-steps aria-label="Two steps to check your soil"><div class="wrap">'
             '<div class="hl-ctl" hidden><button type="button" class="hl-btn" data-prev>Previous step</button><output class="hl-count">1 / 2</output><button type="button" class="hl-btn" data-next>Next step</button></div>'
             '<ol class="hl-flow">' + ''.join(f'<li class="hl-lift"><b>{h}</b><span>{t}</span></li>' for h, t in STEPS) + '</ol></div></figure>')

SOURCES = [('Soundarya, PhD thesis, University of Agricultural Sciences, Dharwad, 2023',
            'A survey of 200 Karnataka growers. We use its description of where sandalwood thrives and its regional wording on soils, which we matched to zones ourselves, and its line that sandalwood does not tolerate waterlogging.'),
           ('IWST, Sandalwood Information System, habitat page (undated), read 13 December 2026',
            'Says sandalwood normally grows in sandy or stony red soils, but a wide range of soil types are inhabited. It gives no pH figure.'),
           ('Mohsenzadeh, a mini-review of Santalum album, Eurasian Journal of Agricultural Research 8(1), 2024',
            'A review. Its abstract says well-drained loamy soil with a pH range of 6 to 9, and laterite soil but not waterlogged ground. The abstract names no source for these figures, and we read the abstract only.')]
SRC = src_details('The sources, and what we take from them', ''.join(f'<li><b>{n}</b><span>{t}</span></li>' for n, t in SOURCES))

SOILS_PART = wide('Which soils suit sandalwood?', p('Red, sandy, loamy and laterite soils suit it, if the water drains.') + FIGURE + SOIL_CARDS, 'soils')
WATER = part('Water', p('Young trees need regular water, ideally by drip. Once settled, they can handle dry spells.'), 'water')
AVOID = part('What to avoid', p('Land where water stands. It can damage the roots.') + p('The 2023 Dharwad thesis says sandalwood does not tolerate waterlogging.'), 'avoid')
REGION = wide('Soil by region in Karnataka',
              p('One survey’s soils and zones for Karnataka are in <a href="/sandalwood-farming/karnataka/#regions">the Karnataka page</a>.') + zones_figure(), 'region')
CHECK = wide('How to check', p('Dig a hole, fill it with water and see if it drains. Then get a proper soil test.') + CHECK_FIG
             + p('We found no reliable pH range for sandalwood. IWST’s habitat page gives no pH figure, and a 2024 review abstract says 6 to 9 without naming a source. So we give no range. A soil test tells you your own pH.'), 'check')
DYING = part('Plants dying?', p('<a href="/learn/guides/why-young-sandalwood-plants-die/">Why do young sandalwood plants die, and how do you save them?</a>'))
SOURCES_PART = part('Sources', SRC, 'sources')

INDEX = index((('soils', 'Soil types'), ('water', 'Water'), ('avoid', 'What to avoid'), ('region', 'By region'), ('check', 'How to check'), ('sources', 'Sources')))
PARTS = [SOILS_PART, WATER, AVOID, REGION, CHECK, DYING, SOURCES_PART]

ARGS = ('best-soil-for-sandalwood', 'Best soil for sandalwood', 'What soil is best for sandalwood?', LEAD, GLANCE + SHORT + INDEX, PARTS,
        ('Want us to test it?', 'Land Suitability Check', '/services/land-suitability-check/', 'seed'), 'Best Soil for Sandalwood Plantation | RISPL',
        'Sandalwood likes soil that drains well. Which soils the sources name, why we give no pH range, and how to check yours.', 'long crore-g legal-g hl-g')

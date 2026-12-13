"""Learn guide: how to protect sandalwood from theft, as a visual guide (rollout, 12 Dec 2026). Pattern: v3/learn-build/VISUAL-PATTERN.md.
Every line is either the page's own earlier text or a sourced line already on this site (cost guide, "Is sandalwood farming worth it?", the Karnataka page); nothing here is new research.
Cost and strength notes say plainly when we found no figure."""
from guide_cost import FENCE, ac, inr, span
from guide_crore import p, part
from kit import prnt
from vg import cards, glance, index, src_details, wide

G = '/learn/guides/'

# ---------------------------------------------------------------- the drawing, kept: five layers round one young tree
WALLS = ['Walls', 'Solar fencing', 'Cameras', 'Microchips', 'Guards']
FORT = ''.join(f'<div class="w{i}"><span>{w}</span>' for i, w in enumerate(WALLS, 1)) + prnt('sprig') + '</div>' * len(WALLS)
FIGURE = ('<figure class="dw fort" data-see role="img" aria-label="A drawing of a young tree inside five layers: walls, solar fencing, cameras, microchips and guards.">'
          f'<div class="wrap" aria-hidden="true">{FORT}</div></figure>')

LEAD = 'Nothing stops theft completely. Watch your trees, keep records, and get your security in place before the trees are valuable.'

GLANCE = glance('hl-gl', '', [
    ('183 of 200', 'Karnataka growers ranked theft as their biggest worry, in one survey (Soundarya, 2023).', False),
    ('8%', 'had actually had trees stolen, mostly young trees, in the same survey.', False),
    ('Four measures', 'walls, solar fencing, cameras and chips have not stopped theft on their own, says a growers’ group in Kolar.', False)])

SHORT = ('<section class="short-ans wrap" id="short-answer"><h2>The short answer</h2>'
         + cards('Nothing stops theft completely.', 'Watch your trees and keep records.', 'Get your security in place before the trees are valuable.', cls='hl-facts')
         + '<p class="upd">Last checked 12 December 2026. The sources are at the end of the page.</p></section>')

# ---------------------------------------------------------------- the measures: name, what it costs, how well it works (only what a source on this site says)
BARBED = 'A barbed wire fence cost about ₹650 a metre, labour included, in the 2018 IWST paper.'
FENCING_COST = f'We found no separate price for solar fencing. In the cost guide, fencing and cameras together come to about {span(*FENCE)} for one acre, with barbed wire, solar, concrete and living fences counted together. {BARBED}'
KOLAR = 'A growers’ group in Kolar says {} not stopped theft on their own.'
MEASURES = [
    ('Walls', 'We found no separate price for walls. The cost guide’s fencing line counts barbed wire, solar, concrete and living fences together.', KOLAR.format('walls have')),
    ('Solar fencing', FENCING_COST, 'A growers’ group in Kolar says solar fencing has not stopped theft on its own. The cost guide says a fence helps keep out cattle and goats and slows thieves.'),
    ('Cameras', f'About {inr(ac(6389))} an acre to set up in one thesis model, and {inr(ac(168))} in another.', 'One farmer lost trees in a single year despite ten cameras.'),
    ('Microchips', 'We found no price for microchips.', KOLAR.format('microchips have')),
    ('Guards', 'The 2018 IWST paper priced a guard at ₹5,000 a month. The same paper assumed up to four guards a hectare in the last six years. Guarding costs most in the later years.',
     'We found no separate result for guards.'),
]


def measure(name, cost, how):
    return (f'<li class="hl-lift"><b>{name}</b><dl class="th-dl"><div><dt>What it costs</dt><dd>{cost}</dd></div>'
            f'<div><dt>How well it works</dt><dd>{how}</dd></div></dl></li>')


MEASURE_CARDS = '<ul class="hl-cards th-measures">' + ''.join(measure(*m) for m in MEASURES) + '</ul>'

# ---------------------------------------------------------------- what you can do now: a tick list
DO = ['Keep a list of your trees', 'Don’t share your plantation’s location online', 'Ask your forest office about registering a property mark', 'Report a theft straight away']
TICKS = ('<div class="hl-tickset"><p class="hl-tickn" data-ticks-bar hidden><span>Tick each one as you do it.</span><span><b data-ticks-n>0</b> / ' + str(len(DO)) + ' <span>done</span></span></p>'
         '<ul class="hl-ticks" data-ticks>' + ''.join(f'<li>{i}</li>' for i in DO) + '</ul>'
         '<p class="hl-ticked-done" data-ticks-done hidden>All four are done.</p></div>')

SOURCES = [
    ('PTI, 7 May 2026 (via Devdiscourse)', 'Karnataka’s Industries Minister said farmers report rising theft and that convictions remain very low.'),
    ('Deccan Herald, Kolar growers’ association (undated)', 'The association says many thefts go unreported, and that cameras, walls, solar fencing and chips have not stopped them. We could read only a search summary of the article, not the page.'),
    ('Down To Earth, 17 March 2025', 'One farmer in Uttara Kannada lost trees in a single year despite ten CCTV cameras.'),
    ('Soundarya, PhD thesis, University of Agricultural Sciences, Dharwad, 2023', 'A survey of 200 Karnataka growers: prices, survival and theft, and cost models. Cameras and fencing costs in the cost guide come from its models.'),
    ('Divakara and others, Forest Research, 2017 (published 2018)', 'An economics model by IWST scientists. Its inputs are assumptions. It prices barbed wire fencing and a guard.'),
]
SRC = src_details(f'All {len(SOURCES)} sources, with what each one says', ''.join(f'<li><b>{n}</b><span>{t}</span></li>' for n, t in SOURCES))

PROBLEM = wide('How big is the problem?',
               p('In May 2026, Karnataka’s Industries Minister said farmers report rising theft and few thieves are convicted. One farmer lost trees in a single year despite ten cameras. In Karnataka, the Forest Act asks you to report a theft at once (<a href="/sandalwood-farming/karnataka/#step-3">the Karnataka page</a>).')
               + p('For older trees we found no survey, only reports: two Gujarat growers lost 13% and 16% of their 700 trees each, from about age 10, despite protection (IWST, Wood is Good, 2021). These are single cases, not a survey.'), 'problem')
USE = wide('What growers use',
           p('Walls, solar fencing, cameras, microchips and guards. A growers’ group in Kolar says walls, solar fencing, cameras and chips have not stopped theft on their own, so people combine them.')
           + MEASURE_CARDS
           + p(f'<a href="{G}sandalwood-farming-cost-per-acre/">What guarding and fencing cost per acre</a>'), 'measures')
NOW = wide('What you can do now', p('Four things you can do now.') + TICKS, 'now')
DYING = part('Plants dying?', p('<a href="/learn/guides/why-young-sandalwood-plants-die/">Why do young sandalwood plants die, and how do you save them?</a>'))
SOURCES_PART = part('Sources', SRC, 'sources')

INDEX = index((('problem', 'How big'), ('measures', 'What growers use'), ('now', 'What you can do'), ('sources', 'Sources')))
PARTS = [PROBLEM, USE, NOW, DYING, SOURCES_PART]

ARGS = ('protect-sandalwood-from-theft', 'Protecting sandalwood from theft', 'How to protect sandalwood from theft', LEAD,
        GLANCE + SHORT + FIGURE + INDEX, PARTS,
        ('Want help with security?', 'Plantation Care', '/services/plantation-care/', 'sun'), 'How to Protect Sandalwood Trees from Theft | RISPL',
        'What sandalwood growers use against theft, what works together, and four things you can do now.', 'long crore-g legal-g hl-g')

"""Learn guide: how to care for young sandalwood. Moved out of pages_guides.py for the visual-guide rollout (12 Dec 2026); the words are the page's own.
Shell and kit: v3/learn-build/VISUAL-PATTERN.md. CSS: block-print/inner_p03.css (yg- classes)."""
from kit import prnt
from guide_crore import p, part
from guide_young import tick_set
from vg import cards, glance, index, wide

G = '/learn/guides/'

GLANCE = glance('yc-gl', '', [('1 to 3 months', 'old: the riskiest time. In one Tamil Nadu plantation the youngest plants had the highest death rate.', False),
                              ('4 to 5 years', 'old: by this age none were dying in the same plantation.', False),
                              ('Weekly', 'checks, a good host and regular water: what young trees need.', False)], long=True)

ROW = ''.join(f'<span style="--h:{h}">{prnt("sprig")}</span>' for h in (14, 18, 23, 34, 48, 66, 84, 100))
FIGURE = ('<figure class="dw young" data-see role="img" aria-label="A row of young sandalwood plants, growing taller. The first are one to three months old, the riskiest time. The last are four to five years old.">'
          f'<div class="wrap" aria-hidden="true"><div class="row">{ROW}</div><p><b>1 to 3 months</b><span>The riskiest time</span></p><p><b>4 to 5 years</b><span>None were dying</span></p></div></figure>')

SHORT = ('<section class="short-ans wrap" id="short-answer"><h2>How do I care for young sandalwood? The short answer</h2>'
         '<p>The first few months are the riskiest. Give young trees a good host, regular water and weekly checks.</p>'
         + cards('<b>A good host</b><a href="#start">Start with good plants</a>', '<b>Regular water</b><a href="#jobs">What to do</a>', '<b>Weekly checks</b><a href="#jobs">What to do</a>', cls='hl-facts')
         + '</section>')

INDEX = index((('why', 'Why the start matters'), ('jobs', 'What to do'), ('start', 'Start with good plants')))

PARTS = [
    wide('Why the start matters', p('In one Tamil Nadu plantation, the youngest plants, one to three months old, had the highest death rate. By four to five years, none were dying.')
         + p(f'<a href="{G}why-young-sandalwood-plants-die/">Why do young sandalwood plants die, and how do you save them?</a>'), 'why'),
    wide('What to do', p('Water regularly, clear weeds, look after the host, watch for pests and prune with care. Tick each job as you do it.')
         + tick_set('Water regularly, and don’t let water stand', 'Clear weeds', 'Look after the host plants too', 'Watch for pests', 'Prune with care', hint=False)
         + p(f'Small, stiff leaves? <a href="{G}sandalwood-spike-disease/">Sandalwood spike disease: what it is and what to do</a>'), 'jobs'),
    wide('Start with good plants', p('In one trial, young sandalwood that had grown beside a host in the nursery survived better in the field.'), 'start'),
]

AFTER = ('Want us to look after them?', 'Plantation Care', '/services/plantation-care/', 'sun')
ARGS = ('young-sandalwood-care', 'Caring for young sandalwood', 'How to care for young sandalwood', 'The first few months are the riskiest. Give young trees a good host, regular water and weekly checks.',
        GLANCE + FIGURE + SHORT + INDEX, PARTS, AFTER, 'How to Care for Young Sandalwood Trees | RISPL', 'The first few months are the riskiest. How to water, weed, prune and watch over young sandalwood.', 'hl-g')

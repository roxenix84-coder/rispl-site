"""The State hub (/sandalwood-farming/) in the visual-guide format (kits: vg.py, learn_ui.py; styles: block-print/inner_states_hub.css, prefix sh-).
Words: copy-native/extras-states-hub-visual.txt. No new claims: every line on the cards is a line the State pages already have, in the page's own words.
pages_states.py calls upgrade() for the hub; it replaces the hub's colour cloth with a glance strip, a find-your-State filter and one card per State."""
import re

from kit import ARW
from learn_ui import chips, finder, none, search
from vg import cards, glance, index

DIMS = ('plant', 'cut', 'move', 'sell')
DIM_LABEL = ('Planting', 'Cutting', 'Moving or keeping', 'Selling')  # the third row is "Keeping" on two States


def _pattern(states, kinds, word):
    """How the States answer each step: one bar per step, split by answer (count in each part). aria-hidden: every answer is on the cards below."""
    rows = []
    for n, label in enumerate(DIM_LABEL):
        have = [k for k in kinds if any(s['rules'][n][0] == k for s in states)]
        parts = ''.join(f'<i class="sh-{k}" style="--n:{sum(s["rules"][n][0] == k for s in states)}"><b>{sum(s["rules"][n][0] == k for s in states)}</b></i>' for k in have)
        rows.append(f'<li><span class="sh-pl">{label}</span><span class="sh-bar">{parts}</span></li>')
    leg = ''.join(f'<li class="sh-{k}"><i aria-hidden="true"></i>{word[k]}</li>' for k in kinds)
    return f'<div class="sh-pat" data-see><ul class="sh-rows" aria-hidden="true">{"".join(rows)}</ul><ul class="sh-leg">{leg}</ul></div>'


def _card(s, steps, word):
    rows = ''.join(f'<li class="sh-{k}"><span class="sh-st">{step}</span><b>{word[k]}</b><span class="sh-t">{t}</span></li>' for step, (k, t) in zip(steps, s['rules']))
    tags = ' '.join(f'{d}:{k}' for d, (k, _t) in zip(DIMS, s['rules']))
    return (f'<li class="hl-lift sh-card" data-lf-item data-tags="{tags}" data-q="{s["name"]}" data-lf-text=".sh-nm">'
            f'<h3 class="sh-nm"><a href="/sandalwood-farming/{s["slug"]}/">{s["name"]} {ARW}</a></h3><ol class="sh-steps">{rows}</ol></li>')


def _carve(main, pat, what):
    m = re.search(pat, main, re.S)
    assert m, f'the State hub layout changed: {what}'
    return m


def upgrade(page, states, word, steps_of, order):
    """order: the four answer kinds in the order to show them (free, ask, govt, dark)."""
    kinds = [k for k in order if any(k == r[0] for s in states for r in s['rules'])]
    main = page['main']
    top = _carve(main, r'<section class="st-top".*?</section>', 'top')[0]
    end = _carve(main, r'<div class="wrap weave-end">.*?</div>', 'weave end')[0]
    items = re.findall(r'<li class="big">(.*?)</li>', _carve(main, r'<section class="true">.*?</section>', 'true')[0])
    ours = _carve(main, r'<p class="ours">.*?</p>', 'ours')[0]
    tail = main[main.index('</section>', main.index('<section class="true">')) + len('</section>'):]
    assert items, 'the hub layout changed'

    plant = [s['rules'][0][0] for s in states]
    stats = [(str(len(states)), 'State guides', True),
             (str(plant.count(order[0])), 'States where we found no rule that asks for permission to plant', True),
             (str(plant.count(order[-1])), 'States where we couldn’t find a clear rule on planting', True)]
    gl = glance('sh-gl', _pattern(states, kinds, word), stats)
    groups = []
    for n, (dim, label) in enumerate(zip(DIMS, DIM_LABEL)):
        have = [k for k in kinds if any(s['rules'][n][0] == k for s in states)]
        groups.append(chips(f'sh-f-{dim}', label, [(k, word[k]) for k in have], dim))
    ui = finder([search('sh-q', 'Find your State')] + groups, 'State guides', len(states), 'Show all')
    cs = ''.join(_card(s, steps_of(s), word) for s in states)
    ix = index([('sh-find', 'State guides'), ('sh-true', 'What’s true across India'), ('talk', 'Tell us about your land')])
    find = (f'<div class="sh-head wrap" id="sh-find"><h2>State guides</h2></div>{ui}{none("No State guide matches. Clear a choice to see more.")}'
            f'<section class="sh-find wrap" aria-label="State guides"><ul class="sh-cards">{cs}</ul></section>')
    true = (f'<section class="sh-true wrap" id="sh-true"><h2>What’s true across India</h2>{cards(*items, cls="hl-pts sh-pts")}{ours}</section>')
    new = f'<main id="main" class="states hl-g hl-u">\n  {top}{gl}{ix}{find}<section class=\"sh-end\">{end}</section>\n  {true}{tail}'
    return {**page, 'main': new}

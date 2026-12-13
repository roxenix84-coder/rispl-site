"""State pages and the State hub in the visual-guide format (kit: vg.py, learn_ui.py; styles: block-print/inner_states.css, sv- block).
Words: copy-native/extras-states-visual.txt and extras-states-hub-visual.txt. No new claims: every line is a line the pages already had.
pages_states.py calls upgrade_state() for the six States other than Karnataka (Karnataka has its own build, state_karnataka.py) and upgrade_hub() for the hub."""
import re

from kit import ARW
from learn_ui import chips, finder, none, search
from vg import cards, glance


def _swap(main, start_pat, new):
    """Replace one whole <section class="..."> ... </section> found by its opening tag; the page must still have it."""
    m = re.search(start_pat, main)
    assert m, f'the State page layout changed: {start_pat}'
    end = main.index('</section>', m.start()) + len('</section>')
    return main[:m.start()] + new + main[end:]


def upgrade_state(page, s, word, steps, checked):
    """Glance strip (step and its answer), then each step as a card with the page's own line. The old four-panel band becomes these two."""
    rules = s['rules']
    stats = ''.join(f'<li class="sv-{k}"><b>{step}</b><span>{word[k]}</span></li>' for step, (k, _t) in zip(steps, rules))
    gl = glance('sv-gl', '', [], long=True).replace('<ul class="hl-stats hl-stats-long"></ul>', f'<ul class="hl-stats hl-stats-long sv-four">{stats}</ul>')
    cs = ''.join(f'<li class="hl-lift sv-c sv-{k}"><h3>{step}</h3><p>{t}</p></li>' for step, (k, t) in zip(steps, rules))
    body = (f'<section class="sv-rules wrap" aria-labelledby="rules-h"><h2 id="rules-h">What are the rules?</h2><ul class="hl-cards sv-cards">{cs}</ul>'
            f'<p class="ours">{s.get("checked", checked)} This is our own reading of the rules, so please check with a lawyer before you act on it.</p></section>')
    main = _swap(page['main'], r'<section class="rules"', gl + body)
    return {**page, 'main': main.replace('<main id="main" class="state">', '<main id="main" class="state hl-g">', 1)}


def upgrade_hub(page, states, word, free, dark, ask, govt):
    """Glance strip, a find-your-State filter (search and chips) over the cloth, and 'what's true' as cards."""
    planting = [st['rules'][0][0] for st in states]
    stats = [(str(len(states)), 'State guides', True),
             (str(planting.count(free)), 'States where we found no rule that asks for permission to plant', True),
             (str(planting.count(dark)), 'States where we couldn’t find a clear rule on planting', True)]
    gl = glance('sv-hub-gl', '', stats)
    tags = {st['slug']: ' '.join(f'{d}:{k}' for d, (k, _t) in zip(('plant', 'cut', 'move', 'sell'), st['rules'])) for st in states}
    groups = [chips('sv-f-plant', 'Planting', [(free, word[free]), (dark, word[dark])], 'plant'),
              chips('sv-f-cut', 'Cutting', [(ask, word[ask]), (govt, word[govt]), (dark, word[dark])], 'cut'),
              chips('sv-f-sell', 'Selling', [(ask, word[ask]), (govt, word[govt]), (dark, word[dark])], 'sell')]
    ui = finder([search('sv-q', 'Find your State')] + groups, 'State guides', len(states), 'Show all')
    main = page['main']
    for st in states:
        a = f'<li><a href="/sandalwood-farming/{st["slug"]}/">'
        assert a in main, st['slug']
        main = main.replace(a, f'<li data-lf-item data-tags="{tags[st["slug"]]}" data-q="{st["name"]}"><a href="/sandalwood-farming/{st["slug"]}/">', 1)
    main = main.replace('<section class="weave" aria-label="State guides">', ui + none('No State guide matches. Clear a choice to see more.') + '<section class="weave" aria-label="State guides">', 1)
    top = re.search(r'<section class="st-top".*?</section>', main, re.S)[0]
    main = main.replace(top, top + gl, 1)
    true_ol = re.search(r'<ol>(<li class="big">.*?</li>)+</ol>', main)
    assert true_ol, 'the hub layout changed'
    items = re.findall(r'<li class="big">(.*?)</li>', true_ol[0])
    main = main.replace(true_ol[0], cards(*items, cls='hl-pts sv-true'), 1)
    return {**page, 'main': main.replace('<main id="main" class="states">', '<main id="main" class="states hl-g hl-u">', 1)}


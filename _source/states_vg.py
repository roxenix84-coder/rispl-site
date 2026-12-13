"""The six State pages (Andhra Pradesh, Gujarat, Kerala, Maharashtra, Tamil Nadu, Telangana) in the visual-guide format.
Kit: vg.py (glance, defs), visual-guide.js (share, step-through, glossary tips). Styles: block-print/inner_states.css (sv- block).
Karnataka is not touched here (state_karnataka.upgrade). No new claims: every sentence is a line the page already had.
pages_states.py calls upgrade_state() after state() has built the page, so state() and its markers stay as they were."""
import re

from learn_glossary import TERMS, slug
from vg import glance

# Terms the State pages use, as the reader meets them: (word on the page, glossary term it opens)
TIPS = (('pass', 'Transit pass'), ('Depot', 'Depot'))
_MEANING = {name: meaning for name, _g, meaning, *_rest in TERMS}


def _swap(main, start_pat, new):
    """Replace one whole <section ...> ... </section> found by its opening tag; the page must still have it."""
    m = re.search(start_pat, main)
    assert m, f'the State page layout changed: {start_pat}'
    end = main.index('</section>', m.start()) + len('</section>')
    return main[:m.start()] + new + main[end:]


def _glance(steps, rules, word):
    """Plant, cut, move, sell: the step and its answer, as four stat cards."""
    stats = ''.join(f'<li class="sv-{k}"><b>{step}</b><span>{word[k]}</span></li>' for step, (k, _t) in zip(steps, rules))
    box = glance('sv-gl', '', [], long=True)
    return box.replace('<ul class="hl-stats hl-stats-long"></ul>', f'<ul class="hl-stats hl-stats-long sv-four">{stats}</ul>')


def _path(steps, rules):
    """The four steps in order as a step-through; each step keeps its own line. Without script: four cards, all shown."""
    items = ''.join(f'<li class="hl-lift sv-c sv-{k}"><b>{step}</b><span>{text}</span></li>' for step, (k, text) in zip(steps, rules))
    return ('<figure class="hl-fig sv-steps" data-steps><div class="hl-ctl" hidden><button type="button" class="hl-btn" data-prev>Previous step</button>'
            f'<output class="hl-count">1 / {len(rules)}</output><button type="button" class="hl-btn" data-next>Next step</button></div>'
            f'<ol class="hl-flow">{items}</ol></figure>')


def _defs(lead):
    """Hidden glossary list for the terms the lead uses (the script wraps each first use in a tap-for-meaning button)."""
    out = ''
    for text, term in TIPS:
        if re.search(rf'(?<![A-Za-z]){text}(?![A-Za-z])', lead, re.I):
            sl = slug(term)
            out += f'<dt data-term="{sl}">{text}</dt><dd><p>{_MEANING[term]}</p><a href="/learn/glossary/#{sl}">Sandalwood words, explained</a></dd>'
    return f'<dl class="hl-defs" hidden>{out}</dl>' if out else ''


def upgrade_state(page, s, word, steps, checked):
    rules = s['rules']
    lead = re.search(r'<p class="lead">(.*?)</p>', page['main'], re.S)
    assert lead, 'the State page layout changed: lead'
    body = (f'<section class="sv-rules wrap" aria-labelledby="rules-h"><h2 id="rules-h">What are the rules?</h2>{_path(steps, rules)}'
            f'<p class="ours">{s.get("checked", checked)} This is our own reading of the rules, so please check with a lawyer before you act on it.</p></section>')
    main = _swap(page['main'], r'<section class="rules"', _glance(steps, rules, word) + body)
    defs = _defs(lead[1])
    if defs:  # the kit looks for glossary words inside .short-ans; the wrapper is reset to plain in CSS (.sv-lead)
        main = main.replace(lead[0], f'<div class="short-ans sv-lead">{lead[0]}</div>', 1).replace('</main>', defs + '</main>', 1)
    return {**page, 'main': main.replace('<main id="main" class="state">', '<main id="main" class="state hl-g">', 1)}

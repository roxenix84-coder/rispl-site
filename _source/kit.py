"""The pieces inner pages are made of."""
import json, pathlib

import block_print as bp
from block_print import ARW, I, pic

EMB = json.loads((pathlib.Path(__file__).parent / 'emb.json').read_text(encoding='utf-8'))


def prnt(k, cls='', pad=4):
    """One of the pictures from the logo, as a block print."""
    x0, y0, x1, y1 = EMB[k]['box']
    return f'<svg class="print {cls}" viewBox="{x0 - pad:g} {y0 - pad:g} {x1 - x0 + 2 * pad:g} {y1 - y0 + 2 * pad:g}" aria-hidden="true"><path fill-rule="evenodd" d="{EMB[k]["d"]}"/></svg>'


def trail(here, *steps):
    links = ''.join(f'<li><a href="{u}">{n}</a></li>' for n, u in (('Home', '/'), *steps))
    return f'<nav class="trail" aria-label="You are here"><ol>{links}<li aria-current="page">{here}</li></ol></nav>'


def more(text, url):
    return f'<a class="link" href="{url}">{text} {ARW}</a>'


def next_step(question, action, url, mark, tone=''):
    """The one thing to read next, as a printed panel right across the page."""
    return f'<a class="next {tone}" data-see href="{url}">{prnt(mark)}<span class="wrap"><span>{question}</span><span class="vh">. </span><b class="big">{action} {ARW}</b></span></a>'


def talk(need='', heading='Tell us about your land', mark='planter'):
    """The form at the foot of every page, with the visitor's need already chosen."""
    form = bp.page[bp.page.index('<section class="talk"'):bp.page.index('</main>')]
    form = form.replace('<h3 id="enq-h">Tell us about your land</h3>', f'<h3 id="enq-h">{heading}</h3>')
    form = form.replace(bp.prnt('planter'), prnt(mark))
    if need:
        assert f'<option value="{need}">' in form, need
        form = form.replace(f'<option value="{need}">', f'<option value="{need}" selected>')
    return form


def page_top(name, steps, h1, intro, button, cls, extra='', to='#talk'):
    """The top of a page: where you are, the heading, one sentence, one button."""
    btn = f'<a class="btn" href="{to}">{button}</a>' if button else ''
    lead = f'<p class="lead">{intro}</p>' if intro else ''
    tag = 'section' if cls != 'bare' else 'div'
    return f'''<{tag} class="top {cls}">
    <div class="top-tx">{trail(name, *steps)}<h1>{h1}</h1>{lead}{btn}</div>
    {extra}
  </{tag}>'''


def shot(n, a, alt):
    """One project photo: (file name, shape, alt text)."""
    if n.startswith('f-'):  # a frame from RISPL's own video
        return f'<span class="ph" style="--a:{a:g}"><img src="{I}{n}-360.webp" width="360" height="640" alt="{alt}" loading=lazy decoding=async></span>'
    ws = [480, 720] if a < 1 else [640, 1080 if n == 'v-karna1' else 1280]
    return f'<span class="ph" style="--a:{a:g}">{pic(n, "(max-width:800px) 84vw, 34vw", ws, ws[-1], round(ws[-1] / a), alt)}</span>'


def photos(label, *items):
    """Photos side by side; on a phone they swipe."""
    return f'<div class="phs" role="group" aria-label="{label}">{"".join(shot(*i) for i in items)}</div>'


def symbol(k):
    """Defines a print once, so a drawing can repeat it many times."""
    x0, y0, x1, y1 = EMB[k]['box']
    return f'<symbol id="y-{k}" viewBox="{x0} {y0} {x1 - x0} {y1 - y0}"><path fill-rule="evenodd" d="{EMB[k]["d"]}"/></symbol>'


# Pages kept only as a short pointer to a newer page: not in the sitemaps, and their canonical is the newer page. At launch, delete them and add 301s.
STANDINS = {'/learn/guides/when-is-sandalwood-mature/': '/learn/guides/how-long-sandalwood-takes/', '/learn/is-sandalwood-a-good-investment/': '/learn/is-sandalwood-farming-worth-it/'}

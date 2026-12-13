"""Builders for the visual-guide format (Learn pages). Kit reference: v3/learn-build/VISUAL-PATTERN.md, section "Shared kit".
Markup only; the styles are block-print/inner_vg.css and the behaviour is shared/visual-guide.js (bundled by build.py for any page whose <main> has class hl-g).
Every label stays in the markup (hidden until script runs where needed), so Kannada and Hindi are translated by the normal build."""

# How strong is the evidence behind a line: key -> (label, filled pips). Set from what each source's own entry in the page's Sources says.
TAGS = {'measured': ('Measured', 3), 'review': ('Review', 2), 'preprint': ('Preprint', 2), 'opinion': ('Opinion or plan', 1), 'claim': ('Unsupported claim', 0)}


def tag(key):
    label, n = TAGS[key]
    return f'<span class="hl-tag" data-s="{n}"><i aria-hidden="true"></i>{label}</span>'


def evidence(*items):
    """Dense list of studies as compact cards: (strength key, the sourced line)."""
    return '<ul class="hl-cards hl-evid">' + ''.join(f'<li class="hl-lift">{tag(k)}<span>{t}</span></li>' for k, t in items) + '</ul>'


def cards(*items, cls='hl-pts'):
    """A list of labelled points as cards: each item keeps its own bold lead-in."""
    return f'<ul class="hl-cards {cls}">' + ''.join(f'<li class="hl-lift">{i}</li>' for i in items) + '</ul>'


def lead_in(text):
    """'When it starts: reports ...' -> the label in bold, then the same words."""
    head, rest = text.split(': ', 1)
    return f'<b>{head}:</b> {rest}'


def wide(head, body, sid=''):
    return f'<section class="hl-wide"{f" id={chr(34)}{sid}{chr(34)}" if sid else ""}><h2>{head}</h2><div>{body}</div></section>'


def index(items, label='On this page:'):
    """The sticky section index: (id, label) pairs. Direct child of <main>, after the short answer."""
    return (f'<nav class="hl-index" aria-labelledby="hl-ix"><span id="hl-ix" class="hl-ixl">{label}</span><ol>'
            + ''.join(f'<li><a href="#{i}">{t}</a></li>' for i, t in items) + '</ol></nav>')


def defs(*names):
    """Hidden glossary list: the script wraps the first use of each term in a tap-for-meaning button. Definitions are the glossary's own."""
    from learn_glossary import TERMS, slug  # here, not at the top: learn_glossary imports guide_crore, which imports this file
    return '<dl class="hl-defs" hidden>' + ''.join(
        f'<dt data-term="{slug_}">{name}</dt><dd><p>{meaning}</p><a href="/learn/glossary/#{slug_}">Sandalwood words, explained</a></dd>'
        for name, _g, meaning, _kn, _hi, _gu in TERMS for slug_ in [slug(name)] if name in names) + '</dl>'


SHARE = ('<div class="hl-share" data-share hidden><button type="button" class="hl-btn" data-copy>Copy the answer</button>'
         '<a class="hl-btn hl-wa" data-wa href="https://wa.me/">Share on WhatsApp</a><span class="hl-toast" role="status" data-toast>Copied</span></div>')


def glance(gid, ruler, stats, long=False):
    """At-a-glance strip: heading with share buttons, an optional aria-hidden ruler, and stat cards (value, caption); count=True puts data-count on the value."""
    lis = ''.join(f'<li><b{" data-count" if c else ""}>{v}</b><span>{t}</span></li>' for v, t, c in stats)
    return (f'<section class="hl-glance wrap" aria-labelledby="{gid}"><div class="hl-gbox"><div class="hl-ghead"><h2 id="{gid}">At a glance</h2>{SHARE}</div>'
            f'{ruler}<ul class="hl-stats{" hl-stats-long" if long else ""}">{lis}</ul></div></section>')


def ruler(rows, axis_label, ticks, scale, grid=31.25):
    """Mini range chart. rows: (label, left %, width %, class). ticks: (value, text) on 0..scale. grid: gridline spacing in %."""
    body = ''.join(f'<div class="hl-rw"><span class="hl-rl">{lab}</span><span class="hl-rt"><i class="{cls}" style="left:{l:.2f}%;width:{w:.2f}%"></i></span></div>' for lab, l, w, cls in rows)
    ax = ''.join(f'<em style="left:{v / scale * 100:.2f}%">{t}</em>' for v, t in ticks)
    edge = ' hl-edge' if ticks and ticks[-1][0] == scale else ''
    return f'<div class="hl-ruler" style="--g:{grid}%" data-see aria-hidden="true">{body}<div class="hl-rw hl-rx"><span class="hl-rl">{axis_label}</span><span class="hl-rt hl-ax{edge}">{ax}</span></div></div>'


def pop_row(i, pid, name, bar, value, pop_html, cls='', small='', style=''):
    """One chart row you can tap: name, bar (inner html of the .hl-t track), value, and a detail that opens under it. Needs data-pops on the figure."""
    return (f'<li class="{cls}" style="--r:{i}{";" + style if style else ""}" data-pop="{pid}"><span class="hl-row"><span class="hl-n">{name}{f"<small>{small}</small>" if small else ""}</span>'
            f'<span class="hl-t">{bar}</span><span class="hl-v">{value}</span></span>'
            f'<div class="hl-pop" id="{pid}"><div>{pop_html}</div></div></li>')


def axis_row(ticks, scale, fmt=lambda v: str(v)):
    ems = ''.join(f'<em style="left:{v / scale * 100:.2f}%">{fmt(v)}</em>' for v in ticks)
    edge = ' hl-edge' if ticks and ticks[-1] == scale else ''
    return f'<li class="hl-axis" aria-hidden="true"><span></span><span class="hl-t{edge}">{ems}</span><span></span></li>'


def src_details(summary, items_html):
    return f'<details class="hl-src"><summary><span>{summary}</span></summary><ol class="src-list">{items_html}</ol></details>'


def taps(*items, cls=''):
    """Tap cards. items: (id, head html, peek html or '', detail html). The detail opens under the head; every detail is in the page without script."""
    lis = ''.join(
        f'<li class="hl-tap hl-lift" id="{i}"><h3 class="hl-th"><span class="hl-tt">{h}</span>{f"<span class=\"hl-tp\">{pk}</span>" if pk else ""}</h3>'
        f'<div class="hl-td" id="{i}-d"><div>{d}</div></div></li>' for i, h, pk, d in items)
    return f'<ul class="hl-taps {cls}" data-taps>{lis}</ul>'


def answer_path(cap_b, cap_span, questions, end_html, ui_labels):
    """One question at a time. questions: (question, note if no). ui_labels: (Yes, No, Back, Start again). Without script: the numbered list with every note and the closing line."""
    y, n, b, a = ui_labels
    lis = ''.join(f'<li class="hl-pq"><span class="wt-q">{q}</span><span class="wt-no"><i>If no:</i> {no}</span></li>' for q, no in questions)
    return (f'<figure class="dw hl-fig hl-path" data-path aria-labelledby="hlp-cap"><div class="wrap"><p class="hl-cap" id="hlp-cap"><b>{cap_b}</b><span>{cap_span}</span></p>'
            f'<ol class="hl-pqs">{lis}</ol><p class="hl-pend wt-yes">{end_html}</p>'
            f'<div class="hl-pathui" hidden><output class="hl-count" aria-live="polite"></output><button type="button" class="hl-btn" data-yes>{y}</button>'
            f'<button type="button" class="hl-btn" data-no>{n}</button><button type="button" class="hl-btn" data-back hidden>{b}</button>'
            f'<button type="button" class="hl-btn" data-again hidden>{a}</button></div></div></figure>')


def timeline(fid, caption, hint, events):
    """Tap-detail timeline (rules pages). events: (date, one line, detail html), oldest first; each row opens its detail under it (barDetails in visual-guide.js).
    caption: (bold line, small line). hint: the tap hint, shown only with script."""
    rows = ''.join(
        f'<li class="hl-tl-ev" style="--r:{i}" data-pop="{fid}{i}"><span class="hl-row"><span class="hl-n">{d}</span><span class="hl-tl-t">{t}</span><span class="hl-v"></span></span>'
        f'<div class="hl-pop" id="{fid}{i}"><div>{pop}</div></div></li>' for i, (d, t, pop) in enumerate(events))
    return (f'<figure class="dw hl-fig hl-range hl-tline" data-see data-pops aria-labelledby="{fid}-cap"><div class="wrap">'
            f'<p class="hl-cap" id="{fid}-cap"><b>{caption[0]}</b><span>{caption[1]}</span></p>'
            f'<p class="hl-hint" data-pops-hint hidden>{hint}</p><ol class="hl-rows">{rows}</ol></div></figure>')

"""Builders for the second Learn kit: filter lists with search and chips (shared/learn-ui.js, block-print/inner_lu.css, prefix lu-).
Markup only. Every label is in the HTML (the finder is hidden until the script runs), so Kannada and Hindi are translated with the page."""


def chips(cid, label, items, dim, all_label='All'):
    """A group of toggle chips. items: (value, text). The 'All' chip clears the dimension."""
    btns = [f'<li><button type="button" class="hl-btn lu-chip" data-f="{dim}:" aria-pressed="true">{all_label}</button></li>']
    btns += [f'<li><button type="button" class="hl-btn lu-chip" data-f="{dim}:{v}" aria-pressed="false">{t}</button></li>' for v, t in items]
    return f'<div class="lu-chips" role="group" aria-labelledby="{cid}"><b id="{cid}">{label}</b><ul>{"".join(btns)}</ul></div>'


def search(sid, label, hint=''):
    return (f'<div class="lu-search"><label for="{sid}">{label}</label><input id="{sid}" type="search" data-lf-q autocomplete="off" spellcheck="false"'
            f'{f" aria-describedby={chr(34)}{sid}-h{chr(34)}" if hint else ""}>{f"<p class={chr(34)}hl-hint{chr(34)} id={chr(34)}{sid}-h{chr(34)}>{hint}</p>" if hint else ""}</div>')


def count(noun, n):
    return f'<p class="lu-count" role="status"><b data-lf-n>{n}</b> <span>{noun}</span></p>'


def finder(parts, noun, n, clear_label, extra=''):
    """The control block above a filter list: parts are the search and chip groups; hidden until script runs."""
    return (f'<section class="lu-find wrap" data-lf-ui hidden>{"".join(parts)}<div class="lu-bar">{count(noun, n)}{extra}'
            f'<button type="button" class="hl-btn" data-lf-clear hidden>{clear_label}</button></div></section>')


def none(text):
    return f'<p class="lu-none wrap" data-lf-none hidden>{text}</p>'

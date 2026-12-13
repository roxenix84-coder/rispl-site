"""Learn guide: where the "crore per acre" figures come from. Copy: v3/learn-build/01-crore-figures/copy-en.md.
Held from going live until RISPL's scientists check its figures (research rule ref 18 §6): see HOLD_PAGES in build.py.
"""
from kit import ARW, prnt

G = '/learn/guides/'
OUT = ARW.replace('arw"', 'arw up"')


def part(head, body, sid=''):
    return f'<section{f" id={chr(34)}{sid}{chr(34)}" if sid else ""}><h2>{head}</h2><div>{body}</div></section>'


def p(t):
    return f'<p>{t}</p>'


def ul(*items):
    return '<ul>' + ''.join(f'<li>{i}</li>' for i in items) + '</ul>'


SOURCES = [
    ('Brand, Norris and Dumbrell, Australian Forestry, 2012', '32 felled trees at 16 years in Western Australia. We read the summary only.', ''),
    ('Sridhar and others, Plant Science Today, 2026', '20 trees chosen by the researchers, at 15 years, in one watered plantation in Jhansi.', ''),
    ('Arun Kumar and others, Current Science, 2011', 'A research collection of trees at Hoskote, Karnataka.', ''),
    ('Divakara and others, Forest Research, 2017 (published 2018)', 'An economics model by IWST scientists. Its inputs are assumptions.', ''),
    ('Soundarya, PhD thesis, University of Agricultural Sciences, Dharwad, 2023', 'A survey of 200 Karnataka growers: prices, survival and theft, and cost models.', ''),
    ('McComb and others, Journal of the Royal Society of Western Australia, 2009', 'Survival of trees at three watered research sites in Western Australia.', ''),
    ('Down To Earth (Hindi), 30 April 2025', 'One named farm’s survival count.', 'https://hindi.downtoearth.org.in/agriculture/down-to-earth-special-story-the-truth-of-sandalwood-cultivation'),
    ('The South First, 15 September 2023', 'The Kerala e-auction of private-land wood.', 'https://thesouthfirst.com/kerala/marayoor-sandalwood-receives-record-money-in-online-auction/'),
    ('Star of Mysore, 24 March 2026', 'A growers’ association’s prices for Karnataka and Tamil Nadu, and the buyer’s tax.', 'https://starofmysore.com/138-tonne-sandalwood-auction-on-mar-25-growers-seek-tn-model-price-fixation/'),
    ('IWST, “Sandalwood Trade” page, undated', 'A price for Class I heartwood.', 'https://iwst.icfre.gov.in/database/SIS/trade.html'),
]


def src(n, what, url):
    name = f'<a class="link" href="{url}">{n} {OUT}</a>' if url else f'<b>{n}</b>'
    return f'<li>{name}<span>{what}</span></li>'



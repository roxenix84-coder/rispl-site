"""Learn articles as visual pages: a glance strip and point cards on the three people-and-places articles (kit: vg.py, block-print/inner_vg.css).
Every number and line comes from the article's own text; nothing is added."""
from kit import more, photos
from vg import cards, glance

KANCHI = ('Ten acres for Kanchi Peetam', '/learn/articles/kanchi-peetam-plantation/')
KANPUR = ('Why a Kanpur doctor came back', '/learn/articles/kanpur-doctor-plantation/')
SCI = ('Meet the two scientists behind RISPL', '/learn/articles/meet-our-scientists/')


def also(*links):
    return '<p class="go">' + ' '.join(more(n, u) for n, u in links) + '</p>'

from pages_work import PLAY  # noqa: F401  (keeps import order the same as the other Learn modules)


def kanchi():
    stats = [('10', 'acres planted', True), ('Tamil Nadu', 'on the Peetam’s own land', False), ('3', 'things we brought: the plants, the labour and a technical team', True)]
    pts = cards('<b>We brought</b> the plants', '<b>We brought</b> the labour', '<b>We brought</b> a technical team', '<b>We planted</b> 10 acres')
    return (glance('ar-glance', '', stats, long=True)
            + f'''<section class="pj-ph n3">{photos('Photos of Sri Kanchi Kamakoti Peetam, Tamil Nadu', ('v-kanchi1', .8, 'People planting a sandalwood plant in a pit ringed with flowers'), ('v-kanchi2', .8, 'A planting ceremony among tall trees'), ('v-kanchi3', .8, 'A prayer beside flower-ringed planting pits'))}</section>
  <section class="told wrap"><div><h2>What we did</h2></div><div><p class="big say">We brought the plants, the labour and a technical team, and planted 10 acres.</p>{pts}<p class="go">{more('See the project', '/our-work/kanchi-kamakoti-peetam/')}</p>{also(KANPUR, SCI)}</div></section>''')


def kanpur():
    stats = [('2023', 'the year a doctor in Kanpur asked if sandalwood would grow on 10 acres', True), ('10', 'acres in Kanpur', True), ('2', 'plantings: the first, then more a year later', True)]
    pts = cards('<b>First</b> we tested the soil', '<b>Then</b> we designed the plantation', '<b>Then</b> we planted it', '<b>A year later</b> the doctor planted more')
    return (glance('ar-glance', '', stats, long=True)
            + f'''<section class="pj-ph n3">{photos('Photos of Kanpur, Uttar Pradesh', ('f-kanpur1', .5625, 'Water running between rows of newly planted sandalwood'), ('f-kanpur3', .5625, 'Young trees growing under a cloudy sky'), ('f-kanpur2', .5625, 'A freshly watered row of young sandalwood'))}</section>
  <section class="told wrap"><div><h2>What happened next</h2></div><div><p class="big say">We tested the soil, designed the plantation and planted it. A year later, the doctor planted more.</p>{pts}<p class="go">{more('See the project', '/our-work/kanpur/')}</p>{also(KANCHI, SCI)}</div></section>''')


def scientists(pairs):
    stats = [('30+', 'years in sandalwood anatomy and forest botany: Dr K T Chandrashekar', True), ('30+', 'years in forest chemistry: G Ravikumar', True), ('31', 'research works: G Ravikumar', True)]
    return glance('ar-glance', '', stats, long=True) + pairs.replace('<li>', '<li class="hl-lift">') + '<div class="wrap">' + also(KANCHI, KANPUR) + '</div>'

"""Learn guide: what one acre of sandalwood costs to start and run, line by line. Copy: v3/learn-build/04-cost-per-acre/copy-en.md.
Cost only: no returns, no income, no prices for wood. Every figure below is a Karnataka-survey or IWST model figure turned into rupees an acre
(per-hectare figure divided by 2.4711, rounded to the nearest 100 rupees, or 10 under 1,000) unless the copy says "our arithmetic" for something else.
Held from going live until a scientist checks the cost figures and a lawyer reads the registration lines: see HOLD_PAGES in build.py.
"""
from guide_crore import OUT, p, part, ul
from vg import axis_row, cards, defs, glance, index, lead_in, pop_row, ruler, src_details, wide

G = '/learn/guides/'
HA = 2.4711  # acres in a hectare
SQ_ACRE_M = 4046.86 ** 0.5  # side of a square acre, metres


def ac(per_ha):
    """Rupees (or plants) a hectare -> an acre, rounded: nearest 100 from 1,000 up, else nearest 10."""
    v = per_ha / HA
    return round(v / 100) * 100 if v >= 1000 else round(v / 10) * 10


def inr(n):
    """12345 -> ₹12,345 and 162400 -> ₹1,62,400 (Indian grouping)."""
    s = str(int(round(n)))
    if len(s) > 3:
        head, tail = s[:-3], s[-3:]
        parts = []
        while len(head) > 2:
            parts.insert(0, head[-2:])
            head = head[:-2]
        s = ','.join(([head] if head else []) + parts + [tail])
    return '₹' + s


def lakh(n, places=1):
    return f'₹{n / 100000:.{places}f} lakh'


def span(lo, hi):
    return f'{inr(lo)} to {inr(hi)}'


# ---------------------------------------------------------------- the figures, per hectare, as the sources print them
T1, T2, T3 = 'model 1', 'model 2', 'model 3'
T = {  # Soundarya thesis, 2023: Tables 4.9, 4.16, 4.23 (establishment), costs for 2021 to 2022
    'land': (9389, 11799), 'sapl': (15855, 6382), 'host': (3639 + 167, 7893 + 146),
    'pits': (8318, 5800), 'manure': (48102 + 4980 + 1473 + 12, 36640 + 5568 + 580 + 5211),
    'drip': (42463, 28394), 'irrig': (27426, 24748), 'bore': (401383, 143649), 'fence': (168263 + 28082, 88390 + 9593),
    'cam': (6389, 168), 'total': (765940, 374961, 694800),
}
P = {  # Divakara and others, Forest Research, 2018: first-year cost data, per hectare
    'land': 8000, 'sapl': 12000, 'pits': 7000, 'host': 250 + 1400, 'manure': 4000 + 1400, 'water': 350000, 'fence_per_m': 650,
}
# ranges an acre (low, high), each with who gives the low and who gives the high
LAND = (ac(7113), ac(T['land'][1]))  # low: model 3
SAPL_PAID = (ac(T['sapl'][1]), ac(T['sapl'][0]))
SAPL_ASK = (7000, 52800)  # 202 plants at ₹35 (our arithmetic) up to 440 plants at ₹120 (one seller's page)
HOST = (ac(P['host']), ac(T['host'][1]))
PIT_PER_PLANT_PAPER = 17.5  # 20 pits a day at ₹350
PITS = (5700, 9100)  # our arithmetic: 11.8 days x 486 and 19.5 days x 465 (thesis days and wages); the 2018 paper's rate gives 7,100
MANURE = (ac(P['manure']), ac(T['manure'][0]))
DRIP = (ac(T['drip'][1] + T['irrig'][1]), ac(44655 + 27710))  # high: model 3
BORE = (ac(T['bore'][1]), ac(T['bore'][0]))
FENCE_ACRE_M = 4 * SQ_ACRE_M
FENCE = (ac(T['fence'][1] + T['cam'][1]), round(FENCE_ACRE_M * P['fence_per_m'] / 100) * 100)
YEARLY = (33400, 61800)  # a year on average, care and guarding: thesis model 1 (our arithmetic) and the 2018 IWST paper (our arithmetic)

ONCE = [
    ('Land preparation', 'Machine hours and working days', LAND, 'thesis, 2018 paper'),
    ('Sandalwood saplings', 'Joins what farmers paid and what sellers ask. Leave blank if a planting plan covers them', (SAPL_PAID[0], SAPL_ASK[1]), 'thesis; asking prices (our arithmetic)'),
    ('Host plants', 'Seed or small plants. Leave blank if a planting plan covers them', HOST, 'thesis, 2018 paper'),
    ('Pits and planting labour', 'Digging, planting, firming', PITS, 'our arithmetic from the thesis; 2018 paper'),
    ('Manure and fertiliser at planting', 'Farmyard manure in each pit. Leave blank if a planting plan covers it', MANURE, 'thesis, 2018 paper'),
    ('Drip set and first watering', 'Drip set after subsidy, as the thesis counts it, and water at planting', DRIP, 'thesis'),
    ('Fencing and cameras', 'Materials and labour', FENCE, 'thesis; 2018 paper (our arithmetic for a square acre)'),
]
ONCE_LOW = round(sum(r[2][0] for r in ONCE) / 100) * 100
ONCE_HIGH = round(sum(r[2][1] for r in ONCE) / 100) * 100
BORE_LINE = ('Borewell and pump, only if you have no water', 'Leave blank if your land has water', BORE, 'thesis')
YEARS = 15
ALL_LOW = ONCE_LOW + YEARLY[0] * YEARS
ALL_HIGH = ONCE_HIGH + YEARLY[1] * YEARS

# ---------------------------------------------------------------- figure 1: the cost bars
SCALE_MAX = 175000
BAR_ROWS = [
    ('Land preparation', LAND, 'once'), ('Saplings, as farmers paid', SAPL_PAID, 'once'), ('Saplings, at asking prices, 2025 to 2026', SAPL_ASK, 'once'),
    ('Host plants', HOST, 'once'), ('Pits and planting', PITS, 'once'), ('Manure and fertiliser', MANURE, 'once'),
    ('Drip set (after subsidy) and first watering', DRIP, 'once'), ('Borewell and pump (only if you have no water)', BORE, 'once'), ('Fencing and cameras', FENCE, 'once'),
    ('Care and guarding, on average each year (not one-time)', YEARLY, 'year'),
]


YEAR_MAX = 75000


# what each bar counts, and where the figures come from: the calculator's own hints and sources where they fit, short new lines where they don't
BAR_POPS = [
    ('Machine hours and working days', 'thesis, 2018 paper', 'land'),
    ('What a sapling cost Karnataka farmers in recent studies: about ₹8 to ₹30 a plant.', 'thesis', 'saplings'),
    ('What sellers ask in listings seen in November 2026: ₹35 to ₹90 a plant, and ₹120 on one seller’s page.', 'thesis; asking prices (our arithmetic)', 'saplings'),
    ('Seed or small plants for the helper plants whose roots sandalwood joins.', 'thesis, 2018 paper', 'saplings'),
    ('Digging, planting and firming, priced at the thesis’s own days and wages.', 'our arithmetic from the thesis; 2018 paper', 'pits'),
    ('Farmyard manure in each pit, at planting.', 'thesis, 2018 paper', 'pits'),
    ('Drip set after subsidy, as the thesis counts it, and water at planting', 'thesis', 'water'),
    ('Leave blank if your land has water', 'thesis', 'water'),
    ('Materials and labour', 'thesis; 2018 paper (our arithmetic for a square acre)', 'fence'),
    ('Manure, water, weeding, guards', 'thesis, 2018 paper', 'care'),
]


def bar_row(i, label, rng, kind):
    lo, hi = rng
    top = YEAR_MAX if kind == 'year' else SCALE_MAX
    what, source, where = BAR_POPS[i]
    pop = (f'<span>{what}</span><span><b>Source:</b> <span>{source}</span></span>'
           f'<a class="link" href="#{where}">Details below</a>')
    bar = f'<i style="left:{lo / top * 100:.2f}%;width:max({(hi - lo) / top * 100:.2f}%,6px)"></i>'
    return pop_row(i, f'cpop{i}', label, bar, span(lo, hi), pop, cls=f'cp-{kind}', style='--g:33.3333%' if kind == 'year' else '')


TICKS = [0, 50000, 100000, 150000]
YTICKS = [0, 25000, 50000, 75000]
BARS = ('<figure class="dw hl-fig hl-range cp-bars" data-see data-pops aria-labelledby="cpb-cap"><div class="wrap">'
        '<p class="hl-cap" id="cpb-cap"><b>What one acre costs, line by line</b><span>The lowest and the highest figure we found or worked out, in rupees. A long bar means the sources disagree, not that it always costs that much.</span></p>'
        '<p class="hl-hint" data-pops-hint hidden>Tap a bar to see what it counts and where it comes from.</p>'
        '<ol class="hl-rows">' + axis_row(TICKS, SCALE_MAX, inr)
        + '<li class="cp-h">Once, in the first year</li>' + ''.join(bar_row(i, *r) for i, r in enumerate(BAR_ROWS[:-1]))
        + '<li class="cp-h">Every year, on its own scale</li>'
        + axis_row(YTICKS, YEAR_MAX, inr).replace('<li class="hl-axis"', '<li class="hl-axis" style="--g:33.3333%"') + bar_row(len(BAR_ROWS) - 1, *BAR_ROWS[-1]) + '</ol></div></figure>')

MULTI = ('<section class="cp-multi wrap"><p>For more than one acre, plants, pits, hosts and care multiply by the number of acres. Fencing doesn’t: a bigger block needs less fence for each acre.</p>'
         f'<p>First year, with water on the land: {span(ONCE_LOW, ONCE_HIGH)}. With a new borewell: {span(ONCE_LOW + BORE[0], ONCE_HIGH + BORE[1])}.</p></section>')

# ---------------------------------------------------------------- figure 2: an acre from above, three plans
PLANS = [
    ('5 m × 4 m', 'A host between each pair of sandalwood in a row', 202, 202, 'A', (4, 5, [(1, 2.5, 's'), (3, 2.5, 'h')])),
    ('6 m × 3 m', 'Hosts in staggered rows between the sandalwood', 225, 225, 'B', (6, 3, [(1.5, 0.75, 's'), (4.5, 2.25, 'h')])),
    ('Survey average', 'Pattern of two sandalwood to one host, on an even grid', 434, 217, 'C', (6, 3, [(1.5, 0.75, 's'), (4.5, 0.75, 's'), (3, 2.25, 'h')])),
]
DOT = 0.72


def pattern(pid, w, h, dots, r=DOT):
    shapes = ''.join(
        f'<circle cx="{x}" cy="{y}" r="{r}" class="{"cp-s" if k == "s" else "cp-h"}"/>' for x, y, k in dots)
    return f'<pattern id="cp{pid}" x="1" y="1" width="{w}" height="{h}" patternUnits="userSpaceOnUse">{shapes}</pattern>'


def plan_svg(pid, w, h, dots):
    r = 0.55 if pid == 'C' else DOT
    side = round(SQ_ACRE_M, 1)
    return (f'<svg viewBox="0 0 {side + 2:g} {side + 2:g}" aria-hidden="true" focusable="false"><defs>{pattern(pid, w, h, dots, r)}</defs>'
            f'<rect x="1" y="1" width="{side}" height="{side}" class="cp-plot"/><rect x="1" y="1" width="{side}" height="{side}" fill="url(#cp{pid})"/></svg>')


PLANS_FIG = ('<figure class="dw hl-fig hl-plans cp-plans" data-see data-tabs aria-labelledby="cpp-cap"><div class="wrap">'
             '<p class="hl-cap" id="cpp-cap"><b>One acre from above, three plans</b><span>Each square is one acre, about 64 m on a side. The dots show each pattern, not an exact count, and are drawn larger than the plants.</span></p>'
             '<div class="hl-tabs" role="group" aria-labelledby="cpp-cap" hidden>' + ''.join(
                 f'<button type="button" class="hl-btn" aria-pressed="false" data-tab="plan{pid}">{name}</button>' for name, _n, _s, _h, pid, _g in PLANS) + '</div>'
             '<ol class="hl-panels">' + ''.join(
                 f'<li id="plan{pid}" class="cp-plan">{plan_svg(pid, *g)}<div class="cp-pt"><b>{name}</b><span>{note}</span><span class="cp-n"><i class="cp-ks"></i>{s} sandalwood<i class="cp-kh"></i>{h} hosts</span></div></li>'
                 for name, note, s, h, pid, g in PLANS) + '</ol></div></figure>')

# ---------------------------------------------------------------- figure 3: year by year, thesis model 1
CARE = [33300, 32900, 33000, 21400, 18100, 8600, 200, 9400, 200, 200, 200, 0, 0, 0, 0]
GUARD = [0, 0, 0, 0, 0, 11400, 11400, 32200, 32200, 32200, 32200, 32200, 53400, 53400, 53400]
Y_MAX = 60000
CW, CH, CL, CB = 600, 250, 46, 28  # chart width, plot height, left margin, bottom margin


def years_chart(mobile=False):
    cw, ch, cl, cb = (260, 220, 50, 30) if mobile else (CW, CH, CL, CB)
    step = (cw - cl) / YEARS
    bw = step * 0.66
    out = [f'<svg class="{"cp-sv-m" if mobile else "cp-sv-d"}" viewBox="0 0 {cw} {ch + cb + 10}" aria-hidden="true" focusable="false">']
    for t in (0, 20000, 40000, 60000):
        y = ch - t / Y_MAX * ch + 4
        out.append(f'<line x1="{cl}" x2="{cw}" y1="{y:.1f}" y2="{y:.1f}" class="cp-g"/><text x="{cl - 6}" y="{y + 4:.1f}" text-anchor="end">{inr(t)[1:]}</text>')
    for i, (c, g) in enumerate(zip(CARE, GUARD)):
        x = cl + i * step + (step - bw) / 2
        hc, hg = c / Y_MAX * ch, g / Y_MAX * ch
        yc = ch + 4 - hc
        if hc:
            out.append(f'<rect x="{x:.1f}" y="{yc:.1f}" width="{bw:.1f}" height="{hc:.1f}" class="cp-care" data-n="{i + 1}"/>')
        if hg:
            out.append(f'<rect x="{x:.1f}" y="{yc - hg:.1f}" width="{bw:.1f}" height="{hg:.1f}" class="cp-guard" data-n="{i + 1}"/>')
        if not mobile or i % 2 == 0:
            out.append(f'<text x="{x + bw / 2:.1f}" y="{ch + 22}" text-anchor="middle">{i + 1}</text>')
        if i in (0, 7, 12):
            anchor, tx = ('start', x) if (mobile and i == 0) else (('end', cw - 2) if (mobile and i == 12) else ('middle', x + bw / 2))
            out.append(f'<text x="{tx:.1f}" y="{yc - hg - 5:.1f}" text-anchor="{anchor}">{inr(c + g)}</text>')
    out.append('</svg>')
    return ''.join(out)


YEARS_FIG = ('<figure class="dw hl-fig hl-rowslide cp-years" data-see data-rowslide="cp-yt" aria-labelledby="cpy-cap"><div class="wrap">'
             '<p class="hl-cap" id="cpy-cap"><b>Which years cost most</b><span>Rupees an acre each year, one Karnataka survey model (52 farms)</span></p>'
             '<div aria-hidden="true">' + years_chart() + years_chart(True) + '<p class="cp-axt">Year</p><p class="cp-key"><i class="cp-ks cp-kc"></i>Care<i class="cp-ks cp-kg"></i>Guarding</p></div>'
             f'<div class="hl-slider" data-rowslide-ui hidden><label for="cp-yr">Year</label><div class="hl-sl"><input type="range" id="cp-yr" min="1" max="{YEARS}" step="1" value="1"></div>'
             '<output for="cp-yr" class="hl-age">1</output><p class="hl-hint">Drag or use the arrow keys.</p></div>'
             '<div class="hl-view" role="status" hidden></div></div></figure>')

# ---------------------------------------------------------------- the short answer
SHORT_ITEMS = [
    f'Starting: {lakh(ac(T["total"][1]))} to {lakh(ac(T["total"][0]))} an acre in three Karnataka farm models, with costs from 2021 to 2022. Most of it is water and fencing. At the prices farmers paid, saplings and host plants are among the smallest lines.',
    'Each year: care costs most in years 1 to 3, about ₹33,000 an acre a year in one model. Guarding costs most in the later years.',
    'Over 15 years: the sums we found run from about ₹8 lakh (IWST’s package) to about ₹17 lakh (the thesis models, which also count land rent, interest and family labour). The calculator counts only what is listed here, so its range is lower: ' + f'{span(ALL_LOW, ALL_HIGH)} with no borewell.',
    'These are model sums, mostly from Karnataka. None is a quote. Your land, your State and the year will change them.',
    'This page counts what you spend. It says nothing about what you may get back, and a low cost here is no sign of a good outcome.',
    'RISPL sells planting and care. Our plan prices are in the section “What does a planting service charge, and what does it cover?” and in one row of the calculator.',
]
SHORT = ('<section class="short-ans cp-short wrap" id="short-answer"><h2>How much does one acre of sandalwood cost? The short answer</h2>'
         '<ul class="hl-cards hl-facts">' + ''.join(f'<li class="hl-lift">{lead_in(t) if i < 3 else t}</li>' for i, t in enumerate(SHORT_ITEMS)) + '</ul>'
         '<p><a class="link" href="#calculator">Jump to the calculator</a></p><p class="upd">Written 12 December 2026, from sources dated 2011 to 2026. Prices change.</p></section>')

LAKH = 100000
GLANCE = glance('hl-gl', ruler(
    [('Starting, in the first year', ac(T['total'][1]) / (20 * LAKH) * 100, (ac(T['total'][0]) - ac(T['total'][1])) / (20 * LAKH) * 100, 'hl-ra'),
     ('Over 15 years, all the sums we found', 8 / 20 * 100, 9 / 20 * 100, 'hl-rc')],
    'Rupees', [(0, '₹0'), (5 * LAKH, '₹5 lakh'), (10 * LAKH, '₹10 lakh'), (15 * LAKH, '₹15 lakh'), (20 * LAKH, '₹20 lakh')], 20 * LAKH, grid=25),
    [(f'{lakh(ac(T["total"][1]))} to {lakh(ac(T["total"][0]))}', 'to start one acre, in three Karnataka farm models, with costs from 2021 to 2022. Most of it is water and fencing.', False),
     ('About ₹33,000', 'an acre a year for care in years 1 to 3, in one model. Guarding costs most in the later years.', False),
     ('₹8 lakh to ₹17 lakh', 'over 15 years, from IWST’s package to the thesis models. The thesis models also count land rent, interest and family labour.', False)], long=True)

# ---------------------------------------------------------------- small tables
TBL_COUNT = [0]


def tbl(caption, heads, rows):
    TBL_COUNT[0] += 1
    cid = f'cpt{TBL_COUNT[0]}'
    head = ''.join(f'<th scope="col">{h}</th>' for h in heads)
    body = ''.join('<tr>' + f'<th scope="row">{r[0]}</th>' + ''.join(f'<td>{c}</td>' for c in r[1:]) + '</tr>' for r in rows)
    return f'<div class="tbl cp-tbl" tabindex="0" role="region" aria-labelledby="{cid}"><table><caption class="vh" id="{cid}">{caption}</caption><thead><tr>{head}</tr></thead><tbody>{body}</tbody></table></div>'


def fold(summary, inner):
    return f'<details><summary>{summary}</summary>{inner}</details>'


M1, M2, M3 = 'Thesis, model 1 (52 farms)', 'Thesis, model 2 (32 farms)', 'Thesis, model 3 (20 farms)'
PAPER = 'IWST paper, 2018'

# ---------------------------------------------------------------- the parts
def lead_dot(text):
    """'Water. A new borewell ...' -> the first word or words in bold, then the same sentences."""
    head, rest = text.split('. ', 1)
    return f'<b>{head}.</b> {rest}'


WHY = wide('Why do the published costs differ so much?',
           p('Published costs differ because they count different things: water, fencing, plant numbers, guards, the year of the prices and what is included. The Institute of Wood Science and Technology in Bengaluru (IWST) and a university thesis give the most detail, and they differ in six ways. This guide counts costs only. For past prices of the wood, see <a href="/learn/sandalwood-price/">sandalwood price per kg, and why every number differs</a>.')
           + p('We lean on four sources. A 2023 thesis from Dharwad costed three kinds of Karnataka farm, with costs for 2021 to 2022. We call them models 1 to 3: sandalwood with red gram and hebbevu, with mango, and with pomegranate. The 2018 IWST paper is an IWST cost model. IWST’s planting package dates from about 2011 to 2012. IWST’s magazine is from 2021. The Sources list has the details.')
           + cards(*[lead_dot(t) for t in (
               'Water. A new borewell was more than half of the set-up cost in one model. On land that already has water it costs nothing.',
               'Fencing. Fence length grows with the side of the plot, not its area. One acre needs about three times as much fence for each acre as a square block of ten acres (our arithmetic).',
               'Plants. Plans run from about 160 to 450 sandalwood plants an acre, and a plant costs from ₹8 to ₹120.',
               'Guards. One model pays for up to four guards a hectare in the last six years. Another pays for guarding only from year 6.',
               'Year and wages. The sources use costs from about 2011 to 2012, 2018 and 2021 to 2022. A day’s wage was ₹350 in one and about ₹465 in another.',
               'What is counted. One thesis total includes land rent, interest and family labour. Another source does not.')])
           + p('We turned each hectare figure into an acre figure by dividing by 2.47, and rounded it. One acre is about 0.4 hectare, or 40 guntas. Where we did other sums, we say “our arithmetic”.'), 'why-differ')

LAND_PART = part('What does land preparation cost?',
                 p(f'About {span(*LAND)} an acre, for land that is already open farmland. It means levelling, ploughing and marking where the pits will go. IWST says to prepare the site three to four months before planting.')
                 + fold('The figures behind this line', tbl('Land preparation, a hectare and an acre', ['Source', 'What it counted', 'A hectare', 'An acre'], [
                     (M1, '9.6 working days and 4.9 machine hours', inr(T['land'][0]), inr(ac(T['land'][0]))),
                     (M2, '11.6 working days and 6.2 machine hours', inr(T['land'][1]), inr(ac(T['land'][1]))),
                     (M3, '5.0 working days and 5.0 machine hours', inr(7113), inr(ac(7113))),
                     (PAPER, 'A digger for 10 hours at ₹800 an hour', inr(P['land']), inr(ac(P['land'])))]))
                 + p('Clearing trees or stones, or levelling a slope, would add to this. We found no figure for them. A soil test is part of our Land Suitability Check, which is a paid visit. We tell you the fee before you book.')
                 + p('<a href="/services/land-suitability-check/">See Land Suitability Check</a>'), 'land')

PLANTS_PART = wide('How many sandalwood and host plants go on one acre, and how far apart?',
                   p('One acre usually holds about 160 to 450 sandalwood plants, with host plants on top. Hosts are the helper plants whose roots sandalwood joins. Most plans use about one host for each sandalwood, and some suggest two or three.')
                   + p('Sandalwood roots reach only about 1.5 to 3 metres sideways, so a host has to be close. A review in Current Science puts the best spacing between a sandalwood and its host at 1.5 to 3 metres.')
                   + PLANS_FIG
                   + tbl('Plans we found, converted to one acre', ['Plan', 'Sandalwood an acre', 'Hosts an acre', 'Source'], [
                       ('5 m × 4 m, a host between each pair of sandalwood in a row', '202', '202', 'Current Science review, 2021'),
                       ('6 m × 3 m, amla hosts in staggered rows', '225', '225', 'Current Science review, 2021; IWST package'),
                       ('Pure plantation, 3 m × 3 m to 5 m × 5 m', '162 to 450', 'Not counted', 'IWST magazine, 2021'),
                       ('Karnataka survey average, model 1', '434', '217 (hebbevu, a timber tree)', 'Thesis, 2023'),
                       ('Karnataka survey average, model 2', '333', '60 (mango)', 'Thesis, 2023'),
                       ('Karnataka survey average, model 3', '402', '201 (pomegranate)', 'Thesis, 2023'),
                       ('10 ft × 10 ft, one seller’s plan', '440', 'Not stated', 'A seller’s page, 2025')])
                   + p('More plants isn’t better. In the survey, 92 of every 100 farmers planted closer than 400 sandalwood a hectare, which is 162 an acre. The thesis model thins back to 400 a hectare in year 8, and counts the cost. A Vanuatu growers’ guide, for a different sandalwood, says growth stalls when plants are closer than 3 m × 4 m.')
                   + p(f'Plants and pits both scale with the plan you choose, so decide the spacing first. <a href="{G}sandalwood-host-plants/">What are sandalwood host plants?</a> says which plants work as hosts.'), 'plants')

SAPLINGS_PART = part('What do sandalwood saplings and host plants cost?',
                     p(f'A sandalwood sapling cost Karnataka farmers about ₹8 to ₹30 in recent studies. Sellers ask ₹35 to ₹90 in listings we saw in November 2026, and one seller’s page from July 2025 asks ₹120. For one acre that is {span(*SAPL_PAID)} at the prices farmers paid, and {span(*SAPL_ASK)} at asking prices (our arithmetic).')
                     + p('The range is wide for good reasons. Most Karnataka farmers in the survey took part in a State scheme that supplies seedlings (76.5% of the farms). IWST’s own cost to raise a seedling was about ₹7, without supervision or buildings. Punjab forest nurseries were reported at ₹35 a plant in 2021. Marketplace prices change with the order size, the plant’s height and whether a host is in the bag.')
                     + p(f'A cheap plant is no bargain if it is weak. Ask its age and height, look at the roots and check that a pot host is in the bag. <a href="{G}why-young-sandalwood-plants-die/">Why do young sandalwood plants die, and how do you save them?</a>')
                     + p(f'Host plants cost much less, about {span(*HOST)} an acre, because they are cheap plants or seed.')
                     + fold('The figures behind this line', tbl('Sapling and host prices', ['Source', 'What it says', 'A plant'], [
                         (M1, '1,072 sandalwood a hectare, bought at an average price', '₹14.79'),
                         (M2, '823 sandalwood a hectare', '₹7.75'),
                         (M3, '993 sandalwood a hectare', '₹14.40'),
                         (PAPER, '400 seedlings a hectare', '₹30'),
                         ('IWST package, about 2011 to 2012', 'Cost to raise a seedling in a root-trainer cup, without supervision or buildings', '₹7'),
                         ('IWST magazine, 2021', 'Punjab forest nurseries, in-State and out-of-State buyers', '₹35 and ₹45'),
                         ('Marketplace listings, 18 November 2026', 'Asking prices; ₹90 is for 30 to 45 cm with a host, minimum order 200', '₹35 to ₹90'),
                         ('A seller’s page, dated 9 July 2025', 'The seller’s count is 440 plants an acre for ₹52,800 (about 436 by arithmetic)', '₹120'),
                         (M1 + ', hosts', '536 hebbevu a hectare (217 an acre)', '₹6.79'),
                         (M2 + ', hosts', '148 mango a hectare (60 an acre)', '₹53.16'),
                         (M3 + ', hosts', '497 pomegranate a hectare (201 an acre)', '₹12.60'),
                         (PAPER + ', hosts', 'Pigeon pea seed, 1 kg at ₹250, and sowing labour ₹1,400 a hectare', 'Seed (no plant price)')]))
                     + p('The 2018 IWST paper also uses citrus as a second host and leaves its cost out.'), 'saplings')

PITS_PART = part('How big are the pits, and what do they cost?',
                 p(f'At the thesis’s own days and wages, pits and planting labour cost about {span(*PITS)} an acre. IWST advises a pit 45 cm each way, dug three to four months before planting, with 2 to 3 kg of well-rotted farmyard manure added at planting.')
                 + p('The sources disagree on the cost of one pit. The 2018 IWST paper has one labourer digging 20 pits a day at ₹350, which is ₹17.50 a pit. The thesis prints pit labour at only ₹170 to ₹200 a day in models 1 and 2, less than half the ₹465 to ₹486 wage it uses elsewhere, so its printed pit figures look low. We priced its days at its wages instead.')
                 + fold('The figures behind this line', tbl('Pits and planting', ['Source', 'What it counted', 'A hectare', 'An acre'], [
                     (M1, '48 working days for pits and planting', inr(T['pits'][0]), inr(ac(T['pits'][0]))),
                     (M2, '29 working days for pits and planting', inr(T['pits'][1]), inr(ac(T['pits'][1]))),
                     (M3, '45 working days for pits and planting', inr(16815), inr(ac(16815))),
                     (PAPER, '400 pits, 20 labourers for one day at ₹350', inr(P['pits']), inr(ac(P['pits']))),
                     ('Our arithmetic, thesis wages', '11.8 days an acre at ₹486, and 19.5 days at ₹465', '', '₹5,700 and ₹9,100'),
                     ('Our arithmetic, 2018 paper', '404 plants (the 5 m × 4 m plan) at ₹17.50 a pit', '', inr(round(PIT_PER_PLANT_PAPER * 404 / 100) * 100))])), 'pits')

WATER_PART = part('What does water cost: a borewell, pipes and drip?',
                  p(f'If you must dig a borewell, water is the biggest cost: {span(*BORE)} an acre in the Karnataka models, before the drip set. A drip set (after subsidy, as the thesis counts it) and the first watering cost {span(*DRIP)} an acre in the three models. The sources don’t give the cost before subsidy.')
                  + p('If your land already has water, the borewell line is nothing. The thesis table doesn’t say whether every farm dug a new borewell, so the borewell lines are averages across farms.')
                  + p('How much water? IWST advises watering on planting day, then daily at 8 to 10 litres a plant for early establishment, then every fourth day for 3 to 6 months. For 202 to 434 sandalwood plants, that is about 1,600 to 4,300 litres a day at first, for the sandalwood plants alone and before the hosts (our arithmetic). Drip is better than flooding, IWST says, because it drains properly.')
                  + fold('The figures behind this line', tbl('Water, a hectare and an acre', ['Source', 'Borewell and pump', 'Drip set, after subsidy', 'Watering at planting'], [
                      (M1, f'{inr(T["bore"][0])} ({inr(ac(T["bore"][0]))} an acre)', f'{inr(T["drip"][0])} ({inr(ac(T["drip"][0]))})', f'{inr(T["irrig"][0])} ({inr(ac(T["irrig"][0]))})'),
                      (M2, f'{inr(T["bore"][1])} ({inr(ac(T["bore"][1]))} an acre)', f'{inr(T["drip"][1])} ({inr(ac(T["drip"][1]))})', f'{inr(T["irrig"][1])} ({inr(ac(T["irrig"][1]))})'),
                      (M3, f'{inr(334483)} ({inr(ac(334483))} an acre)', f'{inr(44655)} ({inr(ac(44655))})', f'{inr(27710)} ({inr(ac(27710))})'),
                      (PAPER, f'Borewell, pipes, transformer, 5 horsepower pump and drip together: {inr(P["water"])} ({inr(ac(P["water"]))} an acre)', 'In the same sum', 'Not priced')]))
                  + p(f'Yearly watering and power are in <a href="#care">care each year</a>. <a href="{G}best-soil-for-sandalwood/">What soil is best for sandalwood?</a> covers drainage.'), 'water')

FENCE_PART = part('What do fencing and protection cost?',
                  p(f'Fencing is the second-biggest set-up line: about {span(*FENCE)} for one acre. Fence length depends on the shape and size of your plot. A square acre has about {round(FENCE_ACRE_M)} metres of boundary. A square block of ten acres has about 80 metres of boundary for each acre. So one acre costs more to fence, acre for acre, than a big block.')
                  + p(f'The thesis lumped barbed wire, solar, concrete and living fences together. The 2018 IWST paper priced barbed wire at ₹6.5 lakh a kilometre, labour included, which is ₹650 a metre. For a square acre that comes to {inr(round(FENCE_ACRE_M * P["fence_per_m"] / 100) * 100)} (our arithmetic).')
                  + fold('The figures behind this line', tbl('Fencing and cameras', ['Source', 'Fence, materials', 'Fence, labour', 'Cameras', 'An acre, all'], [
                      (M1, inr(168263), inr(28082), inr(6389), inr(ac(T['fence'][0] + T['cam'][0]))),
                      (M2, inr(88390), inr(9593), inr(168), inr(ac(T['fence'][1] + T['cam'][1]))),
                      (PAPER, f'{inr(260000)} for 400 m, labour included', 'In the same sum', 'None', inr(round(FENCE_ACRE_M * P['fence_per_m'] / 100) * 100) + ' for 254 m (our arithmetic)')]))
                  + p(f'A fence helps keep out cattle and goats and slows thieves. It doesn’t stop theft on its own, so growers combine fences, walls, cameras and guards. Guarding costs most in the later years: see <a href="#care">care each year</a>. <a href="{G}protect-sandalwood-from-theft/">How to protect sandalwood from theft</a>'), 'fence')

LABOUR_PART = part('How much labour does one acre need?',
                   p('In the two survey models, setting up took about 29 to 52 working days an acre in the first year, plus about 2 to 2.5 hours of machine work. Fencing and pits take most of it.')
                   + tbl('Working days an acre in the first year', ['Task', 'Model 1', 'Model 2'], [
                       ('Land preparation', '3.9', '4.7'), ('Pits and planting', '19.5', '11.8'), ('Manure and fertiliser', '4.3', '4.3'), ('Fencing', '24.4', '8.0'), ('All four', '52.1', '28.8')])
                   + p('A day’s wage was ₹465 in model 1 and ₹486 in model 2, in 2021 to 2022. It was ₹350 in the 2018 IWST paper, which priced a guard at ₹5,000 a month. After planting, labour is mostly care and guarding.'), 'labour')

CARE_PART = wide('What does care cost each year?',
                 p('In one survey model, care costs about ₹33,000 an acre a year for the first three years, then falls. Guarding starts in year 6 and rises to ₹53,400 a year in years 13 to 15.')
                 + p('Care means manure, fertiliser, watering, weeding, spraying, pruning, replacing dead plants and, in year 8, thinning (₹9,200 an acre). In that model, replacing plants was a small cost: about 36 sandalwood plants an acre in the first two years.')
                 + YEARS_FIG
                 + p('Guarding is the biggest cost over 15 years in most of these models. It came to ₹3.4 lakh an acre in the model shown and ₹6.1 lakh in the thesis’s second model, and about half of ₹19.87 lakh a hectare (about ₹4 lakh an acre) in IWST’s older package. The 2018 IWST paper assumed more: ₹9.2 lakh an acre (our arithmetic), at ₹5,000 a month for each guard, with one guard a hectare in years 2 and 3, two in years 4 to 9 and four in years 10 to 15. The thesis says farmers hired more guards after year 6, when heartwood starts to form.')
                 + p('The 2018 paper has almost no care cost, only fertiliser: about ₹700 an acre a year for five years (our arithmetic). Averaged over 15 years, care and guarding come to about ₹33,400 an acre a year in the model shown and ₹61,800 in the 2018 paper (our arithmetic).')
                 + fold('Year by year, model 1', tbl('Cost an acre each year, thesis model 1', ['Year', 'Care', 'Guarding', 'Together'],
                                                     [(str(i + 1), inr(c), inr(g), inr(c + g)) for i, (c, g) in enumerate(zip(CARE, GUARD))]).replace('<table>', '<table id="cp-yt">', 1))
                 + p('Our Plantation Care page explains what we do each year for a yearly fee. We quote the fee after learning about your trees. Ask for the yearly fee in writing. <a class="link" href="/services/plantation-care/">See Plantation Care</a>'), 'care')

REGISTER_PART = part('Do I need to register the plantation, or pay a fee, to plant?',
                     p('In the States whose rules we read, we found no rule that asks for permission to plant sandalwood, and no registration fee for planting. We read Karnataka, Maharashtra, Tamil Nadu and Kerala in November 2026.')
                     + p('The rules start when you cut, move or sell. Karnataka: permission to cut, and a pass to move. Maharashtra: forest department permission to cut, and a pass to move. Tamil Nadu: the forest department cuts, and you need a permit and a property mark to move. Kerala: only the forest department can cut or remove it, and we couldn’t confirm the pass procedure. A State may bar planting on some land, such as paddy fields in Kerala. We found no fee figures, and we couldn’t confirm how each works today. Ask your forest office and a lawyer before you plant.')
                     + p('In June 2025 the Centre published model rules for cutting trees on farmland. As the reports read, they ask landowners to register plantations on a national timber portal. Each State decides whether to use them. We found no mention of sandalwood, we haven’t read the full rules, and we found no fee.')
                     + p(f'Keep your land papers and a record of what you planted. <a href="{G}is-sandalwood-farming-legal-in-india/">Is sandalwood farming legal in India?</a>') + p('For one State in full, see <a href="/sandalwood-farming/karnataka/">Karnataka</a>.'), 'register')

HELP_PART = part('Is there government help with the cost?',
                 p('Possibly: we found three schemes, but we did not confirm that any is open to you today. Check your State first.')
                 + cards(*[lead_in(t) for t in ('The central horticulture mission (MIDH): its 2025 guidelines, dated 31 December 2024, list sandalwood under cost-intensive aromatic plants, with a cost norm of ₹1.25 lakh a hectare. Help is 40% of that norm in general areas (50% in some regions), for up to 2 hectares for each person, paid in two instalments. That is at most about ₹50,000 a hectare, or ₹20,200 an acre. It covers planting material and materials for nutrient and pest management. A cost norm is the ceiling used to work out the subsidy. It isn’t an estimate of what planting costs.',
                      'Karnataka’s Krishi Aranya Protsaha Yojane: seedlings at subsidised rates, and ₹125 for each plant that survives, paid over three years (₹35, ₹40 and ₹50), for up to 400 plants a hectare, as IWST’s magazine and the thesis describe it. In the Karnataka survey, 12% of farmers had used it.',
                      'Karnataka’s scheme to raise seedlings for public distribution: 76.5% of the surveyed farms had used it.')])
                 + p('RISPL doesn’t arrange or apply for these schemes. Ask your State horticulture or forest department what is open in your district.') + p('<a href="/learn/government-support/">What is the government doing for sandalwood?</a>'), 'help')

SERVICE_PART = part('What does a planting service charge, and what does it cover?',
                    p('Our Sandalwood Planting page lists two plans, each for 5 acres or more: Gold at ₹1.3 lakh an acre and Premium at ₹1.8 lakh an acre. You get the full price in writing before any work starts.')
                    + p('Both plans include the sandalwood plants, the host plants and our fertiliser. In both, land, water, power and fencing are yours. With Gold, you also pay for moving and unloading the plants, the machines, the workers, and our trainer’s travel, food and stay. With Premium, our team brings the machines and does the planting. Plans start at 5 acres, so for one acre the plan prices are for comparison only. On a bigger block fencing costs less an acre.')
                    + p('The price pays for more than the plants, because the plans include fertiliser and, with Premium, our team and machines. So a planting price is not the all-in cost, and it isn’t comparable with the plant line alone. In the sources above, water and fencing are most of the set-up cost, and they sit outside both plans.')
                    + p('Plants, hosts and fertiliser, the three lines a plan covers, come to about ₹5,500 to ₹31,800 an acre at the prices farmers paid, and up to ₹78,200 at asking prices (our arithmetic). The ₹78,200 rests on one seller’s ₹120 plant. Ask for the rest of the price line by line before you decide. The full price is in writing before any work starts.')
                    + p('<a class="link" href="/services/sandalwood-planting/">See Sandalwood Planting</a>')
                    + p(f'<a href="{G}how-long-sandalwood-takes/">How long does sandalwood take?</a>')
                    + p(f'<a href="{G}crore-per-acre-sandalwood/">Where do the “crore per acre” sandalwood figures come from?</a>')
                    + p(f'Before you pay any company, ask about fees and extras: <a href="{G}what-to-ask-a-sandalwood-company/">What to ask a sandalwood company before you sign, and the red flags</a>'), 'service')

LEAVES_OUT = part('What do these figures leave out?',
                  ul('What you may get back. This page is cost only. No one can tell today what wood will sell for in 15 years or more. These guides cover what is known and what is not:<br><a href="/learn/guides/how-long-sandalwood-takes/">How long does sandalwood take?</a><br><a href="/learn/guides/crore-per-acre-sandalwood/">Where do the “crore per acre” sandalwood figures come from?</a>', 'The land: buying it, renting it, or the rent you give up. One thesis total counts it, and our lines don’t.', 'Your own time and your family’s labour.',
                     'Intercrops such as red gram, mango or pomegranate. We left their costs out where the sources let us.', 'Interest on borrowed money, and taxes such as GST on plants and services.',
                     'Replacing plants after the first years, and losses to theft or disease.', 'A soil test, legal advice, and the cost of cutting, moving and selling the wood at the end. We found no figures for these.',
                     'A person you trust to watch the land, if you live far away. Ask who is responsible, in writing.', 'Rising prices. The sources use costs from 2011 to 2022, and today’s may be higher.'), 'leaves-out')

# ---------------------------------------------------------------- the calculator
def meter(lo, hi, top, gauge=False):
    """The guide's own range for a line, drawn on a short scale; script adds a dot where your figure falls."""
    attrs = 'data-cp-gauge' if gauge else f'data-cp-range="{lo},{hi}"'
    return (f'<span class="hl-meter" {attrs} data-cp-max="{top}" aria-hidden="true"><i style="left:{lo / top * 100:.2f}%;width:max({(hi - lo) / top * 100:.2f}%,6px)"></i>'
            f'<b class="hl-me"{" hidden" if gauge else ""}></b></span>')


WHERE = ''.join(f'<span class="cp-where" data-where-is="{k}" hidden>{t}</span>' for k, t in (('below', 'Below the guide range'), ('inside', 'Inside the guide range'), ('above', 'Above the guide range')))


def calc_row(i, label, hint, rng, src, attr):
    lo, hi = rng
    top = round(hi * 1.25 / 1000) * 1000 or 1000
    return (f'<tr><th scope="row">{label}<span>{hint}</span></th><td data-label="Guide, an acre">{span(lo, hi)}<span>{src}</span>{meter(lo, hi, top)}</td>'
            f'<td data-label="Your figure"><label class="vh" for="cp{i}">Your figure for {label.lower()}, in rupees</label>'
            f'<input id="cp{i}" type="number" inputmode="numeric" aria-describedby="cp-msg" min="0" step="100" {attr}>{WHERE}</td></tr>')


def calc():
    rows = ''.join(calc_row(i, *r, 'data-cp-once') for i, r in enumerate(ONCE + [BORE_LINE]))
    n = len(ONCE) + 1
    rows += ('<tr><th scope="row">A planting service price, if you buy one<span>Gold and Premium cover plants, hosts and fertiliser. Put your own figures for everything else</span></th><td data-label="Guide, an acre">₹1,30,000 or ₹1,80,000<span>our Planting page, 5 acres or more</span>' + meter(130000, 180000, 225000) + '</td>'
             '<td data-label="Your figure"><label class="vh" for="cpp">Your figure for a planting service price, in rupees</label><input id="cpp" type="number" inputmode="numeric" aria-describedby="cp-msg" min="0" step="100" data-cp-once>' + WHERE + '</td></tr>')
    rows += (f'<tr><th scope="row">Anything else, such as a soil test or legal advice<span>We found no figure</span></th><td data-label="Guide, an acre">No figure found</td>'
             f'<td data-label="Your figure"><label class="vh" for="cp{n}">Your figure for anything else, in rupees</label><input id="cp{n}" type="number" inputmode="numeric" aria-describedby="cp-msg" min="0" step="100" data-cp-once></td></tr>')
    FOR = ' '.join([f'cp{i}' for i in range(n + 1)] + ['cpp'])
    once_guide = f'Guide, without a borewell: {span(ONCE_LOW, ONCE_HIGH)}. With one: {span(ONCE_LOW + BORE[0], ONCE_HIGH + BORE[1])}.'
    year_top = round(YEARLY[1] * 1.25 / 1000) * 1000
    all_top = round(ALL_HIGH * 1.25 / 10000) * 10000
    return (
        '<div class="cp-calc" data-cp-calc role="group" aria-labelledby="calc-h">'
        '<p>Type your own quotes, line by line. The guide shows the range from this page, for one acre. This only adds up costs. It doesn’t predict yours.</p>'
        '<p data-cp-nojs>Without JavaScript, write your figures in the boxes and add them up on paper. You can print this page.</p>'
        '<div class="tbl cp-tbl" tabindex="0" role="region" aria-labelledby="cpcap"><table><caption class="vh" id="cpcap">Your cost for one acre, line by line</caption>'
        '<thead><tr><th scope="col">Line</th><th scope="col">Guide, an acre</th><th scope="col">Your figure (₹)</th></tr></thead><tbody>'
        '<tr class="cp-sec"><th scope="colgroup" colspan="3">Once, in the first year</th></tr>' + rows +
        f'<tr class="cp-tot"><th scope="row" id="cph1">Your one-time total<span>{once_guide}</span></th><td></td><td data-label="Your figure"><output data-cp-sum-once for="{FOR}" aria-labelledby="cph1" aria-live="off">—</output></td></tr>'
        '<tr class="cp-sec"><th scope="colgroup" colspan="3">Every year</th></tr>'
        f'<tr><th scope="row">Care and guarding, on average each year<span>Manure, water, weeding, guards</span></th><td data-label="Guide, an acre">{span(*YEARLY)}<span>thesis, 2018 paper</span>{meter(YEARLY[0], YEARLY[1], year_top)}</td>'
        f'<td data-label="Your figure"><label class="vh" for="cpy">Your figure for care and guarding each year, in rupees</label><input id="cpy" type="number" inputmode="numeric" aria-describedby="cp-msg" min="0" step="100" data-cp-year>{WHERE}</td></tr>'
        f'<tr><th scope="row">Number of years<span>The sources use 15. Guarding costs most late, so a shorter period costs less a year than the average</span></th><td data-label="Guide, an acre">{YEARS}</td>'
        f'<td data-label="Your figure"><label class="vh" for="cpn">Number of years</label><input id="cpn" type="number" inputmode="numeric" aria-describedby="cp-msg" min="1" max="40" step="1" value="{YEARS}" data-cp-years></td></tr>'
        f'<tr class="cp-tot"><th scope="row" id="cph2">Your care and guarding total</th><td data-label="Guide, an acre">For 15 years: {span(YEARLY[0] * YEARS, YEARLY[1] * YEARS)}</td><td data-label="Your figure"><output data-cp-sum-care for="cpy cpn" aria-labelledby="cph2" aria-live="off">—</output></td></tr>'
        f'<tr class="cp-all"><th scope="row" id="cph3">Your total for one acre<span>Guide, 15 years, no borewell: {span(ALL_LOW, ALL_HIGH)}</span></th><td data-label="Guide, an acre">{meter(ALL_LOW, ALL_HIGH, all_top, True)}</td><td data-label="Your figure"><output data-cp-sum-all for="{FOR} cpy cpn" aria-labelledby="cph3" aria-live="off" aria-atomic="true">—</output></td></tr>'
        '</tbody></table></div>'
        '<p class="vh" role="status" data-cp-say></p>'
        '<p class="cp-msg" id="cp-msg" data-cp-msg></p><p class="cp-note">This range is wider than the three model totals above, because it joins the lowest or highest line from different sources. No single source has all the lows or all the highs. Your own quotes matter more than this guide.</p>'
        '<p class="cp-acts"><button class="hl-btn" type="button" data-cp-clear hidden>Clear my figures</button><button class="hl-btn" type="button" data-print hidden>Print this page</button></p></div>')


CALC_PART = wide('Work out your own cost for one acre', calc(), 'calculator').replace('<h2>', '<h2 id="calc-h">', 1)

# ---------------------------------------------------------------- sources
SOURCES = [
    ('Soundarya, PhD thesis, University of Agricultural Sciences, Dharwad, 2023', 'A survey of 200 Karnataka sandalwood farms. Costs for 2021 to 2022 in three farm models, per hectare: tables 4.9 to 4.11, 4.16, 4.17, 4.23 and 4.24. Model 1 has 52 farms (sandalwood, red gram, hebbevu), model 2 has 32 (with mango) and model 3 has 20 (with pomegranate). Costs were recalled by farmers and projected forward. We read the tables in full. One printed total (model 2) doesn’t add up, so we use the corrected sum.', ''),
    ('Divakara, Viswanath, Nikhitha and Kumar, Forest Research 7:223, 2018 (volume dated 2017)', 'An IWST cost model from visits to Karnataka farms. It doesn’t say which year its prices are from. The journal is an open-access one of uncertain standing.', ''),
    ('Viswanath, Joshi and Rathore, IWST, technology package for raising sandal plantations from quality planting material, undated (about 2011 to 2012)', 'Cost to raise a seedling, a 6 m × 3 m plan with amla, and a 15-year cost of ₹19.87 lakh a hectare, about half of it guarding.', ''),
    ('IWST, Wood is Good, volume 2, issue 2, July to September 2021', 'Pit size, spacing, watering, the Karnataka schemes and Punjab nursery prices. A magazine, not a trial.', ''),
    ('Doddabasawa and Chittapur, Current Science 120(7), 10 April 2021', 'A review. Table 3 gives spacings and host counts for commercial plantings in India, and the text gives host ratios and root reach.', ''),
    ('A Vanuatu growers’ guide, ACIAR Monograph 151, 2012', 'A different sandalwood species, in another country. Used only for the warning about close spacing.', ''),
    ('Mission for Integrated Development of Horticulture, operational guidelines 2025 (dated 31 December 2024), page 51', 'The cost norm and the share of help for sandalwood.', 'https://nhb.gov.in/writereaddata/082825102800MIDH%20Guideline%202025.pdf'),
    ('Marketplace listings of white sandalwood plants, seen 18 November 2026', 'Asking prices from two plant marketplaces, with minimum orders. Sellers weren’t contacted.', 'https://www.exportersindia.com/beed/sandalwood-plants.htm'),
    ('A contract-farming seller’s web page, dated 9 July 2025, seen 18 November 2026', 'A plan of 10 ft × 10 ft, 440 plants an acre, at ₹120 a plant. We use only the plant count and the plant price.', 'https://www.maatitatva.com/contract-farming/detail/45'),
    ('RISPL’s Sandalwood Planting, Plantation Care and Land Suitability Check pages, seen 12 December 2026', 'Our own plans, what each covers, and how the other fees are quoted.', ''),
    ('Our legal guide and State pages, last checked November 2026; press reports of the June 2025 model rules', 'What we found on planting, passes and registration. These are our readings, not legal advice.', ''),
]


def src(n, what, url):
    name = f'<a class="link" href="{url}">{n} {OUT}</a>' if url else f'<b>{n}</b>'
    return f'<li>{name}<span>{what}</span></li>'


SOURCES_PART = part('Sources', src_details(f'All {len(SOURCES)} sources, with what each one says', ''.join(src(*s) for s in SOURCES))
                    + p('Words explained: <a href="/learn/glossary/#t-host-ratio">see the glossary</a>.') + p('We read these between 17 November and 12 December 2026. The costs come from Karnataka models and old papers, not from invoices.'), 'sources')

INDEX = index((('why-differ', 'Why costs differ'), ('land', 'Set-up, line by line'), ('water', 'Water and fencing'), ('care', 'Care each year'), ('register', 'Rules and help'),
               ('service', 'Planting service'), ('calculator', 'Your own sum'), ('sources', 'Sources')))
DEFS = defs('Host plant', 'Host ratio', 'Intercrop', 'Pit', 'IWST')

PARTS = [WHY, LAND_PART, PLANTS_PART, SAPLINGS_PART, PITS_PART, WATER_PART, FENCE_PART, LABOUR_PART, CARE_PART, REGISTER_PART, HELP_PART, SERVICE_PART, CALC_PART, LEAVES_OUT, SOURCES_PART, DEFS]

AFTER = ('Not sure what your land needs?', 'Land Suitability Check', '/services/land-suitability-check/', 'seed')
ARGS = ('sandalwood-farming-cost-per-acre', 'Cost per acre', 'How much does it cost to start and run one acre of sandalwood?',
        f'To start one acre: about {lakh(ac(T["total"][1]))} to {lakh(ac(T["total"][0]))} in the Karnataka farm figures we found, with a borewell. About {span(ONCE_LOW, ONCE_HIGH)} if your land already has water (the calculator’s range). Then care and guarding: about {span(*YEARLY)} an acre a year, averaged over 15 years. Land, your own labour and interest are not counted.',
        GLANCE + SHORT + BARS + MULTI + INDEX, PARTS, AFTER, 'Sandalwood Farming Cost Per Acre in India, Line by Line | RISPL',
        'What it costs to start and run one acre of sandalwood in India: land, plants, hosts, pits, water, fencing, labour and yearly care. Sourced, with a calculator.', 'long crore-g cp-g hl-g')

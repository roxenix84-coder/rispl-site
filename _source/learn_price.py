"""Learn page /learn/sandalwood-price/: why every sandalwood price per kg looks different. Copy: v3/learn-build/05-price-explainer/copy-en.md.
Past prices only: no per-tree or per-acre value, and no price multiplied by any yield. Every figure has its source, its date and the source's own strength.
Held from going live until a scientist and a lawyer read it: see HOLD_PAGES in build.py.
"""
from guide_crore import OUT, p, part, ul
from kit import ARW, next_step, prnt, talk, trail
from vg import axis_row, cards, defs, glance, index, pop_row, src_details, wide

G = '/learn/guides/'
HUB = ('Learn', '/learn/')
AXIS_MAX = 25000


def inr(n):
    """12345 -> ₹12,345 and 162400 -> ₹1,62,400 (Indian grouping)."""
    s = str(int(round(n)))
    if len(s) > 3:
        head, tail = s[:-3], s[-3:]
        groups = []
        while len(head) > 2:
            groups.insert(0, head[-2:])
            head = head[:-2]
        s = ','.join(([head] if head else []) + groups + [tail])
    return '₹' + s


def lk(label, url):
    return f'<a class="link" href="{url}">{label} {OUT}</a>'


# ---------------------------------------------------------------- drawing 1: the price ladder (Karnataka's own list, March 2021)
LADDER = [  # (class as the list prints it, what it is, rupees a kg, kind)
    ('Heartwood billets, class I', 'Vilayetbudh: sound billets of at least 9 kg a piece', 12200, 'h'),
    ('Heartwood roots, class I', 'Pieces of at least 6.75 kg', 9700, 'h'),
    ('Heartwood, short sound pieces', 'Gotla: no limit on weight or number of pieces', 7000, 'h'),
    ('Heartwood pieces and chips', 'Ain chilta', 5400, 'm'),
    ('Heartwood and sapwood mixed', 'Milvachilta: chips with fair parts of both', 3400, 'm'),
    ('Saw dust', 'Powder from sawing the wood', 810, 's'),
    ('White chips', 'Chips of sapwood only', 105, 's'),
    ('Bark and waste', '', 25, 's'),
]
LADDER_KEY = [('h', 'Heartwood pieces'), ('m', 'Chips and mixed wood'), ('s', 'Sapwood, dust and waste')]


LADDER_AXIS = 15000  # rupees a kilogram across the ladder
LIST_SOURCE = 'Karnataka Forest Department price list, March 2021, as printed in an IWST magazine. A list price, not a sale.'


def ladder_row(i, name, what, v, k):
    bar = f'<i style="left:0;width:max({v / LADDER_AXIS * 100:.2f}%,4px)"></i>'
    pop = (f'<span>{what}</span>' if what else '') + f'<span><b>Source:</b> <span>{LIST_SOURCE}</span></span>'
    return pop_row(i, f'lad{i}', name, bar, inr(v), pop, cls=f'pl-{k}')


LADDER_FIG = ('<figure class="dw hl-fig hl-range pl-ladder" data-see data-pops aria-labelledby="pll-cap"><div class="wrap">'
              '<p class="hl-cap" id="pll-cap"><b>One kilogram, eight rungs</b><span>Eight of the 20 classes in Karnataka Forest Department’s price list, March 2021, rupees a kilogram, picked to show the spread, not the highest prices</span></p>'
              '<p class="hl-hint" data-pops-hint hidden>Tap a rung to see what the class is and where the price comes from.</p>'
              '<ol class="hl-rows">' + axis_row((0, 5000, 10000, 15000), LADDER_AXIS, inr) + ''.join(ladder_row(i, *r) for i, r in enumerate(LADDER)) + '</ol>'
              '<p class="hl-key">' + ''.join(f'<span><i class="pl-k pl-{k}"></i>{t}</span>' for k, t in LADDER_KEY) + '</p></div></figure>')

# ---------------------------------------------------------------- drawing 2: dated ranges by kind of number
RANGES = [  # (what, kind of number and date, low, high, style, shown)
    ('Karnataka depot price list, first six classes', 'List price, March 2021', 7000, 12700, 'rec', '₹7,000 to ₹12,700'),
    ('Kerala department rates, first and second class', 'A quote from a news report, June 2021, tax not checked', 14000, 16000, 'quo', '₹14,000 to ₹16,000'),
    ('Kerala e-auction, all lots, classes mixed', 'Auction totals, September 2023, our arithmetic', 10400, 12200, 'rec', '₹10,400 to ₹12,200'),
    ('One grade in two States (two quotes)', 'A growers’ association, March 2026: Karnataka ₹7,000, Tamil Nadu ₹22,823', 7000, 22823, 'two', '₹7,000 and ₹22,823'),
    ('Institute page, Class I and “domestic market”', 'A quote, undated', 7500, 16500, 'quo', '₹7,500 to ₹16,500'),
    ('White sandalwood in trade-directory listings', 'Asking prices, saved on 12 December 2026', 3000, 15000, 'ask', '₹3,000 to ₹15,000'),
]
RANGE_KEY = [('rec', 'A sale or an official list'), ('quo', 'A quote: someone said it'), ('ask', 'An asking price')]
TICKS = (0, 5000, 10000, 15000, 20000, 25000)


RANGE_POPS = [  # per row: kind of number, then a sentence the page already says about it
    ('A sale or an official list', 'Strength: an official list, printed in a government institute’s magazine. It is five years old. We found no newer list.'),
    ('A quote: someone said it', 'Strength: a news feature quoting forest officials.'),
    ('A sale or an official list', 'Strength: an official’s totals in a news report. The per-kg figures are ours and mix classes. It was one auction.'),
    ('A quote: someone said it', 'The gap could come from the year, the class, a list price against an auction average, or tax. The article’s headline says the growers want Tamil Nadu’s way of fixing prices, so read the figure as a quote, not a record.'),
    ('A quote: someone said it', 'Class I heartwood, oil, and the “domestic market” and international prices. No date or method; the footer says 2014.'),
    ('An asking price', 'Strength: asking prices from sellers we haven’t checked, with no sale shown, no date on most, and no tax stated. We couldn’t open a price-tracking page, so we give no price for retail packs of “chandan lakdi” on shopping sites.'),
]


def range_row(i, w, when, lo, hi, s, shown):
    if s == 'two':  # two separate quotes: two dots, not one range
        bar = ''.join(f'<i class="pl-dot" style="left:{v / AXIS_MAX * 100:.2f}%"></i>' for v in (lo, hi))
        cls = 'pl-quo'
    else:
        bar = f'<i style="left:{lo / AXIS_MAX * 100:.2f}%;width:max({(hi - lo) / AXIS_MAX * 100:.2f}%,6px)"></i>'
        cls = f'pl-{s}'
    kind, said = RANGE_POPS[i]
    pop = f'<span><b>{kind}</b></span><span>{said}</span>'
    return pop_row(i, f'rng{i}', w, bar, shown, pop, cls=cls, small=when)


RANGE_FIG = ('<figure class="dw hl-fig hl-range pl-range" data-see data-pops aria-labelledby="plr-cap"><div class="wrap">'
             '<p class="hl-cap" id="plr-cap"><b>Six kinds of number, one scale</b><span>Rupees a kilogram, by who said it and when. The rows are not the same product.</span></p>'
             '<p class="hl-hint" data-pops-hint hidden>Tap a row to see what kind of number it is and how far to trust it.</p>'
             '<ol class="hl-rows">' + axis_row(TICKS, AXIS_MAX, lambda t: inr(t) if t else '₹0') + ''.join(range_row(i, *r) for i, r in enumerate(RANGES)) + '</ol>'
             '<p class="hl-key">' + ''.join(f'<span><i class="pl-k pl-{k}"></i>{t}</span>' for k, t in RANGE_KEY) + '</p></div></figure>')

# ---------------------------------------------------------------- drawing 3: from tree to buyer, and who sets each price
FLOW = [  # (picture, step, who sets the price)
    ('sprig', 'Who buys the wood', 'It depends on the State: a government depot, a state buyer, or another buyer the State allows.'),
    ('planter', 'The depot sorts it', 'The forest department sorts the wood into classes and prints a price for each.'),
    ('offer', 'The sale', 'Bidders at an e-auction, or a state buyer such as KSDL, Karnataka’s state soap company. A reserve price is the lowest the seller will take.'),
    ('oil', 'Oil, chips and goods', 'The maker, and the importer who declares a value at the border. Oil and chips are priced on their own, not as wood.'),
    ('sun', 'A shop or website', 'The seller. The price adds the seller’s costs, tax and margin, and may be per kg, per litre or per bottle.'),
]


FLOW_FIG = ('<figure class="dw hl-fig hl-flowfig pl-flow" data-see data-steps aria-labelledby="plf-cap"><div class="wrap">'
            '<p class="hl-cap" id="plf-cap"><b>From tree to buyer: who sets the price</b><span>Five steps, five different prices</span></p>'
            '<div class="hl-ctl" hidden><button type="button" class="hl-btn" data-prev>Previous step</button><output class="hl-count">1 / 5</output><button type="button" class="hl-btn" data-next>Next step</button></div>'
            '<ol class="hl-flow">'
            + ''.join(f'<li class="hl-lift"><span class="pl-pic" aria-hidden="true">{prnt(k)}</span><b>{n}</b><span class="pl-who">{w}</span></li>' for k, n, w in FLOW)
            + '</ol></div></figure>')

# ---------------------------------------------------------------- the full class list (table)
CLASSES = [  # (class, what it is, rupees a kg), as the March 2021 list prints them
    ('Vilayetbudh (Billets I)', 'Sound billets of at least 9 kg a piece', 12200), ('Chinnabudh (Billets II)', 'Slightly inferior billets of at least 4.5 kg', 10900),
    ('Panjam (Billets III)', 'Billets with small knots, cracks and hollows, at least 2.2 kg', 10000), ('Gotla', 'Short, sound pieces, no limit on weight or number', 7000),
    ('Ghatabadla', 'Billets with knots, cracks and small hollows, at least 4.5 kg', 12700), ('Bagardad', 'Solid pieces of any size', 10900),
    ('Roots I', 'Pieces of at least 6.75 kg', 9700), ('Roots II', 'Pieces of at least 2.25 kg', 8300), ('Roots III', 'Small and side roots under 2.25 kg', 8500),
    ('Jajpokal I', 'Hollow pieces of at least 3.1 kg', 13700), ('Jajpokal II', 'Hollow pieces of at least 1.3 kg', 10600), ('Ainbagar', 'Solid, cracked and hollow pieces of at least 450 g', 8900),
    ('Cheriya or China Sali', 'Pieces and chips of heartwood, large chilta', 5500), ('Ain chilta', 'Pieces of heartwood', 5400), ('Hatri chilta', 'Heartwood and chips from planing billets', 2850),
    ('Milvachilta', 'Heartwood and chips, fair parts of heartwood and sapwood', 3400), ('Basola buini', 'Small heartwood and sapwood chips', 3600),
    ('Saw dust', 'Powder from sawing the wood', 810), ('White chips', 'Chips of sapwood only', 105), ('Bark and waste', '', 25),
]
def cell(name, what):
    return f'{what}<small>{name}</small>' if what else name


TABLE = ('<details class="pl-tbl"><summary>See all 20 classes and their prices</summary><div class="pl-scroll" tabindex="0" role="region" aria-label="All 20 classes, with prices in rupees a kilogram"><table>'
         '<caption>Karnataka Forest Department price list, March 2021, rupees a kilogram, as printed in an IWST magazine</caption><thead><tr><th scope="col">What it is, and its class name</th><th scope="col">₹ a kg</th></tr></thead><tbody>'
         + ''.join(f'<tr><th scope="row">{cell(c, w)}</th><td>{inr(v)}</td></tr>' for c, w, v in CLASSES) + '</tbody></table><p class="pl-note">Printed as in the magazine. Roots III is listed higher than Roots II, and we haven’t been able to ask why. Class I is not the highest price on this list: Jajpokal I (hollow pieces of at least 3.1 kg) is ₹13,700 and Ghatabadla is ₹12,700, as printed.</p></div></details>')

# ---------------------------------------------------------------- the short answer
GLANCE = glance('hl-gl', '', [
    ('₹7,000 to ₹12,700', 'a kg for the first six heartwood classes, in the Karnataka Forest Department price list of March 2021. Five years old, and the latest we found.', False),
    ('₹105', 'a kg for white chips, which are sapwood only, in the same list.', False),
    ('₹7,000 and ₹22,823', 'a kg for one grade, in Karnataka and in Tamil Nadu, in March 2026. Two quotes, not a range.', False)], long=True)
SHORT = ('<section class="short-ans wrap" id="short-answer"><h2>The short answer</h2>'
         '<p>There is no single price for a kilogram of sandalwood. In the Karnataka Forest Department price list of March 2021, as printed in an IWST magazine, the first six heartwood classes ran from ₹7,000 to ₹12,700 a kg, and white chips (sapwood only) were ₹105. That list is five years old and is the latest we found.</p>'
         '<p>Heartwood is the dark, scented middle of the trunk. Sapwood is the pale outer wood. A billet is a straight, trimmed piece of heartwood.</p>'
         '<ul class="hl-cards hl-facts">'
         '<li class="hl-lift">The State, the tax and the year. One growers’ association put one grade at ₹7,000 in Karnataka and ₹22,823 in Tamil Nadu in March 2026. It didn’t say how it got ₹22,823.</li></ul>'
         '<p>Every number here is a past price from a public source, with its date. None is a forecast, none is an offer for any grower’s wood, and none tells you what a grower would be paid.</p>'
         '<p>RISPL wrote this page. We plant and look after sandalwood for landowners.</p>'
         '<p class="upd">Written 12 December 2026, from sources dated 2021 to 2026. Prices change.</p></section>')
LADDER_SECTION = f'<section class="hl-ladder wrap">{LADDER_FIG}</section>'
INDEX = index((('why', 'Why numbers differ'), ('buyer', 'Tree to buyer'), ('grades', 'The classes'), ('lists', 'Lists and auctions'), ('gap', 'Karnataka and Tamil Nadu'),
               ('oil', 'Oil, chips and shops'), ('read', 'Read a price'), ('gaps', 'Not confirmed'), ('sources', 'Sources')))
DRAWING = GLANCE + SHORT + LADDER_SECTION + INDEX
DEFS = defs('Billet', 'Heartwood', 'Sapwood', 'Depot', 'Reserve price', 'KSDL', 'IWST', 'Chips')


def dated(label, when, said, strength):
    return f'<b>{label}.</b> <em class="pl-when">{when}</em> {said}<span class="pl-str">Strength: {strength}</span>'


def tick_list(*items, total):
    """Interactive ticks: each question becomes a checkbox with script; the count and the closing line are in the page's own words."""
    return ('<div class="hl-tickset"><p class="hl-tickn" data-ticks-bar hidden><span>Tick each question the source answers.</span><span><b data-ticks-n>0</b> / ' + str(total) + ' <span>answered</span></span></p>'
            '<ul class="hl-ticks" data-ticks>' + ''.join(f'<li>{i}</li>' for i in items) + '</ul>'
            '<p class="hl-ticked-done" data-ticks-done hidden>All seven are answered, so this number can be checked against its source. If any answer is missing, the number can’t be checked.</p></div>')


PARTS = [
    part('Why does every sandalwood price per kg look different?', p('Because the number answers a different question each time. Six things change it:')
         + cards('<b>The grade.</b> Karnataka sorts its wood into classes, and each class has its own price.',
              '<b>Heartwood or the whole log.</b> Only the dark, scented heartwood is the prized part. A log, a root or a bag from a sawmill holds heartwood, sapwood and bark in different shares. A price for one isn’t a price for another.',
              '<b>Wet or dry.</b> Fresh wood holds water, so it weighs more. The research weights we read are “air-dry”, meaning dried to about 12% moisture. Prices rarely say which weight they mean.',
              '<b>Auction or shop.</b> An auction price is what a buyer bid. A listing is what a seller asks, with the seller’s costs and margin inside it. A listing is not a sale.',
              '<b>The tax.</b> One growers’ association said buyers pay about 30% on top at Karnataka depots (18% GST and a 12% forest development tax). We haven’t checked this against the rules. A 2021 Kerala news report said a 23% tax is taken off the total price, and the rules may have changed. Ask a lawyer. The same number can sit before tax or after it. For the rules, see <a href="' + G + 'is-sandalwood-farming-legal-in-india/">is sandalwood farming legal in India?</a>',
              '<b>The State.</b> Each State has its own classes, rules and sale route, so a number from one State can’t be set against another’s without asking how each was made. Karnataka’s list has 20 rows, and Kerala has 15 classes.')
         + p(f'A price is only one part of a crore-per-acre claim, and no price here can be turned into the value of a tree or an acre. To see why, read <a href="{G}crore-per-acre-sandalwood/">where the “crore per acre” figures come from</a>.'), 'why'),
    wide('Who sets the price at each step?', p('Nobody sets “the” price. The forest department prints a list, bidders set the auction price, buyers and sellers agree the rest, and customs records what importers declare. The picture follows the wood from the tree to a shop shelf.')
         + p('A grower usually doesn’t choose the sale route. Which of these prices a farm’s wood meets depends on the State and on who may buy. For the rules, see <a href="/sandalwood-farming/">sandalwood farming by State</a> and ask a lawyer before you act. No page can say what your own wood would be paid. To find out, ask the forest department office for your area for its current price list, how your wood would be graded, what is deducted and when you are paid.')
         + FLOW_FIG, 'buyer'),
    part('How does the grade system work?', sid='grades', body=p('In Karnataka, the Forest Manual of 1976 sorts sandalwood into 18 classes. The first six are heartwood. The other twelve cover woods, chips, mixed heartwood, white wood, and saw dust or powder. That is how two senior Karnataka Forest Department officers described it in an IWST magazine in 2021. The price list printed in the same issue has 20 rows. We don’t know why the counts differ.')
         + cards('<b>Billets.</b> Straight, sound pieces of heartwood, graded by weight. Class I is at least 9 kg a piece. The March 2021 list priced it at ₹12,200 a kg. That is a list price, not a sale.',
              '<b>Mixed wood.</b> Heartwood and sapwood together. “Milvachilta” was ₹3,400 a kg on the 2021 list. Which class a lot falls into is the grader’s call, not the seller’s.')
         + TABLE
         + p('Tamil Nadu has its own classes, and we found no open list.')),
    wide('What do Karnataka’s and Kerala’s price lists and auctions show?', p('Karnataka’s depot list of March 2021 priced the first six heartwood classes at ₹7,000 to ₹12,700 a kg, and Kerala’s September 2023 e-auction averaged about ₹12,200 a kg across all lots (our arithmetic). The chart puts them beside quotes and asking prices. Each row has the source’s own strength:')
         + cards(dated('Karnataka depot list', 'March 2021.', 'The first six classes of the Forest Manual’s rule, which are billets and short pieces of heartwood, are priced from ₹7,000 to ₹12,700 a kg. This is the Forest Department’s administrative price at state depots.', 'an official list, printed in a government institute’s magazine. It is five years old. We found no newer list.'),
              dated('A thesis on Karnataka', '2013 to 2022.', 'We don’t give this as what any grower would get. The thesis reports ₹6,400 a kg as an average for what the state company paid over those years, and uses the same number in its own model. Among 200 mostly young plantations it found one grower who had sold plantation wood.', 'one thesis from the University of Agricultural Sciences, Dharwad, 2023. The average is as the thesis reported it.'),
              dated('Kerala department rates', 'June 2021.', 'First class ₹16,000 a kg and second class ₹14,000, as a news feature quoted forest officials.', 'a news feature quoting forest officials.'),
              dated('Kerala e-auction', 'September 2023.', 'Karnataka’s soap company (KSDL) bought 25.99 tonnes for ₹27 crore, about ₹10,400 a kg by our arithmetic. All 30,467 kg that sold made ₹37.22 crore, about ₹12,200 a kg, a different number from Karnataka’s ₹12,200 Class I list price. White sandalwood bark had a minimum price of ₹225 a kg.', 'an official’s totals in a news report. The per-kg figures are ours and mix classes. It was one auction.'))
         + RANGE_FIG, 'lists'),
    part('Why do Karnataka and Tamil Nadu numbers differ so much?', p('The sources don’t say. One growers’ association quoted one grade, “chotla”, at ₹7,000 a kg in Karnataka and ₹22,823 in Tamil Nadu in March 2026, with no method for the Tamil Nadu figure. The Karnataka figure matches the ₹7,000 the 2021 list gives for a class spelled “Gotla”, and the March 2026 depot auction notice lists a class spelled “Ghotla”. We think it is the same class, but we haven’t confirmed it, and a class with the same name in Tamil Nadu may not mean the same wood.')
         + p('The gap could come from the year, the class, a list price against an auction average, or tax. The article’s headline says the growers want Tamil Nadu’s way of fixing prices, so read the figure as a quote, not a record.')
         + p(f'{lk("Star of Mysore, 24 March 2026", "https://starofmysore.com/138-tonne-sandalwood-auction-on-mar-25-growers-seek-tn-model-price-fixation/")}'), 'gap'),
    part('What does sandalwood oil sell for per kg or litre?', p('Imported sandalwood oil was declared at about ₹55,000 to ₹60,000 a kg in 2024–25 and 2025–26; quotes and listings are far apart. Three kinds of number exist:')
         + cards(dated('Declared at the border', 'FY 2024–25 and 2025–26.', 'Imports of sandalwood oil were declared at about ₹59,600 a kg (21,742 kg for ₹129.59 crore) and about ₹55,300 a kg (11,875 kg for ₹65.65 crore). Exports were about ₹59,900 a kg (2,651 kg) and ₹56,300 a kg (3,369 kg). Earlier export years swing between ₹20,400 and ₹87,700, on 0.9 to 5.5 tonnes a year.', 'official customs data, read on 18 November 2026. The per-kg figures are ours. It is a value declared by traders, the grade of oil is unknown, and the quantities are small.'),
              dated('Quoted in print', '2021 to 2026.', '₹1.5 lakh a kg on an undated institute page and in a February 2026 opinion piece. ₹3 lakh a kg in a June 2021 Kerala feature.', 'no source or method given in any of them.'),
              dated('Listed for sale', '12 December 2026.', 'On one trade-directory page, asking prices ran from a few hundred rupees to well over ₹1 lakh a kg or litre, and some listings were priced a bottle. Titles that said “fragrance” or “cosmetic grade” sat at the low end, and one listed another species.', 'asking prices from sellers we haven’t checked. Oil is quoted by the kilogram and by the litre, which aren’t the same measure.')), 'oil'),
    part('What do chips and powder sell for, and what about export and import?', p('Chips and dust sell for far less than heartwood. Customs doesn’t say what share is sapwood:')
         + cards(dated('Imports of chips and dust', 'FY 2024–25 and 2025–26.', 'About ₹665 a kg (788,855 kg for ₹52.44 crore) and about ₹634 a kg (1,037,390 kg for ₹65.74 crore).', 'official customs data, read on 18 November 2026. The per-kg figures are ours. The grade is unknown.'),
              dated('Exports of chips and dust', 'FY 2024–25 and 2025–26.', 'About ₹407 a kg (165,414 kg for ₹6.73 crore) and about ₹236 a kg (445,381 kg for ₹10.50 crore).', 'the same source and the same limits.'))
         + p('We show no customs price for logs. The border figures for sandalwood counted by volume turn into prices per kilogram that can’t be right for heartwood, so we think a unit or classification fault is likely. Customs values are what importers declare. They aren’t what a grower is paid.'), 'chips'),
    part('What do shops and websites ask?', p('Listings are the easiest numbers to find and the hardest to trust. On 12 December 2026 we saved the text of a trade-directory page. Listings for white sandalwood logs, sticks and rolls asked from ₹3,000 to ₹15,000 a kg. Red sandalwood, a different tree, sits in the same list at other prices, so check which tree a listing means. See <a href="' + G + 'sandalwood-or-red-sandalwood/">sandalwood or red sandalwood?</a>')
         + p('Across blogs, farm news and listings we read in November 2026, claims for heartwood ran from about ₹3,000 to ₹35,000 a kg.')
         + p('Strength: asking prices from sellers we haven’t checked, with no sale shown, no date on most, and no tax stated. We couldn’t open a price-tracking page, so we give no price for retail packs of “chandan lakdi” on shopping sites.'), 'shops'),
    part('How do I read a price I see in a video or the news?', sid='read', body=p('Ask seven things. If the answers aren’t given, the number can’t be checked:')
         + tick_list('Which grade or class, and is it heartwood, chips or oil?', 'Is the weight wet or dry?', 'Is it a sale, an official list, a quote or an asking price?', 'Is the tax in the number or on top?', 'Which year, and which State?', 'Is the unit a kilogram, a litre, a tonne or a bottle?', 'Where is the source, and can I open it?', total=7)
         + p(f'Prices are half the story. Before you decide, see <a href="{G}what-to-ask-a-sandalwood-company/">what to ask a sandalwood company</a>. For what the work costs, see <a href="{G}sandalwood-farming-cost-per-acre/">what one acre costs, line by line</a>.')),
    part('What couldn’t we confirm?', sid='gaps', body=p('We couldn’t confirm a current Karnataka price list, any dated auction price series, or the Kerala tax rules. We leave these gaps open:')
         + cards('<b>What farmers were paid.</b> Besides the thesis average above, we found one grower’s sale in the same thesis and a recent total quoted by a minister for what the state company bought from farmers. They are far apart, and the minister’s total doesn’t fit the lists, so we can’t say what either measures. We print neither as a price.', 'A current Karnataka price list. The latest we found is March 2021.', 'Any dated price series from auctions. None is public that we could find.', 'The Kerala rules on tax and what the owner receives: we know of changes in 2025 and 2026 but have not yet read the official versions.')
),
    part('Sources', src_details('All 10 sources, with what each one says', ''.join(
        (f'<li><a class="link" href="{u}">{n} {OUT}</a><span>{w}</span></li>' if u else f'<li><b>{n}</b><span>{w}</span></li>') for n, w, u in [
            ('IWST, “Wood is Good”, volume 2, issue 2, July to September 2021', 'Karnataka’s class list and price list of March 2021 (Table 4), the Forest Manual’s 18 classes, and the 2008 notification of state buyers. An official magazine of a government institute. We hold a copy and have no link to give.', ''),
            ('Soundarya, PhD thesis, University of Agricultural Sciences, Dharwad, 2023', 'A reported average for the state company, 2013 to 2022, and its use in a model. A survey of 200 Karnataka growers, mostly with young trees.', ''),
            ('The South First, 15 September 2023', 'The Kerala e-auction totals and the minimum price for bark. It says 15 classes, as does Onmanorama.', 'https://thesouthfirst.com/kerala/marayoor-sandalwood-receives-record-money-in-online-auction/'),
            ('Onmanorama, 17 June 2021', 'Kerala class prices and the 23% deduction; an oil figure with no source.', 'https://www.onmanorama.com/news/kerala/2021/06/16/marayoor-sandalwood-bounty-karnataka-australia.amp.html'),
            ('Star of Mysore, 15 March 2026', 'The plan to auction 138 tonnes of seized logs.', 'https://starofmysore.com/138-tonne-seized-sandalwood-auction/amp'),
            ('Star of Mysore, 24 March 2026', 'A growers’ association’s prices for Karnataka and Tamil Nadu, and the 30% buyer’s tax. An advocacy piece.', 'https://starofmysore.com/138-tonne-sandalwood-auction-on-mar-25-growers-seek-tn-model-price-fixation/amp'),
            ('IWST, “Sandalwood Trade” page, undated', 'Class I heartwood, oil, and the “domestic market” and international prices. No date or method; the footer says 2014.', 'https://iwst.icfre.gov.in/database/SIS/trade.html'),
            ('Policy Circle, 13 February 2026', 'An opinion piece that repeats ₹7,500 for heartwood and ₹1.5 lakh for oil without a source.', 'https://policycircle.org/?p=40909'),
            ('Department of Commerce, TradeStat, read 18 November 2026', 'Customs quantity and value for oil (code 33012937) and chips and dust (12119051).', 'https://tradestat.commerce.gov.in/eidb/commodity_wise_import'),
            ('Trade-directory pages for sandalwood and sandalwood oil, saved 12 December 2026', 'Sellers’ asking prices. Sellers not named and not checked.', 'https://www.exportersindia.com/indian-suppliers/sandalwood.htm'),
        ])) + p('Words explained: <a href="/learn/glossary/#t-billet">see the glossary</a>.') + p('Our own arithmetic is marked “our arithmetic”: a total divided by a weight, rounded. Rupee amounts are as each source gave them.'), 'sources'),
    DEFS,
]

IMAGE_ALT = 'A ladder of Karnataka’s March 2021 sandalwood price list, by class, in rupees a kilogram'
AFTER = ('Prices are half the story', 'Is sandalwood farming worth it?', '/learn/is-sandalwood-farming-worth-it/', 'offer')
TITLE = 'Sandalwood Price per kg in India: Why Numbers Differ | RISPL'
DESC = 'Why sandalwood price per kg differs: grade, State, auction or shop, tax and year. Dated prices from public sources, each with its strength. No forecast.'
H1 = 'Sandalwood price per kg in India: why every number you see is different'
LEAD = ('Each number is real for something. A kilogram can be a billet of heartwood, a bag of chips or a kilogram of oil, sold at a depot, a border or a website, '
        'in a different year, with or without tax. Here is what each number measures.')


def main():
    return f'''<main id="main" class="guide long crore-g price-g hl-g">
  <section class="gd-top"><div class="wrap">{trail('Sandalwood price per kg', HUB)}<h1>{H1}</h1><p class="lead">{LEAD}</p></div></section>
  {DRAWING}
  <div class="gd wrap">{''.join(PARTS)}</div>
  {next_step(*AFTER, 'dark')}
  {talk('Get expert advice', 'Ask an expert', mark='advise')}
</main>'''

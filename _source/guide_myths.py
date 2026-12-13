"""Learn guide: sandalwood myths, as pairs (what people say, what the evidence says). Copy: v3/learn-build/13-myths/copy-en.md.
Held from going live until checks by a scientist and a lawyer: see HOLD_PAGES in build.py. CSS: block-print/inner_p13.css (my- classes).
"""
from guide_crore import OUT, p, part, ul
from vg import cards, defs, glance, index, src_details  # the shared kit's builders

G = '/learn/guides/'
UPDATED = 'Last checked 12 December 2026. Sources change; check them before you rely on any one.'
LEGAL = G + 'is-sandalwood-farming-legal-in-india/'
HOWLONG = G + 'how-long-sandalwood-takes/'
CRORE = G + 'crore-per-acre-sandalwood/'
REDWHITE = G + 'sandalwood-or-red-sandalwood/'
YOUNG = G + 'why-young-sandalwood-plants-die/'
WORTH = '/learn/is-sandalwood-farming-worth-it/'
PRICE = '/learn/sandalwood-price/'
HOSTS = G + 'sandalwood-host-plants/'


def myth(head, sid, body):
    back = '<p class="my-back"><a class="link" href="#myth-cards">Back to all ten beliefs</a></p>'
    return part(head, body + back, sid)


def pair(say, evidence):
    return (f'<div class="my-pair"><p class="my-say"><b>What people say</b>{say}</p>'
            f'<p class="my-ev"><b>What the evidence says</b>{evidence}</p></div>')


def src(text):
    return f'<p class="my-src"><b>Sources and strength.</b> {text}</p>'


# ---------------------------------------------------------------- the card set (a real list)
# (anchor, verdict, tone, myth, one line)
CARDS = [
    ('m-snakes', 'No source found', 'src', 'Snakes live on sandalwood trees.', 'We found no study. Experts say rodents draw snakes to where people live; that report is not about trees.'),
    ('m-forests', 'Evidence says no', 'no', 'Sandalwood grows only in forests.', 'Wild trees do. Farm plantations exist, in India and abroad.'),
    ('m-karnataka', 'Partly true', 'part', 'Sandalwood grows only in Karnataka.', 'Most wild trees are in Karnataka and Tamil Nadu. It is planted elsewhere.'),
    ('m-illegal', 'Depends on the State', 'part', 'It is illegal to grow sandalwood.', 'In four States we found no rule asking permission to plant (checked Nov 2026). Cutting, moving and selling need permission. Ask your forest office first.'),
    ('m-crore', 'No source found', 'src', 'Every tree, or every acre, makes a crore.', 'The sum rests on three numbers, and none is settled.'),
    ('m-water', 'Evidence says no', 'no', 'Sandalwood needs no water or care.', 'It copes with dry spells, but young plants need a host, water and care.'),
    ('m-years', 'Evidence says no', 'no', 'It is ready in 8 to 10 years.', 'Published harvest ages run from 15 to 30 years or more.'),
    ('m-government', 'Depends on the State', 'part', 'The government buys it all at a fixed price.', 'Some States name the government as the buyer. Prices are not one fixed number.'),
    ('m-redwhite', 'Evidence says no', 'no', 'Red and white sandalwood are the same.', 'They are two different trees with different rules.'),
    ('m-smell', 'No source found', 'src', 'You can tell heartwood by smell from outside.', 'We found no study that shows it. Cores and drilling are what researchers use.'),
]
def card(a, v, t, m, o):
    return (f'<li class="my-t-{t}"><div class="hl-rvf"><span class="my-v my-v-{t}">{v}</span><b>“{m}”</b></div>'
            f'<div class="hl-rvp" id="rv-{a[2:]}"><div><span class="my-one">{o}</span><a class="link" href="#{a}">Read the full answer</a></div></div></li>')


CARD_SET = ('<figure class="dw hl-fig my-fig my-cards" id="myth-cards" data-see><div class="wrap"><h2>Myth or fact? Ten beliefs at a glance</h2>'
            '<p class="hl-hint" data-reveal-hint hidden>Tap a belief to see what we found.</p><ul class="hl-reveal" data-reveal>'
            + ''.join(card(*c) for c in CARDS)
            + '</ul><p class="my-cap">‘Evidence says no’ means the evidence points the other way. ‘No source found’ means we found no source or study for the saying. ‘Partly true’ and ‘Depends on the State’ mean it is true only in part or in some places. The sayings are our own short versions of what we have seen and heard, not quotations.</p>'
            f'<p class="my-next">Where next? Want the arithmetic behind a crore claim? <a class="link" href="{CRORE}">Where do the “crore per acre” sandalwood figures come from?</a> Planting for a temple or trust? <a class="link" href="{LEGAL}">Is sandalwood farming legal in India?</a> Choosing a sandalwood company? <a class="link" href="{G}what-to-ask-a-sandalwood-company/">What to ask a sandalwood company before you sign</a> Then ask us. Unsure of a word? See the <a class="link" href="/learn/glossary/">sandalwood glossary</a>.</p></div></figure>')

FACTS = ['<b>The law:</b> in four States we found no rule that asks for permission to plant, and in three we found no clear rule. Cutting, moving and selling are where the rules start.',
         '<b>The money:</b> no source we found supports a crore a tree. A crore-per-acre figure multiplies three numbers, and none is settled.',
         '<b>The wait and the care:</b> published harvest ages run from 15 to 30 years or more, and young plants need a host, water and care.',
         '<b>The snakes:</b> we found no study of snakes on sandalwood trees. Treat any snake with respect, and keep your distance.']
SHORT = ('<section class="short-ans wrap" id="short-answer"><h2>Are the common sandalwood beliefs true? The short answer</h2>'
         '<p>Some are half true, some are not what the evidence shows, and for some we could find no source. We looked at ten.</p>'
         + cards(*FACTS, cls='hl-facts') + f'<p class="upd">{UPDATED}</p></section>')
_N = {t: sum(1 for c in CARDS if c[2] == t) for t in ('no', 'src', 'part')}
GLANCE = glance('my-gl', '', [(f'{_N["no"]} of {len(CARDS)}', 'beliefs where the evidence says no', True), (f'{_N["src"]} of {len(CARDS)}', 'beliefs we found no source for', True),
                              (f'{_N["part"]} of {len(CARDS)}', 'beliefs that are partly true or depend on the State', True)], long=True)
INDEX = index((('myth-cards', 'Ten beliefs'), ('m-snakes', 'Belief by belief'), ('m-crore', 'The crore sum'), ('left-out', 'What we left out'), ('sources', 'Sources')))
DEFS = defs('Heartwood', 'Host plant', 'Core sample', 'Preprint', 'IWST', 'CITES Appendix II')


# ---------------------------------------------------------------- drawing: an average hides the spread (no prices anywhere)
SPREAD_LABEL = ('32 small squares, one for each of 32 felled trees at 16 years in Western Australia, grouped from the lowest heartwood to the highest. The first nine hold an estimated 1 kg of heartwood or less. '
                'The last three hold an estimated 24 to 30 kg. The twenty between hold amounts in between. The average of all 32, 5.8 kg, hides this spread. There are no prices on this chart.')
SQUARES = ''.join(f'<i class="{"lo" if n < 9 else "hi" if n >= 29 else ""}" data-g="{"lo" if n < 9 else "hi" if n >= 29 else "mid"}"></i>' for n in range(32))
SPREAD_FIG = ('<figure class="dw hl-fig my-fig my-spread" data-see data-groups><div class="wrap">'
              f'<div class="my-grid" role="img" aria-label="{SPREAD_LABEL}" data-group-grid>{SQUARES}</div>'
              '<p class="my-cap my-keys"><span data-group-key="lo"><span class="my-key lo"></span> 9 trees at 1 kg or less</span><span data-group-key="hi"><span class="my-key hi"></span> 3 trees at 24 to 30 kg</span><span data-group-key="mid"><span class="my-key"></span> the other 20, in between</span></p>'
              '<p class="my-cap">Each square is one tree: estimated heartwood in 32 felled trees at 16 years, Western Australia. The average of all 32 is 5.8 kg, and not every tree is the average. No prices on this chart.</p></div></figure>')

# ---------------------------------------------------------------- the ten pairs
PARTS = [
    myth('Do snakes live on sandalwood trees?', sid='m-snakes', body=pair(
        ' “Snakes live on sandalwood trees, because the tree is cool and fragrant.”',
        ' We found no study of snakes on sandalwood trees. The World Agroforestry species profile, as far as we could read it, says nothing about snakes. '
        'A 2024 popular article gives reasons: shelter and cooler air in the canopy, birds, rodents and insects as food, camouflage, nesting, and a possible repellent effect of the tree’s oils. It names no study. '
        'Snakes and sacred trees are linked in Hindu tradition, and an old couplet attributed to the poet Rahim pictures snakes coiled round sandalwood. We respect both. We are not testing poetry or faith, only the plain question of whether snakes are found on the trees in the field.')
         + ul('What experts say about snakes in general: in a June 2026 report, two experts interviewed said rodents attract snakes to places where people live, and that snakes shelter in cooler spaces. The report does not discuss trees.',
              'If you see a snake on your land, keep your distance, and ask your local forest office or a snake rescuer for help.')
         + src('A collection of Rahim’s couplets on Bharat Discovery (Bharatkosh), read 12 December 2026: a general reference site, and the wording varies between editions. Mongabay India, “Snake sightings rise even when snakebite deaths fall”, 22 June 2026: a news report of expert interviews, about snakes near people and not about trees. MyPunePulse, 11 September 2024: a popular article that cites no study. Not finding a study is not proof that none exists.')),
    myth('Does sandalwood grow only in forests?', sid='m-forests', body=pair(
        ' “Sandalwood grows only in forests, so it can’t be farmed.”',
        ' Wild sandalwood grows in scrub and dry deciduous forest, and new seedlings come up more in open forest. But it is also planted. The World Agroforestry species profile describes pure plantations, intercropping on farms, house gardens, and hedges and field boundaries.')
         + ul('Uttar Pradesh: a 2026 paper measured 20 felled trees at 15 years in one watered and fertilised plantation in Jhansi.',
              'Western Australia: a 2012 paper estimated the heartwood in 32 felled trees at 16 years on a watered site.')
         + p(f'Planting is possible. What a plantation yields is another question: <a href="{HOWLONG}">How long does sandalwood take, and when does it have heartwood?</a>')
         + src('World Agroforestry species profile and ENVIS (the government’s environmental information service; this sheet is from its medicinal-plants centre, FRLHT): reference databases, undated, read 12 December 2026. Sridhar and others, Plant Science Today, 2026: opened in full, 20 trees picked by the researchers on one site. Brand, Norris and Dumbrell, Australian Forestry, 2012: abstract read only.')),
    myth('Does sandalwood grow only in Karnataka?', sid='m-karnataka', body=pair(
        ' “Only Karnataka’s soil and climate grow real sandalwood.”',
        ' Partly true. Most wild sandalwood is in Karnataka and Tamil Nadu, but it is not only in Karnataka: it is also planted in other States and countries. A national species sheet gives the area occupied by wild trees: over 5,000 square kilometres in Karnataka, over 2,000 in Tamil Nadu and under 50 in Kerala. The World Agroforestry profile names Karnataka and adjoining parts of Maharashtra, Tamil Nadu and Andhra Pradesh as the main tracts.')
         + ul('Planted trees are found beyond those States: Jhansi in Uttar Pradesh, in the paper above, and Western Australia.',
              'Being planted somewhere is not the same as forming heartwood there. IWST, the Institute of Wood Science and Technology in Bengaluru, says that where rain is high, sandalwood can grow luxuriantly with little or no heartwood. We found no study that compares regions.')
         + p(f'See <a href="{HOSTS}">What are sandalwood host plants, by region?</a> and <a href="/sandalwood-farming/karnataka/">Karnataka, step by step</a>.')
         + src('ENVIS (FRLHT) species sheet, undated (the file appears to date from about 2004), read 12 December 2026: the areas are the sheet’s own figures. World Agroforestry species profile: a reference database. The institute’s line on rain is as the how-long guide reports it from its 2021 magazine, read through our records.')),
    myth('Is it illegal to grow sandalwood, and does the government own every tree?', sid='m-illegal', body=pair(
        ' “It is illegal to grow sandalwood. The government owns every tree.”',
        ' It depends on the State and on what you are doing: growing, cutting, moving and selling are treated differently. In Karnataka, Maharashtra, Tamil Nadu and Kerala we found no rule that asks for permission to plant. That is not the same as “no rule”: we could not read every circular and form.')
         + ul('Where the rules start: cutting, moving and selling need permission or a pass, or are done by the forest department itself, in every State whose rules we could read. Doing them without permission can be a criminal offence.',
              'On ownership: in Karnataka the holder of the land is legally entitled to the sandal tree on it, unless a grant, lease or other paper says it is State property. The Act also treats sandalwood as the State’s until you show otherwise, so keep your land papers. In Tamil Nadu the grower owns the tree but may sell it only to the government.')
         + p(f'<a href="{LEGAL}">Is sandalwood farming legal in India? Growing, cutting, moving and selling it</a> has the State-by-State table.')
         + src('State forest acts and rules (official texts), read November 2026; our reading, not legal advice.')),
    myth('Does one sandalwood tree, or one acre, make a crore?', sid='m-crore', body=pair(
        ' “Every tree is worth ₹1 crore”, or “one acre will make you a crorepati.”',
        ' No source we found supports a crore a tree or a crore an acre. A claim like this multiplies three numbers: trees per acre, heartwood per tree, and price per kilogram.')
         + ul('Heartwood per tree: of 32 felled, watered trees at 16 years in Western Australia, the estimated heartwood ran from none to 30 kg. Nine trees held 1 kg or less and three held 24 to 30 kg. The average, 5.8 kg, hides that spread.')
         + SPREAD_FIG
         + p(f'<a href="{CRORE}">Where do the “crore per acre” sandalwood figures come from?</a> goes through each number. <a href="{PRICE}">Sandalwood price per kg: what each number measures</a> explains the prices. <a href="{WORTH}">Is sandalwood farming worth it?</a> covers what has to go right, and what it ties up.')
         + src('Brand, Norris and Dumbrell, Australian Forestry, 2012: abstract read only; moderate for the figures, low for use in India.')),
    myth('Does sandalwood need no water or care?', sid='m-water', body=pair(
        ' “Sandalwood needs no water and no care. Plant it and leave it.”',
        ' No. Sandalwood is drought-hardy once established, but young plants need a host, water and care.')
         + ul('A host plant: sandalwood takes part of its water and minerals from a neighbour’s roots, so a young plant with no host struggles.',
              'Care: even with care, survival varies a lot. In watered research plots in Australia, 21% to 90% of trees were alive at 14 to 15 years.')
         + p(f'<a href="{YOUNG}">Why do young sandalwood plants die, and how do you save them?</a> and <a href="{HOSTS}">What are sandalwood host plants?</a> take this step by step.')
         + src('McComb, Journal of the Royal Society of Western Australia, 2009: research plots, Australia; moderate. The host-plant point is as set out on the young-plants guide.')),
    myth('Is sandalwood ready in 8 to 10 years?', sid='m-years', body=pair(
        ' “It is ready to cut in 8 to 10 years.”',
        ' No source we found says sandalwood is ready in 8 to 10 years. Published harvest ages run from 15 to 30 years or more, and no study has weighed the same trees at two ages to settle it.')
         + ul('An IWST economics model used 15 years, as an assumption. An IWST scientist said in 2025 that heartwood needs at least 20 to 25 years.',
              'Some growers do cut at 10 to 15 years. One Karnataka forest official, quoted in the press in 2022, said heartwood has only begun by then. An IWST scientist said in 2025 that many cut early for fear of theft. Cutting early is a choice some make. It is not a sign the tree is ready.')
         + p(f'<a href="{HOWLONG}">How long does sandalwood take to grow, and when does it have heartwood?</a> shows every study on one scale.')
         + src('As listed on the how-long guide: the IWST cost model, 2018; a 2022 press report; Down To Earth (Hindi), 30 April 2025. These are a mix of reviews, small samples and assumptions; read each one’s own limits there.')),
    myth('Does the government buy all sandalwood at a fixed price?', sid='m-government', body=pair(
        ' “The government buys all your sandalwood at a fixed price, so there is nothing to worry about.”',
        ' The government does not buy all sandalwood at one fixed price. It depends on the State, and where the government buys, the price is not one fixed number. We found no rule that promises to buy every tree.')
         + ul('Tamil Nadu: the grower may sell only to the government, and the forest department does the cutting. The owner is paid a share of what the sale fetches.',
              'Karnataka: since 31 December 2022 a grower may ask to sell to the government depot or to another buyer. An open-market sale still needs the forest department’s transit permission.',
              'Kerala: as we read an extract of the 1961 Forest Act, the wood is sold through the forest department. The rules may have changed.',
              'The percentages, price lists, dates and sources are in the legal guide and the price page.')
         + p(f'A promise from a company to buy your wood in 15 years is only as good as the company then. <a href="{G}what-to-ask-a-sandalwood-company/">What to ask a sandalwood company before you sign</a> has the questions. <a href="{LEGAL}">Is it legal?</a> has the State rules. <a href="{PRICE}">Sandalwood price per kg: what each number measures</a> explains the prices.')
         + src('State acts and rules (official texts), read November 2026; our reading, not legal advice. Prices are on the price page, with their sources and limits.')),
    myth('Are red sandalwood and white sandalwood the same?', sid='m-redwhite', body=pair(
        ' “Red sandalwood and white sandalwood are the same, only a different colour.”',
        ' No. Red sandalwood, or red sanders (Pterocarpus santalinus), is a different tree from a different plant family. White sandalwood (Santalum album) is the tree this site is about. Red sanders is listed in CITES (the international treaty on trade in endangered species) Appendix II, which controls trade across borders, and has its own rules.')
         + p(f'Do not read a red sanders rule or price as a white sandalwood one. <a href="{REDWHITE}">White sandalwood or red sandalwood (red sanders): what’s the difference?</a> compares them side by side.')
         + src('Wikipedia, Santalum album and Pterocarpus santalinus (general reference); Down To Earth, 10 January 2022 (news report on the CITES listing). Both read 12 December 2026; moderate.')),
    myth('Can you tell if a tree has heartwood by its smell from outside?', sid='m-smell', body=pair(
        ' “An expert can smell or tap a standing tree and tell if the heartwood is ready.”',
        ' No study we found shows that smell or tapping from outside tells you whether heartwood is there. The scented, dark core is inside the trunk. IWST says what sets heartwood off is not well understood, and that a simple look at the bark gives some clues. That is a clue, not a test.')
         + ul('What researchers use: a core sample, a thin rod drawn from the trunk, or resistance drilling, a needle whose force is recorded. A 2026 preprint says drilling can find heartwood in standing sandalwood, but it needs a baseline for each age.')
         + p(f'<a href="{HOWLONG}">How long does sandalwood take to grow, and when does it have heartwood?</a> shows how a core sample is taken.')
         + src('IWST “Wood is Good” magazine, 2021, and the studies listed on the how-long guide, read through our records. A 2026 preprint (Bui and others): not peer reviewed.')),
    part('What did we leave out?', sid='left-out', body=p('We do not test faith or ritual, only claims about growth, law and money. Beliefs we could not source we left out.')
         + p('Do you know a belief that is not here? <a class="link" href="https://wa.me/919004013140">Send it to us on WhatsApp</a>, and we will look for a source, and add it only if we find one.')
         + p('RISPL plants and cares for sandalwood, so weigh our reading with that in mind. Every claim here lists its source and how strong it is.')),
    part('Sources', src_details('All the sources, with what each one says', ''.join(
        f'<li>{"<a class=link href=" + chr(34) + u + chr(34) + ">" + n + " " + OUT + "</a>" if u else "<b>" + n + "</b>"}<span>{w}</span></li>' for n, w, u in [
            ('ENVIS medicinal plants sheet for Santalum album, undated', 'Read on 12 December 2026. A database sheet: areas occupied in Karnataka, Tamil Nadu and Kerala; forest types; 50 to 1,400 m.', 'https://envis.frlht.org/tds/1849_1.htm'),
            ('World Agroforestry, Agroforestree Database species profile, Santalum album, undated', 'Read on 12 December 2026. A reference database: main tracts, plantations, farm and garden planting, drought and waterlogging, nursery watering.', 'https://apps.worldagroforestry.org/treedb2/speciesprofile.php?Spid=1481'),
            ('Mongabay India, “Snake sightings rise even when snakebite deaths fall”, 22 June 2026', 'A news report of expert interviews. Read in full. It is not about trees.', 'https://india.mongabay.com/2026/06/snake-sightings-rise-even-when-snakebite-deaths-fall/'),
            ('MyPunePulse, “Do You Know Why Snakes Live on Sandalwood Trees?”, 11 September 2024', 'A popular article that cites no study. Read in full.', 'https://www.mypunepulse.com/?p=107092'),
            ('A collection of Rahim’s couplets, Bharat Discovery (Bharatkosh), read 12 December 2026', 'A general reference site that prints the couplet about sandalwood and snakes and attributes it to Rahim. The wording differs between editions, and we did not check a printed edition.', 'https://bharatdiscovery.org/india/%E0%A4%B0%E0%A4%B9%E0%A5%80%E0%A4%AE_%E0%A4%95%E0%A5%87_%E0%A4%A6%E0%A5%8B%E0%A4%B9%E0%A5%87'),
        ])) + p(f'The heartwood, survival, harvest-age, price and legal lines come from other RISPL guides, which list their sources and limits: <a href="{CRORE}">crore per acre</a>, <a href="{HOWLONG}">how long it takes</a>, <a href="{PRICE}">price</a> and <a href="{LEGAL}">is it legal</a>.'), 'sources'),
]

PARTS.append(DEFS)
AFTER = ('Weighing it up?', 'Is sandalwood farming worth it?', WORTH, 'offer')
ARGS = ('sandalwood-myths', 'Sandalwood myths', 'Sandalwood myths: what’s true and what isn’t',
        'Do snakes live on sandalwood trees? Is farming it illegal? Does one tree make a crore? Ten beliefs people ask about, each as what people say and what the evidence says, with the sources and how strong they are.',
        GLANCE + SHORT + CARD_SET + INDEX, PARTS, AFTER, 'Sandalwood Myths: Snakes, Crores, Law, Water and Years | RISPL',
        'Do snakes live on sandalwood trees? Is farming it illegal? Does one tree make a crore? Ten sandalwood beliefs people ask about, and what the evidence says.', 'long crore-g legal-g my-g hl-g')

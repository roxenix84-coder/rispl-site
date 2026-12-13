"""Learn guide: sandalwood host plants, which to use, by region and stage. Copy: v3/learn-build/09-host-plants/copy-en.md.
Upgrade of /learn/guides/sandalwood-host-plants/ (same URL). The roots drawing (ROOTS) comes from pages_guides and is kept.
Held from going live until a forest scientist checks the host advice: see HOLD_PAGES in build.py.
"""
from guide_crore import OUT, p, part, ul
from vg import axis_row, cards, defs, glance, index, pop_row, src_details, wide

G = '/learn/guides/'
FEE = ' <span class="hp-fee">Our Expert Advice sessions are paid; we tell you the fee first.</span>'
UPDATED = 'Last checked 12 December 2026. Research changes.'

# ---------------------------------------------------------------- the roots drawing, kept, with a caption that names what it shows
CAPTION = ('<p class="hp-cap"><b>How the join works</b>Red lines are the sandalwood’s roots and blue lines are the host’s. The red oval is a haustorium: a small outgrowth on a fine sandalwood root that grows into a host root and takes water and minerals. A real root has many. The drawing is a sketch.</p>')


def roots(drawing):
    drawing = drawing.replace('>Helper plant<', '>Host plant<').replace('and a helper plant.', 'and a host plant.')
    return f'<div class="dw hosts"><div class="wrap">{drawing}{CAPTION}</div></div>'


STAGE_LINES = ['A small pot host (a host plant that grows in the nursery bag with the seedling), such as pigeon pea (the IWST recipe) or Alternanthera.',
               'A short-lived host in the field for the first years, such as pigeon pea or sesbania (the Western Australian system adds this stage in between).',
               'Long-term tree hosts for the rest of the rotation, such as Pongamia, babul (Acacia nilotica) or fruit trees.']
SHORT = ('<section class="short-ans wrap" id="short-answer"><h2>What do sandalwood host plants do? The short answer</h2>'
         '<p>Sandalwood makes its own food but takes some water and minerals through the roots of a neighbour plant, its host. Reviews describe three stages, though in India growers mostly use two: a pot host, then long-term hosts. The sources agree on the stages more than on the species:</p>'
         + cards(*STAGE_LINES, cls='hl-facts') +
         '<p>Most Indian plans use one host for each sandalwood; a 2021 review (Doddabasawa and Chittapur, Current Science) says two or three deserve consideration, that a pattern of four hosts round each sandalwood, which it calls a 4 to 1 ratio, is now being practised (on a 5 m × 5 m grid with every square planted, each host is shared by four sandalwood, which works out at about one host for each sandalwood overall: our arithmetic), and that species should be mixed. No source we found says which host is best for your region. A host that grows too fast can shade the sandalwood, so it needs trimming.</p>'
         f'<p class="upd">{UPDATED}</p></section>')

GLANCE = glance('hl-gl', '', [
    ('3', 'stages of host: a pot host, a short-term host, then long-term hosts. Growers in India mostly use two (2021 review).', False),
    ('1.5 to 3 m', 'the best distance from host to sandalwood, says the 2021 review. Sandalwood roots reach only about that far sideways.', False),
    ('None found', 'No source we found names one best host, or the best one for your district.', False)])

# ---------------------------------------------------------------- figure 1: hosts by stage, as bars on a 20-year line; tap a bar for the sourced lines
Y_MAX = 20
POT_EXTRA = ('In one small trial at a hill site in Himachal Pradesh (2000), 50% of seedlings alone were alive after a year in the nursery, against 80% with a pigeon pea pot host. Read it as a direction, not a rule.',
             'Alternanthera must be trimmed. Left alone it can smother the seedling, and in wet weather its stem can fasten on to the sandalwood stem and rot it (ACIAR Monograph 218; Pacific guide, other species).')
MID_EXTRA = ('In an Indian host test, pigeon pea seedlings reached 41.5 cm in 360 days, against 25.0 cm with no host. Acacia leucophloea gave 69.0 cm. One test, one place (ACIAR Proceedings 84, 1998).',)
STAGES = [
    ('hp-s-pot', 'Pot host', 'In the nursery bag, then planted out: pigeon pea, Alternanthera', 0, 2, '0 to 2 years (India: 6 months to 2)', '', STAGE_LINES[0], POT_EXTRA),
    ('hp-s-mid', 'Short-term host', 'In the field: pigeon pea (1 to 2 years in India), sesbania', 1, 5, '1 to 5 years', 'hp-mid', STAGE_LINES[1], MID_EXTRA),
    ('hp-s-long', 'Long-term host', 'In the field: trees such as Pongamia, babul, fruit trees', 3, 20, '3 years to 20 and more', 'hp-long', STAGE_LINES[2], ()),
]


def stage_row(i, pid, name, note, lo, hi, val, cls, line, extra):
    bar = f'<i style="left:{lo / Y_MAX * 100:g}%;width:{(hi - lo) / Y_MAX * 100:g}%"></i>'
    pop = ''.join(f'<span>{t}</span>' for t in (line, *extra))
    return pop_row(i, pid, name, bar, val, pop, cls, note, '--g:25%')


TIMELINE = ('<figure class="dw hl-fig hl-range hp-time" data-see data-pops aria-labelledby="hp-time-t"><div class="wrap">'
            '<p class="hl-cap"><b id="hp-time-t">Which host, and when</b><span>Years from the nursery. The ranges come from irrigated plantations in Western Australia (Kununurra and Carnarvon) and are a guide, not a rule. In practice a 2021 review says growers in India mostly use two stages. Bars overlap on purpose: the next host takes over while the old one is still there.</span></p>'
            '<p class="hl-hint" data-pops-hint hidden>Tap a stage to read what the sources say about it.</p>'
            '<ol class="hl-rows">' + ''.join(stage_row(i, *s) for i, s in enumerate(STAGES)) + axis_row((0, 5, 10, 15, 20), Y_MAX) + '</ol></div></figure>')

# ---------------------------------------------------------------- figure 2: one sandalwood and its hosts, from above
SCALE = 40  # pixels to a metre
CX = CY = 200


PLAN_TABS = [('hp-d-sq', '5 m square', 'Sandalwood in the middle of a 5 m by 5 m square.'),
             ('hp-d-host', '3.5 m to a host', 'A host at each corner, about 3.5 m from the sandalwood.'),
             ('hp-d-roots', 'Roots reach 1.5 to 3 m', 'Dashed rings at 1.5 m and 3 m show how far sandalwood roots reach sideways.')]


def plan_figure():
    r = lambda m: m * SCALE
    off = r(2.5)
    hosts = [(CX + sx * off, CY + sy * off) for sx in (-1, 1) for sy in (-1, 1)]
    host_svg = ''.join(f'<circle cx="{x:g}" cy="{y:g}" r="15" class="hp-h"/>' for x, y in hosts)
    sq = f'<rect x="{CX - off:g}" y="{CY - off:g}" width="{2 * off:g}" height="{2 * off:g}" class="hp-sq"/>'
    diag = f'<line x1="{CX}" y1="{CY}" x2="{CX + off:g}" y2="{CY + off:g}" class="hp-lead"/>'
    svg = (f'<svg viewBox="0 0 400 420" role="img" aria-labelledby="hp-plan-t" focusable="false"><title id="hp-plan-t">One sandalwood and four hosts, from above</title>'
           f'<circle cx="{CX}" cy="{CY}" r="{r(3)}" class="hp-reach"/><circle cx="{CX}" cy="{CY}" r="{r(1.5)}" class="hp-reach hp-in"/>{sq}{diag}'
           f'{host_svg}<circle cx="{CX}" cy="{CY}" r="13" class="hp-s"/>'
           f'<text x="{CX - 8}" y="{CY - 18}" text-anchor="end" class="hp-t1">Sandalwood</text>'
           f'<text x="{CX + 8}" y="{CY + 62}" class="hp-t1">about 3.5 m</text>'
           f'<text x="{CX}" y="{CY - off - 24:g}" text-anchor="middle" class="hp-t1">5 m</text>'
           f'<text x="{CX}" y="{CY + r(3) + 24}" text-anchor="middle" class="hp-t1">Dashed rings: roots reach 1.5 m (inner) to 3 m (outer)</text>'
           f'<line x1="20" y1="405" x2="{20 + SCALE}" y2="405" class="hp-bar"/><text x="{28 + SCALE}" y="410" class="hp-t1">1 m</text></svg>')
    note = ('<p class="hp-note">This is one layout from the 2021 review, which calls it a 4 to 1 ratio: hosts spaced 5 m × 5 m with the sandalwood in the middle of four. It puts each host about 3.5 metres away (our arithmetic), further than the 1.5 to 3 metres the same review gives as best, and the review doesn’t explain the gap. The hosts sit just outside the outer ring. '
            'Distances are stem to stem. It is not an acre plan. If every square holds a sandalwood, each host serves four, so four hosts round one plant is not four hosts for every plant. '
            f'<a href="{G}sandalwood-farming-cost-per-acre/">The cost guide’s plans</a> give the counts for an acre.</p>')
    tabs = ''.join(f'<button type="button" class="hl-btn" aria-pressed="false" data-tab="{i}">{lab}</button>' for i, lab, _t in PLAN_TABS)
    panels = ''.join(f'<li id="{i}" class="hp-dp">{t}</li>' for i, _l, t in PLAN_TABS)
    return (f'<figure class="dw hl-fig hp-fig hp-plan" data-see data-tabs aria-labelledby="hp-plan-cap"><div class="wrap">'
            '<p class="hl-cap" id="hp-plan-cap"><b>One sandalwood and four hosts, from above</b><span>Red is sandalwood, blue is a host. One documented layout, not a planting plan.</span></p>'
            '<p class="hl-hint" data-tabs-hint hidden>Tap a distance to see it on the drawing.</p>'
            f'<div class="hl-tabs" role="group" aria-labelledby="hp-plan-cap" hidden>{tabs}</div>'
            f'<div class="hp-plan-row">{svg}<ol class="hl-panels">{panels}<li class="hp-dp hp-always">One layout from the 2021 review, not an acre plan.</li></ol></div></div></figure>{note}')


# ---------------------------------------------------------------- tables
def tbl(caption, heads, rows, cid, ids=()):
    head = ''.join(f'<th scope="col">{h}</th>' for h in heads)
    body = ''.join(f'<tr{f" id={chr(34)}{ids[n]}{chr(34)}" if ids else ""}>' + f'<th scope="row">{r[0]}</th>' + ''.join(f'<td data-l="{heads[i + 1]}">{c}</td>' for i, c in enumerate(r[1:])) + '</tr>' for n, r in enumerate(rows))
    return (f'<div class="tbl hp-tbl" tabindex="0" role="region" aria-labelledby="{cid}"><table role="table"><caption class="vh" id="{cid}">{caption}</caption>'
            f'<thead><tr>{head}</tr></thead><tbody>{body}</tbody></table></div>')


HOSTS_TBL = tbl('Long-term hosts, what the sources say, and what to watch', ['Host', 'What a source says', 'Watch for'], [
    ('Babul (Acacia nilotica) and other acacias',
     'Babul and Cassia siamea were the host species found most often beside wild sandalwood in a count in dry north-east Karnataka. In a Tamil Nadu test, Acacia leucophloea gave the tallest seedlings at 360 days (69.0 cm). A 2021 review says slow-growing acacias “seem ideal” because their canopy is sparse and thorns keep browsing animals off.',
     'The Bengaluru trial saw up to 60% early deaths near acacia plots (species not stated), so site and species matter. The Karnataka count took the nearest plant to be the host, with no root check.'),
    ('Casuarina (Casuarina equisetifolia)',
     'In the Bengaluru trial, no early deaths and plants 183 cm tall, against 110 cm with no host.',
     'A 2021 review says it is usually felled at 8 to 12 years, so it shouldn’t be chosen as a long-term host; in the trial it had no early deaths, so it may suit the early years. One Gujarat grower said sandalwood killed his Casuarina.'),
    ('Fruit trees: amla, pomegranate, mango, citrus',
     'Mango, then amla, gave the best sandalwood growth in one intensively managed plantation, which may not match an orchard. In a Gujarat farm study the sandalwood grew best beside citrus, then the citrus died. IWST model plots near Bengaluru pair sandalwood with amla at 6 m × 3 m.',
     'Citrus: 73% of one Gujarat citrus host died by age six, and the Pacific guide warns that sandalwood can kill citrus and calliandra hosts. A fruit tree sandalwood joins may lose vigour or yield (our reasoning); we found no number. Farm surveys that compare hosts mix tree age, soil and spacing, so we don’t quote their wood figures.'),
    ('Melia dubia',
     'Named in a 1990 expert paper (no sample) and a 2024 review. A Telangana grower planted it between the rows beside Casuarina hosts.',
     'The one pot trial (not a field) at Karnal (2024) and the one Haveri farm survey that included it gave no result we could separate from the pot or the farm. It is a fast timber tree, and we found no trial that measured its shade on sandalwood, so keep it well back and trim it (our reading of the review’s warning on fast hosts).'),
    ('Pongamia (Pongamia pinnata)',
     'In a 12-month IWST field trial near Bengaluru, Pongamia plants stood 187 cm and Casuarina 183 cm, both with no early deaths, against 110 cm with no host. Four centimetres is not a ranking. A 1981 Bangalore thesis called Pongamia a permanent host.',
     'One 12-month trial, reported in a newsletter, not a journal paper. A 2023 review reports Pongamia as a carrier of the spike disease germ that shows no sign; we found no study that it causes spike in a plantation. See the <a href="/learn/guides/sandalwood-spike-disease/">spike disease guide</a>.'),
    ('Terminalia (Terminalia arjuna)',
     'Listed among favourable hosts in a 2024 review; no trial we found measured it.',
     'Unproven.'),
], 'hpt1')

REGION_ROWS = [
    ('<a class="link" href="/sandalwood-farming/karnataka/">Dry Deccan (Karnataka)</a>',
     'Seen most often beside wild sandalwood (north-east Karnataka, about 750 mm rain, mostly black soil): babul and Cassia siamea. No early deaths in a 12-month trial near Bengaluru: Pongamia and Casuarina. IWST model plots use amla (6 m × 3 m). Prosopis juliflora: one 11-year plantation reported the best growth with it, and another study named it among hosts that suppressed sandalwood; it is invasive in places. A 1981 Bangalore thesis ranked Calotropis, Lantana, Cassia, Pongamia, guava and tamarind.',
     'Doddabasawa, Chittapur and Lokesh, 2020; IWST newsletter, 2003; IWST package; Srikantaprasad and others, 2022; Prakash, 1981',
     'The 11-year study was read as an abstract only. The others are wild trees or ran for 12 months. Telangana: one grower’s account only.'),
    ('<a class="link" href="/sandalwood-farming/tamil-nadu/">Tamil Nadu</a>',
     'In a 1997 Indian host test, Acacia leucophloea gave the tallest sandalwood at 360 days (69.0 cm), then Albizia saman 49.0, Casuarina 45.0 and pigeon pea 41.5, against 25.0 with no host.',
     'ACIAR Proceedings 84, 1998',
     'One test, growth only. No survival to maturity.'),
    ('Himalayan foothills (Himachal Pradesh)',
     'At one hill site, 28% of sandalwood grown alone was alive at 12 months, against 44% to 67% with hosts. Pigeon pea did best in the nursery and shisham (Dalbergia sissoo) in the field.',
     'Dutt, thesis, 2000',
     'Small groups of 30 plants, one site, 12 months.'),
    ('<a class="link" href="/sandalwood-farming/gujarat/">Gujarat</a>',
     'A six-year farm study found the best sandalwood growth beside citrus, but 73% of that citrus had died by age six. One Mehsana grower said his lemon hosts died and sandalwood killed his Casuarina hosts.',
     'Chavan and others, 2024; IWST, Wood is Good, 2021',
     'One district. The second is a grower’s account, not a trial.'),
    ('Coastal',
     'We found no sandalwood host trial from a coastal site in the papers we read. Casuarina is widely named as a host, but we can’t tell you it suits a coast.',
     'Our reading of the papers listed below. The 2021 review says too little is known to match species to a climate zone.',
     'A coastal field trial.'),
    ('<a class="link" href="/learn/guides/best-soil-for-sandalwood/">Red and laterite soils</a>',
     'We found no host trial on laterite soils in the papers we read. The Haveri farms sat on black, red clay, laterite and loam soils, and the host effect couldn’t be separated from soil.',
     'Venkatesh, thesis, 2023',
     'A host trial on one soil type.'),
    ('Northern India (Haryana, Uttar Pradesh)',
     'No field trial found, only a six-month trial in pots (not a field) at Karnal, Haryana, kept under cover. In it, the abstract names shisham (Dalbergia sissoo) and Casuarina for the most growth in stem diameter; the tallest sandalwood (height) stood with amla, and the paper’s discussion names amla first. No frost data for sandalwood or hosts. A nursery paper from Jhansi quotes unpublished data, place not given, that citrus hosts died after 2 to 3 years.',
     'Verma and others, 2024; Raju and others, 2023',
     'Any field trial.'),

]
REGION_IDS = ('r-deccan', 'r-tn', 'r-him', 'r-guj', 'r-coast', 'r-laterite', 'r-north')
REGION_TAB = {'r-deccan': 'Karnataka (dry Deccan)', 'r-tn': 'Tamil Nadu', 'r-him': 'Himachal', 'r-guj': 'Gujarat', 'r-north': 'Haryana and Uttar Pradesh', 'r-coast': 'Coast', 'r-laterite': 'Red and laterite soil'}
REGION_HEADS = ('What we found', 'Where it comes from', 'What is missing')


def region_figure():
    """The region table as a picker: one button for each kind of country, one panel for each row. Every cell keeps its own words; without script all panels show."""
    tabs = ''.join(f'<button type="button" class="hl-btn" aria-pressed="false" data-tab="{i}">{REGION_TAB[i]}</button>' for i in REGION_IDS)
    panels = ''.join(
        f'<li id="{i}" class="hp-rp"><b class="hp-rn">{r[0]}</b><dl>' + ''.join(f'<div><dt>{h}</dt><dd>{c}</dd></div>' for h, c in zip(REGION_HEADS, r[1:])) + '</dl></li>'
        for i, r in zip(REGION_IDS, REGION_ROWS))
    return ('<figure class="dw hl-fig hp-reg" data-see data-tabs aria-labelledby="hp-reg-cap"><div class="wrap">'
            '<p class="hl-cap" id="hp-reg-cap"><b>Pick your region</b><span>Tap your kind of country to see what has been reported there, where it comes from and what is missing.</span></p>'
            f'<div class="hl-tabs" role="group" aria-labelledby="hp-reg-cap" hidden>{tabs}</div><ol class="hl-panels">{panels}</ol></div></figure>')


REGION_TBL = region_figure()

# ---------------------------------------------------------------- sources
SOURCES = [
    ('Doddabasawa and Chittapur, Current Science, 2021', 'A review of how sandalwood and hosts interact, with ratios and spacings from Indian plantations. It says itself that most host work is in pots.', ''),
    ('Doddabasawa, Chittapur and Lokesh, Current Science, 2020', 'A count of host and distance for wild sandalwood near Bheemarayanagudi, north-east Karnataka, in 2019 to 2020. Trees without ages; not plantations.', ''),
    ('Chavan and others, Discover Applied Sciences, 2024', 'A review of Indian sandalwood cultivation, with a table of favourable and unfavourable hosts and a Gujarat citrus figure.', 'https://link.springer.com/article/10.1007/s42452-024-06337-8'),
    ('Verma and others, Frontiers in Forests and Global Change, 2024', 'A six-month pot trial of ten hosts at Karnal, Haryana (plants grown in pots, not a field). We read the full text on 12 December 2026.', 'https://www.frontiersin.org/journals/forests-and-global-change/articles/10.3389/ffgc.2024.1395394/full'),
    ('Raju and others, Current Science, 2023', 'A small observation of nursery seedlings at Jhansi, with a line citing unpublished data on citrus.', ''),
    ('ACIAR Monograph 218, Pacific sandalwood: growers’ guide, 2022', 'Written for Pacific sandalwood (mostly another species) in another climate. We use it only for host spacing and trimming that Indian sources don’t cover, and say so each time.', 'https://www.aciar.gov.au/sites/default/files/2022-09/ACIAR_MN218_SandalwoodGuide_WebAcc_Comp_Chapter6.pdf'),
    ('Brand, Evans and Sawyer, Department of Primary Industries and Regional Development, Western Australia, 2023', 'The three-stage host system (pot, intermediate, long-term) with years, from irrigated plantations at Kununurra and Carnarvon.', ''),
    ('IWST, Sandalwood Research Newsletter, issue 18, December 2003', 'A 12-month field trial of hosts in Bengaluru: deaths and height.', ''),
    ('IWST, Wood is Good, July to September 2021', 'Farm cases from Gujarat and Telangana, told by an association author and anonymised; a line that weed-killers can disturb sandalwood and its hosts.', ''),
    ('Viswanath, Joshi and Rathore, IWST technology package for quality planting stock, undated', 'Model plots near Bengaluru with amla, and the IWST nursery recipe: pigeon pea or Mimosa pudica in the bag, 6-month seedlings 30 to 50 cm tall.', 'https://iwst.icfre.gov.in/technologies/4RSP.pdf'),
    ('Radomiljac and McComb, and an IWST host table, in ACIAR Proceedings 84, 1998', 'Pot hosts and a 360-day Indian host test (pigeon pea 41.5 cm, no host 25.0 cm); host pruning at Mettupalayam, Tamil Nadu (1997).', 'https://ageconsearch.umn.edu/record/135194/files/PR084.pdf'),
    ('ACIAR Proceedings 150, Sandalwood Regional Forum, 2021 (meeting in Vanuatu, 2019)', 'A Fiji government nursery’s recipe: Alternanthera pot hosts, planted out at 6 months and 30 cm.', 'https://www.aciar.gov.au/sites/default/files/2022-01/ACIAR-PR150.pdf'),
    ('Srikantaprasad and others, Industrial Crops and Products, 2022', 'An 11-year plantation in the northern dry zone of Karnataka: best growth with Prosopis juliflora. We read the abstract only.', ''),
    ('Rocha and others, Current Science, 2017', 'A Kerala field study of a six-year sandalwood tree: root anatomy and a radio-tracer. One tree.', ''),
    ('Dutt, PhD thesis, Nauni, Himachal Pradesh, 2000', 'Nursery and field survival with and without hosts at one hill site.', ''),
    ('Rai, 1990, and Prakash, thesis, Bangalore, 1981', 'Expert paper (no sample) and a thesis. Host lists and the 1 to 3 years without a host.', ''),
    ('US Forest Service, Proceedings of the Symposium on Sandalwood in the Pacific, 1990', 'A paper on cendana (sandalwood) in Indonesia: the pot host may live only 1 or 2 years; a host too close pushed sandalwood over 2 to 3 years after planting.', ''),
]


def src(n, what, url):
    name = f'<a class="link" href="{url}">{n} {OUT}</a>' if url else f'<b>{n}</b>'
    return f'<li>{name}<span>{what}</span></li>'


WHERE = [('Not planted yet', [('stages', 'Which host goes with which stage?'), ('ratio', 'How many hosts for each sandalwood, and how close?')]),
         ('Planted with one kind of host', [('longterm', 'Which long-term hosts have been tried, and what happened?')]),
         ('A host is dying or too tall', [('risks', 'What goes wrong with hosts?'), ('trim', 'How do I trim a host plant?')]),
         ('I have fruit trees already', [('orchard', 'Can I add sandalwood to fruit trees I already have?')])]
WHERE_BOX = ('<section class="short-ans wrap hp-where" id="where"><h2 id="hp-wh">Where are you?</h2>'
             '<div class="hl-pick" role="group" aria-labelledby="hp-wh" hidden>' + ''.join(
                 f'<button type="button" class="hl-btn" aria-pressed="false" data-to="wh{n}">{lab}</button>' for n, (lab, _i) in enumerate(WHERE)) + '</div>'
             '<ul class="hl-cards hl-you hp-you">' + ''.join(
                 f'<li class="hl-lift" id="wh{n}"><b>{lab}</b><ul>' + ''.join(f'<li><a class="link" href="#{i}">{t}</a></li>' for i, t in items) + '</ul></li>'
                 for n, (lab, items) in enumerate(WHERE)) + '</ul></section>')
REGIONS = [('r-deccan', 'Karnataka (dry Deccan)'), ('r-tn', 'Tamil Nadu'), ('r-him', 'Himachal'), ('r-guj', 'Gujarat'), ('r-north', 'Haryana and Uttar Pradesh'), ('r-coast', 'Coast'), ('r-laterite', 'Red and laterite soil')]
CHOOSE = ('<section class="short-ans wrap hp-choose" id="choosing"><h2>What is the best host plant for sandalwood?</h2>'
          '<p>No source we found names one best host, and none says which is best for your district. What the sources support is pigeon pea in the nursery bag, a mix of long-term tree kinds in the field, and hosts 1.5 to 3 metres from each sandalwood (the 2021 review’s best distance; one Indian plan uses 4 metres, and one older report says growth suffers beyond 2.2 metres).</p>'
          '<p>Buying plants? Ask the nursery whether a pot host is in the bag with each seedling, and how old and tall the seedling is.</p>'
          '<p><a class="link" href="#regions">Which hosts grow well in my region?</a></p>'
          '<p>Then <a class="link" href="/services/expert-advice/">ask us</a>, or ask <a class="link" href="https://iwst.icfre.gov.in/">IWST in Bengaluru</a>, your State forest department or an agricultural university.'+FEE+'</p></section>')
ORCHARD = part('Can I add sandalwood to fruit trees I already have?',
               p('We can’t say it is safe: no trial tested it, and in one Gujarat farm study 73% of the citrus hosts had died by age six. The distances above are for hosts planted alongside the sandalwood.')
               + p('Sandalwood takes water and minerals through its host’s roots, so a fruit tree it joins may lose vigour or yield; we found no number (our reasoning, not a measured result). Mango and amla gave good sandalwood growth in one intensively managed plantation where they were planted together; that tells you about the sandalwood, not about the fruit crop. IWST’s model plots pair sandalwood with amla, but we found nothing on a mature canopy shading a young sandalwood.')
               + p('Ask IWST, your forest department or an agricultural university before you plant. If the fruit tree declines, ask the forest department before you cut the sandalwood out.'), 'orchard')

DEFS = defs('Haustorium', 'Pot host', 'Short-term host', 'Long-term host', 'Host ratio', 'Root parasite', 'IWST')

# ---------------------------------------------------------------- the parts
PARTS = [
    part('Why does sandalwood need a host plant?',
         p('Sandalwood is a partial root parasite: it makes its own food from sunlight, but takes water and minerals through the roots of a neighbouring plant. The root organs that do this are called haustoria, from a Latin word for drawing up water. Think of a tiny sucker on a sandalwood root that reaches out and latches on to a host root.')
         + cards('With a host present, a seedling starts forming haustoria within about 30 days of germination. Without a host root nearby a haustorium stays small and withers. With one it grows and the two roots join, so closely that a 2021 review calls them almost a single unit.',
              'In a field study cited in the same review, 6-year-old sandalwood with a Casuarina host had less water stress before dawn (−0.85 MPa) than sandalwood without one (−1.27 MPa), and wilted and shed leaves when its host was removed.',
              'Sandalwood roots reach only about 1.5 to 3 metres sideways, so the host has to be close.',
              'It can join many plants, about 300 kinds from grasses to trees (Chavan and others, 2024; Doddabasawa and others, 2020), but not all are good hosts.',
              'One Kerala study of a six-year tree found root links with grass up to 3 metres away and concluded that a separate host need not be planted. It also found no open water channel between the two root systems (Rocha and others, 2017). It is one tree, so we treat it as a reason for caution, not as advice.')
         + p('How long a seedling lives with no host is disputed: about 1 year (the 2021 review), about 3 years (Rai, 1990), or “satisfactorily” in the nursery in good conditions (Radomiljac and McComb, 1998). A host from the start is the safe choice. Plants that struggle early often lack one: <a href="' + G + 'why-young-sandalwood-plants-die/">Why do young sandalwood plants die, and how do you save them?</a>'), 'why'),
    wide('Which host goes with which stage?',
         p('Three stages, though a 2021 Indian review says growers mostly use two: a pot host and then long-term hosts. Here are the three.')
         + TIMELINE
         + '<h3>The pot host, in the nursery bag</h3>'
         + p('A small low plant, grown in the same bag as the seedling, such as pigeon pea (Cajanus cajan), Mimosa pudica or Alternanthera. The IWST recipe in Karnataka uses pigeon pea or Mimosa pudica in the bag and a 6-month seedling 30 to 50 cm tall. A government nursery in Fiji (2019) plants Alternanthera and moves the seedling to the field at 6 months and 30 cm. Indian reviews give the pot-host stage as 6 months to 2 years.')
         + '<h3>The short-term host, in the first years</h3>'
         + p('A fast, short-lived legume, planted close to the sandalwood to carry it while the long-term trees grow (the Pacific guide, for other species, says 1 to 2 metres). Pigeon pea is the usual one in India; a 2024 review says farmers favour it sown in the same basin (planting pit). Sesbania is another. The Western Australian system gives this stage as years 1 to 5, a 2024 review of India gives pigeon pea a “bridging” role for one to two years after planting, and a 1990 paper says a pot host may last only 1 or 2 years. So the length depends on the plant.')
         + ul('The cost guide lists pigeon pea seed with the other host costs: <a href="' + G + 'sandalwood-farming-cost-per-acre/">How much does it cost to start and run one acre of sandalwood?</a>')
         + '<h3>The long-term host, for the rest of the rotation</h3>'
         + p('A tree that stays alongside the sandalwood for 20 years or more. The Pacific guide (other species) puts a big long-term host 3 to 8 metres from the sandalwood, further than the 1.5 to 3 metres the Indian review gives, because a big tree needs room. Indian plans we found put the host 2 to 4 metres away, and the review’s best distance is 1.5 to 3. We found no Indian trial that compares these distances. This is the most disputed choice, so the table below sets out what each tree has going for it and against it.'), 'stages'),
    part('Which long-term hosts have been tried, and what happened?',
         p('No single long-term host is settled. The sources disagree by site, soil, age of the trees and who ran the study. A 2021 Current Science review says: “too little information is available to draw any generalization on suitability of species for a particular agro-climatic region.”')
         + p('Listed alphabetically by common name, not ranked.') + HOSTS_TBL
         + cards('Prefer deep-rooted hosts, which find water in dry spells; shallow-rooted ones may fail in drought (2021 review).',
              'Avoid heavy feeders such as teak and eucalyptus, and dense-canopy trees (2024 review).',
              'Mix species, legumes and non-legumes. One or two kinds only has led to the decline or death of hosts and sandalwood after 5 to 10 years (2021 review). The review gives no number of kinds and we found no trial of any mix against another, so no package of species is proven.')
         + p('A host can fail for a reason that has nothing to do with the species. If a host dies in your field, ask a forest scientist before you replant.')
         + p('<a href="' + G + 'how-long-sandalwood-takes/">How long does sandalwood take to grow, and when does it have heartwood?</a>'), 'longterm'),
    wide('Which hosts grow well in my region?',
         p('No regional host list for India has been published that we could verify; the table shows what has been reported for each kind of region, with the gaps.')
         + REGION_TBL
         + p('If your region has no reported host, ask the State forest department, <a class="link" href="https://iwst.icfre.gov.in/">IWST in Bengaluru</a>, or the nearest agricultural university before you buy host plants. Or <a class="link" href="/services/expert-advice/">ask us</a>: we will tell you what we know and what we don’t.'+FEE), 'regions'),
    wide('How many hosts for each sandalwood, and how close?',
         p('Most Indian plans use one host for each sandalwood, but a 2021 review argues for more, on reasoning, not on a field trial. Its reasoning: with one host to one sandalwood, the sandalwood puts a heavy load on its host, which may decline or die, and that lowers the ratio further. It says ratios of 2 to 1 and 3 to 1 need consideration, and that a pattern of four hosts round each sandalwood, spaced 5 m × 5 m, is now being practised. We found no field trial that compares these ratios.')
         + cards('Distance: sandalwood roots reach 1.5 to 3 metres, so the review puts the best distance from host to sandalwood at 1.5 to 3 metres. One older report says growth suffers beyond 2.2 metres. A wild-tree count in Karnataka found sandalwood grew best about 2.6 metres from the host. The Bengaluru trial put hosts 3 metres from each sandalwood.',
              'In the pit: when the seedling has no pot host, planting a host 20 to 30 centimetres away in the same pit is suggested. In one Indonesian trial a host that close later pushed the sandalwood over (a 1990 symposium paper), and the review says a sandalwood sharing a pit may be more exposed to wind.',
              'Plans that growers use: 5 m × 4 m with a host between each pair of sandalwood, 6 m × 3 m with amla, 4 m × 4 m with Casuarina; all about one host to one sandalwood (the 2021 review, its Table 3). The first plan uses “rosewood or teak or eucalyptus” as hosts (the review doesn’t name the rosewood), and a 2024 review says to avoid heavy feeders such as teak and eucalyptus. The Casuarina plan puts the host 4 metres away. The Karnataka farm survey in the cost guide averaged one host for every two sandalwood or fewer, below even these plans.')
         + p('<a href="' + G + 'sandalwood-farming-cost-per-acre/">The cost guide’s acre plans</a> show how many sandalwood and host plants go on an acre under each plan, and what they cost.')
         + plan_figure(), 'ratio'),
    ORCHARD,
    part('What goes wrong with hosts?',
         p('Three things: a host grows too tall, it competes for water, or it dies.')
         + cards('Too tall. Sandalwood wants shade when young and plenty of sun later. A 2021 review says fast-growing hosts are likely to overtop it. In one Karnataka study sandalwood growth was suppressed with Leucaena and Prosopis juliflora, and in an Australian study with African mahogany. A good host has a sparse canopy giving 30 to 40% shade (2024 review). Hosts that outgrow the sandalwood “can overtop” it and make it grow poorly (ACIAR Monograph 218).',
              'Too thirsty. Heavy water feeders such as teak and eucalyptus are to be avoided (2024 review). A host close to the sandalwood competes for water and nutrients as well as feeding it. We found no measured water figure for Indian field hosts.',
              'Too slow, or too few. If a host is too slow, the sandalwood can overload it and both may suffer or die (ACIAR Monograph 218). The Pacific guide warns that sandalwood can kill calliandra and citrus hosts, and that brown butt rot can then spread from the dead host into the sandalwood. Its remedy is a variety of hosts and a high ratio. For citrus in India, see the fruit-tree row above.')
         + p('Early deaths of the sandalwood itself can also come from the host. In the Bengaluru trial, up to 60% of plants died in the first year with no host or a poor one. <a href="' + G + 'why-young-sandalwood-plants-die/">Why young plants die</a> says more.'), 'risks'),
    part('How do I trim a host plant?',
         p('The only written advice we found is from a Pacific guide, for other species: prune back a host that is outgrowing the sandalwood, and removing part of the upper crown helps (ACIAR Monograph 218). We found no Indian schedule for how often or how much, and the two small Indian trials point different ways, so ask a forest scientist before you cut.')
         + cards('Pacific guide: trim a pot host regularly, or it smothers the seedling.',
              'The trade-off: the 2021 review says frequent pruning gives the sandalwood more sun but cuts the host’s growth, and with it what the sandalwood can draw from the host.',
              'Two small trials point different ways. At Mettupalayam, Tamil Nadu (1997), seedlings with unpruned hosts had 27% to 30% deaths in 120 days against 11% to 24% with pruned hosts, but severe monthly pruning slowed the sandalwood to 1.5 cm a month against up to 4.5 cm. Plots of 10 plants.',
              'IWST, Wood is Good, 2021, says weed-killers can disturb the growth of sandalwood and its hosts.',
              'The Pacific guide says short-lived hosts may need pruning too if they start to outgrow the sandalwood. We found no Indian measurement.')
         + p('Not sure what to do? <a class="link" href="/services/expert-advice/">Ask us</a>, the State forest department, <a class="link" href="https://iwst.icfre.gov.in/">IWST in Bengaluru</a> or the nearest agricultural university before you cut.'+FEE)
         + p('Planting plans and care are part of what a planting partner does: <a href="/services/plantation-care/">Plantation Care</a>. Questions to ask before you hire anyone: <a href="' + G + 'what-to-ask-a-sandalwood-company/">What should I ask a sandalwood company?</a>')
         + p('Already planted? <a class="link" href="/services/plantation-care/">See Plantation Care</a>'), 'trim'),
    part('Sources', src_details(f'All {len(SOURCES)} sources, with what each one says', ''.join(src(*x) for x in sorted(SOURCES, key=lambda r: r[0].lower())))
         + p('Not sure of a word? <a href="/learn/glossary/">Sandalwood words, explained</a> gives plain meanings.')
         + p('We read these between 17 November and 12 December 2026 (the Pacific guide and the 2024 Frontiers paper on 12 December). Most are reviews, small trials, pot studies or reports from other countries.'), 'sources'),
    DEFS,
]

INDEX = index((('why', 'Why a host'), ('stages', 'Stage by stage'), ('longterm', 'Long-term hosts'), ('regions', 'By region'), ('ratio', 'How many, how close'),
               ('orchard', 'Fruit trees'), ('risks', 'What goes wrong'), ('trim', 'Trimming'), ('sources', 'Sources')))

AFTER = ('Planning to plant? A Land Suitability Check tells you in writing whether sandalwood suits your land.', 'Land Suitability Check', '/services/land-suitability-check/', 'planter')
TITLE = 'Best Host Plants for Sandalwood: By Stage and Region | RISPL'
DESC = 'Which host plants sandalwood needs at each stage, how many and how far apart, what has been reported for each region, and how to trim them.'


def args(roots_drawing):
    return ('sandalwood-host-plants', 'What are sandalwood host plants?', 'What are sandalwood host plants?',
            'They’re plants grown beside sandalwood to help feed it. Sandalwood roots attach to theirs and take water and minerals. Here is which hosts to use at each stage, how many, and how to keep them from crowding the sandalwood.',
            roots(roots_drawing) + GLANCE + SHORT + CHOOSE + WHERE_BOX + INDEX, PARTS, AFTER, TITLE, DESC, 'long crore-g legal-g hp-g hl-g')

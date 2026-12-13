"""Karnataka State page, deepened (page 11). Copy: v3/learn-build/11-karnataka/copy-en.md.
The State page keeps its URL and its old lines. pages_states.py calls upgrade() on the Karnataka page only;
upgrade() adds the deep sections before the “Can sandalwood grow here?” block and changes the title and description.
Held from going live until a lawyer reads every legal line (HOLD_PAGES in build.py).
"""
from kit import ARW, prnt
from guide_crore import part
from vg import wide
from learn_ui import chips, finder
from vg import axis_row, cards, glance, index, pop_row, src_details
from learn_glossary import TERMS, slug as _slug

G = '/learn/guides/'
OUT = ARW.replace('arw"', 'arw up"')
PATH = '/sandalwood-farming/karnataka/'
TITLE = 'Sandalwood Farming in Karnataka: Rules, Step by Step | RISPL'
DESC = 'Sandalwood farming rules in Karnataka: no rule found to plant, permission to cut, a pass to move. Who to ask and what to bring. Checked Nov 2026.'
ASK = 'Ask a lawyer and your Range Forest Officer before you act.'


def p(t, cls=''):
    return f'<p{f" class={chr(34)}{cls}{chr(34)}" if cls else ""}>{t}</p>'


def ul(*items):
    return '<ul>' + ''.join(f'<li>{i}</li>' for i in items) + '</ul>'




# ---------------------------------------------------------------- glance, short answer, index
GLANCE = glance('k11-gl', '', [('6', 'steps, from planting to selling', True), ('3', 'steps need an officer’s permission or a pass', True),
                               ('31 December 2022', 'the date selling to any other buyer, with permission, was allowed', False),
                               ('Up to ten years', 'in prison, the most that section 86 allows for cutting or damaging a sandal tree', False)], long=True).replace('class="hl-stats hl-stats-long"', 'class="hl-stats hl-stats-long k11-four"')
SHORT_ITEMS = ['Planting: we found no rule in the Karnataka Forest Act or Rules that asks for permission to plant. The person who holds the land is “legally entitled” to the sandal tree, unless a grant, lease or other paper says it is State property. But the holder may not fell, move or sell it except under the rules.',
               'Cutting needs permission. You apply to the Range Forest Officer, and the Deputy Conservator of Forests decides.',
               'Moving needs a pass. Selling is to the government depot, a State undertaking the government has notified, or, since 31 December 2022, any other buyer, with permission.',
               'The Act presumes sandalwood belongs to the State until you prove otherwise, so keep your land papers and tree records. Offences carry prison. ' + ASK]
SHORT = ('<section class="short-ans wrap"><h2>The short answer</h2>' + cards(*SHORT_ITEMS, cls='hl-facts')
         + '<p class="upd">Our own reading of the rules. Rules last checked November 2026. Page updated 12 December 2026.</p>'
         '<p class="k11-first">Your first call is the Range Forest Office for your village. Ask which forms it uses today. The application is yours. RISPL doesn’t handle permits or give legal advice.</p>'
         f'<p class="k11-jump"><a class="link" href="#step-4">Trees already grown? Start at step 4 {ARW}</a></p></section>')
INDEX = index((('steps', 'The six steps'), ('buyers', 'Who may buy'), ('presumed', 'Who owns it'), ('penalties', 'Cutting or moving without permission'), ('timeline', 'Timeline'),
               ('help', 'Help for growers'), ('regions', 'Where it grows'), ('unsure', 'What we couldn’t confirm'), ('sources', 'Sources')))

# ---------------------------------------------------------------- 1. the step flow
FLOW = [('seed', 'Plant', 'You'), ('sprig', 'Keep records', 'Revenue office'), ('sun', 'Grow', 'You, Forest Officer if stolen'),
        ('planter', 'Apply to cut', 'Range Forest Officer, Deputy Conservator'), ('elephant', 'Get a pass', 'Range Forest Officer’s office; Deputy Conservator for a private buyer'), ('offer', 'Sell', 'Depot, State undertaking or other buyer')]
FLOWFIG = ('<nav class="k11-flow" aria-label="The six steps, and who is involved in each"><ol>'
           + ''.join(f'<li><a href="#step-{i}"><span class="k11-n">{i}</span><span class="pr">{prnt(k)}</span><b>{n}</b><span class="k11-who"><small>Who</small>{w}</span></a></li>' for i, (k, n, w) in enumerate(FLOW, 1))
           + '</ol></nav>')
TABS = ('<div class="hl-tabs k11-tabs" role="group" aria-label="The six steps" hidden>'
        + ''.join(f'<button type="button" class="hl-btn" data-tab="step-{i}" aria-pressed="false"><span class="k11-n" aria-hidden="true">{i}</span><span class="pr" aria-hidden="true">{prnt(k)}</span><b>{n}</b></button>' for i, (k, n, _w) in enumerate(FLOW, 1))
        + '</div><p class="hl-hint" data-tabs-hint hidden>Tap a step to read who to go to, what you need and what we couldn’t confirm.</p>')


def step(i, name, who, bring, cant, body, need='What you need'):
    return (f'<li id="step-{i}"><h3><span class="k11-n" aria-hidden="true">{i}</span>{name}</h3>{body}'
            f'<dl><div><dt>Who to go to</dt><dd>{who}</dd></div><div><dt>{need}</dt><dd>{bring}</dd></div><div class="cant"><dt>What we couldn’t confirm</dt><dd>{cant}</dd></div></dl></li>')


TICK_ITEMS = ['Form 12, with village, survey number, land details and the list of trees.', 'Your land documents.', 'Say who you want to sell to.', 'Before cutting, a signed declaration and promise to make good any loss (Form 13).']
TICKS4 = ('<div class="hl-tickset"><p class="hl-tickn" data-ticks-bar hidden><span>Tick each item as you gather it.</span><span><b data-ticks-n>0</b> / 4 <span>done</span></span></p>'
          '<ul class="hl-ticks" data-ticks>' + ''.join(f'<li><span>{t}</span></li>' for t in TICK_ITEMS) + '</ul>'
          '<p class="hl-ticked-done" data-ticks-done hidden>Everything on the list is ticked. That only ticks your own list: it doesn’t check the rules for you. ' + ASK + '</p></div>'
          '<p class="k11-forms">We haven’t seen today’s forms.</p>')
STEPS = [
    step(1, 'Plant', 'You. The Forest Department, if you take its seedlings or its scheme.',
         'Your land papers, such as the RTC (the land record). Read any grant, lease or other paper for a line that makes sandalwood State property.',
         'The Forest Code, circulars and forms, and any rule after June 2024. Our reading is that the Act and Rules ask for no permission, notice or registration to plant; we couldn’t rule out a circular.',
         p('The Act says the occupant or holder of land is “legally entitled” to the sandal tree on it, unless a grant, lease, contract or other paper declares it State property (section 83). The same section says the holder may not fell or sell the tree, or move or sell the wood, except under the rules. The Act’s own statement of its aim, in 2001, was to remove restrictions on growing sandalwood on private land. The Karnataka Preservation of Trees Act 1976 leaves sandal and rosewood out of its definition of “tree”, so, as we read it, its felling rules don’t apply.')),
    step(2, 'Keep your records', 'The revenue office (the Tahsildar, the taluk’s revenue officer) for your RTC. The Range Forest Officer for anything about the trees.',
         'Your RTC, your survey number, and your own dated list and photos of what you planted (our suggestion, not a rule).',
         'We found no rule that asks you to register planted sandalwood. We couldn’t confirm how to get trees written into the RTC, or whether an entry helps in court (a lawyer’s reading), or exactly which plots count as hiduvali land. Whether the RTC must stand in your name first, if you inherited the land.',
         p('Why keep records? The Act presumes sandalwood is State property “until the contrary is proved”, and in a prosecution the burden of proving otherwise lies on the accused (section 84). Land papers, any grant or lease, and your own dated list and photos are the evidence you might use to show the wood is yours. When you apply to cut, the Range Forest Officer also asks the revenue office for an opinion on who owns the land and the trees. Under the 2022 rule that opinion is not needed if the land is hiduvali land (a Kannada revenue term in the rule), fully surrounded by hiduvali land, and the trees are recorded in the RTC. We found no rule that says an RTC entry answers the presumption in section 84.')),
    step(3, 'Grow', 'You. The nearest Forest Officer or the police, if trees are stolen.',
         'A record of trees, losses and thefts. For the Krishi Aranya Protsaha Yojane, ask the Forest Department what it needs.',
         'Whether the duty in section 85 applies to a tree you planted yourself; that is a lawyer’s reading. Whether Krishi Aranya Protsaha Yojane still runs on the terms below. The section 87(1) limit of 3 kg of wood and 100 g of oil is for keeping wood at home for your own use. It is not a limit on what you may sell or move.',
         p('Two duties: look after your sandal trees, and tell the nearest Forest Officer or the police at once if one is stolen (section 85). Section 87(1), third proviso, lifts the licence to keep wood from a tree you grew on your own land. Whether it covers your case is for a lawyer. Cutting, moving and selling still need the steps below. This covers wood from a tree you grew on your own land. If an officer asks where wood came from, the Act puts the burden of showing it on the person holding it (section 84).') + p('In the Act’s words, every occupant or holder “shall preserve all sandal trees growing in his land”, and must report a theft “at once”. The third proviso lifts the section 87 licence to possess, store or sell wood from a tree you grew on your own land. Section 83 still says the holder may not fell, move or sell except under the rules. The proviso doesn’t name distilling or making oil, which needs a licence from the Deputy Conservator. How these fit together is for a lawyer.')),
    step(4, 'Apply for permission to cut', 'The Range Forest Officer, who sends your file up. The Deputy Conservator of Forests decides. Your taluk office or the nearest forest office can tell you which Range covers your village.',
         TICKS4,
         'The form as issued today, any fee, who values the trees, how long it takes in practice, whether someone can apply for you (for example under a power of attorney), and whether Form 12 can be filed online. The rule says the Range Forest Officer reports within 30 days and the Deputy Conservator may permit within 15 days of the report. We found nothing that treats a late answer as permission.',
         p('The Range Forest Officer visits, checks, and asks the Tahsildar (trees valued up to ₹10 lakh) or the Assistant Commissioner (above ₹10 lakh) for a revenue opinion. The Deputy Conservator may permit extraction “if satisfied about the ownership and the title”. The rule says “Ordinarily such permission shall not be refused” if the tree is wind-fallen, is a danger to life or property, or is needed to be removed “for extension of cultivation or for any other reason irrespective of age of the tree”. “Ordinarily” is not “always”: the Deputy Conservator still has to be satisfied about ownership and title.') + p('<strong>If permission is refused.</strong> We haven’t found a rule that sets out an appeal against a refusal to fell (the appeal in rule 122 is for licences). Ask for the decision in writing and show it to a lawyer.'), need='What the rule names'),
    step(5, 'Get a pass', 'Depot or State undertaking: the Range Forest Officer’s office (passes under rule 155). Private buyer: the Deputy Conservator issues the transit permission after the Range Forest Officer’s field check. Out of the State: the Conservator (Form 41, as we read rule 155). Rule 156 asks the application to enclose the certificate of registration of a property mark (rule 157). A refusal needs written reasons, and the appeal goes to the Chief Conservator.',
         'For a sale to a buyer other than the State: Form 31 (online or on paper). For the depot: the department moves the wood under Form 38, and you may arrange the transport at your cost. For a State undertaking: Form 38-A and a Form 15-A receipt. We haven’t seen today’s forms.',
         'Form 31 is named in rule 108(4)(c) as the sale application, but the consolidated Rules use the same number for an older way-permit; we haven’t seen the form issued today. Which form the pass is issued on today, and which form the Conservator’s out-of-State pass is issued on. A search snippet of the department’s own service page names Form 28; we couldn’t open the page.',
         p('No one may transport sandalwood into, within or out of Karnataka without a pass (rule 154). The one exception is up to 4 kg carried for your own bona fide personal use, not for sale. Rule 155 describes “a ‘P’ with a chisel hammer” as the mark that shows wood belongs to its owner. We couldn’t confirm who applies it or when. Don’t mark wood yourself: ask the Range Forest Officer. Fees for passes were raised in 2023 rules; we couldn’t tell whether that copy is final.'), need='What the rule names'),
    step(6, 'Sell', 'The Government Sandal Depot, a State undertaking the government has notified, or another buyer you find.',
         'Your permission to extract, your pass, and, for a private buyer, the transit permission.',
         'Which undertakings are notified today. The press reports Karnataka Soaps and Detergents Limited (KSDL) and the Karnataka State Handicrafts Development Corporation were allowed to buy from 2008; we didn’t read that notification. Fees that may reach a private sale: we found no reading that they do.',
         p('You sell to the Government Sandal Depot, a State undertaking the government has notified, or another buyer, and each route has its own form (see the table below). At the depot, the rate is fixed each year by the Principal Chief Conservator of Forests from auction averages, less transport, preparation, supervision and incidental charges, and is payable within three months of the wood reaching the depot. For past prices, see <a class="link" href="/learn/sandalwood-price/">sandalwood price per kg, and why every number differs</a>.')),
]

BUYERS = [('The Government Sandal Depot', 'Sells to the State', 'Form 38. The department moves the wood.'),
          ('A State undertaking the government has notified', 'Press reports name KSDL', 'Form 38-A and a Form 15-A receipt.'),
          ('Any other entity', 'Allowed since 31 December 2022, with the Deputy Conservator’s permission', 'Form 31 to the Deputy Conservator, a field check, then transit permission.')]
BUYER_CAP = 'Who may buy sandalwood you grew, under rule 108'
BUYER_TABLE = (f'<p class="k11-cap" id="k11-cap-1">{BUYER_CAP}</p><div class="k11-tbl" tabindex="0" role="region" aria-labelledby="k11-cap-1"><table id="k11-buyers" aria-labelledby="k11-cap-1"><thead><tr><th scope="col">Buyer</th><th scope="col">Note</th><th scope="col">What the rule says you file</th></tr></thead><tbody>'
               + ''.join(f'<tr><th scope="row">{a}</th><td>{b}</td><td>{c}</td></tr>' for a, b, c in BUYERS) + '</tbody></table></div><p class="swipe-hint">Swipe sideways to see all columns.</p>')





# ---------------------------------------------------------------- 2. the timeline
WHEN = [('1792', 'Mysore declares sandalwood a “Royal Tree”. As reported by Down To Earth, 17 March 2025.', 'k11-rep'),
        ('1963', 'The Karnataka Forest Act 1963. Sections 83 to 87 sit in it.', 'k11-law'),
        ('1969', 'The Karnataka Forest Rules 1969. Rule 108 and rules 154 to 157 sit in them.', 'k11-law'),
        ('5 September 2002', 'Act 20 of 2001, passed in 2001, takes effect (the official text’s footnote gives this date). The holder of the land is legally entitled to the sandal tree, but may not fell, move or sell it except under the rules.', 'k11-law'),
        ('2008', 'KSDL and the Karnataka State Handicrafts Development Corporation are reported to be allowed to buy from private growers. Press report; we didn’t read the notification.', 'k11-rep'),
        ('2011–12', 'The Krishi Aranya Protsaha Yojane begins (Soundarya thesis, 2023).', 'k11-rep'),
        ('31 December 2022', 'Rules substitute rule 108. A grower may apply to sell to the depot, a notified State undertaking, or any other entity, with permission.', 'k11-law'),
        ('17 November 2023', 'Rules raise fees, including pass and property-mark fees and licence fees. They don’t touch rule 108. We couldn’t tell whether our copy is final.', 'k11-law'),
        ('28 June 2024', 'Rules bring online transit passes for other forest produce. Rules 154 to 156, on sandalwood passes, aren’t among those changed.', 'k11-law'),
        ('29 January 2025', 'A High Court order on valuing trees is reported. We didn’t find the order.', 'k11-rep'),
        ('June 2025', 'The Forest Minister says the policy will be simplified. We found no notification.', 'k11-rep')]
TAG = {'k11-law': 'Official text', 'k11-rep': 'A report'}

# ---------------------------------------------------------------- 3. help

# ---------------------------------------------------------------- 4. regions
SURVEY = [('Kolar', 62), ('Chikkaballapura', 33), ('Koppal', 25), ('Chitradurga', 20), ('Mysuru', 15), ('Bagalkot', 11), ('Belagavi', 10), ('Vijayapura', 7),
          ('Mandya', 5), ('Shivamogga', 4), ('Haveri', 3), ('Dharwad', 2), ('Gadag', 2), ('Chikkamagaluru', 1)]

ZONES = [('Eastern Dry', 'Bengaluru Urban and Rural, Ramanagara, Kolar, Chikkaballapura, part of Tumakuru', 'Red, well-drained', 'Kolar 62, Chikkaballapura 33'),
         ('Southern Dry', 'Mysuru, Chamarajanagar, Mandya, parts of Tumakuru and Hassan', 'Red, well-drained', 'Mysuru 15, Mandya 5'),
         ('Central Dry', 'Chitradurga, parts of Davanagere, Tumakuru, Chikkamagaluru and Hassan', 'Not stated for this zone', 'Chitradurga 20, Chikkamagaluru 1'),
         ('Northern Dry', 'Koppal, Gadag, Bagalkot, Vijayapura, Ballari, parts of Belagavi, Dharwad, Davanagere and Raichur', 'Black, in the north-west, rich in clay', 'Koppal 25, Bagalkot 11, Belagavi 10, Vijayapura 7, Dharwad 2, Gadag 2'),
         ('Southern and North Transition', 'Hassan, Shivamogga, Haveri, parts of Mysuru, Belagavi, Dharwad and Davanagere', 'Not stated for these zones', 'Shivamogga 4, Haveri 3'),
         ('Hilly and Coastal', 'Uttara Kannada, Kodagu, Udupi, Dakshina Kannada, parts of Shivamogga and Chikkamagaluru', 'Lateritic gravelly in the hills; laterite, less fertile, on the coast', 'None')]
ZONE_CAP = 'Karnataka’s agro-climatic zones, and the soils we matched to them from the thesis’s wording'
ZONE_TABLE = (f'<p class="k11-cap" id="k11-cap-2">{ZONE_CAP}</p><div class="k11-tbl" tabindex="0" role="region" aria-labelledby="k11-cap-2"><table aria-labelledby="k11-cap-2"><thead><tr><th scope="col">Zone</th><th scope="col">Districts (as the thesis lists them)</th><th scope="col">Soil (our match from the thesis’s regional wording)</th></tr></thead><tbody>'
              + ''.join(f'<tr><th scope="row">{a}</th><td>{b}</td><td>{c}</td></tr>' for a, b, c, *_ in ZONES) + '</tbody></table></div>')

# ---------------------------------------------------------------- 5. what we couldn't confirm, sources, what to do
CANT = ul('Any Karnataka rule after 28 June 2024. We found none; that isn’t proof there is none.',
          'The Forest Code and circulars, which we haven’t read.',
          'The 2025 simplification, which is a minister’s statement, and the 29 January 2025 High Court order, which we know only from a news report.')

SOURCES = [
    ('Karnataka Forest Act 1963, sections 2(18), 83 to 87 and 101, consolidated text to Act 23 of 2016, Karnataka Department of Parliamentary Affairs and Legislation (dpal.karnataka.gov.in)', 'Ownership, the presumption, the duty to preserve, penalties and licences. Opened 17 November 2026.', ''),
    ('Karnataka Forest (Amendment) Rules 2022, notification FEE 46 FDP 2022, 31 December 2022', 'Rule 108 as changed: application, revenue opinion, buyers, Form 31. Official text.', ''),
    ('Karnataka Forest Rules 1969, rules 154 to 157 and 118', 'Passes, forms, the owner’s mark and licences. Consolidated text, opened 17 November 2026.', ''),
    ('Karnataka Forest (Amendment) Rules of 17 November 2023 and 28 June 2024', 'Fees, and passes for other forest produce. Rule 108 not changed.', ''),
    ('Karnataka Preservation of Trees Act 1976, sections 2(g) and 28', 'Sandal and rosewood are left out of its definition of “tree”.', ''),
    ('Soundarya S R, “An economic assessment of sandalwood cultivation in Karnataka”, PhD thesis, University of Agricultural Sciences, Dharwad, September 2023', 'The survey of 200 growers, the zones and soils, and the Krishi Aranya Protsaha Yojane terms. A thesis, not a peer-reviewed paper.', ''),
    ('Down To Earth, “Against the grain”, 17 March 2025', 'The 1792 and 2008 history, as reported. Part of the article is behind a subscription.', 'https://www.downtoearth.org.in/forests/against-the-grain'),
    ('Deccan Herald, 20 November 2022 and 13 February 2022', 'What officials said before and after the 2022 rules. News, not law.', 'https://www.deccanherald.com/state/conservationists-urge-caution-over-relaxation-to-sandalwood-rules-1164203.html'),
    ('Reports of the Forest Minister’s statement (June 2025) and a High Court order (29 January 2025)', 'News only. We found no notification and no order.', ''),
]


def src(n, what, url):
    name = f'<a class="link" href="{url}">{n} {OUT}</a>' if url else f'<b>{n}</b>'
    return f'<li>{name}<span>{what}</span></li>'



# ---------------------------------------------------------------- the sections (visual-guide kit; the words are the page's own)
def defs_k(*pairs):
    """Hidden glossary list. pairs: (word as it appears on this page, the glossary's name for it). Definitions are the glossary's own."""
    out = ''
    for word, name in pairs:
        for n, _g, meaning, *_ in TERMS:
            if n == name:
                out += f'<dt data-term="{_slug(n)}">{word}</dt><dd><p>{meaning}</p><a href="/learn/glossary/#{_slug(n)}">Sandalwood words, explained</a></dd>'
    return f'<dl class="hl-defs" hidden>{out}</dl>'


DEFS = defs_k(('Range Forest Officer', 'Range Forest Officer'), ('Deputy Conservator', 'Deputy Conservator of Forests'), ('RTC', 'RTC (pahani)'), ('hiduvali', 'Hiduvali'), ('Tahsildar', 'Tahsildar'))

S1 = wide('What are the steps, from planting to selling, in Karnataka?',
          p('Six steps: plant, keep records, grow, apply to cut, get a pass, sell. Three need an officer’s permission or a pass: applying to cut, getting a pass and selling. Each step says who to go to, what the rule asks for and what we couldn’t confirm. The rules are as of November 2026.')
          + f'<figure class="hl-fig k11-stepfig" data-tabs>{FLOWFIG}{TABS}<ol class="hl-panels k11-steps">{"".join(STEPS)}</ol></figure>', 'steps')

PICK_UI = ('<div class="k11-pick" data-rowpick="k11-buyers"><p class="hl-pickq" data-pick-ui hidden><b>Who are you selling to?</b></p>'
           '<div class="k11-btns" data-pick-ui hidden>' + ''.join(f'<button type="button" class="hl-btn" aria-pressed="false">{a}</button>' for a, _b, _c in BUYERS)
           + '</div><div class="hl-view k11-view" role="status" hidden></div></div>')
S2 = wide('Who may buy sandalwood I grew in Karnataka?',
          p('The government depot, a State undertaking the government has notified, or, with permission, any other entity. The “any other entity” route comes from rule 108 as changed on 31 December 2022. Before that, the rule named only the State and its undertakings.')
          + PICK_UI + BUYER_TABLE
          + p('Some of this still depends on a form and an officer’s permission, so a private sale is not a free sale. A buyer who keeps or sells sandalwood needs its own licence under section 87 and rule 118. Ask your Range Forest Officer which buyers are notified today.'), 'buyers')

S3 = part('Does the State own the sandalwood on my land?',
          p('It can be yours, but the Act presumes sandalwood is the State’s until you prove otherwise. Section 84 says sandalwood “shall until the contrary is proved be presumed to be the property of the State Government”, and in a prosecution the burden of proving the contrary lies on the accused, who may be the person holding the wood.')
          + cards('Section 83 says the other half: the holder of the land is “legally entitled” to the sandal tree on it, unless a grant, lease, contract or other paper declares it State property. Both sit in the same Act. How a court reads them together is for a lawyer.',
                  'What you can do: keep your land papers, any grant or lease, and your own dated list and photos of what you planted. They are the evidence you might use. We found no rule that says an RTC entry answers the presumption, and we couldn’t confirm how trees get entered; whether an entry helps in court is for a lawyer.'), 'presumed')

S4 = part('What happens if I cut or move sandalwood without permission?',
          p('It can be a criminal offence. Section 86 covers cutting, uprooting, removing or damaging a sandal tree, or part of one, belonging to the Government or to an occupant or holder of land. The penalty is prison of up to ten years and a fine of up to ₹1 lakh.')
          + cards('A first offence: at least five years and a fine of at least ₹50,000.', 'A second or later offence: at least seven years and a fine of at least ₹75,000.', 'Section 87(2), on licences, carries the same ranges.')
          + p('We haven’t confirmed how section 86 applies to an owner who cuts their own tree outside the rules. Moving wood without a pass breaks rule 154. We haven’t confirmed which penalty section applies to that; the ranges above are for cutting and for licence offences. Please ask a lawyer before you cut or move anything.'), 'penalties')

# the timeline: dots, dates and tags as before; chips narrow it to official text or reports
CHIPS = finder([chips('k11-fc', 'Show:', [('law', 'Official text'), ('rep', 'A report')], 'k')], 'dates', len(WHEN), 'Show all')
TIMEFIG = ('<figure class="hl-fig k11-fig k11-time" data-see><ol aria-label="Dates, each tagged as official text or as a report">'
           + ''.join(f'<li class="k11-t {k}" data-lf-item data-tags="k:{k[4:]}"><div class="k11-d"><b>{d}</b><span class="k11-tag">{TAG[k]}</span></div><span class="k11-txt">{t}</span></li>' for d, t, k in WHEN) + '</ol></figure>')
S5 = wide('When did Karnataka’s sandalwood rules change?',
          p('Only the 31 December 2022 rules changed who may buy. The 2023 rules changed fees, including the pass and property-mark fees in rules 155 and 157 and the licence fees. The 2024 rules changed passes for other forest produce. As we read them, none of them touched rule 108 or the pass rules in rules 154 to 156. Each date is tagged. Official text means we read the rule itself. A report means a news item, a thesis or a statement we could not check.')
          + CHIPS + TIMEFIG + p('We found no Karnataka rule after June 2024. That isn’t proof there is none. <a class="link" href="/learn/articles/sandalwood-rules-since-2022/">What’s changed since 2022</a>'), 'timeline')

# help: the three yearly payments as a small step chart (35, 40, 50 on a 0 to 50 scale)
PAYS = [('End of year one', 35), ('End of year two', 40), ('End of year three', 50)]
PAYFIG = ('<figure class="hl-fig hl-range k11-pays" data-see aria-labelledby="k11-pay-cap"><p class="hl-cap" id="k11-pay-cap"><b>What the scheme pays for each surviving seedling</b><span>As the 2023 Dharwad thesis describes it</span></p>'
          '<ol class="hl-rows">' + ''.join(f'<li style="--r:{i}"><span class="hl-row"><span class="hl-n">{n}</span><span class="hl-t"><i style="left:0;width:{v / 50 * 100:.0f}%"></i></span><span class="hl-v">₹{v}</span></span></li>' for i, (n, v) in enumerate(PAYS))
          + '</ol></figure>')
S6 = part('What help does Karnataka give sandalwood growers?',
          p('The Forest Department’s Krishi Aranya Protsaha Yojane pays ₹125 for each surviving seedling over three years, as the 2023 Dharwad thesis describes it: ₹35 at the end of year one, ₹40 at the end of year two and ₹50 at the end of year three. It began in 2011–12.')
          + PAYFIG
          + p('Only 12% of the 200 farmers in the thesis’s survey had used it. The author says many farmers didn’t know of it, and that the procedures made it hard to claim.')
          + p('We couldn’t confirm today’s amounts, who applies or whether the scheme still runs. Ask your Range Forest Office. <a class="link" href="/learn/government-support/">More on government support</a>'), 'help')

# regions: the survey bars, tap a district for its zone and the districts the thesis lists for it
ZONE_OF = {d.rsplit(' ', 1)[0]: (z, ds) for z, ds, _soil, surv in ZONES for d in surv.split(', ') if d != 'None'}
BARS = ''.join(pop_row(i, f'k11-d{i}', n, f'<i style="left:0;width:{c / 62 * 100:.1f}%"></i>', c, f'<p><b>{ZONE_OF[n][0]}</b></p><p>{ZONE_OF[n][1]}</p>')
               for i, (n, c) in enumerate(SURVEY))
BARFIG = ('<figure class="hl-fig hl-range k11-bars" data-see data-pops aria-labelledby="k11-bar-cap"><p class="hl-cap" id="k11-bar-cap"><span>Where the 200 growers in one survey farmed (Soundarya thesis, 2023). A referral sample of 200 growers, not a map of where sandalwood grows.</span></p>'
          '<p class="hl-hint" data-pops-hint hidden>Tap a district to see its zone.</p><ol class="hl-rows" style="--g:25%">' + BARS + '</ol></figure>')
S7 = wide('Where in Karnataka does sandalwood grow, and in what soil?',
          p('In one survey of 200 growers, 95 farmed in Kolar and Chikkaballapura, in the dry east. The thesis describes sandalwood as thriving in red ferruginous loam, but adapting to other soils. We found no official map of where it grows well, and we haven’t drawn a district map, because we have no map data we can check. This chart and table show what one survey found, and no more.')
          + BARFIG
          + p('The survey asked 200 growers in 14 districts. It found them by referral, one grower naming the next, so it shows where its researcher could reach growers, not where sandalwood can or can’t grow. Districts can sit in more than one zone; the table lists each as the thesis does. We matched soils to zones ourselves from the thesis’s wording on regions.')
          + ZONE_TABLE + '<p class="swipe-hint">Swipe sideways to see all columns.</p>'
          + p('The thesis gives 650 to 1,200 m as the elevation where it flourishes, 500 to 2,000 mm of yearly rain, and says it does not tolerate waterlogging. In 2021 Bagalkot had the State’s lowest rain, 550 mm, and Udupi the highest, 4,797 mm. Rain and soil alone don’t settle it. <a class="link" href="/services/land-suitability-check/">Our Land Suitability Check looks at your plot</a>, and <a class="link" href="' + G + 'best-soil-for-sandalwood/">the soil guide</a> goes further.'), 'regions')

S8 = part('What we couldn’t confirm', cards('Any Karnataka rule after 28 June 2024. We found none; that isn’t proof there is none.', 'The Forest Code and circulars, which we haven’t read.',
                                         'The 2025 simplification, which is a minister’s statement, and the 29 January 2025 High Court order, which we know only from a news report.'), 'unsure')
S9 = part('Sources', src_details('All 9 sources, with what each one says', ''.join(src(*s_) for s_ in SOURCES))
          + p('We read the official texts between 17 and 19 November 2026 and the news items in December 2026. Every legal line here is our reading, dated, and not legal advice. We are not a law firm. ' + ASK)
          + p(f'Read on: <a class="link" href="{G}is-sandalwood-farming-legal-in-india/">Is sandalwood farming legal in India?</a> · <a class="link" href="{G}sandalwood-farming-cost-per-acre/">What one acre costs, line by line</a> · <a class="link" href="/learn/articles/sandalwood-rules-since-2022/">What’s changed since 2022</a>'), 'sources')

DEEP = GLANCE + SHORT + INDEX + f'<div class="gd wrap">{S1}{S2}{S3}{S4}{S5}{S6}{S7}{S8}{S9}{DEFS}</div>'

MARK = '<section class="told wrap">'


LEAD_OLD = 'You can grow sandalwood in Karnataka, and we found no permission needed to plant. You do need permission to cut it and a pass to move it. With permission, you can sell to a government depot or another buyer.'
LEAD_NEW = 'You can grow sandalwood in Karnataka. We found no rule that asks for permission to plant. You do need permission to cut it and a pass to move it. With permission, you can sell to a government depot or another buyer.'
GROW_OLD = 'Yes. We’ve planted in Karnataka, including Mysore and Udupi.'
GROW_NEW = 'It depends on the plot. We’ve planted in Karnataka, including Mysore and Udupi. Rain, soil and drainage decide it plot by plot, and our Land Suitability Check looks at yours. The check looks at your site, soil and water. It doesn’t cover permits, who owns the trees or who may buy; for those, start with your Range Forest Office.'


OTHER_OLD = '<p>This guide is about Indian sandalwood'
OTHER_NEW = '<p>These pages are shorter: a summary of each State’s rules, not a step-by-step.</p><p>This guide is about Indian sandalwood'


def upgrade(page):
    """Return the Karnataka page with its deep sections added and its title and description changed."""
    main = page['main']
    assert MARK in main, 'the State page layout changed'
    main = main.replace('<main id="main" class="state">', '<main id="main" class="state hl-g hl-u">', 1).replace(OTHER_OLD, OTHER_NEW, 1).replace(LEAD_OLD, LEAD_NEW, 1).replace(GROW_OLD, GROW_NEW, 1)
    assert LEAD_NEW in main and GROW_NEW in main, 'the State page lines changed'
    return {**page, 'headline': 'Sandalwood farming in Karnataka: the rules, step by step', 'title': TITLE, 'desc': DESC, 'main': main.replace(MARK, DEEP + MARK, 1)}

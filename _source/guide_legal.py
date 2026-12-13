"""Learn guide: is sandalwood farming legal in India? Copy: v3/learn-build/02-is-it-legal/copy-en.md.
Our own reading of the law records; a lawyer reads every line in the real build (see the project memory: prototype now, Next.js later).
"""
from kit import ARW, prnt
from guide_crore import OUT, p, part, ul
from vg import cards, defs, glance, index, lead_in, src_details, wide

G = '/learn/guides/'
S = '/sandalwood-farming/'

STAGES = [('seed', 'Planting', 'No permission rule found in 4 States'), ('planter', 'Cutting', 'Ask first, or the forest department cuts'), ('elephant', 'Moving', 'A pass or a permit'), ('offer', 'Selling', 'Depends on your State')]
GLANCE = glance('lv-gl', '', [(n, t, False) for _k, n, t in STAGES], long=True).replace('class="hl-stats hl-stats-long"', 'class="hl-stats hl-stats-long lv-four"')

def lead(text, sep=': '):
    """'Head. rest' or 'Head: rest' -> the head in bold, then the same words."""
    head, rest = text.split(sep, 1)
    return f'<b>{head}{sep.strip()}</b> {rest}'


SHORT_ITEMS = ['Planting: in Karnataka, Maharashtra, Tamil Nadu and Kerala we found no rule that asks for permission. In the other three States we couldn’t find a clear rule.', 'Cutting, moving and selling: in every State whose rules we could read, these need permission or a pass, or are done by the forest department itself.', 'Who may buy depends on the State. In Karnataka, the government or, with permission, another buyer. In Tamil Nadu, only the government. In Kerala, the forest department buys it, as we read an extract of the Act.', 'These rules have been changing since 2022. Please check with a lawyer and your forest office before you plant, cut, move or sell.']
SHORT = ('<section class="short-ans wrap"><h2>The short answer</h2>'
         + cards(lead_in(SHORT_ITEMS[0]), lead_in(SHORT_ITEMS[1]), lead(SHORT_ITEMS[2], '. '), lead(SHORT_ITEMS[3], '. '), cls='hl-facts')
         + '<p class="upd">Our own reading of the rules. State rules last checked November 2026; NRI rules December 2026. Page updated 12 December 2026.</p></section>')

PICK = [('Karnataka: no permission rule found for planting. Cutting, moving and selling: ask first. You need a pass to move the wood.', 'karnataka'),
        ('Maharashtra: no permission rule found for planting. Cutting: ask first. Moving: a pass, and for scented sandalwood a registered property mark (a stamp showing the wood is yours). Who may buy: not clear.', 'maharashtra'),
        ('Tamil Nadu: no permission rule found for planting. The forest department cuts the tree, and only the government may buy the wood. Moving: a permit and a property mark; we couldn’t confirm the form used today.', 'tamil-nadu'),
        ('Kerala: no permission rule found for planting (not on paddy fields, forest-reserve land or land assigned to Scheduled Tribes). Only the forest department may cut or remove the tree, as we read the 2005 Act. Rules may have changed in 2025 and 2026; we couldn’t confirm.', 'kerala'),
        ('Andhra Pradesh: we couldn’t find a clear rule on planting, cutting or selling. Keeping more than 10 kg of wood needs a licence, unless the wood carries the forest department’s mark.', 'andhra-pradesh'),
        ('Telangana: we couldn’t find a clear rule on planting, cutting or selling. Keeping more than 10 kg of wood needs a licence, unless the wood carries the forest department’s mark.', 'telangana'),
        ('Gujarat: we couldn’t find a clear rule on planting. Cutting: ask first. Moving: a pass. Not yet checked against the official rules.', 'gujarat')]
ROWS = [('Karnataka', 'karnataka', 'No permission rule found', 'Ask first', 'Ask first (a pass)', 'Ask first (government depot or another buyer, with permission)'),
        ('Maharashtra', 'maharashtra', 'No permission rule found', 'Ask first', 'Ask first (a pass)', 'Not clear'),
        ('Tamil Nadu', 'tamil-nadu', 'No permission rule found', 'Government only', 'Ask first (a permit and a property mark; keeping: licence above 5 kg)', 'Government only (80% of the depot average)'),
        ('Kerala', 'kerala', 'No permission rule found (not on paddy fields, forest-reserve land or land assigned to Scheduled Tribes)', 'Government only (as we read the 2005 Act)', 'Government only (pass procedure not confirmed)', 'Government only (rules may have changed in 2025 and 2026; we couldn’t confirm)'),
        ('Andhra Pradesh', 'andhra-pradesh', 'Not clear', 'Not clear', 'Keeping: ask first (licence above 10 kg)', 'Not clear'),
        ('Telangana', 'telangana', 'Not clear', 'Not clear', 'Keeping: ask first (licence above 10 kg)', 'Not clear'),
        ('Gujarat', 'gujarat', 'Not clear', 'Ask first (not checked against official rules)', 'Ask first, a pass (not checked against official rules)', 'Not clear')]
TABLE = ('<div class="tbl" tabindex="0" role="region" aria-label="What the 7 States say"><table id="lv-tbl"><caption>What the 7 States say</caption><thead><tr><th scope="col">State</th><th scope="col">Planting</th><th scope="col">Cutting</th><th scope="col">Moving or keeping</th><th scope="col">Selling</th></tr></thead><tbody>'
         + ''.join(f'<tr><th scope="row"><a href="{S}{u}/">{n}</a></th>' + ''.join(f'<td>{c}</td>' for c in cells) + '</tr>' for n, u, *cells in ROWS) + '</tbody></table></div>')

PICKER = ('<section class="pick-state wrap lv-pick" id="your-state" data-rowpick="lv-tbl"><h2>Your State in one line</h2><p>Our reading, last checked November 2026, not legal advice.</p>'
          '<p class="hl-pickq" data-pick-ui hidden><b>Pick your State</b></p>'
          '<div class="lv-btns" data-pick-ui hidden>' + ''.join(f'<button type="button" class="hl-btn" aria-pressed="false">{n}</button>' for n, *_ in ROWS) + '</div>'
          '<div class="hl-view lv-view" role="status" hidden></div>'
          '<p class="hl-note" data-pick-note hidden>State rules last checked November 2026.</p>'
          '<p>Tap your State for the full page.</p><ul>'
          + ''.join(f'<li data-pick-line><a href="{S}{u}/">{t}</a></li>' for t, u in PICK) + '</ul></section>')


SOURCES = [
    ('Karnataka Forest Act 1963, sections 84 and 86 (as we read them)', 'Sandalwood treated as the State’s until shown otherwise; prison up to ten years for offences on sandal trees, at least five for a first offence. How they apply to an owner is for a lawyer.', ''),
    ('Kerala Promotion of Tree Growth in Non-Forest Areas Act 2005, section 7(2)', 'Six months to three years in prison and a fine of at least ₹50,000.', ''),
    ('Tamil Nadu Forest Department, Citizen Charter 2019–20', 'No mature sandalwood trees available for the department to extract at present.', ''),
    ('Reports of Tamil Nadu’s Agroforestry Policy, March 2026', 'Plans for easier growing, cutting and moving of farm timber. Reported; we haven’t read the policy.', ''),
    ('Onmanorama, 13 September 2025 and 9 March 2026, and other reports', 'Kerala’s Bill and rule changes. Reports conflict.', 'https://www.onmanorama.com/'),
    ('Reports of the Karnataka Forest Minister’s statement, June 2025', 'A promise to make the rules simpler. We found no notification.', ''),
    ('Indian Forest Act 1927, sections 2(4) and 41', 'States control timber and forest produce in transit.', 'https://www.indiacode.nic.in/'),
    ('Karnataka Forest Act 1963, as changed by Act 20 of 2001', 'The holder is entitled to the sandal tree; felling and sale only under the rules; penalties.', ''),
    ('Karnataka Forest (Amendment) Rules 2022, rule 108, 31 December 2022', 'How to apply; sale to “any other entity” with permission.', ''),
    ('Karnataka rules of 17 November 2023 and 28 June 2024', 'Fees, including pass, property-mark and licence fees (2023), and passes for other forest produce (2024); rule 108 and the pass rules in rules 154 to 156 not changed. Whether the 2023 copy is final isn’t clear.', ''),
    ('Tamil Nadu Forest Act 1882, sections 36-A, 36-F and 40-G', 'The grower owns the tree; sale only to the government; licence above 5 kg. Official text; may not be current.', ''),
    ('Tamil Nadu Sandalwood Trees on Patta Land Rules 2008 (Gazette, 22 January 2009)', 'The 80% rule and payment times.', ''),
    ('Tamil Nadu Sandalwood Transit Rules 1967 and Possession Rules 1970', 'Permit and property mark; licence above 5 kg. Official copies printed with 1980s changes.', ''),
    ('Kerala Promotion of Tree Growth in Non-Forest Areas Act 2005', 'Free to plant (not on paddy fields, forest-reserve land or land assigned to Scheduled Tribes); only the Forest Department may cut or remove sandalwood. Later changes not searched.', ''),
    ('Kerala Forest Act 1961, sections 47B and 47E, as quoted in the 2025 Bill', 'The owner-to-department sale route. Extract only; the Act’s current text not read.', ''),
    ('Kerala Forest (Amendment) Bill 2025, and news reports from 2025 and 2026', 'The proposed changes. A Bill isn’t law, and reports conflict on whether it is in force.', ''),
    ('Andhra Pradesh Forest Act 1967, section 32; Telangana Forest Act and Possession Rules 1969, adopted 2015', 'Licence above 10 kg.', ''),
    ('Maharashtra Land Revenue Code 1966, section 25; Bombay Forest Rules 1942 and the 1999 amendment', 'The tree right stays with the holder; permission and marks. The 1942 scan was read by us; the 1999 change, in Marathi, not checked.', ''),
    ('Gujarat Forest Department page and the Bombay Forest Rules as amended', 'A partial reading. Not yet checked against the official rules.', ''),
    ('Ministry of Environment, Model Rules for Felling of Trees in Agricultural Lands (press release, 18 June 2025)', 'A template for States. Reported; we didn’t read the full rules.', ''),
    ('RBI Master Direction on immovable property, and FEMA rules of 2019', 'What NRIs and OCIs may and may not acquire. Official; State limits not checked.', ''),
]


def src(n, what, url):
    name = f'<a class="link" href="{url}">{n} {OUT}</a>' if url else f'<b>{n}</b>'
    return f'<li>{name}<span>{what}</span></li>'


DEFS = defs('Range Forest Officer', 'Depot')
INDEX = index((('who', 'Who makes the rules'), ('plant', 'Planting'), ('cut', 'Cutting'), ('sell', 'Selling'), ('keep', 'Keeping'), ('before', 'Before you plant'), ('karnataka', 'Karnataka'),
               ('kerala', 'Kerala'), ('tn', 'Tamil Nadu'), ('nri', 'NRIs and OCIs'), ('states', 'All 7 States'), ('unsure', 'Not confirmed'), ('sources', 'Sources')))
CUT_STEPS = ['Planting: no permission rule found in the States above.', 'Cutting. Karnataka: you apply to the Range Forest Officer, and the Deputy Conservator of Forests may permit it after checking ownership. Maharashtra: as we read the old Bombay Forest Rules, the Divisional Forest Officer’s permission. The State’s Land Revenue Code says trees on occupied land belong to the holder, and we couldn’t confirm how the two fit together. Gujarat: forest department permission (not yet checked against the official rules). Tamil Nadu and Kerala: the forest department cuts it.', 'Moving, with a transit pass: the forest department’s paper that lets wood travel. Karnataka and Gujarat need one. Maharashtra needs a pass, and for scented sandalwood a registered property mark: a stamp that shows the wood is yours. In Tamil Nadu the 1967 rules ask for a permit and a property mark; we couldn’t confirm the form used today. In Kerala, the 2005 Act says only the Forest Department may remove a sandalwood tree from private land, and an owner must file a declaration before moving timber of listed trees. We couldn’t confirm the pass procedure.', 'Selling: who may buy depends on the State. See the table below.']
CUT_FIG = ('<figure class="hl-fig lv-steps" data-steps><div class="hl-ctl" hidden><button type="button" class="hl-btn" data-prev>Previous step</button><output class="hl-count">1 / 4</output>'
           '<button type="button" class="hl-btn" data-next>Next step</button></div><ol class="hl-flow">'
           + ''.join(f'<li class="hl-lift">{lead(t, ". " if t.startswith("Cutting.") else ": ")}</li>' for t in CUT_STEPS) + '</ol></figure>')
TICK_OPEN = ('<div class="hl-tickset"><p class="hl-tickn" data-ticks-bar hidden><span>Tick each step as you do it.</span><span><b data-ticks-n>0</b> / 5 <span>done</span></span></p>'
             '<ul class="hl-ticks" data-ticks>')
TICK_CLOSE = '<p class="hl-ticked-done" data-ticks-done hidden>All five steps are ticked. That only ticks your own list: it doesn’t check the rules for you, so still ask your forest office and a lawyer.</p></div>'
SPLIT_FIG = ('<figure class="hl-fig lv-split" data-see aria-labelledby="lv-sp-cap"><p class="hl-cap" id="lv-sp-cap"><b>Where the depot’s average sale price goes</b><span>The 2008 rules, as shares of the average sale price at the depot</span></p>'
             '<div class="lv-bar" aria-hidden="true"><i class="lv-own" style="left:0;width:80%"></i><i class="lv-cost" style="left:80%;width:10%"></i><i class="lv-adm" style="left:90%;width:10%"></i></div>'
             '<ul class="lv-key"><li class="lv-k-own"><b>80%</b> paid to the owner</li><li class="lv-k-cost"><b>10%</b> extraction, transport and final cleaning</li><li class="lv-k-adm"><b>10%</b> administration</li></ul>'
             '<p class="hl-cap lv-cap2"><b>When the owner is paid</b><span>The owner’s share, in two payments</span></p>'
             '<div class="lv-bar" aria-hidden="true"><i class="lv-own" style="left:0;width:20%"></i><i class="lv-rest" style="left:20%;width:80%"></i></div>'
             '<ul class="lv-key"><li class="lv-k-own"><b>A fifth</b> within 30 days of extraction</li><li class="lv-k-rest"><b>The rest</b> within 90 days</li></ul></figure>')


PARTS = [
    part('Who makes the rules for sandalwood?', p('Mostly the State, not the Centre. Each State handles sandalwood in its own forest law and rules. The central Indian Forest Act 1927 lets each State control timber and forest produce on the move, and make its own rules for it.')
         + p('So there is no single national sandalwood law for farmers. That is why one video says “no permission needed” and another says “jail”, and both can be half right. The first is about planting. The second is about cutting, moving and selling.'), 'who'),
    part('Can I plant sandalwood on my land?', p('Yes, in the States where we found a clear rule. Kerala’s 2005 tree law says owners “shall be free to plant trees” on their land. In Karnataka, Maharashtra and Tamil Nadu we found no rule that asks for permission to plant. That isn’t the same as “no rule”: we couldn’t read every circular and form.')
         + p('Kerala’s freedom to plant doesn’t cover paddy fields, forest-reserve land or land assigned to Scheduled Tribes. In Andhra Pradesh, Telangana and Gujarat we couldn’t find a clear rule on planting either way.'), 'plant'),
    wide('Can I cut a sandalwood tree I planted?', p('Not on your own, in the States whose rules we could read. There are four stages, and each has its own rule:')
         + CUT_FIG
         + p('Cutting outside the rules is a criminal matter. The penalty sections in the Karnataka and Kerala Acts are severe; the details are in Sources. We haven’t confirmed how they apply to an owner who cuts their own tree. Please ask a lawyer before you cut anything.'), 'cut'),
    part('Can I sell sandalwood I grew?', p('Only by the rules of your State, and who may buy differs. In Karnataka you may sell to the government depot or, with permission, another buyer. In Tamil Nadu only the government may buy, under the 80% rule below. In Kerala, as we read an extract of the Act, it is sold through the forest department. In Maharashtra, Andhra Pradesh, Telangana and Gujarat we couldn’t confirm who may buy.'), 'sell'),
    part('Do I need a licence just to keep sandalwood?', p('Sometimes. These are called possession licences. Karnataka has a licence system. As we read its Act, an owner may not need a licence just to keep or store wood from a tree grown on their own land; that doesn’t cover making oil. Moving and selling it need permission and a pass, and the Act treats sandalwood as the State’s until you can show otherwise, so keep your land papers. Ask your Range Forest Officer in writing. Andhra Pradesh and Telangana ask for a licence above 10 kg, and Tamil Nadu above 5 kg, unless the wood carries the forest department’s mark. Keeping more than that without a licence can be an offence. Penalties differ, and the Andhra Pradesh and Telangana copies of the Act don’t match.'), 'keep'),
    part('Before you plant: five steps', TICK_OPEN
         + f'<li><span>Check your State’s four stages in the table above, and read <a href="{S}">your State page</a>.</span></li>'
         + '<li><span>Check your land papers. Who holds the land, and does any grant or lease say the trees belong to the State? In Karnataka, a grant can say this, and the Act presumes sandalwood belongs to the State until the contrary is proved, so keep your land papers and tree records.</span></li>'
         + '<li><span>Ask your forest office how to cut, move and sell where you live, and which form applies. Ask for the answer in writing if you can.</span></li>'
         + '<li><span>Ask a lawyer to read the rules for your State and your land.</span></li>'
         + f'<li><span>Then think about your land, host plants and the wait. <a href="{G}how-long-sandalwood-takes/">How long sandalwood takes</a> Heard “it’s illegal to grow”? <a href="{G}sandalwood-myths/">Sandalwood myths: what’s true and what isn’t</a></span></li></ul>' + TICK_CLOSE
         + p('This guide covers forest and land rules for growing, cutting, moving and selling the wood. It doesn’t cover tax, export, selling oil, plantation companies or investment rules. Those are for a lawyer and an accountant.') + p('This guide is our own reading of the rules, not legal advice. RISPL is a sandalwood planting and advice company, not a law firm.') + p(f'<a href="{G}crore-per-acre-sandalwood/">Where do the “crore per acre” sandalwood figures come from?</a>'), 'before'),
    part('What changed in Karnataka in 2001 and 2022?', p('In 2001 Karnataka changed its Forest Act so that the person who holds the land is “legally entitled” to the sandal tree on it. The aim was to remove limits on growing sandalwood on private land. It came into effect on 5 September 2002. The owner still may not cut or sell the tree except under the rules.')
         + p('On 31 December 2022 the rules changed again. A grower may now ask to sell to the government depot, a State undertaking the government has notified, or “any other entity”. An open-market sale still needs the forest department’s permission to move the wood. Rules in 2023 changed fees, including pass, property-mark and licence fees, and rules in 2024 changed how passes are issued for other forest produce. As we read them, they didn’t change rule 108 or the pass rules in rules 154 to 156. The 2023 copy we read may be a draft. In 2025 the Forest Minister promised to make things simpler: we found no notification yet.') + p(f'<a href="/learn/articles/sandalwood-rules-since-2022/">What’s changed since 2022</a>') + p(f'<a href="{S}karnataka/">Karnataka, step by step: who to go to, what you need</a>'), 'karnataka'),
    part('What did the Centre say in 2025?', p('In June 2025 the Ministry of Environment published model rules for cutting trees on farmland. They are a template: each State decides whether to use them. As we read the reports, they ask landowners to register plantations on a national timber portal, and keep things simple for very small holdings.')
         + p('We found no mention of sandalwood in the reports we read, and we haven’t read the full rules. Sandalwood is handled by State forest law, so please don’t assume the model rules free it up.'), 'centre'),
    part('What is happening in Kerala?', p('Kerala is changing, and we couldn’t confirm where it stands. Under the 2005 Act, only the Forest Department may cut or remove a sandalwood tree on private land. In 2025 the State put forward a Bill to change the Forest Act 1961 so owners can have sandal trees cut for sale through the Forest Department. We haven’t read how the 1961 Act works today beyond an extract. Reports say the Assembly passed it on 8 October 2025; one later report says the government held it back, and reports conflict on whether it is in force. A March 2026 report says the sandalwood rules were also changed. We haven’t read those rules.'), 'kerala'),
    part('What is Tamil Nadu’s 80% rule?', p('It is the price rule for selling to the government. In Tamil Nadu, whoever grows sandalwood on patta land they hold, as owner, tenant or lessee, owns the tree, but may sell it only to the government.') + p('The forest officer can refuse permission, and the State’s own Citizen Charter says no mature sandalwood trees are available for the department to extract at present. We couldn’t confirm how this works in practice for growing trees.') + p('Under the 2008 rules, the owner is paid 80% of the average sale price at the depot, after 10% for extraction, transport and final cleaning and 10% for administration. A fifth of that is paid within 30 days of extraction, and the rest within 90 days.') + SPLIT_FIG + p('In March 2026 Tamil Nadu released an Agroforestry Policy that, as reported, plans easier growing, cutting and moving of farm timber, sandalwood included. The laws above still apply until they are changed. We haven’t read the policy.'), 'tn'),
    part('Is red sandalwood the same?', p(f'No. Red sandalwood is a different tree, from a different plant family, with its own rules, and its trade across borders is controlled. This guide is about Indian sandalwood (chandan). Don’t read a red sandalwood rule or price as a sandalwood one. <a href="{G}sandalwood-or-red-sandalwood/">Sandalwood or red sandalwood?</a>'), 'red'),
    part('What do the foreign exchange rules say for NRIs and OCIs?', p('Under India’s foreign exchange rules, an NRI or OCI can’t buy, or receive as a gift, agricultural land, plantation property or a farm house in India. They can inherit it, and can sell it only to a person resident in India (we haven’t confirmed whether the buyer must also be an Indian citizen). These rules are about owning land. They don’t say whether or how you may plant, and State land and forest law, and tax, may add limits. If you are an NRI or OCI with land in India, please talk to a lawyer before you plant. Foreign exchange rules are outside this guide’s scope; this is a pointer only.'), 'nri'),
    part('What the 7 States say', p('“No permission rule found” means just that: we found no rule that asks for permission, not that there is none. “Ask first” means permission, a pass or a licence. Last checked November 2026; Gujarat not yet checked against the official rules.') + '<p class="swipe-hint">Swipe sideways to see all columns.</p>' + TABLE, 'states'),
    part('What we couldn’t confirm', cards('Whether Kerala’s 2025 Bill is in force, and its 2026 rules.', 'What Tamil Nadu’s 2026 policy changes for sandalwood.', 'Who may buy in Maharashtra, Andhra Pradesh, Telangana and Gujarat.', 'Moving rules in Kerala, Andhra Pradesh and Telangana, and the form Tamil Nadu uses today.', 'Whether sandalwood on private land in Maharashtra is still a “reserved tree” under the old rules.', 'Any Karnataka rule after June 2024. We found none; that isn’t proof there is none.', 'Whether the Centre’s 2025 model rules reach sandalwood at all.'), 'unsure'),
    part('Choosing a company', p('Before you sign with any company, ask who owns the trees and who handles the permits: <a href="' + G + 'what-to-ask-a-sandalwood-company/">What to ask a sandalwood company before you sign, and the red flags</a>'), 'choose'),
    part('Sources', src_details(f'All {len(SOURCES)} sources, with what each one says', ''.join(src(*s) for s in SOURCES)) + p('Words explained: <a href="/learn/glossary/#t-transit-pass">see the glossary</a>.') + p('We read these between 17 and 19 November 2026, and the NRI rules in December 2026. Where we say “official”, we read the government’s own copy. All readings are ours, not legal advice.'), 'sources'),
    DEFS,
]

AFTER = ('Check your own State', 'Sandalwood farming by State', S, 'sprig')
ARGS = ('is-sandalwood-farming-legal-in-india', 'Is it legal?', 'Is sandalwood farming legal in India? Growing, cutting, moving and selling it',
        'Planting is where you have the most freedom. Cutting, moving and selling are where the rules start, and they differ by State. Doing them without permission can be a criminal offence.',
        GLANCE + SHORT + PICKER + INDEX, PARTS, AFTER, 'Is Sandalwood Farming Legal in India? Rules by State | RISPL',
        'In the 4 States we could read, we found no rule asking for permission to plant sandalwood. Cutting, moving and selling are controlled by State law. Checked November 2026.', 'long crore-g legal-g hl-g')

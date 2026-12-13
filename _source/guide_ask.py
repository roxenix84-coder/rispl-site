"""Learn guide: what to ask a sandalwood company before you sign, and the red flags. Copy: v3/learn-build/08-what-to-ask/copy-en.md.
Upgrade of /learn/guides/what-to-ask-a-sandalwood-company/ (same URL). No returns, no company named as wrong; RISPL's own answers use only
what the About (ownership and fees) and Services pages already say. Held from going live until a lawyer reads it: see HOLD_PAGES in build.py.
"""
import re

from guide_crore import OUT, p, part, src, ul
from kit import ARW, prnt
from vg import defs, glance, index, src_details, taps, wide

G = '/learn/guides/'


# ---------------------------------------------------------------- the eleven questions
QD = {}


def q(head, why, good, flag, sid, extra=''):
    body = (f'<p class="ak-why"><b>Why it matters.</b> {why}</p><p class="ak-good"><b>A good answer looks like this.</b> {good}</p>'
            f'<p class="ak-flag"><b>Red flag.</b> {flag}</p>{extra}')
    QD[sid] = (head, body)
    return QD[sid]


QS = [
    q('Who owns the land and the trees?', 'Planting on your land with your money should leave you owning the trees, but a grant or your State’s rules can change that. Whoever owns the trees owns the wood. In most States the rules also decide who may cut it and who may buy it.',
      'Your land stays in your name. The agreement says in plain words that the trees you plant are yours, and what your State’s rules say about who may cut and sell the wood. In Karnataka, for example, the law presumes sandalwood belongs to the State until the contrary is proved, so keep your land papers and tree records.',
      'The trees, or the “plantation”, belong to the company, and you hold a paper, a share or a unit. Or the agreement is vague about who owns what.', 'own'),
    q('What is in writing?', 'A spoken promise can’t be checked in ten or fifteen years, when the people you met may have left. Anything not written down is a hope.',
      'A signed agreement or an accepted quote, with a copy for you before you pay. It names the work, the fee, what happens if something goes wrong, and how either side can end it. The company is willing to give you a sample to show your family, your accountant (CA) or a lawyer first.',
      'Pressure to sign or pay today. A “special price” that ends this week. Answers that change between the meeting and the paper.', 'writing'),
    q('What happens if the company stops?', 'Ask what happens to your trees and their care if the company closes, changes hands or stops, because sandalwood takes many years and companies do not always last that long.',
      'The trees are on your land, so they should stay yours. The agreement says what happens to care in that case. You hold a map or record of your trees, so another person can look after them.',
      'The company would hold the land, the trees or the records, so that you could not carry on without it.', 'stops'),
    q('Is anyone promising a return?', 'Nobody knows today what wood will sell for in 15 years or more, and trees vary. A promise of a return is a promise about things no one can see. A guaranteed income can also be a sign of a pooled scheme, which regulators treat differently, and it can hurt you if the scheme falls apart.',
      'The company says plainly that it does not guarantee returns, explains what can go wrong, and does not talk about “crores per acre”. <a href="' + G + 'crore-per-acre-sandalwood/">Where the “crore per acre” figures come from</a> shows why.',
      'A guaranteed figure, a fixed yearly income, “double your money”, or a table of future earnings. A figure with no named source and year.', 'returns'),
    q('Is a buy-back promised?', 'A promise to buy your wood in 15 years is only as good as the company then. State rules also decide who may buy sandalwood: in some States, as we read the rules in November 2026, the government is the only buyer. <a href="' + G + 'is-sandalwood-farming-legal-in-india/">Is sandalwood farming legal in India?</a> has the State rules. For what past prices mean, see <a href="/learn/sandalwood-price/">sandalwood price per kg, and why every number differs</a>.',
      'The company says whether it will buy your wood or not. If it will, the agreement states the legal route, the price rule and who pays the tax. If it won’t, it says so, and tells you that who may buy your wood depends on your State’s rules, which can mean selling only to the government.',
      'An “assured buy-back” at a price fixed years ahead, with no mention of the State’s rules.', 'buyback'),
    q('Is this a pooled scheme, where you buy “units” or “trees” on someone else’s land?', 'Some schemes sell you a number of trees, or units, on land the company holds, and run the plantation for everyone together. That is very different from planting on your own land. The notices of SEBI, the stock-market regulator, say that schemes of this kind, where money from many people is pooled and managed for them with a view to produce or profit, count as collective investment schemes, and running one needs SEBI’s registration. Whether a particular arrangement is one is a question for a lawyer who knows securities law (shares and investment schemes).',
      'You own your own land, the contract is your own, and your money is not mixed with other people’s. No units, no shares in a plantation. Not pooling is a good sign, not a clearance: what counts depends on the whole arrangement. Ask any company whether plants are bought or grown in bulk and costed across owners. SEBI’s own notice says no entity had been registered as a collective investment scheme. The notice is not dated and we found no later one. If a company says it is registered, ask for the certificate number and check it on SEBI’s site. Ask a lawyer who knows securities law (shares and investment schemes) before you pay.',
      'You buy “units”, “trees”, “plots” or a “share” on land you will never own and may not be able to find. The company does the planting, the care and the sale, and you wait for a payout.', 'pooled', '<p><a href="#pooled-draw">See the two arrangements side by side</a></p>'),
    q('Who handles the permits?', 'In the States whose rules we could read, cutting and moving sandalwood need permission or a pass, and who may sell depends on the State. If no one is named for it, the job can fall on you at the last moment, or not get done.',
      'The company says clearly who applies, who pays and who is named on the permit. In some States it is the owner, in others the forest department does the cutting, and a good company tells you which. If it says it will help, it says how, and in writing.',
      '“Don’t worry, we handle everything”, with no name on the permit, no fee shown and no description of the steps.', 'permits'),
    q('Where do the plants come from, and who replaces the ones that die?', 'Weak plants and a poor start are among the usual causes, and some plants die even with good care. <a href="' + G + 'why-young-sandalwood-plants-die/">Why young sandalwood plants die</a> shows the causes. We found no count of survival to harvest on any Indian farm, so no one can honestly promise that every plant will live.',
      'The company says where the plants are raised, how old they are, and which host plant is in the bag (the helper plant sandalwood grows with). It says how many dead plants it will replace, for how long, and who pays. You can see the plants or the nursery before planting.',
      '“All plants will survive”, or “we guarantee 100%”. No word on replacements. Plants of unknown age or origin.', 'plants'),
    q('Who visits, how often, and what do I get to see?', 'Ask who will visit, how often and what report you get, because problems like termites, drought and theft are easiest to fix when found early. If you live far away, the visits and the report are all you will see.',
      'A set number of visits in a year, who makes them, and what you receive afterwards: dated notes, photos, a count of live plants. You can also visit the land whenever you like.',
      'Care is promised but visits are not counted, or reports never reach you. You are told the trees are “fine” with nothing to show.', 'visits'),
    q('What are the fees, and what is extra?', 'Ask whether the first number is the whole price. You should know the whole cost before any work starts, and what each rupee pays for.',
      'The full price in writing before work starts, with what is included and what you pay separately, such as transport, machines, workers, water, power and fencing. Any yearly fee is stated, and so is what happens if you stop paying it. Payments follow work done.',
      'A large payment in advance for work that happens years later. A fee that is a “registration” or a “membership”. Extras that appear only after you have signed.', 'fees'),
    q('How do I leave?', 'Ask how you can end the agreement, because you should be able to leave without losing the trees or being trapped.',
      'The agreement says how either side can end it, with what notice, what you owe for work already done, and what you keep. The agreement says your trees stay yours either way.',
      'No exit clause. Penalties for leaving that are larger than the work done. A promise of a refund that is not in the agreement.', 'exit'),
]

GLANCE = glance('hl-gl', '', [
    ('11', 'questions to ask any sandalwood company, with every answer in writing.', True),
    ('4', 'things to look for in any company before you sign.', True),
    ('2', 'kinds of arrangement: your own land, or a pooled scheme.', True)])
SHORT = ('<section class="short-ans wrap"><h2>The short answer</h2><p>Before you sign with any sandalwood planting company, ask 11 things and get every answer in writing. Take the list to the meeting. In any company, look for these four things:</p>'
         '<ul class="hl-cards hl-facts"><li class="hl-lift">You own the land and the trees, and the paper says so.</li><li class="hl-lift">No one promises a return or a buy-back. No one can know today what wood will sell for in 15 years or more.</li>'
         '<li class="hl-lift">Your money is not pooled with other people’s, and you are not sold “units” or “trees” on someone else’s land.</li><li class="hl-lift">The fee, the visits, the replacement of dead plants and the way out are all written down.</li></ul>'
         '<p>If you are checking whether an offer is a scam or a fraud, start with these four things.</p><p>A red flag is a reason to ask more, not proof that a company is dishonest.</p>'
         '<p><a class="link" href="#card">Jump to the card to print</a></p><p class="upd">Last checked 12 December 2026. Rules change. This is not legal advice: ask a lawyer before you sign.</p></section>')

SHARE = ('<p class="wrap ak-share">Send this page to someone who can read it with you. Your accountant (CA), your family or a friend will see what you may miss. '
         '<a class="link" href="https://wa.me/?text=https%3A%2F%2Froyalindiansandalwood.com%2Flearn%2Fguides%2Fwhat-to-ask-a-sandalwood-company%2F">Send on WhatsApp ' + ARW + '</a></p>')
INDEX = index((('owns', 'Who owns what'), ('flags', 'Red and green flags'), ('questions', 'The 11 questions'), ('card', 'The card to print'), ('rispl', 'How RISPL answers'), ('signed', 'Already signed?'), ('sources', 'Sources')))
DEFS = defs('Host plant')

# ---------------------------------------------------------------- who owns what: a toggle between two arrangements
OWN_ROWS = [('Land', 'You'), ('Trees', 'You (check your land papers and your State’s rules)'), ('Wood', 'You (the State’s rules decide how it is cut and sold)'), ('The contract', 'Yours alone, for your land only'),
            ('Your money', 'Pays for the work on your land'), ('If the company stops', 'The trees should still be yours')]
POOL_ROWS = [('Land', 'The company, or a group'), ('Trees', 'The company, or shared. You hold units or a share'), ('Wood', 'The company sells it, then pays you a share'),
             ('The contract', 'One scheme, many people'), ('Your money', 'Goes into one pot with other people’s'), ('If the company stops', 'You hold a paper, and may not be able to find your trees')]


def side(pid, cls, title, sub, rows, mark):
    items = ''.join(f'<li><span>{a}</span><b>{b}</b></li>' for a, b in rows)
    return f'<li id="{pid}" class="ak-side {cls}"><span class="pr">{prnt(mark)}</span><h3>{title}</h3><p>{sub}</p><ul>{items}</ul></li>'


DRAW_OWN = ('<figure class="dw hl-fig ak-fig ak-own" id="pooled-draw" data-see data-tabs aria-label="Who owns what"><div class="wrap">'
            '<div class="hl-tabs" hidden><button type="button" class="hl-btn" data-tab="own-yours" aria-pressed="true">Your land, your trees</button><button type="button" class="hl-btn" data-tab="own-pool" aria-pressed="false">A pooled scheme</button></div>'
            '<ul class="hl-panels ak-two">'
            + side('own-yours', 'ak-yours', 'Your land, your trees', 'The company plants and cares for a fee', OWN_ROWS, 'sprig')
            + side('own-pool', 'ak-pool', 'A pooled scheme', 'You buy “units” or “trees” on someone else’s land', POOL_ROWS, 'offer')
            + '</ul><p class="ak-note">Ownership depends on your State and your land papers. In Karnataka, sandalwood is presumed to be the State’s until the contrary is proved, and in Tamil Nadu and Kerala only the government buys the wood, as we read the rules in November 2026. Ask a lawyer.</p></div></figure>')
OWN_PART = wide('Who owns what', p('Two very different arrangements can both be called “sandalwood farming”.') + DRAW_OWN, 'owns')

# ---------------------------------------------------------------- red flag or green flag: tap cards
FLAGS = [('Ownership', 'The company owns the trees; you hold units', 'You own the land and the trees, and the paper says so'),
         ('Returns', 'A guaranteed income or a figure per acre', 'No guarantee, and a plain list of what can go wrong'),
         ('Buy-back', 'An assured buy-back at a fixed price', 'It says if it will buy, and by what legal route'),
         ('Money', 'Money pooled with others; registration claimed but not checkable', 'Your own contract; your money isn’t mixed with others’'),
         ('Permits', '“We handle everything”, with no one named', 'It says who applies, who pays, who is named'),
         ('Plants', '“All plants will survive”', 'Replacement of dead plants: how many, how long, who pays'),
         ('Fees', 'Big payment up front; extras appear later', 'Full price in writing before work; payments follow work'),
         ('Pressure', 'Sign today for a special price', 'A sample to take home, and time to ask a lawyer')]
FLAG_TAPS = taps(*[(f'flag-{k}', t, f'<span class="ak-r"><b>Red flag</b> <span>{r}</span></span>', f'<p class="ak-g"><b>Green flag</b> <span>{g}</span></p>') for k, (t, r, g) in enumerate(FLAGS)], cls='ak-flagcards')
FLAGS_PART = wide('Red flag or green flag', p('No single flag proves anything. Several red ones together mean stop and ask.') + FLAG_TAPS, 'flags')

# ---------------------------------------------------------------- the 11 questions: tap cards, in the order to ask them
ORDER = ['pooled', 'own', 'returns', 'buyback', 'fees', 'permits', 'plants', 'visits', 'stops', 'exit', 'writing']
Q_TAPS = taps(*[(k, QD[k][0], '', QD[k][1]) for k in ORDER], cls='hl-one ak-q')
Q_PART = wide('The 11 questions', p('Ask all 11, and get each answer in writing. Tap a question to see why it matters, what a good answer looks like and the red flag.') + Q_TAPS, 'questions')

# ---------------------------------------------------------------- the card to print, with a live count
CARD_ITEMS = ['Is my money mixed with other people’s? Do I get “units” or “trees”? If you say you are registered with SEBI (the market regulator), what is the number?',
              'Whose name are the land and the trees in? Is that written in the agreement?', 'Do you promise any return? (No one can know today what wood will sell for.)',
              'Do you promise to buy back my wood? By what legal route, at what price rule?', 'What is the full fee, and what is extra? When is each payment due?',
              'Who applies for permits, who pays, whose name is on them?', 'Where do the plants come from, and how old are they? Which host plant (the helper plant sandalwood grows with)?',
              'How many dead plants do you replace, for how long, and who pays?', 'Who visits, how often, and what report do I get?',
              'If the company stops, who owns the trees, and who looks after them? Do I get a record of where they are?', 'How do I leave? What do I owe, and what do I keep?',
              'Is every promise on paper, signed, with my copy before I pay? May I take a sample home?']
CARD_LI = ''.join(f'<li><input type="checkbox" id="akc{i}"><label for="akc{i}" class="ak-qt">{t}</label><span class="ak-ln" aria-hidden="true"></span></li>' for i, t in enumerate(CARD_ITEMS, 1))
CARD = ('<section class="ak-wide ak-card-wrap" id="card"><h2>A card to take to the meeting</h2><p>Print this page to get the card on one sheet, or keep it on your phone. Tick each box when you have the answer in writing, and on paper write the answer on the line. Take a photo of each written answer, with the date, so you have it on your phone.</p>'
        '<div class="ak-card"><div class="ak-card-h"><b>Questions for any sandalwood planting company</b><span>Company: ________________ &nbsp; Date: __________</span><span>Person we spoke to: ________________ &nbsp; Phone: ______________</span></div>'
        '<p class="hl-tickn" data-ticks-bar hidden><span>Tick each question when you have the answer in writing.</span><span><b data-ticks-n>0</b> / 12 <span>answered</span></span></p>'
        f'<ol data-ticks>{CARD_LI}</ol><p class="hl-ticked-done" data-ticks-done hidden>All 12 are answered in writing. Keep the card, and a photo of each answer.</p>'
        '<p class="ak-card-f"><b>Stop and ask a lawyer if:</b> you are sold units or trees on land you won’t own; a return or buy-back is guaranteed; no one is named for the permits; you are told to pay or sign today.</p>'
        '<p class="ak-card-s">RISPL, “What to ask a sandalwood company”. Not legal advice. Checked 12 December 2026.</p></div>'
        '<button class="btn" type="button" data-print hidden>Print this card</button></section>')

# ---------------------------------------------------------------- how RISPL answers
RISPL = [('Who owns the land and trees?', 'Your land is yours. The trees you plant on it are yours, and the wood too, but your State’s rules decide how it is cut and who can buy it. In Karnataka sandalwood is presumed to be the State’s until the contrary is proved, so check your land papers.'),
         ('What is in writing?', 'A signed agreement, or a quote you accept. You can ask us for a sample.'),
         ('If RISPL stops?', 'The trees are on your land, so they should stay yours. Our website doesn’t say who would look after them or keep your records, so ask us.'),
         ('Returns?', 'We don’t guarantee returns.'),
         ('Buy-back?', 'We don’t buy back wood or seed. Who can buy your wood depends on your State’s rules.'),
         ('Pooled?', 'Ask us to show you, in your agreement, that your land, trees and money are not pooled with anyone else’s, and how each plant is paid for.'),
         ('Permits?', 'We don’t handle government permits. Our website doesn’t say who applies in your State or who pays, so ask us what you would need to do.'),
         ('Fees?', 'We tell you the fee before any work starts. Ask for the whole price in writing. Our website doesn’t say when each payment is due. Sandalwood Planting is ₹1.3 lakh an acre (Gold) or ₹1.8 lakh an acre (Premium), from 5 acres. With Gold, transport, machines, workers and our trainer’s travel, food and stay are extra. With both plans, land, water, power and fencing are yours. Plantation Care is a yearly fee we quote after learning about your trees. Our website doesn’t say what happens if you stop it, so ask us.'),
         ('Plants, replacement, visits, leaving?', 'Our website doesn’t yet set out where the plants are raised or how old they are, how many dead plants we replace, how often we visit, what happens if care stops, or how you end an agreement. Plantation Care says our team keeps a record of how your trees are growing. Ask us for all of these in writing, as you would ask anyone.')]
RISPL_LI = ''.join(f'<li><b>{a}</b><span>{b}</span></li>' for a, b in RISPL)
RISPL_PART = part('How does RISPL answer these questions?', p('Hold us to the same list. This is what our website says today, and nothing more. Where it is silent, or where we ask you to check, we say so.')
                  + f'<ul class="ak-rispl">{RISPL_LI}</ul>' + p('Two of our answers fall short of the green flags above. Our yearly care fee is quoted after we see your trees, not stated up front, and our website doesn’t say that payments follow work. Ask us for both in writing.') + p('<a href="/about/ownership-and-fees/">Who owns what, and what you pay for</a> and <a href="/services/sandalwood-planting/">Sandalwood Planting</a> have the details.'), 'rispl')

SOURCES = [
    ('SEBI public notice on collective investment schemes (filed under October 2002 on SEBI’s site)', 'Says schemes issuing “Agro Bonds, Plantation Bonds etc.” are treated as collective investment schemes. Of 642 entities that sent information, 605 were told to wind up and repay investors by May 2000. Read on 12 December 2026.', 'https://www.sebi.gov.in/media/public-notices/oct-2002/collective-investment-schemes-public-notice_16622.html'),
    ('SEBI Act, 1992, sections 11AA and 12(1B), as SEBI’s own documents describe them', 'A scheme of this kind needs SEBI registration to run. We read SEBI’s notices, not the statute text itself, so a lawyer should confirm the wording. A Bill to replace the SEBI Act was before Parliament in 2026, so the section numbers may change.', 'https://www.sebi.gov.in/cis/notice2.html'),
    ('A SEBI Special Court judgment of 6 May 2025 on a plantation scheme with teak and sandalwood, as a law blog reported it', 'It concerned money raised without registration. We did not read the judgment. Judgments can be appealed.', ''),
    ('RISPL, Ownership and fees, and Sandalwood Planting pages', 'What we say about ownership, promises, permits, pooling and fees. Read on 12 December 2026.', '/about/ownership-and-fees/'),
]
SOURCE_PART = part('Sources', src_details('All 4 sources, with what each one says', ''.join(src(*s) for s in SOURCES))
                   + p('Also: our own reading of the State rules in November 2026, in <a href="' + G + 'is-sandalwood-farming-legal-in-india/">Is sandalwood farming legal in India?</a>, and the survival and plant-source notes in <a href="' + G + 'why-young-sandalwood-plants-die/">Why young sandalwood plants die</a>. '
                     'We found no SEBI order about a sandalwood-only company. This page is general information, not legal advice.'), 'sources')

SIGNED = part('Already signed?', p('Ask the company for your own copy of the agreement if you do not have one. Read what it says about fees, who owns the trees, how to leave, and what happens if the company stops.')
              + p('Take the card above and ask the company to answer in writing. If you were sold units or trees on land you will not own, or were promised a return or a buy-back, ask a lawyer to read your papers. Ask the lawyer about any payments still due before you decide to pay or to stop: what stopping means depends on what you signed. A lawyer can also tell you whether, and where, to complain. Keep every receipt, message and paper. We are not lawyers and cannot tell you your rights under an agreement you have signed.') + p('You do not need to contact us for any of this.'), 'signed')
PARTS = [OWN_PART, FLAGS_PART, Q_PART, CARD, RISPL_PART,
        part('Where this leaves you', p('A good company is happy to put its answers on paper. If any answer is vague, or comes with pressure, wait: do not sign or pay yet, and ask for the answer in writing. Before you sign, you can ask us the same 11 questions.') + p('Any lawyer you trust can read an agreement. For a pooled scheme, ask for one who knows securities law.')
            + p(f'<a class="link" href="/services/expert-advice/">Talk to an expert {ARW}</a>'), 'close'), SIGNED, SOURCE_PART, DEFS]

AFTER = ('Ask us all eleven', 'Talk to an expert', '/services/expert-advice/', 'advise')
ARGS = ('what-to-ask-a-sandalwood-company', 'What to ask a sandalwood company', 'What to ask a sandalwood company before you sign, and the red flags',
        'Planting sandalwood on your land means trusting someone for 15 years or more. Here are 11 questions to ask any company, why each matters, what a good answer looks like, and the red flags.',
        GLANCE + SHORT + SHARE + INDEX, PARTS, AFTER, 'What to Ask a Sandalwood Company: 11 Questions, Red Flags | RISPL',
        'Worried a sandalwood plantation offer is a scam? 11 questions on ownership, returns, buy-back, pooled schemes, permits and fees, plus a card to print.', 'long crore-g ask-g hl-g')

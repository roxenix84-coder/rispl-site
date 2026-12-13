"""Learn page /learn/is-sandalwood-farming-worth-it/ (renamed 12 Dec 2026 from /learn/is-sandalwood-a-good-investment/, which is now a pointer; make it a 301 in Next.js): is sandalwood farming worth it, before you plant. Copy: v3/learn-build/06-is-it-worth-it/copy-en.md.
No figure for return, income, profit, yield value or price times yield, and no "investment" framing (research-compliance drafts/11, option A, and 04: SEBI collective-investment-scheme risk).
Held from going live until a lawyer reads it and a scientist checks its figures: see HOLD_PAGES in build.py.
"""
from guide_crore import OUT, p, part, ul
from kit import next_step, prnt, talk, trail
from vg import answer_path, axis_row, cards, defs, glance, index, pop_row, ruler, src_details, wide

G = '/learn/guides/'
HUB = ('Learn', '/learn/')
PAGE_URL = '/learn/is-sandalwood-farming-worth-it/'
OLD_PATH = '/learn/is-sandalwood-a-good-investment/'
TITLE = 'Is Sandalwood Farming Worth It? What to Weigh First | RISPL'
DESC = 'Is sandalwood farming profitable? Nobody can honestly promise it, and we give no figure. What has to go right, what it ties up, who it may suit.'
H1 = 'Is sandalwood farming worth it? What to weigh before you plant'
LEAD = ('It’s slow and uncertain. Nobody can promise what your trees will earn, and we don’t. This page sets out what has to go right, what it ties up, '
        'who it may suit and the questions to answer before you decide.')


def lk(label, url, out=False):
    arrow = f' {OUT}' if out else ''
    return f'<a class="link" href="{url}">{label}{arrow}</a>'


# ------------------------------------------------------------ drawing 1: a chain of five things that must all go right
CHAIN = [  # (picture, link in the chain, what must go right, the risk note with its source)
    ('sprig', 'The plants live', 'Most of the plants you plant have to stay alive for years.',
     'We found no count of survival to harvest on any Indian farm. A Karnataka survey found 82% alive at about 7 years, counting theft as well as death, on farms picked by word of mouth (Soundarya, 2023). Watered research plots in Western Australia: 21% to 90% alive at 14 to 15 years, by clone, site and host (McComb and others, 2009).'),
    ('elephant', 'The trees form heartwood', 'Enough of the trees have to form scented heartwood (the dark core of the trunk, the part that is sold) by the time you cut.',
     'In one research collection at Hoskote, 15 of 111 trees (about 14%) had no heartwood at about 20 years (Arun Kumar and others, 2011). Other studies found 2.5% to 25% with none at 12 to 14 years, and the share on any one farm is not known. Twenty trees chosen by researchers at Jhansi all had heartwood at 15 years, but they were chosen, so that is not a rate (Sridhar and others, 2026). Coring and scanning are used to look for heartwood in a standing tree, but we found no study showing either is reliable.'),
    ('offer', 'You may cut, move and sell', 'The rules of your State have to let you cut, move and sell the wood, and a buyer has to be there.',
     'In every State whose rules we could read, cutting, moving and selling need permission or a pass, or are done by the forest department itself. In Tamil Nadu, as we read the Act, only the government may buy. Karnataka’s rules were amended in 2022, 2023 and 2024, and other States may follow.'),
    ('planter', 'The trees are not stolen', 'The trees have to stay yours until the day you cut them.',
     'In a survey of 200 Karnataka growers, 183 named theft as their biggest worry, and 8% had had trees stolen, on trees averaging about 7 years old (Soundarya, 2023). For older trees we found no survey, only reports: two Gujarat growers lost 13% and 16% of their 700 trees each, from about age 10, despite protection (IWST, 2021), and a review quoted in Soundarya’s thesis (2023) says up to 30% (Mishra and others, 2018). No measure stops theft completely.'),
    ('sun', 'The years pass', 'You can wait, and keep the plot in good order, for 15 years or more.',
     'Advice on when to cut ranges from 15 years to 25 to 30 years, and no study has measured the same trees at two ages (see the time bar below).'),
]


AXIS = 30
BARS = [  # (label, from, to, shown, kind)
    ('Heartwood first seen', 4, 13, 'Reports range from about 4 to 13 years', 'src'),
    ('Advice on when to cut', 15, 30, '15 to 30 years or more', 'src'),
    ('Example: you, if you plant at 40', 0, 30, 'Age 40, then 55 at year 15, 60 at year 20, 70 at year 30', 'you'),
    ('Example: you, if you plant at 60', 0, 30, 'Age 60, then 75 at year 15, 80 at year 20, 90 at year 30', 'you'),
]
TICKS = (0, 5, 10, 15, 20, 25, 30)



PATH = [  # (question, if the answer is no)
    ('Is the land yours to use for the next 20 years or more?', 'Hold off. Sort out the title or the lease first.'),
    ('Can you leave the money and the plot alone for 15 years or more, without needing anything from the trees?', 'It may not suit you. Trees can’t be hurried.'),
    ('Will someone you trust water, weed, fence and watch the plants every week in the early years?', 'Plan who will, or talk first to someone with nothing to sell you.'),
    ('Could you live with it if few trees form heartwood, or some are stolen?', 'Don’t plant on money you can’t spare.'),
    ('Have you read your State’s rules on cutting, moving and selling, and asked a lawyer?', 'Do that first. The rules decide what you can do with the wood.'),
]
END = 'Five yeses are not a recommendation. Whether it suits you depends on things this page cannot see. The next step is the questions further down.'



SOURCES = [
    ('Soundarya, PhD thesis, University of Agricultural Sciences, Dharwad, 2023', 'A survey of 200 Karnataka growers: theft named as the biggest worry by 183, trees stolen on 8% of farms, and 82% of plants alive at about 7 years. Farms picked by word of mouth; the survival count includes theft.', ''),
    ('Arun Kumar and others, Current Science 100(6), 2011', 'A research collection at Hoskote, Karnataka: 15 of 111 trees at about 20 years had no heartwood. Read as a single collection, not as a rate for farms.', ''),
    ('Sridhar and others, Plant Science Today, 2026', '20 trees chosen by the researchers at 15 years in one watered plantation at Jhansi; all had some heartwood. Chosen trees, so not a rate.', ''),
    ('Mishra and others, 2018, as quoted in Soundarya (2023); IWST, “Wood is Good”, 2021, page 26', 'Theft from about age 10: a review quoted in Soundarya’s thesis says up to 30%; two Gujarat growers lost 90 and 110 of 700 trees each from 2017 to 2020 despite protection. Reports and single cases, not a survey. We have not read Mishra and others ourselves.', ''),
    ('McComb and others, Journal of the Royal Society of Western Australia, 2009', 'Survival at 14 to 15 years in watered research plots ranged from 21% to 90% by clone, site and host. The low end was one poorly formed clone.', ''),
    ('IWST, “Wood is Good”, July to September 2021, and the IWST “Sandalwood Trade” page, undated', 'Advice on when to harvest, and the range of 15 to 30 years or more. Opinion of experts, with no measurement of the same trees at two ages.', 'https://iwst.icfre.gov.in/database/SIS/trade.html'),
    ('A review of why plantation schemes sold to private buyers failed: Australian blue-gum schemes (2006), Indian teak schemes (2000) and Indian plantation companies (2002)', 'Three sources name the same mechanisms: the seller holds the information, there is no independent trustee or valuation, commissions are paid, promised yields are far above research yields, land title is unclear, and short-term money funds a 20-year crop. We read it through the project’s literature note, not the three originals. None covers an Indian sandalwood scheme.', ''),
    ('Our guide on the law', 'The State rules on cutting, moving and selling, last checked November 2026. Our own reading, not legal advice.', G + 'is-sandalwood-farming-legal-in-india/'),
]


def src(n, what, url):
    name = f'<a class="link" href="{url}">{n} {OUT}</a>' if url else f'<b>{n}</b>'
    return f'<li>{name}<span>{what}</span></li>'


QUESTIONS = [
    'Is the land mine, with clear title, for the next 20 years or more? Who gets it, and the trees, if I can’t see them through?',
    'Can I leave it alone for 15 years or more without needing money from the trees?',
    'Who will water, weed, fence and watch the plants every week in the early years?',
    'What can I cut, move and sell in my State, and who may buy?',
    'What will it cost, line by line, before any wood is sold?',
    'What do past prices show, and why does every number differ?',
    'What if few of my trees form heartwood?',
    'What if trees are stolen, and what can I do about it?',
    'If a company is involved (this includes us): who owns the trees, what does the fee cover, and is anyone promising a result? Is my money pooled with other people’s? Ask a lawyer whether the arrangement needs registration with SEBI, the securities regulator. Our answers on ownership and fees are on the <a class="link" href="/about/ownership-and-fees/">ownership and fees page</a>.',
    'Have I shown this to my family, and to a chartered accountant and a lawyer?',
]

# ------------------------------------------------------------ chain of five links: a step-through, one link open at a time
def chain_item(k, n, w, r):
    return (f'<li class="hl-lift"><div class="wt-lk"><span class="wt-pic" aria-hidden="true">{prnt(k)}</span><div><b>{n}</b><span class="wt-need">{w}</span>'
            f'<span class="wt-rw"><span class="wt-risk">{r}</span></span></div></div></li>')


CHAIN_FIG = ('<figure class="dw hl-fig hl-flowfig wt-links" data-see data-steps aria-labelledby="wtc-cap"><div class="wrap">'
             '<p class="hl-cap" id="wtc-cap"><b>Five things that must all go right</b><span>Each link has its own risk, with its source</span></p>'
             '<div class="hl-ctl" hidden><button type="button" class="hl-btn" data-prev>Previous step</button><output class="hl-count">1 / 5</output><button type="button" class="hl-btn" data-next>Next step</button></div>'
             '<ol class="hl-flow">' + ''.join(chain_item(*c) for c in CHAIN) + '</ol></div></figure>')

# ------------------------------------------------------------ the years, against a person's own life (no money)
TIME_POPS = {
    'src0': 'The often-quoted 10 to 13 years comes from one 1990 paper with no sample.',
    'src1': 'This is advice from experts, not a measurement: no study has followed the same trees at two ages.',
    'you0': 'An example to set the years against a life, not data.', 'you1': 'An example to set the years against a life, not data.'}


def time_row(i, n, a, b, s, k):
    bar = f'<i style="left:{a / AXIS * 100:.1f}%;width:{(b - a) / AXIS * 100:.1f}%"></i>'
    pid = f'{"src" if k == "src" else "you"}{i % 2}'
    return pop_row(i, f'wtp{i}', n, bar, '', f'<span>{TIME_POPS[pid]}</span>', cls=f'wt-{k}', small=s)


TIME_FIG = ('<figure class="dw hl-fig hl-range wt-time" data-see data-pops aria-labelledby="wtt-cap"><div class="wrap">'
            '<p class="hl-cap" id="wtt-cap"><b>15 years or more, set against a life</b><span>Years from planting. The first two bars are what sources say; the last two are examples, not data</span></p>'
            '<p class="hl-hint" data-pops-hint hidden>Tap a bar to read more.</p>'
            '<ol class="hl-rows" style="--g:16.666%">' + axis_row(TICKS, AXIS) + ''.join(time_row(i, *r) for i, r in enumerate(BARS)) + '</ol>'
            '<p class="hl-key"><span><i class="hl-k wt-k"></i>What sources say</span><span><i class="hl-k wt-k wt-you"></i>An example: you</span></p></div></figure>')

# ------------------------------------------------------------ does it suit you? five questions, one at a time, no verdict
PATH_FIG = answer_path('Does it suit you? Five questions', 'Answer in order. Any “no” is worth stopping at', PATH, END, ('Yes', 'No', 'Back', 'Start again'))

GLANCE = glance('hl-gl', ruler([('Heartwood first seen', 4 / 30 * 100, 9 / 30 * 100, 'hl-rc'), ('Advice on when to cut', 15 / 30 * 100, 15 / 30 * 100, 'hl-ra')],
                               'Years from planting', [(0, '0'), (10, '10'), (20, '20'), (30, '30')], 30, grid=33.33), [
    ('5', 'things must all go right, one after the other, like links in a chain.', True),
    ('15+', 'years: how long your land, your money and your attention are tied up.', False),
    ('0', 'figures from us for what trees may earn. Nobody can promise it.', False)])

SHORT = ('<section class="short-ans wrap" id="short-answer"><h2>Is sandalwood farming profitable or worth it? The short answer</h2>'
         '<p>This page does not tell you whether to plant. It helps you decide.</p><p>Whether sandalwood farming is profitable or worth it depends on things nobody can promise, so we give no figure for what trees may earn. In short:</p>'
         '<ul class="hl-cards hl-facts">'
         '<li class="hl-lift">Five things must all go right: the plants live, enough trees form heartwood, the rules let you cut and sell, the trees aren’t stolen, and you can wait.</li>'
         '<li class="hl-lift">It ties up your land, your money and your attention for 15 years or more.</li>'
         '<li class="hl-lift">It may suit a landowner who can wait, can watch the land, and could cope if it turned out badly. It may not suit someone who needs money soon.</li>'
         '<li class="hl-lift">Quoted a figure of crores per acre? We give none. Here is what such figures rest on: ' + lk('what the “crore per acre” figures are based on', G + 'crore-per-acre-sandalwood/') + '</li>'
         '<li class="hl-lift">Heard other things about sandalwood? ' + lk('Sandalwood myths: what’s true and what isn’t', G + 'sandalwood-myths/') + '</li>'
         '<li class="hl-lift">Ask early who holds the title, who will look after the trees if you can’t, and who gets the land after you.</li>'
         '<li class="hl-lift">Read the five questions below before you decide.</li></ul>'
         '<p>We are RISPL. We sell planting and care, so you should know where we stand. RISPL was founded in April 2023, so none of the trees we planted is old enough to cut.</p>'
         '<p class="upd">Figures and sources last checked 12 December 2026. State rules last checked November 2026. Prices, science and rules change.</p></section>')
INDEX = index((('right', 'What must go right'), ('ties', 'What it ties up'), ('years', 'How long'), ('suits', 'Does it suit you'), ('first', 'First steps'), ('ask', 'Questions to answer'), ('gaps', 'Not confirmed'), ('sources', 'Sources')))
DRAWING = GLANCE + SHORT + CHAIN_FIG + INDEX
DEFS = defs('Heartwood')


def tick_list(*items, total):
    return ('<div class="hl-tickset"><p class="hl-tickn" data-ticks-bar hidden><span>Tick each question when you have answered it in writing.</span><span><b data-ticks-n>0</b> / ' + str(total) + ' <span>answered</span></span></p>'
            '<ul class="hl-ticks" data-ticks>' + ''.join(f'<li>{i}</li>' for i in items) + '</ul>'
            '<p class="hl-ticked-done" data-ticks-done hidden>All ten are answered in writing. Now show them to your family, a chartered accountant and a lawyer.</p></div>')


PARTS = [
    part('What has to go right for sandalwood farming to work out?', p('Five things must all go right for sandalwood farming to work out: the plants live, enough trees form heartwood, the rules let you cut and sell, the trees are not stolen, and you can wait. They sit one after the other like links in a chain, so one weak link is enough. The picture above gives each link its risk and its source. The one that most needs words is the law:')
         + cards('<b>Legal cutting and sale.</b> In the four States where we could find a clear rule (Karnataka, Maharashtra, Tamil Nadu and Kerala) we found no permission rule for planting, with some exceptions. Cutting, moving and selling are where the rules bite, and who may buy depends on the State. See ' + lk('is sandalwood farming legal in India', G + 'is-sandalwood-farming-legal-in-india/') + '.')
         + p('We can’t give a chance for each link, because no source measures them on Indian farms. A number that claims to is a guess.'), 'right'),
    part('What does sandalwood farming tie up?', p('Sandalwood farming ties up four things for 15 years or more: your land, your money, your time and attention, and your other choices.')
         + cards('<b>Land.</b> The plot is committed to a single tree crop for 15 years or more. It can’t easily be used for something else, sold with ease or split between heirs without taking the trees into account.',
                 '<b>Money.</b> Costs come first and come for years: plants, host plants, water, fencing, watching the plot. Sales, if any, come at the end. We give no cost here; the line-by-line guide has the sourced lines: ' + lk('what one acre costs', G + 'sandalwood-farming-cost-per-acre/') + '.',
                 '<b>Time and attention.</b> The early years need regular visits. Later years need someone watching for theft. If you live far away, ask who that will be.',
                 '<b>Choices.</b> Money tied up in trees can’t be used for something else while you wait. Ask what else you would have done with the land and the money.')
         + p('Weighing it against arecanut, coconut or another crop? Put the same questions to each: when does the first money come, how many years of cost come before it, and who buys it under what rules. We give no figure for any crop.')
         + p('Nothing on this page says what you would get back for it. Past prices are not a forecast, and no price is a promise. For what past sales have been, with the dates and what each number measures, see ' + lk('what sandalwood sells for', '/learn/sandalwood-price/') + ' and ' + lk('what the “crore per acre” figures are based on', G + 'crore-per-acre-sandalwood/') + '.'), 'ties'),
    wide('How long is 15 years or more?', p('15 years or more is a long part of one person’s life. The bars below set the years that sources give against a person planting at 40 or at 60. The two lower bars are examples, not data.')
         + TIME_FIG
         + p('Add 15 and 30 to your own age. Then ask who will look after the trees at that age, and who gets the land after you.')
         + p('Reports of when heartwood starts range from about 4 to 13 years. The often-quoted 10 to 13 comes from one 1990 paper with no sample. Advice on when to cut runs from 15 years to 25 to 30 years, and it is opinion: no study has followed the same trees at two ages. See ' + lk('How long does sandalwood take to grow, year by year?', G + 'how-long-sandalwood-takes/') + '.'), 'years'),
    part('Who may sandalwood farming suit, and who may it not?', p('It may suit a landowner who can wait, can watch the land and could cope if it turned out badly, and it may not suit someone who needs money soon. This is general information, not advice on your case.') + '<div class="wt-suit"><div><h3>It may suit you if</h3>'
         + ul('You own land and don’t need it for other crops', 'You can wait 15 years or more', 'You’re planting for the long term', 'You can have someone watch the plot every week', 'You could cope if it turned out badly')
         + '</div><div><h3>It may not suit you if</h3>'
         + ul('You need income soon', 'You can’t keep an eye on the land', 'You want a certain outcome', 'You would need to borrow to do it', 'You are counting on a figure someone quoted you')
         + '</div></div>' + p('These lists are our reading, not a test. Some landowners may find it suits them and others will not. We can’t tell you which you are.') + PATH_FIG, 'suits'),
    part('What should I do first?', p('Before anything else, read your State’s rules, ask the forest department, and talk to someone who has no sandalwood to sell you.')
         + ul(lk('Read the legal guide for your State', G + 'is-sandalwood-farming-legal-in-india/') + '.', 'Ask your nearest forest department office what they need for cutting, moving and selling.', 'If a company is involved, ask a lawyer and a chartered accountant to read the arrangement.', 'Visit someone who planted sandalwood on their own land 10 years ago or more, and ask what they would do differently.')
         , 'first'),
    part('What should I answer before I decide?', p('Before you decide, answer these ten questions in writing and show them to your family, a chartered accountant and a lawyer. If you can’t answer one, that is worth knowing before you plant, not after.')
         + tick_list(*QUESTIONS, total=10)
         + p('Plantation schemes sold to private buyers have failed in the same ways before, in Australia and in India: the seller held the information, commissions were paid, promised yields ran far above research yields, and the land title was unclear. None of the studies we read covers an Indian sandalwood scheme, so we don’t know how often it happens here.')
         + p('Questions 3 to 6, 8 and 9 each have a guide: ' + lk('why young plants die', G + 'why-young-sandalwood-plants-die/') + ', ' + lk('is it legal', G + 'is-sandalwood-farming-legal-in-india/') + ', ' + lk('what one acre costs', G + 'sandalwood-farming-cost-per-acre/') + ', ' + lk('what sandalwood sells for', '/learn/sandalwood-price/') + ', ' + lk('how to protect sandalwood from theft', G + 'protect-sandalwood-from-theft/') + ' and ' + lk('what to ask a sandalwood company', G + 'what-to-ask-a-sandalwood-company/') + '.'), 'ask'),
    part('What couldn’t we confirm?', p('These gaps are real, so we leave them open:')
         + cards('Any measured chance that a plant on an Indian farm lives to harvest.', 'How many trees on an Indian farm will form heartwood, and how much. The counts we have are from research collections and chosen trees.', 'A theft count from a survey of trees older than about 7 years. We have only single cases and a quoted review.', 'What the rules will be in 15 years. Karnataka’s rules were amended in 2022, 2023 and 2024, and other States may follow.', 'How often plantation schemes fail in India, and whether sandalwood ones do.', 'Whether an arrangement with any company would need SEBI registration. That is for a securities lawyer.'), 'gaps'),
    part('Sources', src_details('All 8 sources, with what each one says', ''.join(src(*s) for s in SOURCES)) + p('Read between 17 November and 12 December 2026. Most are single studies, summaries or opinion, and we say so beside each.'), 'sources'),
    DEFS,
]
VOW = '<section class="wt-vow wrap"><p class="big say">We don’t promise returns, set a price or buy back your wood. We charge for our work, and the trees on your land are yours, subject to your land title and your State’s rules.</p><p>Don’t decide on this page alone. Show it to your family, an accountant and a lawyer first.</p><p>If you then want to talk to us, the form is at the foot of the page.</p></section>'

AFTER = ('Share it with your family or CA', 'Ownership and fees', '/about/ownership-and-fees/', 'planter')


def main():
    return f'''<main id="main" class="guide long crore-g worth-g hl-g">
  <section class="gd-top"><div class="wrap">{trail('Is it worth it?', HUB)}<h1>{H1}</h1><p class="lead">{LEAD}</p></div></section>
  {DRAWING}
  <div class="gd wrap">{''.join(PARTS)}</div>
  {VOW}
  {next_step(*AFTER, 'dark')}
  {talk()}
</main>'''


def pointer():
    """The old address, kept as a short page that points to the new one."""
    return f'''<main id="main" class="guide long worth-g">
  <section class="gd-top"><div class="wrap">{trail('Is it worth it?', HUB)}<h1>This page has moved</h1><p class="lead">The answer to “Is sandalwood farming worth it?” now has its own address.</p><p><a class="btn" href="{PAGE_URL}">Go to the new page</a></p></div></section>
  {talk()}
</main>'''

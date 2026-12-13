"""Learn guide /learn/guides/crore-per-acre-sandalwood/ as a visual guide. Copy: v3/learn-build/01-crore-figures/copy-en.md.
Held from going live until RISPL's scientists check its figures: see HOLD_PAGES in build.py. No tool, no sum, no value: the three numbers are cards with what the evidence says.
Lives in its own module because vg.defs() needs learn_glossary, which imports guide_crore."""
from guide_crore import ARW, G, OUT, SOURCES, p, part, src, ul
from vg import cards, defs, glance, index, src_details, taps, wide

# The top of the page: at a glance, the short answer as cards, the section index. No tool, no sum, no value.
GLANCE = glance('hl-gl', '', [
    ('3', 'numbers are multiplied in every “crore per acre” figure: trees, heartwood and price.', True),
    ('1', 'measured average of heartwood per tree that we found: 5.8 kg at 16 years, from watered trees in Western Australia.', True),
    ('0', 'crore-per-acre figures we can confirm. We don’t think anyone can reliably today.', False)])
SHORT = ('<section class="short-ans wrap"><h2>The short answer</h2><p>We can’t confirm any crore-per-acre figure, and we don’t think anyone can reliably today. Each one rests on three numbers, and the evidence for each is limited:</p>'
         '<ul class="hl-cards hl-facts">'
         '<li class="hl-lift">Trees per acre: plans run from about 160 to 450 an acre. Ask whether the count includes host plants.</li>'
         '<li class="hl-lift">Heartwood per tree: the one measured average we found is 5.8 kg at 16 years, from watered trees in Western Australia. 15 kg a tree at 15 years appears in an Indian economics model as an assumption.</li>'
         '<li class="hl-lift">Price per kilogram: past prices differ with grade, State, year and tax. Nobody knows today what wood will sell for in 15 years or more.</li></ul>'
         '<p><a class="link" href="#ask">Jump to the questions to ask</a></p><p class="upd">Last checked 12 December 2026. Prices and rules change.</p></section>')
INDEX = index((('made', 'How a figure is made'), ('numbers', 'The three numbers'), ('leaves-out', 'What it leaves out'), ('ask', 'Questions to ask'), ('close', 'Where this leaves you'), ('sources', 'Sources')))
DRAWING = GLANCE + SHORT + INDEX
DEFS = defs('Heartwood', 'Host plant')

def sub(t):
    return f'<p class="hl-sub"><b>{t}</b></p>'


def tick_list(*items, total):
    """Tick each question as you get an answer. The count and the closing line are in the page's words, hidden until script runs."""
    return ('<div class="hl-tickset"><p class="hl-tickn" data-ticks-bar hidden><span>Tick each question as you get an answer.</span><span><b data-ticks-n>0</b> / ' + str(total) + ' <span>answered</span></span></p>'
            '<ul class="hl-ticks" data-ticks>' + ''.join(f'<li>{i}</li>' for i in items) + '</ul>'
            '<p class="hl-ticked-done" data-ticks-done hidden>All seven are answered. Check that each answer is written down, with its source.</p></div>')


TREES = (sub('How many trees go on an acre?') + p('Plans differ, so there is no single number. The one Indian economics model we read used 400 trees a hectare, about 160 an acre. Press and farm reports give 300, 350 or 410 an acre, and an IWST magazine table of plans (2021) runs from 162 to 450. Part of the difference is host plants: sandalwood feeds partly from the roots of other plants, and they need room too.')
         + p('So the count runs from about 160 to 450 an acre, depending on the plan. Ask whether the figure counts only sandalwood trees.')
         + sub('How many trees live to harvest?') + p('We found no count of survival to harvest on Indian farms. What we found differs a lot:')
         + ul('The one Indian economics model we read assumed only 10% lost over 15 years, without saying why.', 'In watered research plots in Australia, 21% to 90% were alive at 14 to 15 years.', 'A survey of Karnataka farms, picked by word of mouth, found 82% of trees alive on average at about 7 years. That is survival so far, not to harvest.', 'One named farm reported 650 of 1,000 alive at about 15 years.')
         + p('Plants die from missing hosts, water, pests, disease and theft. The sum should start from trees that live, not trees planted.'))
HEART = (sub('How much heartwood does one tree hold?') + p('This is the least certain input. Very few trees have been cut and their heartwood measured:')
         + ul('Western Australia, 32 watered trees at 16 years: 5.8 kg of dried heartwood on average, estimated from cut sections, from none to 30 kg. Nine trees held 1 kg or less. This is the one measured average we found.', 'Jhansi, India, 20 trees chosen by the researchers, at 15 years, in one watered plantation: 5 to 30 kg each. No average was given.', 'Hoskote, Karnataka, a research collection at about 20 years: 15 of 111 trees, about 1 in 7, had no heartwood. These were selected survivors on one site.')
         + p('A figure of 15 kg a tree at 15 years appears in an Indian review and in an economics model. The model’s authors give it as an assumption and cite another paper, which we could not read. Later estimates are lower: 10 kg in a 2023 thesis model, and 7 kg “in the ideal case” in an IWST brochure, as a magazine reported it.')
         + sub('How many years until harvest?') + p('Nobody can say for sure. Experts disagree, and we found no study that weighed the same trees at two ages.')
         + ul('When heartwood starts: The long-quoted figure, 10 to 13 years, goes back to one 1990 paper with no sample. A 2011 paper calls it speculated. Measurements on Karnataka farms have found some heartwood earlier. Having heartwood isn’t the same as having enough to sell.', 'When to harvest: one cost model chose 15 years. Others say 20 to 30.')
         + p(f'Ask which age the figure assumes, and for how long you would hold the land, guard the trees and wait. <a href="{G}how-long-sandalwood-takes/">How long does sandalwood take to grow, year by year?</a> goes through the range.'))
PRICE = (sub('What price per kilogram?') + p('Past prices per kilogram differ with grade, State, year and tax, from about ₹7,000 to ₹22,823 in the sources we read. The top figure is one growers’ association’s quote for Tamil Nadu, with no method given. Every one is dated and explained on <a href="/learn/sandalwood-price/">sandalwood price per kg: what each number measures</a>. None is a forecast, and none is what an owner would receive.'))
NUMBERS = taps(('n-trees', 'Trees per acre', 'Plans differ, and not every tree lives', TREES), ('n-heart', 'Heartwood per tree', 'Trees vary, and some have none', HEART),
               ('n-price', 'Price per kilogram', 'Grade, State, year and tax all change it', PRICE), cls='hl-one')

PARTS = [
    wide('How is a crore-per-acre figure made?', p('It is three numbers multiplied: trees per acre, kilograms of heartwood per tree, and price per kilogram. Heartwood is the dark, scented core of the tree. It is the part that is sold.')
         + p('Because the three are multiplied, a small change in any one moves the answer a lot. Double one input and the answer doubles. So the useful question isn’t “is the answer right?” It’s “where did each input come from?”')
         + p('This guide takes the inputs one at a time. It doesn’t give a figure of its own.')
         + p('Is a crore-per-acre figure the profit? No. It is a sales total: trees, times kilograms, times price. It comes before any cost, tax or wait, and before the State rules decide who can sell. <a href="#leaves-out">What the sum leaves out</a>'), 'made'),
    wide('What does the evidence say about each of the three numbers?', p('Each of the three numbers rests on limited evidence. Tap a card to see what it says.') + NUMBERS, 'numbers'),
    part('What does the sum leave out?', sid='leaves-out', body=cards('<b>Costs.</b> Fifteen years or more of planting, water, care and guarding cost money long before any wood is sold. <a href="/learn/guides/sandalwood-farming-cost-per-acre/">What one acre costs, line by line</a>', '<b>The wait.</b> Money spent now comes back, if it does, many years later.',
         '<b>State rules.</b> As we read them in November 2026: in Karnataka you need permission to cut, a pass to move the wood and permission to sell. In Tamil Nadu the forest department cuts the trees, only the government can buy the wood, and owners receive 80% of the depot’s average sale price. In Kerala the forest department cuts and sells the wood, and the rules changed in 2025 and 2026; we’re still checking the official versions. Where the forest department cuts, you don’t choose the year. Please check with a lawyer. <a href="/learn/guides/is-sandalwood-farming-legal-in-india/">Is sandalwood farming legal in India?</a>',
         '<b>Theft.</b> In one survey of 200 Karnataka growers, 183 ranked theft as their biggest worry. In the same survey, 8% had actually had trees stolen, mostly young trees, at about 7 years. We found no theft count for older trees. The Hoskote research collection was lost to thieves in 2003 and 2004.')),
    part('What to ask anyone who shows you a crore-per-acre figure', sid='ask', body=tick_list('How many trees, and how many of them are sandalwood, not hosts?', 'How many do you expect to live, and why?', 'How many kilograms of heartwood per tree, and who weighed it?', 'At what age, and who pays for the years until then?', 'What price per kilogram, for which grade, in which year, after which tax?', 'What is left after costs, and what do my State’s rules let me sell?', 'Will you write all of this down, with sources?', total=7)
         + p(f'If the answers are vague, you can’t check the figure. <a href="{G}what-to-ask-a-sandalwood-company/">11 questions to ask a sandalwood company</a> has more, for any company, including us. Heard other sandalwood beliefs? <a href="{G}sandalwood-myths/">Sandalwood myths: what’s true and what isn’t</a>.')),
    part('Where this leaves you', p('Sandalwood is slow, and trees vary. Nobody knows today what wood will sell for in 15 years or more. We don’t promise returns, and we don’t give a figure per acre. We can check what your land can grow.') + p(f'<a class="link" href="/services/land-suitability-check/">See Land Suitability Check {ARW}</a>'), 'close'),
    part('Sources', src_details('All 10 sources, with what each one says', ''.join(src(*s) for s in SOURCES)) + p('Also: press and farm reports of trees per acre (TNAU, 2015; Zee Business, October 2022; TV9 Kannada, February 2023; an IWST brochure as a magazine reported it, December 2023), video titles and blogs we looked at in November 2026, and our own reading of the State rules, checked in November 2026. Every figure here is a past measurement, a report or an assumption, never a forecast.') + p('We looked at dozens of video titles and posts in English, Kannada and Hindi in November 2026. We keep the list of titles and links, and will share it on request.'), 'sources'),
    DEFS,
]

AFTER = ('Before you pay anyone', '11 questions to ask a sandalwood company', G + 'what-to-ask-a-sandalwood-company/', 'advise')
ARGS = ('crore-per-acre-sandalwood', 'Crore-per-acre figures', 'Where do the “crore per acre” sandalwood figures come from?',
        'In videos and blogs we looked at in November 2026, one acre of sandalwood is said to be worth ₹2 crore to ₹10 crore. We can’t tell where any one video got its number. We can show what such a figure is made of, and what the evidence says about each part.',
        DRAWING, PARTS, AFTER, 'Sandalwood Profit per Acre: Are the Crore Figures Real? | RISPL',
        'Searching for sandalwood profit per acre? Videos say crores. See what the evidence says about trees, heartwood, price and rules, and what to ask.', 'long crore-g hl-g')

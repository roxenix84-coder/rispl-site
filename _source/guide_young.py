"""Learn guide: why young sandalwood plants die. Copy: v3/learn-build/03-young-plants-die/copy-en.md.
Practical advice marked "(to confirm)" in the copy needs an agronomist in the real build; it is listed there, not shown on the page.
"""
from kit import prnt
from guide_crore import OUT, p, part, ul
from vg import axis_row, cards, defs, evidence, glance, index, pop_row, src_details, tag, wide

G = '/learn/guides/'

CAUSES = [('sprig', 'No host', 'It feeds partly from a neighbour'), ('sun', 'Water', 'Too wet, or too dry'), ('seed', 'A weak start', 'Check the bag before you plant'),
          ('elephant', 'Pests and animals', 'Termites and grazing animals'), ('planter', 'Weeds and heat', 'Clear a circle round each plant')]
DRAWING = ('<figure class="dw lg-stages yg-causes" data-see role="img" aria-label="Five common causes: no host, water, a weak start, pests and animals, weeds and heat.">'
           '<div class="wrap" aria-hidden="true"><ol>' + ''.join(f'<li><span class="pr">{prnt(k)}</span><b>{n}</b><span>{s}</span></li>' for k, n, s in CAUSES) + '</ol></div></figure>')

SYMPTOMS = [('Small, pale or yellow leaves, slow growth, no better after watering', 'No host close by', 'host'),
            ('Yellow leaves, soft or dark stem base, soil wet for days', 'Too much water, or water that doesn’t drain', 'water'),
            ('Wilting, dry and cracked soil', 'Too little water', 'water'),
            ('Wilting in the first weeks, thin or coiled roots, no host in the bag', 'A weak start', 'weak'),
            ('Mud tracks up the stem, or plants drying with no other cause', 'Termites', 'pests'),
            ('Plants eaten or broken, gaps in the rows', 'Animals browsing', 'pests'),
            ('Small, stiff, narrow leaves', 'Possible spike disease; only a plant pathologist can confirm it', 'pests'),
            ('Weeds crowding the plant, or scorched leaves in a hot spell', 'Weeds and heat', 'weeds'),
            ('Several plants dying within a few weeks', 'Call an expert', 'expert')]


def lead_dot(text):
    """'Termites. An IWST paper ...' -> the label in bold, then the same words (cut at the first full stop; the translation is cut at the same place)."""
    head, rest = text.split('. ', 1)
    return f'<b>{head}.</b> {rest}'


def symptom_card(i, a, b, h):
    return (f'<li class="hl-lift" id="sy{i}"><b>{a}</b><span class="yg-chk"><small>Check this</small><a class="hl-btn" href="#{h}">{b}</a></span></li>')


FIND = ('<section class="yg-find wrap" id="symptoms"><h2>Why is my sandalwood plant dying? Find your symptom</h2>'
        '<p>Match what you see in the field. Many causes look alike, so check the first one listed, then the next, before you change anything.</p>'
        '<p class="hl-pickq" id="yg-pq"><b>What do you see?</b></p>'
        '<div class="hl-pick" role="group" aria-labelledby="yg-pq" hidden>' + ''.join(f'<button type="button" class="hl-btn" aria-pressed="false" data-to="sy{i}">{a}</button>' for i, (a, b, h) in enumerate(SYMPTOMS)) + '</div>'
        '<ul class="hl-cards hl-you yg-you">' + ''.join(symptom_card(i, *x) for i, x in enumerate(SYMPTOMS)) + '</ul>'
        '<p>These signs are a starting point. Yellow or wilting leaves have many causes, including nutrients, soil and insects; the first check is the host and the roots.</p></section>')

GLANCE = glance('yg-gl', '', [('5', 'usual causes of young plants dying. We found no count of which is commonest.', True),
                              ('1 to 3 months', 'old: the riskiest age in the one plantation summary we found.', False),
                              ('Host', 'first: almost every source says a young plant needs one close by for early growth.', False)], long=True)

FIRST_CHECKS = ['No host, or a poor one. Sandalwood takes part of its water and minerals from a neighbour plant’s roots.', 'Water: too much, standing water, or too little in the first dry seasons.', 'A weak start: plants that were unrooted, unhosted, not hardened to the sun, or stressed when planted.', 'Termites and grazing animals, and less often spike disease or root rot.', 'Weeds and heat. Weeds crowd a seedling, and open sun dries it.']
SHORT = ('<section class="short-ans wrap" id="short-answer"><h2>Why do young sandalwood plants die? The short answer</h2><p>The five usual causes are no host, too much or too little water, a weak start, termites and animals, and weeds and heat. We found no count of which is commonest. A sensible order to check them:</p>'
         + '<ul class="hl-cards hl-facts hl-pts">' + ''.join(f'<li class="hl-lift">{t}</li>' for t in FIRST_CHECKS) + '</ul>'
         + '<p>The first months after planting look like the riskiest. In one Indian plantation summary, the youngest plants, 1 to 3 months old, had the highest mortality.</p>'
         '<p class="upd">Written 12 December 2026.</p></section>')

SOURCES = [
    ('Srivastava, Indian Forester, 2003 (data from 1999 to 2000)', 'A 10-hectare plantation in Tamil Nadu: mortality by age group. We read the summary only; no plant counts.', ''),
    ('Dutt, PhD thesis, Nauni, Himachal Pradesh, 2000', 'Survival with and without a host, in the nursery and the field: small groups of 30 plants at one hill site.', ''),
    ('Soundarya, PhD thesis, University of Agricultural Sciences, Dharwad, 2023', 'Survival at about 7 years on Karnataka farms picked by word of mouth; counts theft as well as deaths.', ''),
    ('McComb, Journal of the Royal Society of Western Australia, 2009', 'Survival at 14 to 15 years in watered research plots, by clone, site and host.', ''),
    ('IWST papers in ACIAR Proceedings 84, 1998', 'Host pruning at Mettupalayam, Tamil Nadu (1997); termites at Yelwala, Karnataka (1994 to 1995).', 'https://ageconsearch.umn.edu/record/135194/files/PR084.pdf'),
    ('Radomiljac and McComb, ACIAR Proceedings 84, 1998', 'Seedlings grew about as well with and without a pot host in the nursery in good conditions; field survival was better with one.', 'https://ageconsearch.umn.edu/record/135194/files/PR084.pdf'),
    ('Doddabasawa and Chittapur, Current Science, 2021', 'Up to about 1 year without a host; pot-host stage. A review.', ''),
    ('Rai, 1990', 'About 3 years without a host. Traced to one source, with no sample.', ''),
    ('Prakash, thesis, Bangalore, 1981', 'Sandalwood alone lived 12 to 13 months.', ''),
    ('Raju and others, Current Science, 2023', 'Nursery seedlings joined roots with weeds at 3 months. A small observation.', ''),
    ('IWST, Wood is Good, July to September 2021: planting and watering chapter', 'Pit size, watering after planting, browsing by animals, no weed-killers.', ''),
    ('IWST technology package for quality planting stock (undated, about 2011 to 2012); IWST, Wood is Good, 2021', 'Seedling specification; a proposal to accredit sandalwood nurseries.', ''),
    ('A smallholder sandalwood guide from Vanuatu, 2012', 'Drainage, hardening, planting in moist soil, weeds, cattle, root rot. A different country and system.', ''),
    ('A northern Australian company’s chapter, 2019', 'Drainage, termites, frost and weeding.', ''),
    ('A felled-tree study of one private plantation at Jhansi, 2026', 'Weekly tanker watering in summer in the early years. One farm, no survival count.', ''),
    ('Spike disease: Government of India report, 1931; a review, 2016; Shafiullah, thesis, 2001', 'No practical cure; counts from forest areas only.', ''),
    ('The Better India, profile of a doctor-farmer in Barmer, Rajasthan, 16 September 2025', 'One planter’s account that all 900 plants he planted in 2021 died, which he put down to termites. Read through a search summary; we couldn’t open the full page.', ''),
]


def src(n, what, url):
    name = f'<a class="link" href="{url}">{n} {OUT}</a>' if url else f'<b>{n}</b>'
    return f'<li>{name}<span>{what}</span></li>'


HOST_BARS = [  # source name, months lived without a host (lo, hi), words, strength key
    ('Doddabasawa and Chittapur, Current Science, 2021', 0, 12, 'about 1 year', 'review'),
    ('Prakash, thesis, Bangalore, 1981', 0, 13, '12 to 13 months', 'measured'),
    ('Rai, 1990', 0, 36, 'about 3 years', 'claim'),
]
_WHAT = {n: w for n, w, _u in SOURCES}


def host_row(i, name, lo, hi, words, key):
    bar = f'<i style="left:{lo / 36 * 100:.2f}%;width:{(hi - lo) / 36 * 100:.2f}%"></i>'
    return pop_row(i, f'hpop{i}', name, bar, words, f'{tag(key)}<span>{_WHAT[name]}</span>', style='--g:33.3333%')


HOST_CHART = ('<figure class="dw hl-fig hl-range" data-see data-pops aria-label="How long a seedling lived without a host, by source"><div class="wrap">'
              '<p class="hl-cap"><b>How long a seedling can live without a host</b><span>By source, in months. The sources disagree. The bars show the words each one gives, not a measured window.</span></p>'
              '<p class="hl-hint" data-pops-hint hidden>Tap a bar to see how strong the claim is.</p>'
              '<ol class="hl-rows">' + axis_row((0, 12, 24, 36), 36) + ''.join(host_row(i, *b) for i, b in enumerate(HOST_BARS)) + '</ol></div></figure>')

TRIALS = ('<details><summary>What the trials found</summary>' + evidence(
    ('measured', 'In a one-year trial at one hill site in Himachal Pradesh, sandalwood planted without a host had 28% alive at 12 months. With a host, the averages were 44% to 67%, and the best single group (30 plants, host in the same pit) was about 87%. Browsing and soil washing were reported at the site. In the nursery, 50% of seedlings alone were alive after a year, against 80% with a pigeon pea pot host. These are small single trials, so read them as a direction, not a rule.'),
    ('measured', 'In one small Tamil Nadu trial (1997, 30 plants a treatment), 27% to 30% of seedlings with unpruned hosts died in 120 days, against 11% to 24% with pruned hosts.')) + '</details>')


def tick_set(*items, hint=True):
    """A checklist: each line becomes a checkbox with script; the count and the closing line are the page's own words (hidden until the script runs)."""
    n = len(items)
    return ('<div class="hl-tickset"><p class="hl-tickn" data-ticks-bar hidden>' + ('<span>Tick each job as you do it.</span>' if hint else '') + f'<span><b data-ticks-n>0</b> / {n} <span>done</span></span></p>'
            '<ul class="hl-ticks" data-ticks>' + ''.join(f'<li>{i}</li>' for i in items) + '</ul>'
            '<p class="hl-ticked-done" data-ticks-done hidden>Everything in this list is ticked.</p></div>')


def cards_p(*texts):
    return cards(*texts, cls='hl-pts')


PARTS = [
    wide('Does my sandalwood plant need a host?', p('Yes, for early growth almost every source says so. Sandalwood makes its own food from sunlight, but its roots join a neighbour’s roots through tiny suckers called haustoria, and take water and minerals from them.')
         + cards_p('Give each plant a host close by from the start. Growers use a small pot host in the nursery bag, then a field host at planting. A small host planted too early can grow over and shade out the seedling.', 'If the host grows over the sandalwood, a Pacific guide (for other species) says to prune it back; ask a forest scientist how much. Two small trials point different ways: one found hard pruning slowed growth, the other found fewer deaths with pruned hosts.')
         + p('How to spot it: a plant that is small, pale or yellowing and slow, that doesn’t recover with water, and has no other plant close to its roots.')
         + p('Sources disagree on how long a seedling can live without a host: about 1 year, 12 to 13 months, or about 3 years. A host from the start is the safe choice.')
         + HOST_CHART + TRIALS
         + p(f'Which plants make good hosts, and how many: <a href="{G}sandalwood-host-plants/">What are sandalwood host plants?</a>'), 'host'),
    wide('Is it too much water, or too little?', p('Both kill, and standing water surprises people. Roots in waterlogged soil rot.')
         + cards_p('Common signs (general nursery experience, not measured in the sources we read): with too much water, yellowing leaves, a soft or dark stem base and soil wet for days; with too little, wilting and dry, cracked soil. Yellow leaves can also come from no host, poor soil or pests, so check the roots and the host before you change the watering.',
                   'If water collects on your land, plant on a rise or a slope. Some growers also use ridges or mounds on wet ground; ask an agronomist what suits your soil. A northern Australian company called drainage the biggest limit on survival.',
                   'In the first dry seasons, don’t let the young plant dry out, but don’t keep the soil wet either. One IWST planting guide suggests watering every day for the first days after planting, 8 to 10 litres a plant, then about once every four days for 3 to 6 months, adjusted to how dry the soil is. It also says sandalwood is hardy and doesn’t need much water. One Jhansi farm watered young trees from a tanker about once a week in summer in the early years.')
         + p(f'<a href="{G}best-soil-for-sandalwood/">What soil is best for sandalwood?</a>'), 'water'),
    wide('Did I buy a weak sapling, or is it transplant shock?', p('Many early deaths start in the nursery. Price alone doesn’t tell you whether a sapling is good.')
         + p('How to spot it: wilting in the first weeks, a thin or coiled root ball, no host in the bag.')
         + cards_p('Ask the nursery the seedling’s age and which pot host is in the bag. One IWST specification (undated, from about 2011 to 2012) is six-month seedlings, 30 to 50 cm tall, raised in root-trainer cups with a pot host.',
                   'Hardening matters. One guide says seedlings moved straight from shade into full sun usually do badly, and gets them used to the sun over about three months before planting: 50% shade for a month, then 25%, then open sun.',
                   'Plant when the soil is moist and the weather isn’t at its hottest.',
                   'Ask the nursery the plant’s age, which pot host is in the bag, and whether the roots are healthy, and look at the roots yourself.'), 'weak'),
    wide('What kills sandalwood: termites, spike, root rot, animals?', p('Termites and grazing animals are the best recorded. Spike and root rot matter, but we found less on them for private farms.')
         + cards(*[lead_dot(t) for t in (
             'Termites. An IWST paper on a Karnataka plantation (1994 to 1995) found termite infestation common, up to 50% in winter, and one treatment protected for about four months before it wore off. A Rajasthan planter told a news profile that all 900 plants he planted in 2021 had died, which he blamed on termites. Signs to look for: mud tracks up the stem, and plants dying or drying with no other cause. If you see them, ask your local agriculture or forest extension office, or an agronomist, which treatment is allowed and safe for your plot before you use any chemical. Don’t wait: photograph the stem and the base of the plant today, and send the photos to your extension office or to us.',
             'Animals. An IWST article says wild animals, cattle and goats browse young sandalwood, and a Vanuatu planting guide says cattle “can completely destroy a young sandalwood plantation”. Fence early.',
             'Leaf-eating insects. We found nothing on them for young plants; ask an agronomist.',
             'Spike disease. It is spread by sap-sucking insects. Signs: small, stiff, narrow leaves and decline. There is no practical cure that we found: a 1931 report says a spiked tree had never been known to recover, and a 2016 review calls antibiotic treatment impractical at forest scale. Get a plant pathologist (a forest research institute or agricultural university) to confirm it before you act, and ask your forest department whether and how infected trees may be removed, since a confirmed spiked tree can spread it. The counts we found are from forest areas and plantations, including one 2019 survey of 24 plantations in southern Karnataka (0 to 18 per cent); we found none for private farms. <a href="' + G + 'sandalwood-spike-disease/">Sandalwood spike disease: what it is and what to do</a>',
             'Root rot. A fungus kills seedlings in the Vanuatu guide, which advises choosing the site well and removing infected stumps. We found no Indian figure.')], cls='hl-pts')
         + p(f'<a href="{G}protect-sandalwood-from-theft/">How to protect sandalwood from theft</a>'), 'pests'),
    wide('Can weeds and heat kill a young sandalwood plant?', p('Yes. The Vanuatu guide calls poor weeding in the first few years the main cause of tree death, and keeps a weed-free circle round each seedling for at least 3 years.')
         + cards_p('One small Jhansi nursery observation found seedlings joining the roots of 8 of 13 weed kinds, with no difference in growth at 3 months. That doesn’t show whether weeds help or harm over years, so clear a circle round each plant and keep the host you chose. Avoid weed-killers near sandalwood and its host: an IWST guide says they can harm both. Weed by hand or with tools.',
                   'Some guides shade young plants for the first week after planting, or in the hottest spells if the leaves scorch, with a neighbour plant or a light frame. Mulching is common farm practice, but we found no sandalwood trial on it, so ask an agronomist. Frost slowed growth in one Australian planting; if frost is possible where you farm, ask before planting.'), 'weeds'),
    wide('Is it normal to lose some young sandalwood plants?', p('Some loss is common, but we can’t give you a safe number. We found no count of survival to harvest on any Indian farm. The counts that exist are from different places and ages:')
         + evidence(('measured', 'One Tamil Nadu plantation of 10 hectares, studied in 1999 to 2000: the summary reports 86.68% mortality in the youngest age group (1 to 3 months old) and none at 4 to 5 years. We read only the summary, which gives no plant counts and doesn’t say how the age groups were counted.'),
                    ('measured', 'A survey of Karnataka farms: 82% alive at about 7 years. It counts theft as well as death, on farms picked by word of mouth.'),
                    ('measured', 'Watered research plots in Western Australia: 21% to 90% alive at 14 to 15 years, depending on the clone, the site and the host (the 21% was one poorly formed clone).'))
         + p('These are single studies of different places and ages. They are not a rate for any farm, and not a rate for RISPL’s plantations. So the early months look like the dangerous ones. If you’re losing plants then, find the cause rather than waiting.') + p(f'<a href="{G}how-long-sandalwood-takes/">How long does sandalwood take to grow?</a>'), 'normal'),
    wide('First 90 days and first year: a checklist', p('The first three months look like the riskiest in the one count we found, so check often. This timing comes from one summary and general practice, not a tested schedule. Your soil may need more or less water; ask an agronomist.')
         + '<h3>Before planting</h3>' + tick_set('Soil drains; no water stands after rain.', 'Prepare the pit early. One IWST guide gives a 45 cm cube, dug 3 to 4 months before planting.', 'Each seedling has a host in the bag, healthy roots, and has been hardened to the sun.', 'A fence or guard keeps cattle and goats out.')
         + '<h3>Weeks 1 to 4</h3>' + tick_set('Water well straight after planting, then check the soil every day or two and water only if the top soil is dry.', 'Look for wilting, mud tracks and gaps.', hint=False)
         + '<h3>Months 2 and 3</h3>' + tick_set('Check each plant weekly: leaf colour, stem base, host health.', 'Weed a circle round each plant. Check whether the host is outgrowing the sandalwood.', hint=False)
         + '<h3>Months 4 to 12</h3>' + tick_set('Water through the first dry season when the soil is dry: moist, not wet.', 'Check for termites, especially in winter, and for small stiff leaves.', 'Replace dead plants in the next planting season, with a host in the bag.', 'Keep a simple record: date planted, how many alive each month, what you changed.', hint=False)
         + '<button class="btn" type="button" data-print hidden>Print this page</button>', 'checklist'),
    wide('When should I call an expert?', p('Call someone if several plants die within a few weeks, if you see small stiff leaves, or if termites are in the stem. Only a plant pathologist can confirm spike.')
         + p('Before you call, note the date planted, how many plants are affected, and take a photo of a sick plant.') + p('Our Plantation Care page explains what RISPL’s care service covers.') + p('<a class="link" href="/services/plantation-care/">See Plantation Care</a>') + p(f'For the basics: <a href="{G}young-sandalwood-care/">How to care for young sandalwood</a>') + p(f'Ask any company how many dead plants it replaces: <a href="{G}what-to-ask-a-sandalwood-company/">What to ask a sandalwood company before you sign, and the red flags</a>'), 'expert'),
    wide('Sources', src_details('All 17 sources, with what each one says', ''.join(src(*s) for s in SOURCES)) + p('Words explained: <a href="/learn/glossary/#t-hardening">see the glossary</a>.') + p('We read these between 17 and 19 November 2026. Most are summaries, single trials or reports from other countries.'), 'sources'),
    defs('Pot host', 'Hardening', 'Spike disease'),
]

INDEX = index((('host', 'Host'), ('water', 'Water'), ('weak', 'Weak start'), ('pests', 'Pests and animals'), ('weeds', 'Weeds and heat'), ('normal', 'Normal losses'), ('checklist', 'Checklist'), ('expert', 'Call an expert'), ('sources', 'Sources')))

AFTER = ('Choose the right neighbours', 'What are sandalwood host plants?', G + 'sandalwood-host-plants/', 'sprig')
ARGS = ('why-young-sandalwood-plants-die', 'Why young plants die', 'Why do young sandalwood plants die, and how do you save them?',
        'Losing young sandalwood plants is common. Many of the causes can be avoided or caught early. Here are the usual causes, in the order to check them, how to spot each one, and what to do.',
        GLANCE + FIND + SHORT + DRAWING + INDEX, PARTS, AFTER, 'Sandalwood Plant Dying? 5 Common Causes and Fixes | RISPL',
        'Sandalwood sapling dying or not growing? The commonest causes (no host, too much or too little water, weak saplings, termites, weeds) and what to do.', 'long crore-g legal-g hl-g')

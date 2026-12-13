"""Article: what has changed in sandalwood rules since 2022, as a tap-detail timeline. Every detail line is a line already on the legal guide
(guide_legal.py) or the government support page, word for word, with its date; nothing here restates the law in new words.
"""
from guide_crore import OUT, p, part
from vg import glance, index, src_details, timeline, wide
import guide_legal

WHEN = [('2022', '2022', 'Karnataka let growers sell to any buyer, with permission.'), ('2025', 'June 2025', 'The Centre published model rules for cutting trees on farmland. Each State decides whether to use them.'), ('2025', 'October 2025', 'Kerala’s Assembly is reported to have passed a Bill letting owners sell sandalwood through the forest department. We couldn’t confirm it is in force.'),
        ('2026', 'February 2026', 'The Union Budget named sandalwood for focused cultivation. It was not a scheme or a subsidy.'), ('2026', 'March 2026', 'A news report says Kerala changed its sandalwood rules, including for rituals and medicine. We haven’t read them. Tamil Nadu released a policy planning easier rules.')]
SAY = 'You’ll still need permission to cut and move sandalwood in the States whose rules we’ve been able to read.'
QUOTE = '“Sandalwood is closely linked to India’s social and cultural heritage. Our Government will partner with State Governments to promote focused cultivation and post-harvest processing to restore the glory of the Indian Sandalwood ecosystem.”'
CAPTION = 'Finance Minister Nirmala Sitharaman, Union Budget speech, 1 February 2026'
KERALA = ['Kerala is changing, and we couldn’t confirm where it stands.', 'Under the 2005 Act, only the Forest Department may cut or remove a sandalwood tree on private land.', 'In 2025 the State put forward a Bill to change the Forest Act 1961 so owners can have sandal trees cut for sale through the Forest Department.', 'We haven’t read how the 1961 Act works today beyond an extract.', 'Reports say the Assembly passed it on 8 October 2025; one later report says the government held it back, and reports conflict on whether it is in force.', 'A March 2026 report says the sandalwood rules were also changed.', 'We haven’t read those rules.']
TN = ['In March 2026 Tamil Nadu released an Agroforestry Policy that, as reported, plans easier growing, cutting and moving of farm timber, sandalwood included.', 'The laws above still apply until they are changed.', 'We haven’t read the policy.']
SPEECH = f'<a class="link" href="https://www.indiabudget.gov.in/doc/Budget_Speech.pdf">Read the speech {OUT}</a>'

DETAILS = [
    p('On 31 December 2022 the rules changed again. A grower may now ask to sell to the government depot, a State undertaking the government has notified, or “any other entity”. An open-market sale still needs the forest department’s permission to move the wood. Rules in 2023 changed fees, including pass, property-mark and licence fees, and rules in 2024 changed how passes are issued for other forest produce. As we read them, they didn’t change rule 108 or the pass rules in rules 154 to 156. The 2023 copy we read may be a draft. In 2025 the Forest Minister promised to make things simpler: we found no notification yet.'),
    p('In June 2025 the Ministry of Environment published model rules for cutting trees on farmland. They are a template: each State decides whether to use them. As we read the reports, they ask landowners to register plantations on a national timber portal, and keep things simple for very small holdings.') + p('We found no mention of sandalwood in the reports we read, and we haven’t read the full rules. Sandalwood is handled by State forest law, so please don’t assume the model rules free it up.'),
    p(' '.join(KERALA[2:5])),
    f'<blockquote><p>{QUOTE}</p></blockquote><p>{CAPTION}</p>' + p(SPEECH),
    p(' '.join(KERALA[5:7])) + p(TN[0]) + p(TN[2]),
]
EVENTS = [(d, t, DETAILS[i]) for i, (_k, d, t) in enumerate(WHEN)]
TL = timeline('rl', ('Five changes since 2022', 'Oldest first. Each opens to what we found.'), 'Tap a change to read what we found and what we couldn’t confirm.', EVENTS)

GLANCE = glance('rl-gl', '', [('2022', WHEN[0][2], False), ('2025 and 2026', 'The Centre’s model rules, a Kerala Bill, the Union Budget and a Tamil Nadu policy. We couldn’t confirm that any of them changes the rules for sandalwood farmers.', False), ('Unchanged', SAY, False)], long=True)
INDEX = index((('changes', 'What changed'), ('unchanged', 'What hasn’t changed'), ('sources', 'Sources')))
WANT = ('Karnataka Forest (Amendment) Rules 2022', 'Karnataka rules of 17 November 2023', 'Reports of the Karnataka Forest Minister', 'Ministry of Environment, Model Rules', 'Kerala Forest (Amendment) Bill 2025', 'Onmanorama', 'Reports of Tamil Nadu')
SOURCES = [s for s in guide_legal.SOURCES if s[0].startswith(WANT)]

PARTS = [
    wide('What changed, and when', p('Five dated changes, oldest first. Tap one to see what we found and what we couldn’t confirm.') + TL, 'changes'),
    part('What hasn’t changed', p(SAY) + p('<a class="link" href="/sandalwood-farming/karnataka/">Karnataka’s dates and who may buy: the Karnataka page</a>'), 'unchanged'),
    part('Sources', src_details(f'All {len(SOURCES)} sources, with what each one says', ''.join(guide_legal.src(*s) for s in SOURCES)), 'sources'),
]
MIDDLE = GLANCE + INDEX + f'<div class="gd wrap">{"".join(PARTS)}</div>'
ARGS = ('sandalwood-rules-since-2022', 'What’s changed in the rules', 'What’s changed in sandalwood rules since 2022', 'For decades, the government tightly controlled sandalwood. That’s slowly changing.', MIDDLE,
        ('Rules differ by State', 'Check your State', '/sandalwood-farming/', 'seed'), 'Sandalwood Rules in India: What’s Changed | RISPL', 'How the rules on growing, cutting and selling sandalwood in India have changed since 2022.', 'long crore-g hl-g')

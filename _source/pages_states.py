"""Sandalwood farming by State: a cloth of answers, woven from each State's rules, and a page for every State."""
from kit import ARW, more, next_step, photos, prnt, talk, trail
from pages_work import PROJECTS, full_name
from state_karnataka import upgrade as upgrade_karnataka
from states_vg import upgrade_state
from states_hub import upgrade as upgrade_hub

HUB = ('Sandalwood farming by State', '/sandalwood-farming/')
STEPS = ('Planting', 'Cutting', 'Moving', 'Selling')
FREE, ASK, GOVT, DARK = 'free', 'ask', 'govt', 'dark'
WORD = {FREE: 'No permission rule found', ASK: 'Ask first', GOVT: 'Government only', DARK: 'Not clear'}
LOST = (DARK, 'We couldn’t find a clear rule. Get legal advice first.')
NOT_YET = (DARK, 'We couldn’t confirm the rule. Ask your forest office.')
PERMIT = (ASK, 'You need forest department permission.')
PASS = (ASK, 'You need a pass.')
KEEP = (ASK, 'You need a licence to hold more than 10 kg.')
MAYBE = 'It depends on your land. We can check it for you.'
CHECKED = 'Last checked November 2026.'

# name, short address, the short answer, can it grow, rules in the order of STEPS, checked on
STATES = [
    dict(name='Karnataka', slug='karnataka', short='You can grow sandalwood in Karnataka, and we found no permission needed to plant. You do need permission to cut it and a pass to move it. With permission, you can sell to a government depot or another buyer.',
         grow='Yes. We’ve planted in Karnataka, including Mysore and Udupi.', rules=[(FREE, 'We found no rule that asks for permission.'), (ASK, 'You need permission.'), PASS, (ASK, 'With permission, to a government depot or another buyer.')]),
    dict(name='Maharashtra', slug='maharashtra', short='We found no rule against planting sandalwood in Maharashtra. Cutting it needs forest department permission, and moving it needs a pass. The rules aren’t clear on who owns sandalwood on private land, so get legal advice first.',
         grow='It depends on your land. We’ve worked on a project in Shirdi, and we can check yours.', rules=[(FREE, 'We found no rule against it.'), PERMIT, PASS, NOT_YET]),
    dict(name='Tamil Nadu', slug='tamil-nadu', short='We found no permission needed to plant sandalwood in Tamil Nadu. The forest department cuts the trees, and only the government can buy the wood. Owners receive 80% of the depot’s average sale price.',
         grow='Yes. We’ve planted in Tamil Nadu, including 10 acres for Sri Kanchi Kamakoti Peetam.', rules=[(FREE, 'We found no rule that asks for permission.'), (GOVT, 'The forest department cuts the trees.'), (ASK, 'You need a permit and a property mark. We couldn’t confirm the form used today.'), (GOVT, 'Only the government can buy the wood.')]),
    dict(name='Kerala', slug='kerala', short='We found no rule against planting sandalwood in Kerala. Only the forest department can cut it, and it’s sold through them. Rules may have changed in 2025 and 2026, and we couldn’t confirm the official versions.',
         grow=MAYBE, rules=[(FREE, 'We found no rule against it.'), (GOVT, 'Only the forest department can cut it.'), (GOVT, 'Only the forest department may remove it. We couldn’t confirm the pass procedure.'), (GOVT, 'It’s sold through the forest department.')]),
    dict(name='Andhra Pradesh', slug='andhra-pradesh', short='We found one clear rule in Andhra Pradesh: you need a licence to hold more than 10 kg of sandalwood. We couldn’t find the rules on planting, cutting or selling, so get legal advice first.',
         grow='Yes. We’ve planted in Andhra Pradesh, including Madanapalle.', rules=[LOST, LOST, KEEP, LOST], keep=True),
    dict(name='Telangana', slug='telangana', short='We found rules on holding sandalwood in Telangana: you need a licence for more than 10 kg. We couldn’t find the rules on planting, cutting or selling, so get legal advice first.',
         grow=MAYBE, rules=[LOST, LOST, KEEP, LOST], keep=True),
    dict(name='Gujarat', slug='gujarat', short='Sandalwood is a reserved tree in Gujarat. Cutting it needs forest department permission, and moving it needs a pass. We couldn’t find rules on planting or selling, so get legal advice first.',
         grow=MAYBE, rules=[LOST, PERMIT, PASS, LOST], checked='We haven’t yet checked these against the official rules.'),
]


def steps_of(s):
    return ('Planting', 'Cutting', 'Keeping', 'Selling') if s.get('keep') else STEPS


def weave(s):
    """One State as a row of the cloth."""
    cells = ''.join(f'<span class="c {k}"><span class="st">{step}</span><b>{WORD[k]}</b></span>' for step, (k, _) in zip(steps_of(s), s['rules']))
    return f'<li><a href="/sandalwood-farming/{s["slug"]}/"><span class="nm big">{s["name"]} {ARW}</span><span class="cells">{cells}</span></a></li>'


TRUE = ['Private landowners do grow sandalwood.', 'Cutting, moving and selling it usually needs permission.', 'Who can buy the wood depends on your State.']
hub = f'''<main id="main" class="states">
  <section class="st-top"><div class="wrap">{trail(HUB[0])}<h1>Can you grow sandalwood in your State?</h1><p class="lead">The rules change from State to State. Choose yours to see what applies.</p></div></section>
  <section class="weave" aria-label="State guides"><ul>{''.join(map(weave, STATES))}</ul>
    <div class="wrap weave-end"><p>Don’t see your State? Tell us about your land and we’ll help you directly.</p><a class="link" href="#talk">Tell us about your land {ARW}</a></div></section>
  <section class="true"><div class="wrap"><h2>What’s true across India</h2><ol>{''.join(f'<li class="big">{t}</li>' for t in TRUE)}</ol>
    <p class="ours">Last checked November 2026. “No permission rule found” means just that: we found no rule that asks for permission to plant, not that there is none. This is our own reading of the rules, so please check with a lawyer before you act on it.</p></div></section>
  {next_step('The rules are changing', 'What’s changed since 2022', '/learn/articles/sandalwood-rules-since-2022/', 'teach', 'dark')}
  {talk()}
</main>'''


def ours(s):
    mine = [p for p in PROJECTS if p['state'] == s['name']]
    if not mine:
        return ''
    cards = ''.join(f'<li>{photos("Photos of " + full_name(p), *(p["pics"][:3] if len(mine) == 1 else p["pics"][:1]))}<h3><a href="/our-work/{p["slug"]}/">{full_name(p)}</a></h3><p>{p["card"]}</p></li>' for p in mine)
    return f'<section class="here n{len(mine)}"><div class="wrap"><h2>Our work in {s["name"]}</h2><ul>{cards}</ul></div></section>'


PRICE_LINE = {k: '<p>For past prices of the wood, see <a class="link" href="/learn/sandalwood-price/">sandalwood price per kg, and why every number differs</a>.</p>' for k in ('karnataka', 'tamil-nadu')}


def state(i, s):
    after = STATES[(i + 1) % len(STATES)]
    panels = ''.join(f'<li class="{k}"><h3>{step}</h3><b class="big">{WORD[k]}</b><p>{text}</p></li>' for step, (k, text) in zip(steps_of(s), s['rules']))
    others = ''.join(f'<li><a href="/sandalwood-farming/{o["slug"]}/">{o["name"]}</a></li>' for o in STATES if o is not s)
    return f'''<main id="main" class="state">
  <section class="st-top"><div class="wrap">{trail(s['name'], HUB)}<h1>Sandalwood farming in {s['name']}</h1><p class="lead">{s['short']}</p></div></section>
  <section class="rules" aria-labelledby="rules-h"><h2 id="rules-h" class="vh">What are the rules?</h2><ol>{panels}</ol>
    <div class="wrap"><p class="ours">{s.get('checked', CHECKED)} This is our own reading of the rules, so please check with a lawyer before you act on it.</p></div></section>
  <section class="told wrap"><div><h2>Can sandalwood grow here?</h2></div><div><p class="big say">{s['grow']}</p>{more('Land Suitability Check', '/services/land-suitability-check/')}</div></section>
  {ours(s)}
  <section class="others wrap"><h2>Other States</h2><ul>{others}</ul><p>This guide is about Indian sandalwood (chandan). Red sandalwood has different rules.</p>{PRICE_LINE.get(s['slug'], '')}</section>
  {next_step('The whole country', 'Is sandalwood farming legal in India? Growing, cutting, moving and selling it', '/learn/guides/is-sandalwood-farming-legal-in-india/', 'seed', 'dark')}
  {talk(heading='Thinking of planting in ' + s['name'] + '?')}
</main>'''


PAGES = [{'path': '/sandalwood-farming/', 'name': HUB[0], 'title': 'Sandalwood Farming Rules by State | RISPL', 'desc': 'See whether you can grow, cut, move and sell sandalwood in your State, and who to ask first.', 'main': hub, 'crumbs': []}]
PAGES += [{'path': f'/sandalwood-farming/{s["slug"]}/', 'name': s['name'], 'title': f'Sandalwood Farming in {s["name"]}: Rules and Guide | RISPL',
           'desc': f'Can you grow sandalwood in {s["name"]}? See the rules on planting, cutting, moving and selling, and who to ask first.', 'main': state(i, s), 'crumbs': [HUB]} for i, s in enumerate(STATES)]
PAGES = [upgrade_karnataka(pg) if pg['path'] == '/sandalwood-farming/karnataka/' else pg for pg in PAGES]
_BY_PATH = {f'/sandalwood-farming/{s["slug"]}/': s for s in STATES}
PAGES = [upgrade_state(pg, _BY_PATH[pg['path']], WORD, steps_of(_BY_PATH[pg['path']]), CHECKED) if pg['path'] in _BY_PATH and _BY_PATH[pg['path']]['slug'] != 'karnataka'
         else upgrade_hub(pg, STATES, WORD, steps_of, (FREE, ASK, GOVT, DARK)) if pg['path'] == '/sandalwood-farming/' else pg for pg in PAGES]

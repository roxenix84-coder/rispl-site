"""Learn page /learn/government-support/: what the 2026 Union Budget said, and the schemes we found. The scheme lines are the cost guide's own, word for word."""
from guide_crore import OUT, p, part
from kit import next_step, talk, trail
from vg import cards, glance, index, lead_in, src_details

HUB = ('Learn', '/learn/')
H1 = 'What is the government doing for sandalwood?'
LEAD = 'The 2026 Union Budget said the government will help States grow more sandalwood. No scheme or payment for farmers was named in the speech.'
SAY = 'It shows interest from the government. It doesn’t promise a subsidy or a price.'
QUOTE = '“Sandalwood is closely linked to India’s social and cultural heritage. Our Government will partner with State Governments to promote focused cultivation and post-harvest processing to restore the glory of the Indian Sandalwood ecosystem.”'
CAPTION = 'Finance Minister Nirmala Sitharaman, Union Budget speech, 1 February 2026'
SCHEMES = ['The central horticulture mission (MIDH): its 2025 guidelines, dated 31 December 2024, list sandalwood under cost-intensive aromatic plants, with a cost norm of ₹1.25 lakh a hectare. Help is 40% of that norm in general areas (50% in some regions), for up to 2 hectares for each person, paid in two instalments. That is at most about ₹50,000 a hectare, or ₹20,200 an acre. It covers planting material and materials for nutrient and pest management. A cost norm is the ceiling used to work out the subsidy. It isn’t an estimate of what planting costs.', 'Karnataka’s Krishi Aranya Protsaha Yojane: seedlings at subsidised rates, and ₹125 for each plant that survives, paid over three years (₹35, ₹40 and ₹50), for up to 400 plants a hectare, as IWST’s magazine and the thesis describe it. In the Karnataka survey, 12% of farmers had used it.', 'Karnataka’s scheme to raise seedlings for public distribution: 76.5% of the surveyed farms had used it.']
SOURCES = [
    ('Union Budget speech 2026–27, 1 February 2026', 'The sentence on sandalwood, word for word.', 'https://www.indiabudget.gov.in/doc/Budget_Speech.pdf'),
    ('Sansad TV recording of the speech', 'The same speech, on video.', 'https://www.youtube.com/watch?v=KafrSC76vd8'),
    ('Mission for Integrated Development of Horticulture, operational guidelines 2025 (dated 31 December 2024), page 51', 'The cost norm and the share of help for sandalwood.', 'https://nhb.gov.in/writereaddata/082825102800MIDH%20Guideline%202025.pdf'),
    ('Soundarya, PhD thesis, University of Agricultural Sciences, Dharwad, 2023', 'Describes Krishi Aranya Protsaha Yojane and how many of the 200 surveyed Karnataka farmers used it.', ''),
    ('IWST, Wood is Good, volume 2, issue 2, July to September 2021', 'Describes Krishi Aranya Protsaha Yojane and the Karnataka seedling scheme.', ''),
]


def src(n, what, url):
    name = f'<a class="link" href="{url}">{n} {OUT}</a>' if url else f'<b>{n}</b>'
    return f'<li>{name}<span>{what}</span></li>'


GLANCE = glance('gs-gl', '', [('1 February 2026', 'The date of the Union Budget speech that named sandalwood.', False), ('None named', LEAD.split('. ', 1)[1], False), ('3', 'Schemes we found. None is confirmed as open to you today.', True)], long=True)
SHORT = ('<section class="short-ans wrap"><h2>The short answer</h2>' + cards(SAY, 'RISPL isn’t part of any government scheme.', cls='hl-facts') + '</section>')
INDEX = index((('budget', 'What the Budget said'), ('schemes', 'Schemes we found'), ('more', 'Read more'), ('sources', 'Sources')))
PARTS = [
    part('What the Budget said', p('The sentence, in the government’s own words.')
         + f'<figure class="gs-quote"><blockquote><p>{QUOTE}</p></blockquote><figcaption>{CAPTION}</figcaption></figure>'
         + '<p class="gs-srcs"><a class="link" href="https://www.indiabudget.gov.in/doc/Budget_Speech.pdf">Read the speech ' + OUT + '</a><a class="link" href="https://www.youtube.com/watch?v=KafrSC76vd8">Watch it on Sansad TV ' + OUT + '</a></p>', 'budget'),
    part('Schemes we found', p('Possibly: we found three schemes, but we did not confirm that any is open to you today. Check your State first.') + cards(*[lead_in(t) for t in SCHEMES], cls='hl-pts gs-schemes') + p('RISPL doesn’t arrange or apply for these schemes. Ask your State horticulture or forest department what is open in your district.'), 'schemes'),
    part('Read more', '<ul class="gs-links"><li><a href="/learn/guides/sandalwood-farming-cost-per-acre/">What one acre costs, line by line</a></li>'
         '<li><a href="/sandalwood-farming/karnataka/">Karnataka’s Krishi Aranya Protsaha Yojane, and the rules to cut and sell</a></li></ul>', 'more'),
    part('Sources', src_details(f'All {len(SOURCES)} sources, with what each one says', ''.join(src(*s) for s in SOURCES)), 'sources'),
]


def main():
    return f'''<main id="main" class="guide long crore-g govt hl-g">
  <section class="gd-top"><div class="wrap">{trail('Government support', HUB)}<h1>{H1}</h1><p class="lead">{LEAD}</p></div></section>
  {GLANCE}{SHORT}{INDEX}
  <div class="gd wrap">{''.join(PARTS)}</div>
  {next_step('Check the rules before you plant', 'See your State', '/sandalwood-farming/', 'seed', 'dark')}
  {talk()}
</main>'''

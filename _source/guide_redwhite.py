"""Learn guide: white sandalwood or red sandalwood (red sanders). Copy: v3/learn-build/10-red-or-white/copy-en.md.
Upgrade of /learn/guides/sandalwood-or-red-sandalwood/ (same URL). Held from going live until a lawyer reads the legal lines
and a botanist checks the identification lines: see HOLD_PAGES in build.py.
"""
from guide_crore import OUT, p, part, ul
from kit import pic
from vg import cards, defs, glance, index, src_details, wide  # the shared kit's builders

G = '/learn/guides/'


def hi(t):
    return f'<span lang="hi">{t}</span>'


def kn(t):
    return f'<span lang="kn">{t}</span>'


UPDATED = 'Last checked 12 December 2026. Rules and listings change.'

# ---------------------------------------------------------------- short answer
FACTS = ['<b>White sandalwood</b> (Santalum album, chandan) is in the sandalwood family. Its heartwood is fragrant, and it is grown for oil, incense and carving.',
         '<b>Red sandalwood, or red sanders</b> (Pterocarpus santalinus, rakta chandan) is in the pea family. It is valued for its red wood, a red dye, furniture and instruments, not for scent. It grows naturally only in a small part of South India.',
         '<b>The law is different.</b> Red sanders is on CITES Appendix II, India restricts its export, and Andhra Pradesh has its own rules. For anything about growing or selling either tree, ask your State forest department and a lawyer.']
SHORT = ('<section class="short-ans wrap" id="short-answer"><h2>What’s the difference between white and red sandalwood? The short answer</h2>'
         '<p>They are two unrelated trees that share part of a name. This site is about the first.</p>'
         + cards(*FACTS, cls='hl-facts') +
         '<p>If you saw “red sandalwood farming” videos, they are about this second tree. Ask your State forest department before you plant it, buy its plants, or move or sell its wood.</p>'
         '<p>Buying plants? Ask the seller for the Latin name. White sandalwood is Santalum album.</p>'
         '<p><a class="link" href="#tell">Holding a piece of wood or a twig? Jump to the identifier.</a></p>'
         f'<p class="upd">{UPDATED}</p></section>')

GLANCE = glance('rw-gl', '', [('2', 'different trees, from different plant families', True), ('Appendix II', 'the CITES listing of red sanders: trade needs permits', False),
                              ('Three leaflets', 'on one red sanders leaf; white sandalwood’s plain leaves sit in facing pairs', False)], long=True)
INDEX = index((('two', 'Two trees'), ('range', 'Where they grow'), ('uses', 'Scent and uses'), ('names', 'Why they get mixed up'), ('tell', 'Telling them apart'), ('law', 'The law'), ('rispl', 'What RISPL plants'), ('sources', 'Sources')))
DEFS = defs('Heartwood', 'Sapwood', 'Host plant', 'CITES Appendix II')

# ---------------------------------------------------------------- figure 1: side-by-side comparison card
ROWS = [
    ('Plant family', 'Sandalwood family (Santalaceae)', 'Pea family (Fabaceae)'),
    ('Leaf', 'Plain, undivided leaves, two facing each other on the twig', 'Three leaflets on one stalk, leaves one at a time up the twig'),
    ('Heartwood', 'Yellow to brown; the paler sapwood outside has no scent', 'Red'),
    ('Scent', 'Heartwood is fragrant', 'Not valued for scent'),
    ('Grows naturally', 'Dry parts of India and Indonesia', 'Southern Eastern Ghats, Andhra Pradesh hills'),
    ('Used for', 'Oil, incense, carving, perfume', 'Red dye, furniture, instruments, traditional medicine'),
    ('Red List (IUCN)', 'Vulnerable (2019, per Wikipedia)', 'Endangered (2021 assessment)'),
    ('Trade and law', 'State rules apply; this guide doesn’t cover its export. <a class="link" href="' + G + 'is-sandalwood-farming-legal-in-india/">See the legal guide</a>', 'CITES Appendix II; India export limits; Andhra Pradesh rules'),
]


def panel_row(k, v):
    return f'<div><dt>{k}</dt><dd>{v}</dd></div>'


def panel(pid, cls, name, latin, col):
    return (f'<li id="{pid}" class="rw-panel {cls}"><h3>{name}<small>{latin}</small></h3><dl>' + ''.join(panel_row(r[0], r[col]) for r in ROWS) + '</dl></li>')


COMPARE = ('<figure class="dw hl-fig rw-tog" data-see data-tabs aria-labelledby="rw-cap"><div class="wrap">'
           '<p class="hl-cap" id="rw-cap"><b>White sandalwood and red sanders, side by side</b><span>Two trees. Sources are listed at the foot of the page.</span></p>'
           '<div class="hl-tabs" role="group" aria-labelledby="rw-cap" hidden><button type="button" class="hl-btn" aria-pressed="false" data-tab="rw-white">White sandalwood</button>'
           '<button type="button" class="hl-btn" aria-pressed="false" data-tab="rw-red">Red sanders</button></div>'
           '<ol class="hl-panels">' + panel('rw-white', 'rw-w', 'White sandalwood', 'Santalum album', 1) + panel('rw-red', 'rw-r', 'Red sanders', 'Pterocarpus santalinus', 2) + '</ol></div></figure>')

# ---------------------------------------------------------------- figure 2: leaf photos
def spots(*items):
    """Labelled points on a photo: (left %, top %, label). Only features the photo plainly shows (v3/learn-build/IMAGES.md)."""
    return '<ul class="hl-spots">' + ''.join(f'<li data-x="{x}" data-y="{y}">{t}</li>' for x, y, t in items) + '</ul>'


PHOTOS = ('<figure class="hl-fig rw-photos" data-spots><div class="rw-pair">'
          '<div><span class="rw-ph hl-ph">' + pic('p10-white-leaf', '(max-width:699px) 100vw, 400px', [640, 1080], 1080, 810, 'Green, glossy, oval to pointed leaves in opposite pairs along a white sandalwood twig.') + '</span>'
          '<b>White sandalwood</b><span>Plain leaves, two facing each other on a twig.</span>'
          + spots((60, 57, 'Two leaves facing each other on the twig'), (59, 25, 'A plain, undivided blade')) + '</div>'
          '<div><span class="rw-ph hl-ph">' + pic('p10-red-leaf', '(max-width:699px) 100vw, 400px', [640, 1080], 1080, 810, 'Large rounded leaflets on a red sanders tree, with smaller leaves behind.') + '</span>'
          '<b>Red sanders</b><span>Rounded leaflets of a red sanders tree (Shivanahalli, Bengaluru).</span>'
          + spots((57, 70, 'A broad, rounded blade with a smooth edge'), (48, 24, 'Leaves joined to a thin stalk')) + '</div></div>'
          '<p class="hl-note">This photo of red sanders does not show how the leaflets are grouped on the stalk, so use the words above for that clue. The points are only what each photo plainly shows.</p>'
          '<figcaption><a class="link" href="#sources">Photo credits are under Sources.</a></figcaption></figure>')

CREDIT = ('Photographs, both cropped and resized. White sandalwood: “<a class="link" href="https://commons.wikimedia.org/wiki/File:Sandal_leaf.jpg">Sandal leaf ' + OUT + '</a>” by Pratheepps (English Wikipedia), '
          '<a class="link" href="https://creativecommons.org/licenses/by/2.5/">CC BY 2.5 ' + OUT + '</a>, via Wikimedia Commons. '
          'Red sanders: “<a class="link" href="https://commons.wikimedia.org/wiki/File:Pterocarpus_santalinus_05.JPG">Pterocarpus santalinus 05 ' + OUT + '</a>” by Forestowlet, '
          '<a class="link" href="https://creativecommons.org/publicdomain/zero/1.0/">CC0 1.0 ' + OUT + '</a>, via Wikimedia Commons (Shivanahalli, Bengaluru).')

# ---------------------------------------------------------------- figure 3: which one is this?
CLUES = [
    ('1. Look at the leaves', 'Plain, undivided leaves, two facing each other on the twig', 'Each leaf made of three small leaflets, set one at a time up the twig'),
    ('2. Look at the colour of the heartwood, if the wood is already yours and its source is clear', 'Yellow to brown, with a sweet woody scent', 'Red. Some other red woods are sold under the same name, and a scent test is not reliable'),
]
WARN = 'Don’t cut or scrape wood to test it, and don’t move wood you can’t account for. If you hold wood you think may be red sanders, ask your State forest department before you sell or move it.'


def clue_row(c, w, r):
    return (f'<li class="hl-lift"><b class="rw-q">{c}</b><span class="rw-a rw-w"><small class="rw-lab">Points to white sandalwood</small>{w}</span>'
            f'<span class="rw-a rw-r"><small class="rw-lab">Points to red sanders</small>{r}</span></li>')


IDENT = ('<figure class="dw hl-fig rw-fig rw-id" data-see data-steps aria-labelledby="rw-idh"><div class="wrap">'
         '<p class="hl-cap" id="rw-idh"><b>Which one is this?</b><span>Two clues. Neither is proof.</span></p>'
         f'<p class="hl-warn"><b>Before you look.</b> {WARN}</p>'
         '<div class="hl-ctl" hidden><button type="button" class="hl-btn" data-prev>Previous step</button><output class="hl-count">1 / 2</output><button type="button" class="hl-btn" data-next>Next step</button></div>'
         '<ol class="hl-flow rw-clues">' + ''.join(clue_row(*c) for c in CLUES) + '</ol>'
         '<p class="rw-foot">Only a forest officer or a lab can name the wood.</p></div></figure>')


# ---------------------------------------------------------------- sources
SOURCES = [
    ('Wikipedia, “Santalum album”, read 12 December 2026', 'Family, leaf shape, scent only in the heartwood, uses, native range and the Vulnerable listing, which it cites as the IUCN Red List 2019. A general reference, not a flora.', 'https://en.wikipedia.org/wiki/Santalum_album'),
    ('Wikipedia, “Pterocarpus santalinus”, read 12 December 2026', 'Pea family, three-leaflet leaves, endemic to the southern Eastern Ghats, red colour, uses in furniture and instruments, CITES Appendix II.', 'https://en.wikipedia.org/wiki/Pterocarpus_santalinus'),
    ('Down To Earth, “Red Sanders falls back in IUCN’s ‘endangered’ category”, 10 January 2022', 'Near Threatened in 2018, Endangered again in the 2021 assessment, a 50 to 80 per cent decline over three generations, and the Environment Ministry’s statement that it is in CITES Appendix II.', 'https://www.downtoearth.org.in/wildlife-biodiversity/red-sanders-falls-back-in-iucn-s-endangered-category-81053'),
    ('Taxscan, on DGFT Notification 47/2025-26, 4 November 2025', 'Export of red sanders logs and roots only from cultivated sources, with a Restricted Export Authorisation. We read a news summary, not the notification.', 'https://www.taxscan.in/top-stories/dgft-amends-export-policy-of-red-sanders-export-allowed-only-from-cultivated-sources-under-restricted-authorisation-1436465'),
    ('Directorate of Revenue Intelligence, 21 June 2018', 'Describes red sanders as endemic to the south-eastern part of the Indian peninsula. Its export-ban line is older than the 2019 and 2025 changes, so we don’t rely on it.', 'https://dri.nic.in/writereaddata/5107442_2018-06-21.pdf'),
    ('Andhra Pradesh Forest Department, red sanders and transit pages (search summary), 12 December 2026', 'Red sanders is native to the Seshachalam, Veligonda, Lankamala and Palakonda hill ranges. Also the permission needed to move wood to another State. We read this through a search summary, not the page itself.', 'https://forests.ap.gov.in/production-redsanders.php'),
    ('Andhra Pradesh Red Sanders Wood Possession Rules, 1989, and the Department’s 2003 felling circular, as copied on Indian Kanoon', 'Telling the Divisional Forest Officer within 24 hours of taking possession, and permission to fell on your own land. We did not read the rules in full.', 'https://indiankanoon.org/doc/107679719/'),
    ('Review of red sanders uses (Journal of Forestry Research, 2018), seen through a search summary', 'The heartwood gives a red dye, santalin, and the timber is used for instruments, furniture and carvings. We could not open the full paper.', 'https://link.springer.com/article/10.1007/s11676-018-0714-6'),
    ('RISPL’s own search research, 12 December 2026', 'Hindi and Kannada search words and how people mix the two trees up in autocomplete suggestions. Not a published source.', ''),
]


def src(n, what, url):
    name = f'<a class="link" href="{url}">{n} {OUT}</a>' if url else f'<b>{n}</b>'
    return f'<li>{name}<span>{what}</span></li>'


# ---------------------------------------------------------------- the parts
PARTS = [
    wide('Are white sandalwood and red sandalwood the same tree?',
         p('No. They are different trees from different plant families. White sandalwood, Santalum album, is in the sandalwood family (Santalaceae). It is a partial root parasite that takes some water and minerals from a host plant’s roots. Red sandalwood, Pterocarpus santalinus, is in the pea family (Fabaceae), the family of beans and pigeon peas. It is better known in India as red sanders.')
         + p('They share the word “sandalwood” and a word for colour, and nothing else that matters when you plant, cut or sell. The rules, the price and the use are all different. So a figure or a rule for one tells you nothing about the other.')
         + p(f'Prices are explained on <a href="/learn/sandalwood-price/">sandalwood price per kg: what each number measures</a>, and the rules on <a href="{G}is-sandalwood-farming-legal-in-india/">is sandalwood farming legal in India?</a>') + COMPARE, 'two'),
    part('Where does each tree grow naturally?',
         p('Red sanders grows naturally only in a small area of South India (the southern Eastern Ghats, mostly Andhra Pradesh); white sandalwood grows over a wider area of dry peninsular India and Indonesia.')
         + p('The Andhra Pradesh Forest Department names the Seshachalam, Veligonda, Lankamala and Palakonda hill ranges. Some sources add a few districts over the Tamil Nadu border; they differ, so we don’t draw a map.')
         + p('White sandalwood has a wider range: dry parts of peninsular India, and Indonesia’s Lesser Sunda Islands. Sources differ at the edges, and some name other countries as well. In India it grows in Karnataka, Tamil Nadu and Kerala, and farmers plant it in other States.'), 'range'),
    part('Which one is fragrant, and what is each used for?',
         p('White sandalwood is the fragrant one. Only its heartwood carries the scent; the pale sapwood outside it has none. The heartwood is used for oil, incense, carving, perfume and religious use.')
         + p('Red sanders is not valued for scent. One source we found calls it a non-fragrant sandalwood; we found no study that tests it. It is valued for its red heartwood, which gives a red dye called santalin. The wood is used for furniture, carvings and musical instruments, and in traditional medicine. Wikipedia names the Japanese shamisen among the instruments.')
         + p('Don’t read a red sanders price or profit figure as a sandalwood one.'), 'uses'),
    part('Why do people mix them up?',
         p('Mostly because of the names, and because search results mix them. In English the two are “sandalwood” and “red sandalwood”, so a search for either brings up both. A video that says “sandalwood” may mean either tree.')
         + ul('Hindi: ' + hi('चंदन') + ' (chandan) alone can mean the tilak paste or red sanders, which is why farmers say ' + hi('सफेद चंदन') + ' (safed chandan, white sandalwood) for the real tree. ' + hi('रक्त चंदन') + ' (rakta chandan) and ' + hi('लाल चंदन') + ' (lal chandan) are red sanders.',
              'Kannada: ' + kn('ರಕ್ತಚಂದನ') + ' (raktachandana) and ' + kn('ಕೆಂಪು ಚಂದನ') + ' (kempu chandana) mean red sanders. The autocomplete for ' + kn('ಚಂದನ ಮರ') + ' leads to red sanders.',
              'English: red sandalwood and red sanders are the same tree. White sandalwood is also sold as Indian sandalwood or East Indian sandalwood.')
         + p('We saw this in autocomplete and video titles in our own search research on 12 December 2026. Some titles and sellers mix the two in one list. If a page offers “sandalwood” plants, ask which species, by its Latin name. This is one of ten beliefs we checked: <a href="' + G + 'sandalwood-myths/">Sandalwood myths: what’s true and what isn’t</a>.'), 'names'),
    part('How can you tell the leaves and the wood apart?',
         p('Start with the leaf, because it is the easiest sign and needs no cutting. White sandalwood has plain, undivided leaves, two facing each other on the twig, thin and glossy. Red sanders has leaves made of three leaflets on one stalk, set one at a time up the twig.')
         + PHOTOS
         + p('The wood is harder to judge, and you should not cut it to find out. White sandalwood heartwood is yellow to brown and has a sweet woody scent. Red sanders heartwood is red. But other red woods are sold as red sandalwood, sandalwood sapwood has no scent, and a scent test is not reliable. A leaf and a colour do not prove a species. A trader’s label doesn’t either.')
         + IDENT, 'tell'),
    part('What if I’m offered red chandan wood or powder?',
         p('Ask the seller for papers showing where it came from, and check them with your State forest department before you pay. The leaf and colour clues can’t clear a purchase. We can’t say whether powder, beads or small pieces are treated differently from logs and wood. Don’t assume they are outside the rules. Ask the forest officer before you buy.'), 'offered'),
    part('Can you farm red sandalwood (red sanders)? Is it legal to grow, sell or export?',
         p('It is a controlled tree, so ask before you plant it: what you may plant, fell, move or sell depends on your State, and some of it needs a forest officer’s permission. Here is what we can source, as on 12 December 2026. It may be out of date next year.')
         + p('Red sanders is grown on private land in some States, but a seller’s word that wood is “cultivated” proves nothing; only the State’s own papers do. What a private grower may fell, move or sell depends on the State and needs permissions. We have not read those rules for any State except as summarised here.')
         + ul('<b>International trade.</b> Red sanders is in Appendix II of CITES, and India’s Environment Ministry says it is also scheduled under the Wildlife Protection Act (Down To Earth, 10 January 2022). Appendix II means trade needs permits. It does not mean no trade. The permits come from governments, not from the seller.',
              '<b>Conservation status.</b> The IUCN Red List moved red sanders from Endangered to Near Threatened in 2018, then back to Endangered in a 2021 assessment. That assessment found a decline of 50 to 80 per cent over three generations.',
              '<b>Export from India.</b> As news summaries reported DGFT’s notification of 4 November 2025, red sanders logs and roots can be exported only from cultivated land, only with a Restricted Export Authorisation, and within yearly State-wise quotas. Export of wild-grown wood is not allowed. We have not read the notification itself.',
              '<b>Andhra Pradesh.</b> As we read the Forest Department’s pages and a summary of the 1989 Possession Rules: an owner or stockist who takes possession of a consignment of red sanders wood must tell the Divisional Forest Officer within 24 hours (wood in actual domestic use is treated differently; don’t assume that covers you, ask the officer), felling on your own land needs the officer’s permission, and moving red sanders wood to another State needs the Principal Chief Conservator of Forests’ permission. We did not read the rules in full, and other States have their own.')
         + p(f'For anything about growing, felling, moving or selling red sanders, ask your State forest department and a lawyer. We are not giving legal advice. For sandalwood (chandan), see <a href="{G}is-sandalwood-farming-legal-in-india/">is sandalwood farming legal in India?</a> and <a href="/sandalwood-farming/">sandalwood farming by State</a>.'), 'law'),
    part('Which one does RISPL plant?',
         p('We plant white sandalwood, Santalum album (Indian sandalwood, chandan), with the host plants it needs. We do not plant red sanders.')
         + p('We have not researched growing red sanders for sale, so we do not advise for or against it.')
         + p(f'Red sandalwood is a different tree. If an offer, video or seller says “sandalwood”, ask for the Latin name. For what we do, see <a href="/services/sandalwood-planting/">Sandalwood Planting</a>.'), 'rispl'),
    part('What could we not confirm?',
         p('We could not confirm these four things:')
         + ul('The IUCN Red List entries for both trees: the Red List refused automated access, so we used a news report for red sanders and Wikipedia for white sandalwood.',
            'The text of the DGFT notification, the Andhra Pradesh possession rules and the 2003 circular, and the rules for private land in other States.',
            'Whether red sanders heartwood has any scent at all: we found one source that calls it non-fragrant and no test.',
            'Whether red chandan has ritual uses: some sellers say it does, but we found no reliable source, so the uses above leave it out.'), 'unsure'),
    part('Sources', src_details('All the sources, with what each one says', ''.join(src(*s) for s in SOURCES) + f'<li class="rw-cred">{CREDIT}</li>')
         + p('Not sure of a word? <a href="/learn/glossary/">Sandalwood words, explained</a> gives plain meanings.')
         + p('We read these on 12 December 2026.'), 'sources'),
]

PARTS.append(DEFS)
AFTER = ('New to this?', 'Start with the basics', '/learn/sandalwood-basics/', 'sprig')
TITLE = 'White vs Red Sandalwood (Red Sanders): The Difference | RISPL'
DESC = 'White sandalwood and red sandalwood (red sanders) are two different trees. How to tell them apart, and why red sanders farming is controlled.'

ARGS = ('sandalwood-or-red-sandalwood', 'Sandalwood or red sandalwood?', 'White sandalwood or red sandalwood (red sanders): what’s the difference?',
        'They’re two different trees. Sandalwood (chandan) is valued for its scent. Red sandalwood (rakta chandan) is valued for its red wood.',
        GLANCE + SHORT + INDEX, PARTS, AFTER, TITLE, DESC, 'long crore-g legal-g rw-g hl-g')

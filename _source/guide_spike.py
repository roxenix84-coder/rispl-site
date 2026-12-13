"""Learn guide: sandalwood spike disease. Copy: v3/learn-build/12-spike-disease/copy-en.md.
Held from going live until a plant pathologist checks it: see HOLD_PAGES in build.py. CSS: block-print/inner_p12.css (sp- classes).
"""
from guide_crore import OUT, p, part, ul
from kit import ARW
from guide_young import lead_dot
from vg import cards, defs, glance, index, lead_in, src_details, wide

G = '/learn/guides/'


def ul_dot(*items):
    """Lines that start with a label and a full stop, as numbered cards."""
    return cards(*map(lead_dot, items))


def ul_colon(*items):
    """Dated lines that start with a label and a colon, as cards."""
    return cards(*map(lead_in, items), cls='')


def ul_cards(*items):
    return cards(*items)


UPDATED = 'Written 12 December 2026. Sources change; check them before you rely on any one.'


# ---------------------------------------------------------------- drawing helpers (inline SVG, no text inside)
def _leaf(x, y, ang, ln, wd, cls):
    """One pointed leaf, base at (x, y), tip along the rotated up-axis."""
    return (f'<path class="{cls}" transform="translate({x:g} {y:g}) rotate({ang:g})" '
            f'd="M0 0 Q{wd:g} {-ln / 2:g} 0 {-ln:g} Q{-wd:g} {-ln / 2:g} 0 0Z"/>')


def _twig(pairs, gap, ln, wd, spread, cls, h=170, stem=3):
    """A vertical twig with leaves in opposite pairs, growing up from y=h."""
    out = [f'<path class="sp-stem" d="M60 {h} L60 {h - pairs * gap - 12}" stroke-width="{stem}"/>']
    for i in range(pairs):
        y = h - 10 - i * gap
        out.append(_leaf(60, y, spread, ln, wd, cls) + _leaf(60, y, -spread, ln, wd, cls))
    out.append(_leaf(60, h - pairs * gap - 4, 0, ln * .8, wd * .7, cls))
    return ''.join(out)


STAGES = [
    ('1', 'A healthy twig', 'Leaves in pairs, full size, green and flat. A healthy twig can carry flowers and fruit.', _twig(5, 28, 34, 11, 62, 'sp-ok')),
    ('2', 'Small, stiff leaves', 'New leaves are smaller, narrower and more pointed, and fewer each year. They turn pale or yellow.', _twig(4, 27, 22, 6, 52, 'sp-mid')),
    ('3', 'Bunched “spike” shoots', 'Short joints, so tiny leaves crowd together on a stiff, upright shoot. It bears no flowers.', _twig(10, 11, 13, 3.6, 24, 'sp-bad', stem=3.4)),
]
def _steps(cls, label, items, cap=''):
    """A step-through: the steps are a list (all shown without script); script adds Previous and Next and marks the step you are on."""
    lis = ''.join(f'<li class="hl-lift">{pic}<b>{h}</b><span>{t}</span></li>' for pic, h, t in items)
    ctl = (f'<div class="hl-ctl" hidden><button type="button" class="hl-btn" data-prev>Previous step</button><output class="hl-count">1 / {len(items)}</output>'
           '<button type="button" class="hl-btn" data-next>Next step</button></div>')
    return f'<figure class="dw hl-fig sp-st {cls}" data-see data-steps aria-label="{label}"><div class="wrap">{ctl}<ol class="hl-flow">{lis}</ol>{cap}</div></figure>'


PROGRESS = _steps('sp-st3', 'The three stages on the twig', [(f'<span class="sp-pic" aria-hidden="true"><svg viewBox="0 0 120 180" class="sp-art" focusable="false">{i}</svg></span>', h, t) for n, h, t, i in STAGES],
                  '<p class="sp-cap">A simple drawing from written descriptions, not a photograph. Colours are only a guide: healthy leaves are green, sick ones go pale or yellow. Real twigs vary.</p>')


def _tree(cls, spiky):
    """A tree with three branches. Healthy: full leaves. Infected: stiff upright shoots with crowded tiny leaves."""
    out = ['<path class="sp-stem" d="M60 172 L60 100 M60 124 L36 96 M60 118 L84 92" stroke-width="6"/>']
    if spiky:
        for bx, by in ((60, 100), (36, 96), (84, 92)):
            out.append(f'<path class="sp-stem" d="M{bx} {by} L{bx} {by - 34}" stroke-width="3"/>')
            out.extend(_leaf(bx, by - 4 - i * 4.4, a, 9, 2.6, cls) for i in range(7) for a in (-30, 30))
    else:
        for bx, by in ((60, 100), (36, 96), (84, 92)):
            out.extend(_leaf(bx, by - i * 3, a, 24, 8, cls) for i, a in enumerate((-60, -20, 20, 60)))
    return ''.join(out)


def _bug():
    """A leafhopper from the side: wedge body, pointed head to the right, folded wing, legs, a feeding mouthpart."""
    return ('<g class="sp-bug"><path d="M18 96 Q34 80 70 84 Q88 86 96 98 L88 104 Q60 110 18 96Z"/>'
            '<path class="sp-wing" d="M22 94 Q44 74 84 90 Q60 96 22 94Z"/>'
            '<path d="M44 106 L38 128 M58 107 L58 130 M74 104 L82 126 M88 102 L102 116 M96 99 L108 112" fill="none" stroke-width="2.6"/></g>')


SPREAD = [
    ('An infected tree', 'The germ lives in the tree’s food-carrying tubes (phloem).', '<svg viewBox="0 0 120 180" class="sp-art" aria-hidden="true" focusable="false">' + _tree('sp-bad', True) + '</svg>'),
    ('A sap-sucking insect', 'It feeds on the infected tree and takes up the germ. After a delay, it can pass the germ on when it feeds on a healthy tree.', '<svg viewBox="0 0 120 180" class="sp-art" aria-hidden="true" focusable="false">' + _bug() + '</svg>'),
    ('A tree the insect has fed on', 'It may show no sign for months or years. Then the leaves change.', '<svg viewBox="0 0 120 180" class="sp-art" aria-hidden="true" focusable="false">' + _tree('sp-ok', False) + '</svg>'),
]
SPREAD_FIG = _steps('sp-st3', 'How the germ spreads, in three steps', [(f'<span class="sp-pic" aria-hidden="true">{svg}</span>', h, t) for h, t, svg in SPREAD],
                    '<p class="sp-cap">Joined roots and infected plant material can also pass it on.</p>')

FLOW = [('Suspect', 'Small, stiff, bunched leaves on one or more trees.'), ('Record', 'Dated photos, the tree’s place, a note of what you see.'),
        ('Report', 'Tell the State forest department and a plant-disease specialist.'), ('Confirm', 'A specialist takes samples; a lab test gives the answer.')]
FLOW_FIG = _steps('sp-st4', 'What to do, in four steps', [('', h, t) for h, t in FLOW])

# ---------------------------------------------------------------- the two warnings, first on the page; then the glance strip
WARN = ('<section class="sp-warn wrap" aria-labelledby="sp-wh"><h2 id="sp-wh">Before anything else</h2><ul class="hl-cards sp-warns">'
        '<li><b>Don’t treat the tree yourself: no antibiotics, no spraying.</b></li>'
        '<li><b>Don’t cut it without the forest department’s permission.</b></li></ul></section>')
GLANCE = glance('sp-gl', '', [('0 to 18%', 'spike in one survey of 24 plantations in southern Karnataka, as cited in a 2023 review. Most sites were under 2 per cent.', True),
                              ('2 to 3 years', 'IWST says an infected tree dies in about this time.', True),
                              ('Lab test', 'is the only proof. Looking at the leaves can’t confirm it, because other problems look alike.', False)], long=True)

# ---------------------------------------------------------------- short answer
SHORT = ('<section class="short-ans wrap" id="short-answer"><h2>What is sandalwood spike disease? The short answer</h2>'
         '<p>It is a disease of sandalwood trees caused by a tiny germ called a phytoplasma, which is carried from tree to tree by sap-sucking insects.</p><ul class="hl-cards hl-facts">'
         '<li class="hl-lift"><b>The sign:</b> new leaves get smaller, stiffer and more crowded until the shoots look like spikes.</li>'
         '<li class="hl-lift"><b>How common:</b> one survey of 24 plantations in southern Karnataka found 0 to 18 per cent; most sites were under 2 per cent (as cited in a 2023 review; it does not say who owned them).</li>'
         '<li class="hl-lift"><b>What to do:</b> photograph it, note where it is, and tell the State forest department and a specialist.</li>'
         '<li class="hl-lift"><b>The proof:</b> only a lab test, read by a plant pathologist, can confirm it. Other problems look alike.</li>'
         '<li class="hl-lift"><b>If someone says your trees have it:</b> ask what test they used and for the lab report in writing. Don’t sell, cut or cut your price on their word.</li>'
         '<li class="hl-lift"><b>The result:</b> IWST, the forest research institute at Bengaluru, says the tree dies in about 2 to 3 years, and a 2023 review says young trees die within a year or two. A 1931 government report said a spiked tree had never been known to recover. IWST says no permanent remedy has been prescribed.</li>'
         '</ul><p><a class="link" href="#if-you-suspect">What to do, step by step</a></p>'
         f'<p class="upd">{UPDATED}</p></section>')

PARTS = [
    wide('What causes sandalwood spike disease?', p('A phytoplasma, a kind of bacterium with no cell wall that lives only inside a plant’s food-carrying tubes (the phloem) and inside insects. It can’t be grown in a dish, which makes it hard to study.')
         + '<details><summary>For students: how the germ is named</summary>' + p('Scientists name it by the code of its ribosomal RNA gene, its 16S group. A 2023 review (Selvaraj and others, Indian Journal of Entomology) says the sandalwood germ is ‘Candidatus Phytoplasma asteris’, subgroup 16SrI-B. In the 16 gene sequences it lists, 15 sit there. One sample, from Marayoor in Kerala, falls close to a different group, and the review’s abstract also names 16SrXI-B. Very few sequences exist, and a 2016 review says the 16SrI-B identity was confirmed by only one group, so we leave the exact group open.')
         + p('Before 1969 people argued about the cause: a virus, bad sap flow, even the soil. That year three research groups saw phytoplasma-like bodies in the phloem of spiked trees under an electron microscope.') + '</details>', 'cause'),
    wide('How does spike disease spread?', p('Mainly by insects that suck sap, and also through joined roots and infected plant material. A leafhopper feeds on an infected tree, picks up the germ, and passes it on when it feeds on a healthy one.')
         + SPREAD_FIG
         + ul_dot('Insects. Reports name several leafhoppers: Moonia albimaculata, Coelidia indica and Nephotettix virescens (shown by a transmission experiment in 1978). The review says some of these need further confirmation, and that there have been few vector studies since the 1980s, so which insects matter most is not settled. IWST’s own page names Nephotettix virescens and says other insects may also carry it.',
              'Roots. The review says the roots of neighbouring sandalwood trees can graft together through their feeding organs (haustoria), and puts this route at up to 6 to 7% of spread.',
              'Other plants. The review says other plants near sandalwood can carry the germ and help it survive: Lantana and Pongamia (karanj) are reported as carriers that show no sign, and periwinkle, Dodonaea and a wild jujube (Ziziphus) have shown spike-like signs. Pongamia and Lantana are also used as host plants. We found no study that says they cause spike in a plantation, and the old reports on hosts and spike disagree. Ask a specialist before you change your host plants. <a href="' + G + 'sandalwood-host-plants/">What are sandalwood host plants?</a>',
              'Time. The germ can sit in a tree for months or years before any sign. A tree that looks healthy may already be infected.'), 'spread'),
    wide('Where has spike disease happened in Karnataka and Kerala?', p('Yes, in both Karnataka and Kerala. The record goes back more than a century, and it was still being reported at the Marayoor sandalwood reserve in Kerala in 2022.')
         + ul_colon('1899: first reported in Coorg (now Kodagu), Karnataka. Over a million infected trees were removed in the old Mysore and Coorg states between 1903 and 1916, as a 2016 review reports it, repeated in 2023.',
              'Since the 1990s: reports from both States. A 2023 review says it significantly affects sandalwood production in Kerala and Karnataka, and that incidence in Karnataka and other parts of South India has risen since 1990. It also quotes a 1998 paper that Karnataka’s growing stock was reduced by 25% compared with two decades earlier. We could not tell what forest or area that counts.',
              'About 1999 to 2000: a thesis (Shafiullah, 2001), read through our records, gave spike in 27.85 per cent in the Mysore division and 0.76 per cent in Dharmapuri. By site it ranged from 13.5 per cent at one Mysore plantation to 53 per cent at Chamundi Hills. These are old counts from specific places.',
              'Plantations: a survey of 24 sandal plantations in five districts of southern Karnataka (Murali and others, 2019, as cited in the 2023 review) found spike ranging from 0 to 18 per cent. Most sites were low: the next highest was 1.65 per cent and the lowest 0.33 per cent. The 18 per cent was in Sira taluk, Tumakuru. The review does not say who owned the plantations or what the percentage counts.',
              'Kerala, May 2022: a news report says the State planned to cut about 2,000 infected trees in the Marayoor sandalwood reserve, a government forest, and that the disease had affected trees there for about 40 years. The Forest Minister called cutting the infected trees “currently the only option to contain the spread”, as the report quotes him.')
         + p('These are single studies and reports from different years. They don’t give a rate for your land.'), 'where'),
    wide('What are the signs and symptoms of spike disease, stage by stage?', p('Smaller, stiffer, more crowded leaves, getting worse year by year. The disease can start at any age of the tree.')
         + PROGRESS
         + '<ul class="hl-cards hl-pts">'
         + '<li class="hl-lift"><b>Early.</b> <span class="sp-ref">(drawing 2)</span> Signs often show first on one branch. New leaves are smaller, narrower and more pointed, and fewer each year, and turn pale or yellow, sometimes with a purple tinge. The rest of the tree can look normal.</li>'
         + '<li class="hl-lift"><b>Middle.</b> <span class="sp-ref">(drawing 3)</span> Shoots stand stiff and upright, crowded with tiny leaves, like a spike. The sick part doesn’t flower or fruit, while healthy branches still may.</li>'
         + '<li class="hl-lift"><b>Late.</b> <span class="sp-ref">(no drawing for this stage)</span> The joints on the twigs get shorter as it goes on. The twigs become bushy, the yellow leaves turn reddish shortly before death, and branches die back. The 2023 review says that in the rosette form the tree’s links to its host plant break; in the drooping form they don’t. IWST says the tree dies in about 2 to 3 years. The 2023 review says young trees generally die within a year or two of the first spike.</li></ul>'
         + p('These three stages are our grouping of the written descriptions. The sources don’t set fixed stages, and a tree may not follow them in order.')
         + p('The 2023 review describes two forms: a rosette spike, which is commoner, and a drooping “pendulous” spike with no rosettes in the young leaves. It also says that even after infection, signs can take months or years to appear.'), 'signs'),
    wide('What else looks like spike?', p('A missing host plant, too little or too much water, poor soil, pests and heat can all give small, pale or yellow leaves. Look before you decide. Yellowing alone is not a sign of spike. The sign that should make you suspect it is stiff, upright shoots with short joints and crowded small leaves, usually on part of the tree first. Our guide to why young plants die takes the causes in order.')
         + p(f'<a href="{G}why-young-sandalwood-plants-die/">Why do young sandalwood plants die, and how do you save them?</a>')
         + p('One record of an IWST paper (1998) mentions “spike-like” trees in Madhya Pradesh that were suffering from fire, drought and borers, not the disease. The only way to tell is a test.'), 'lookalike'),
    wide('How is spike disease confirmed?', p('By a lab test on a sample, read by someone trained in plant disease, such as a plant pathologist in a research institute or agricultural university. Looking at the leaves isn’t enough. We have not confirmed that any institute takes samples from farmers.')
         + ul_dot('PCR. The usual test looks for the germ’s DNA. The 2023 review rates PCR as the more reliable test, and describes a two-round version (“nested PCR”) on the 16S gene. A later step reads the DNA code to name the group.',
              'ELISA. A test that uses antibodies to find the germ’s proteins. It can miss the germ when there is little of it, and it needs good antibodies.',
              'Why a test is hard. The review says the germ is hard to detect because there is little of it, it varies by season, and it is unevenly spread in the tree. It can miss a symptomless branch.',
              'Older tests. Passing the germ to a test plant such as periwinkle through a dodder vine, and electron microscopy, were used. The review calls such tests slow and ambiguous.')
         + p('Taking a sample in the right way matters, so don’t cut branches yourself to send. Ask the specialist what they want.'), 'confirm'),
    wide('Can spike disease be treated or controlled?', p('No treatment is proven, as far as the sources we could open show. IWST says “no permanent remedial measures have been prescribed”. A 1931 government report said a spiked tree had never been known to recover; time to death ran from 2 to 36 months, and young plants died sooner. Here is each idea and how well it is backed:')
         + '<div class="tbl" tabindex="0" role="region" aria-label="Control options and how strong their sources are"><table class="sp-tbl"><caption class="vh">Control options and how strong their sources are</caption>'
         '<thead><tr><th scope="col">Idea</th><th scope="col">How strong</th><th scope="col">What the sources say</th></tr></thead><tbody>'
         '<tr><th scope="row">Remove infected trees</th><td><span class="sp-lab">How strong: </span>History and an official statement; we found no trial that shows how well it works. These were government actions on forest land. On private land, felling needs the forest department’s permission: see the next section.</td><td><span class="sp-lab">What the sources say: </span><b>Not for you to do on your own.</b> Done at large scale in 1903 to 1916 in Mysore and Coorg, as reported. In May 2022 Kerala’s Forest Minister called it the only current option at Marayoor, as a news report quotes him.</td></tr>'
         '<tr><th scope="row">Antibiotic treatment (not for farm use)</th><td><span class="sp-lab">How strong: </span>Do not use. Not a farm treatment. Any trial would be run by a specialist, not by a landowner. Don’t inject or spray antibiotics yourself.</td><td><span class="sp-lab">What the sources say: </span>A 2016 review, citing a 1980 review, says tetracycline did best of the chemicals tried (the review’s words). The same review says using it over a large forest area is impractical. A 1970 paper looked at tetracycline-treated spiked trees under a microscope; we read only its title. We found no field trial we could open.</td></tr>'
         '<tr><th scope="row">Kill the insects</th><td><span class="sp-lab">How strong: </span>Idea only; no trial, and the main insects aren’t settled. Don’t spray on your own: it may kill harmless or helpful insects and harm the host plants.</td><td><span class="sp-lab">What the sources say: </span>Several leafhoppers can carry it, some of the named ones still need confirmation, and there have been few vector studies since the 1980s. We found no field trial of insect control that cuts spike.</td></tr>'
         '<tr><th scope="row">Resistant or disease-free plants</th><td><span class="sp-lab">How strong: </span>Research. We know of no certified spike-resistant planting stock on sale.</td><td><span class="sp-lab">What the sources say: </span>In Marayoor, Kerala, researchers followed trees that survived spike and multiplied them (Balasundaran, 1999). A 2016 review says tissue culture to make disease-free clones, and transgenic work, “may be the only realistic solutions”.</td></tr>'
         '</tbody></table></div>'
         + p('If anyone offers you a cure, tonic, injection or spray for spike, ask for the trial report. We found no trial that shows one works.')
         + p('A 2020 review (Mondal, Sundararaj and Yashavantha Rao, Forest Pathology) is titled “A critical appraisal on the recurrence of sandalwood spike disease and its management practices”. We could read only its abstract, so no line here rests on it.'), 'treat'),
    wide('Do I need permission to remove a spiked tree?', p('Yes, in the States whose rules we have read. A sandalwood tree is not yours to cut on your own, even a sick one. Ask the forest department first.')
         + ul_dot('Karnataka. The holder may not fell the tree except under the rules. You apply to the Range Forest Officer, who visits and asks the revenue office; the Deputy Conservator of Forests decides. The rule says permission “shall not ordinarily be refused” if the tree has fallen, is a danger to life or property, or must go to extend cultivation or for any other reason, whatever its age. We found no rule about diseased trees in particular.',
              'Kerala. As we read the 2005 Act, only the Forest Department may cut or remove a sandalwood tree on private land. Its rules may have changed in 2025 and 2026, and we couldn’t confirm.',
              'Tamil Nadu. The forest department cuts the tree.')
         + p(f'This is our reading of the State pages, not legal advice. <a href="{G}is-sandalwood-farming-legal-in-india/">Is sandalwood farming legal in India?</a> and <a href="/sandalwood-farming/karnataka/">Karnataka, step by step</a> have the detail. For other States, ask your forest office; our State pages and the legal guide say what we found. Ask a lawyer before you cut.'), 'permission'),
    wide('What should I do if I think a tree has spike?', p('Suspect, record, report, confirm. Don’t treat or cut the tree yourself, and ask first.')
         + FLOW_FIG
         + '<ul class="hl-cards hl-pts">'
         + '<li class="hl-lift"><b>Told it’s spike?</b> If someone has told you a tree has spike, ask what test they used. Looking at the leaves can’t confirm it. Ask for the lab report in writing.</li>'
         + '<li class="hl-lift"><b>Record.</b> Take dated photos of the whole tree, the twig, and a healthy tree for comparison. Note the row, the planting date and the host plant.</li>'
         + '<li class="hl-lift"><b>Report.</b> Contact the forest department and a plant-pathology specialist (below). Describe the signs. Tell them how many trees, and whether other plants around are sick.</li>'
         + '<li class="hl-lift"><b>Confirm.</b> Let the specialist take the sample and the test. Keep records of what they say, and ask for the answer in writing if you can.</li>'
         + '<li class="hl-lift"><b>In the meantime.</b> Don’t take cuttings from the tree, and don’t move plants from that area to others. These are sensible cautions, not tested rules.</li>'
         + '<li class="hl-lift"><b>Many trees?</b> Walk the rows, tag trees with small stiff leaves, photograph each, and note the count and block. This is a sensible caution, not a tested rule.</li>'
         + '<li class="hl-lift"><b>Don’t treat it yourself.</b> No antibiotic or spray is proven for this disease. Don’t cut the tree without the forest department’s permission.</li></ul>'
         + p(f'Not spike? The young-plants guide covers the other causes. <a href="{G}how-long-sandalwood-takes/">How long sandalwood takes</a> covers the years a tree needs. <a href="{G}young-sandalwood-care/">How to care for young sandalwood</a> covers the first years.'), 'if-you-suspect'),
    wide('Who can I contact about spike disease?', p('Start with your State forest department, and a forest research or agricultural institute. We checked their public websites on 12 December 2026. We don’t give phone numbers here, because we can’t keep them checked.')
         + ul_cards('IWST, Bengaluru (Institute of Wood Science and Technology, a body under ICFRE). Its website, <a class="link" href="https://iwst.icfre.gov.in">iwst.icfre.gov.in ' + OUT + '</a>, has a “Contact us” menu with an “Askus” page, and its research list has a Forest Protection area that covers pests and diseases. We found no helpline or sample-testing service.',
              'Your State forest department. In Karnataka, the Range Forest Officer for your area, through the department’s website <a class="link" href="https://aranya.gov.in">aranya.gov.in ' + OUT + '</a> (use its Contact page and the Divisions list). In other States, your local forest office.',
              'A plant-pathology department at a forestry college or agricultural university. The spike studies we cite came from IWST, the University of Agricultural Sciences, Dharwad, its College of Forestry at Sirsi, and the Kerala Forest Research Institute. We haven’t confirmed that any of them takes enquiries from farmers.',
              'In Kerala, the Kerala Forest Research Institute, Peechi (<a class="link" href="https://kfri.res.in/contact/">kfri.res.in ' + OUT + '</a>, Contact page), which worked on spike at Marayoor. We haven’t confirmed that it takes farmers’ enquiries.')
         + p('If none of these will take a sample, don’t be put off. Your State forest department is the next step: keep your dated photos and notes, and ask your local forest office again. This is our suggestion.')
         + p('If RISPL already looks after your plantation, tell your RISPL contact what you see. We don’t diagnose spike, and we can’t promise to treat it. We will point you to the forest department and a specialist. <a href="/services/plantation-care/">Plantation Care</a> keeps a regular record of your trees, which helps you notice a change early.'), 'contact'),
    wide('Sources', src_details('All 9 sources, with what each one says', ''.join(
        f'<li>{"<a class=link href=" + chr(34) + u + chr(34) + ">" + n + " " + OUT + "</a>" if u else "<b>" + n + "</b>"}<span>{w}</span></li>' for n, w, u in [
            ('Selvaraj, Suryanarayana, Venkataravanappa, Rao and Mandal, “Diagnosis of phytoplasma associated with the sandalwood spike disease”, Indian Journal of Entomology 85(4), 2023', 'A review. Read in full. The main source for cause, signs, spread, incidence and tests. The group naming (16SrI-B and 16SrXI-B) is from its abstract.', 'https://indianentomology.org/index.php/ije/article/download/456/1165/6688'),
            ('IWST, “Pest and Disease” page (Silviculture of Sandal), undated', 'Read on 12 December 2026. Signs, vector, and the line that no permanent remedial measures have been prescribed.', 'https://iwst.icfre.gov.in/database/SIS/silviculture/Pest%20&%20Disease.html'),
            ('Teixeira da Silva, Kher, Soner and Nataraj, “Sandalwood spike disease: a brief synthesis”, Environmental and Experimental Biology 14, 2016', 'A brief review. Abstract read. Cited here for the group and for tissue culture and transgenic work as realistic routes; other lines are from our records of it.', 'https://eeb.lu.lv/EEB/201612/EEB_XIV_Teixeira_da_Silva_B.shtml'),
            ('Balasundaran, “Identification of spike disease resistant sandal trees and their clonal multiplication”, 1999 conference paper', 'Abstract read through a database record. Survivors at Marayoor, Kerala, followed and multiplied.', 'https://agris.fao.org/search/zh/records/6474739f425ec3c088f34b7e'),
            ('The News Minute, “Kerala’s Marayoor sandalwood hit by spike disease, 2000 infected trees to be cut”, 18 May 2022', 'A news report. The numbers and the Minister’s words are as it reports them. It doesn’t say what permission is needed.', 'https://thenewsminute.com/amp/story/kerala/kerala-s-marayoor-sandalwood-hit-spike-disease-2000-infected-trees-be-cut-164099'),
            ('Government of India, Investigations on the Spike-Disease of Sandal, 1931; Shafiullah, thesis, University of Agricultural Sciences, Dharwad, 2001; an IWST paper in ACIAR Proceedings 84, 1998', 'Read through our project’s records, not opened here. Source of the thesis counts, the “spike-like” trees in Madhya Pradesh, and the 1931 finding that a spiked tree was never known to recover, with 2 to 36 months to death.', ''),
            ('Hull, Plaskitt, Nayar and Ananthapadmanabha, Journal of the Indian Academy of Wood Scientists 1(1), 1970', 'Electron microscopy of alternate hosts of the spike germ and of tetracycline-treated trees. Title only, from the 2023 review’s reference list; the review cites it for its alternate-host list. We haven’t read it.', ''),
            ('Mondal, Sundararaj and Yashavantha Rao, Forest Pathology, 2020', 'A review of spike recurrence and management. Abstract only; no line here rests on it.', ''),
            ('Karnataka, Kerala and Tamil Nadu State pages on this site, and the legal guide', 'Our reading of the rules, last checked November 2026.', G + 'is-sandalwood-farming-legal-in-india/'),
        ])) + p('Words explained: <a href="/learn/glossary/#t-phytoplasma">see the glossary</a>.') + p('We found no count of spike on private plantations across Karnataka or Kerala, no field trial of antibiotics or insect control, and no photograph of spike we could rightly use here, so the drawings are our own and simple.'), 'sources'),
    defs('Phytoplasma', 'IWST', 'Range Forest Officer', 'Deputy Conservator of Forests'),
]

INDEX = index((('cause', 'Cause'), ('spread', 'Spread'), ('where', 'Where it has been'), ('signs', 'Signs'), ('lookalike', 'Look-alikes'), ('confirm', 'Confirming it'), ('treat', 'Control'), ('permission', 'Permission to cut'), ('if-you-suspect', 'What to do'), ('contact', 'Who to contact'), ('sources', 'Sources')))
AFTER = ('Seeing small, stiff leaves?', 'Why do young plants die?', G + 'why-young-sandalwood-plants-die/', 'sprig')
ARGS = ('sandalwood-spike-disease', 'Spike disease', 'Sandalwood spike disease: what it is, how to spot it, and what to do',
        'Spike disease is a lethal sandalwood disease caused by a phytoplasma and carried by insects. Here is what it looks like at each stage, how a specialist confirms it, what the sources say about control, and who to contact.',
        WARN + GLANCE + SHORT + INDEX, PARTS, AFTER, 'Sandalwood Spike Disease: Symptoms and What to Do | RISPL',
        'Sandalwood leaves small, stiff or bunched? Spike disease symptoms by stage, how it is confirmed, what to do and who to contact.', 'long crore-g legal-g sp-g hl-g')

"""Learn guide: how long sandalwood takes, and when it has heartwood (merges how-long-sandalwood-takes and when-is-sandalwood-mature).
Copy: v3/learn-build/07-how-long-heartwood/copy-en.md. Held from going live until a scientist checks its figures and a lawyer reads its State-rule lines: see HOLD_PAGES in build.py.
Three drawings: heartwood in cross-sections at several ages, four sources and four ages, and how a core sample is taken.
"""

from guide_crore import ARW, OUT, p, part, ul
from kit import pic
from pages_services import trunk_edge
from vg import TAGS, cards, defs, evidence, index, lead_in, tag, wide  # the shared kit's builders

G = '/learn/guides/'
SCALE = 32  # years across the range chart


# ------------------------------------------------------------------ drawing 1: heartwood inside the trunk, at several ages
# age, heartwood width as a share of the trunk's width (None = no heartwood, 'q' = first reports, size not given), words under it, who found it
CUTS = [
    ('From year 4', 'q', 'The earliest reports', 'Some trees. How much was not given.'),
    ('8 years', .297, 'Queensland, watered', '58% of trees had some. The paper reports an average of about 30% of the core and doesn’t say whether trees with none were counted as zero (this is a preprint, a paper shared before other experts have checked it).'),
    ('8 years', None, 'One Karnataka plantation', 'None in cores from the few trees over 30 cm round (girths there ran from 13.9 to 31.2 cm; abstract only).'),
    ('About 10 years', .505, 'Karnataka farms, by scan', 'By electrical scan, not checked against cut trees. About half the trunk’s width, on average over 73 plots.'),
    ('14 years', .518, 'Kununurra, Western Australia, watered', 'About half the width, measured 30 cm above the ground (a third of the cross-section, in the paper’s count). 4 of 20 trees had none (some reports say 5).'),
    ('20 years', .421, 'A Karnataka research collection', 'Drawn for a tree that has heartwood: on average 4.8 cm across in a trunk of 11.5 cm. 15 of 111 trees had none.'),
]


def cut(i, share):
    shape = f'<path class="hl-sap" d="{trunk_edge(100, 1 + i * .9)}"/>'
    if share == 'q':
        shape += f'<circle class="hl-q" cx="120" cy="120" r="17"/>'
    elif share:
        shape += f'<path class="hl-heart" d="{trunk_edge(100 * share, 1.6 + i * .7)}"/>'
    return f'<svg viewBox="0 0 240 240" aria-hidden="true" focusable="false">{shape}</svg>'


def cuts_label():
    bits = []
    for age, share, where, what in CUTS:
        bits.append(f'{age}: {where}. {what}')
    return ('Six cut trunks, each from a different study, with the dark heartwood in the middle. ' + ' '.join(bits)
            + ' They are not one tree growing: the share of heartwood changes from place to place.')


READ_AGES = [4, 8, 8, 10, 14, 20]  # the age each CUTS reading was taken at, for the year slider
TL_MAX = 30


def stage(i, c):
    a, s, w, t = c
    return (f'<li class="hl-st" style="--n:{i}" data-see data-age="{READ_AGES[i]}"><div class="hl-disc">{cut(i, s)}</div>'
            f'<div class="hl-sx"><b>{a}</b><em>{w}</em><span>{t}</span></div></li>')


GROWTH = ('<figure class="dw hl-fig hl-tl" aria-labelledby="tl-cap" data-years><div class="wrap">'
          '<p class="hl-cap" id="tl-cap"><b>Heartwood inside the trunk, at several ages</b><span>Each circle shows the heartwood’s width as a share of the trunk’s width. Each comes from a different study, so they are not one tree growing, and two are from watered Australian stands. They show that the share changes from place to place. They are not a timetable. The circle for Queensland is drawn at the paper’s average.</span></p>'
          '<div class="hl-slider" data-years-ui hidden><label for="hl-age">Years after planting</label>'
          f'<div class="hl-sl"><input type="range" id="hl-age" min="0" max="{TL_MAX}" step="1" value="8">'
          '<span class="hl-marks" aria-hidden="true">' + ''.join(f'<i style="left:{a / TL_MAX * 100:.2f}%"></i>' for a in sorted(set(READ_AGES))) + '</span></div>'
          '<output for="hl-age" class="hl-age">8</output>'
          '<p class="hl-hint">Drag or use the arrow keys. The dots mark ages that a study reported.</p></div>'
          '<div class="hl-view" role="status" hidden></div>'
          '<p class="hl-nodata" hidden>No study on this page reports exactly this age. The dots on the line show the ages that have one.</p>'
          '<ol class="hl-spine" aria-label="Six cross-sections, each from a different study">' + ''.join(stage(i, c) for i, c in enumerate(CUTS)) + '</ol>'
          '<p class="hl-key"><span><i class="hl-k hl-ks"></i>Sapwood, the pale outer wood</span><span><i class="hl-k hl-kh"></i>Heartwood, the dark scented core</span><span><i class="hl-k hl-kq"></i>Reported, size not given</span></p></div></figure>')


# ------------------------------------------------------------------ drawing 2: four sources, four ages
AGES = [('Rai, 1990', 'When heartwood generally starts', 10, 13, '10 to 13 years', 'start'),
        ('IWST economics model, 2018', 'A cost model’s harvest age, chosen because guarding costs rise after 15', 15, 15.5, '15 years', ''),
        ('An IWST scientist, Down To Earth (Hindi), 30 April 2025', 'Heartwood needs at least this long to develop fully', 20, 25, 'at least 20 to 25 years', 'open'),
        ('A Karnataka forest official, Deccan Herald, 13 February 2022', 'How long good-quality heartwood takes', 25, 30, '25 to 30 years', '')]


# ------------------------------------------------------------------ drawing 3: how a core sample is taken
STEPS = [('A height is chosen', 'Studies cored at 20 cm, 30 cm and breast height.'),
         ('The borer is turned in', 'The hollow steel bit goes to the middle of the trunk.'),
         ('The core is taken out', 'The extractor is slid in beside the core, the borer is turned back a little to snap the core free, and both are drawn out.'),
         ('The core is read', 'It is about 5 mm wide. Pale sapwood, dark heartwood. Each band is measured.'),
         ('The hole is closed', 'IWST waxes it. We found no study of whether this helps. Studies take a second core at right angles.')]
CORE_SVG = ('<svg viewBox="0 0 520 210" aria-hidden="true" focusable="false">'
            f'<g class="hl-disc2" transform="translate(14 4) scale(.8)"><path class="hl-sap" d="{trunk_edge(100, 1.2)}"/><path class="hl-heart" d="{trunk_edge(44, 2)}"/></g>'
            '<circle class="hl-sel" cx="110" cy="100" r="104"/>'
            '<g class="hl-bit"><rect x="0" y="96" width="112" height="9" rx="2"/><rect x="0" y="82" width="9" height="37" rx="2"/>'
            '<rect class="hl-rod" x="12" y="99" width="98" height="3" rx="1"/></g>'
            '<circle class="hl-wax" cx="34" cy="100" r="6"/>'
            '<path class="hl-pull" d="M130 100h96"/><path class="hl-pull hl-head" d="M218 93l12 7-12 7"/>'
            '<g class="hl-strip"><rect class="hl-bk hl-bd" data-band="bk" x="250" y="88" width="11" height="24"/><rect class="hl-sap hl-bd" data-band="sap" x="261" y="88" width="88" height="24"/><rect class="hl-heart hl-bd" data-band="heart" x="349" y="88" width="77" height="24"/></g>'
            '</svg>')

BANDS = [('bk', 'Bark', 'The outer skin, drawn thinner than real bark and not to scale.'),
         ('sap', 'Sapwood', 'The pale wood under the bark.'),
         ('heart', 'Heartwood', 'The dark, scented core. This is the part that is sold.')]

SAMPLE = ('<figure class="dw hl-fig hl-core" data-see data-steps aria-label="How a core sample is taken"><div class="wrap"><p class="hl-cap"><b>How a core sample is taken</b><span>How a trained person takes a core from a standing tree. The tree stays where it is.</span></p>'
          '<p class="hl-warn">This shows what the work involves. It is not a how-to. Every hole is a wound, and we found no study of what coring does to a sandalwood tree. Don’t drill your own trees: ask who will do it. An ordinary drill bit gives shavings, not a core, and can’t show how wide the heartwood is. If a tree has already been drilled, don’t drill it again, because a second hole is a second wound. Ask an experienced person to look at it.</p>'
          f'<div class="hl-draw">{CORE_SVG}</div>'
          '<p class="hl-key hl-bands"><span data-band-key="bk"><i class="hl-k hl-kb"></i>Bark</span><span data-band-key="sap"><i class="hl-k hl-ks"></i>Sapwood</span><span data-band-key="heart"><i class="hl-k hl-kh"></i>Heartwood</span></p>'
          '<ul class="hl-binfo" aria-live="polite">' + ''.join(f'<li data-band-info="{k}"><b>{n}</b> <span>{t}</span></li>' for k, n, t in BANDS) + '</ul>'
          '<div class="hl-ctl" hidden><button type="button" class="hl-btn" data-prev>Previous step</button><output class="hl-count">1 / 5</output><button type="button" class="hl-btn" data-next>Next step</button></div>'
          '<ol class="hl-flow">' + ''.join(f'<li class="hl-lift">{"<b>" + h + "</b><span>" + t + "</span>"}</li>' for h, t in STEPS) + '</ol><p class="hl-note">These steps are the general method for any tree. IWST describes it for sandalwood in less detail.</p></div></figure>')

# ------------------------------------------------------------------ the short answer
SHORT_P = 'We found no study that followed the same Indian farm trees over the years to see when heartwood forms. Published harvest ages, 15 to 30 years or more, are opinions, cost assumptions and a few studies, many from watered plantations in Australia. Heartwood, the dark scented core that is sold, can start forming from about the 4th to the 13th year. The age differs from tree to tree, and some trees form little or none.'
FACTS = ['When it starts: reports of the first heartwood run from the 4th to the 13th year. Some Karnataka farm trees show it by about 10 years.', 'When to harvest: an IWST (Institute of Wood Science and Technology, Bengaluru) cost model used 15 years. An IWST scientist said in 2025 that heartwood needs at least 20 to 25 years. IWST’s 2021 review suggests 20 to 30.', 'Why trees differ: in one Karnataka research collection of 111 trees at about 20 years, 15 had none.', 'Checking: a core sample can show whether a standing tree has heartwood. It can’t tell you the oil, and no method is proven for Indian plantations.']
YOU = ['If you haven’t planted yet: no study can say when trees on your land will have heartwood. Published harvest ages start at 15 years and go past 30, and some trees form little or none. Plan for the long end, not the short. See <a href="/learn/is-sandalwood-farming-worth-it/">Is sandalwood farming worth it?</a>', 'If your trees are about 8 years old: some have a little heartwood and some have none yet. In Queensland cores, 58% of 8-year trees had some; in one Karnataka plantation, none of the few trees over 30 cm round did; in farm cores at Haveri, trees of 5.5 to 9 years averaged 14.5% heartwood, from small groups. Only a check on your own trees can say. Don’t drill them yourself.', 'If your trees are 10 to 15 years old: in the studies we found, most cored trees had some heartwood by 12 to 14 years (2.5% had none at 12 years and 9.4% at 14 in one preprint; 4 of 20 had none at 14 in Western Australia), but those were watered or managed stands, and at 16 years the heartwood in 32 felled trees ran from none to 30 kg a tree. We found no count from an Indian farm at 12 to 14 years. Only a check on your own trees can say.']

GLANCE = ('<section class="hl-glance wrap" aria-labelledby="hl-gl"><div class="hl-gbox"><div class="hl-ghead"><h2 id="hl-gl">At a glance</h2>'
          '<div class="hl-share" data-share hidden><button type="button" class="hl-btn" data-copy>Copy the answer</button><a class="hl-btn hl-wa" data-wa href="https://wa.me/">Share on WhatsApp</a><span class="hl-toast" role="status" data-toast>Copied</span></div></div>'
          '<div class="hl-ruler" data-see aria-hidden="true"><div class="hl-rw"><span class="hl-rl">Heartwood first reported</span><span class="hl-rt"><i class="hl-ra" style="left:12.5%;width:28.13%"></i></span></div>'
          '<div class="hl-rw"><span class="hl-rl">Harvest ages people give</span><span class="hl-rt"><i class="hl-rb" style="left:46.88%;width:53.12%"></i></span></div>'
          '<div class="hl-rw hl-rx"><span class="hl-rl">Years after planting</span><span class="hl-rt hl-ax">' + ''.join(f'<em style="left:{y / SCALE * 100:.2f}%">{y}</em>' for y in (0, 10, 20, 30)) + '</span></div></div>'
          '<ul class="hl-stats"><li><b data-count>Year 4 to 13</b><span>when heartwood is first reported</span></li>'
          '<li><b data-count>15 to 30+</b><span>years: the harvest ages people give. They are opinions and plans, not measurements.</span></li>'
          '<li><b data-count>15 of 111</b><span>trees had no heartwood at about 20 years, in one Karnataka research collection.</span></li></ul></div></section>')

PICKS = ['Not planted yet', 'Trees about 8 years old', 'Trees 10 to 15 years old']
SHORT = ('<section class="short-ans wrap" id="short-answer"><h2>The short answer</h2>'
         f'<p>{SHORT_P}</p>'
         '<ul class="hl-cards hl-facts">' + ''.join(f'<li class="hl-lift">{lead_in(t)}</li>' for t in FACTS) + '</ul>'
         '<p class="hl-pickq" id="hl-pq"><b>Which describes you?</b></p>'
         '<div class="hl-pick" role="group" aria-labelledby="hl-pq" hidden>' + ''.join(f'<button type="button" class="hl-btn" aria-pressed="false" data-to="you{i}">{t}</button>' for i, t in enumerate(PICKS)) + '</div>'
         '<ul class="hl-cards hl-you">' + ''.join(f'<li class="hl-lift" id="you{i}">{lead_in(t)}</li>' for i, t in enumerate(YOU)) + '</ul>'
         '<p class="upd">Last checked 12 December 2026. The sources are at the end of the page.</p></section>')

INDEX = index((('years', 'Year by year'), ('start', 'When heartwood starts'), ('why', 'Why trees differ'), ('harvest', 'Harvest ages'), ('check', 'Checking'), ('law', 'The law'), ('sources', 'Sources')))

# glossary terms the page explains on tap: definitions come from the glossary itself, so they are the same words
DEFS = defs('Heartwood', 'Sapwood', 'Core sample', 'Preprint', 'IWST')

# ------------------------------------------------------------------ the year-by-year table
YEARS = [('In the nursery, to about 6 months', 'One IWST specification is a six-month seedling, 30 to 50 cm tall, raised in a root-trainer cup with a small host plant in the bag.', 'IWST planting-stock package, undated (about 2011 to 2012)'),
         ('The first 3 months in the field', 'In one Tamil Nadu plantation summary (1999 to 2000), plants 1 to 3 months old had the highest death rate. The summary doesn’t say how the age groups were counted. <a href="/learn/guides/why-young-sandalwood-plants-die/">Why do young sandalwood plants die?</a>', 'Srivastava, Indian Forester, 2003'),
         ('Years 1 to 3', 'The roots depend on a host. A small pot host lasts 6 months to 2 years, and then a long-term host takes over.', 'Doddabasawa and Chittapur, Current Science, 2021'),
         ('Years 4 to 7', 'The earliest reports of heartwood: the 4th year (one clone), the 6th and the 7th. Cores from farm trees of about 5.5 to 9 years in Haveri, Karnataka, averaged 14.5% heartwood, from tiny groups with ages reported by farmers.', 'IWST, Wood is Good, 2021; Arun Kumar and others, Indian Forester, 2022 (abstract only); Venkatesh and others, Indian Journal of Ecology, 2023'),
         ('Years 8 to 12', 'IWST scientists say heartwood generally starts around 8 to 12 years. The drawing above shows how much trees of these ages differ.', 'IWST, Wood is Good, 2021; Bui and others, 2026 (preprint); Divakara and Sankar, 2026'),
         ('Years 13 to 16', 'At 16 years, in 32 felled trees on one watered Western Australian site, the heartwood averaged 5.8 kg (air-dry) a tree, ran from none to 30 kg, and 9 trees held 1 kg or less. An IWST article in the same issue says only modest amounts come before 15 to 20 years.', 'Brand and others, Santalum Research Newsletter, 2006; Brand, Norris and Dumbrell, 2012 (abstract only); IWST, Wood is Good, 2021'),
         ('Years 20 to 30', 'IWST’s review suggests 20 to 30 years, and at least 25 for the top grade of heartwood.', 'Arun Kumar and others, Current Science, 2011; IWST, Wood is Good, 2021')]
YEAR_SPAN = [None, (0, 0), (1, 3), (4, 7), (8, 12), (13, 16), (20, 30)]  # years after planting that each row covers, for the little bar and the year slider


def year_row(i, a, b, c):
    span = YEAR_SPAN[i]
    bar = '' if span is None else f'<span class="hl-span" aria-hidden="true"><i style="left:{span[0] / SCALE * 100:.2f}%;width:max({(span[1] - span[0] + 1) / SCALE * 100:.2f}%,6px)"></i></span>'
    rng = '' if span is None else f' data-from="{span[0]}" data-to="{span[1]}"'
    return f'<tr role="row" class="hl-lift" data-see{rng}><th scope="row" role="rowheader">{a}{bar}</th><td role="cell">{b}</td><td role="cell">{c}</td></tr>'


YEAR_TABLE = ('<div class="hl-tbl" role="region" aria-labelledby="yr-cap" tabindex="0"><table role="table"><caption id="yr-cap" class="vh">Sandalwood by age: what the sources report</caption><thead><tr role="row"><th scope="col" role="columnheader">Age</th><th scope="col" role="columnheader">What the sources report</th><th scope="col" role="columnheader">Source</th></tr></thead><tbody role="rowgroup">'
              + ''.join(year_row(i, *y) for i, y in enumerate(YEARS)) + '</tbody></table></div>')

SOURCES = [
    ('Rai, 1990, in US Forest Service proceedings PSW-122', 'A narrative paper on natural forests: heartwood “generally starts around 10 to 13 years”. It gave no sample. Later papers repeat the line.', ''),
    ('Arun Kumar and others, Current Science, 2011', '111 trees at about 20 years in an IWST research collection near Bengaluru: selected survivors on one site. The authors call the 10 to 13 years line “speculated”.', ''),
    ('IWST, Wood is Good, July to September 2021: agroforestry, heartwood-estimation and review articles', 'First reports at the 4th, 6th, 7th and 10th year; “generally” 8 to 12 years; trees with no heartwood; suggested harvest of 20 to 30 years; coring and electrical scans. An institute magazine, not peer reviewed.', ''),
    ('Divakara and others, Forest Research, 2018', 'An economics model by IWST scientists. It chose a 15-year rotation because guarding costs rise after 15; its inputs are assumptions. We could not confirm this journal’s peer-review standing.', ''),
    ('Down To Earth (Hindi), 30 April 2025', 'An unnamed IWST scientist: heartwood needs at least 20 to 25 years. The same story says many growers cut early for fear of theft.', 'https://hindi.downtoearth.org.in/agriculture/down-to-earth-special-story-the-truth-of-sandalwood-cultivation'),
    ('Deccan Herald, 13 February 2022', 'An unnamed senior forest official in Karnataka: good-quality heartwood takes 25 to 30 years; most growers cut at 10 to 15 years, when heartwood has only begun. One press quote.', 'https://www.deccanherald.com/amp/story/india%2Fkarnataka%2Fkarnataka-govt-may-allow-growers-to-sell-sandalwood-in-open-market-1081183.html'),
    ('Bui and others, Research Square preprint, 2026', 'Cores from 96 trees in Queensland (8 and 12 years) and Timor-Leste (14 years), and resistance drilling. Not peer reviewed; 30 to 36 trees a site, one row per site.', ''),
    ('Venkatesh, Maheshnaik and Rathod, Indian Journal of Ecology, 2023', 'Cores from farm trees of about 5.5 to 9 years in Haveri, Karnataka. Tiny groups; ages and hosts were reported by farmers.', ''),
    ('Divakara and Sankar, Open Journal of Forestry, 2026', 'Electrical scans on 73 farm plots in Karnataka, average age about 10 years. The check against felled trees was not shown in what we read.', ''),
    ('Arun Kumar, Joshi and Warrier, Indian Forester, 2022', 'One 8-year plantation in Karnataka: no heartwood in cores from trees over 30 cm round. Abstract only.', ''),
    ('Brand and others, Santalum Research Newsletter, March 2006, and Brand, Norris and Dumbrell, Australian Forestry, 2012', '20 trees cored at 14 years, and 32 trees felled and weighed at 16 years, on one irrigated site in Western Australia. We read the 2012 abstract only.', ''),
    ('McComb, Journal of the Royal Society of Western Australia, 2009', 'Three clones at three Western Australian sites to age 14. Drilling found heartwood in year 10 at one site, and none by year 14 at the coolest and driest.', ''),
    ('Doran and others, Santalum Research Newsletter, 2005 (Pacific sandalwoods, cored in 2003)', 'Cores from young trees in Fiji, Tonga and Niue; 10 of 13 planted Indian sandalwoods, aged 10 to 16 years, showed no heartwood oil at the base (7 of them were 10 years old). The authors think 25 to 30 years “could well be” more realistic than 15 to 20.', ''),
    ('Doddabasawa and Chittapur, Current Science, 2021', 'A review. Some advise harvest at 15 years for financial reasons, but “there is little published information on the productivity of heartwood at this age”.', ''),
    ('Jones, Plummer and Barbour, Journal of Essential Oil Research, 2007', '22 trees of about 10 years in northern Australia: cores compared with distilled oil. Coring for oil is “largely untested and unreliable”. Abstract only.', ''),
    ('A funder report on Santalum austrocaledonicum in Vanuatu', 'Wounding makes stress heartwood, not the age-related kind. A different species.', ''),
    ('Frontiers in Plant Science, 2022, and Plants (MDPI), 2021', 'Gas and chemical treatments that induce heartwood in young Santalum album. Lab and young-tree studies, not farm methods. Two cores at right angles were used. Summaries only.', 'https://www.ncbi.nlm.nih.gov/pmc/articles/PMC9366514/'),
    ('Increment borer, Wikipedia; Open Oregon, Forest Measurements, 4.5 Increment boring', 'How the borer, the extractor and the core work in any tree. Read on 12 December 2026.', 'https://en.wikipedia.org/wiki/Increment_borer'),
    ('Tamil Nadu Forest Department, Citizen Charter 2019 to 2020', 'The department says no mature sandalwood trees are available for it to extract at present. It doesn’t say what mature means.', ''),
]


def age_row(i, who, what, lo, hi, words, kind):
    cls = "hl-start" if kind == "start" else "hl-open" if kind == "open" else ""
    return (f'<li class="{cls}" style="--r:{i}" data-pop="pop{i}"><span class="hl-row"><span class="hl-n">{who}<small>{what}</small></span>'
            f'<span class="hl-t"><i style="left:{lo / SCALE * 100:.2f}%;width:max({(hi - lo) / SCALE * 100:.2f}%,8px)"></i></span><span class="hl-v">{words}</span></span>'
            f'<div class="hl-pop" id="pop{i}"><div>{POPS[i]}</div></div></li>')


def ages_label():
    return ('A line of 32 years with four bars. ' + ' '.join(f'{who}, {what.lower()}: {words}.' for who, what, lo, hi, words, k in AGES)
            + ' The first is about when heartwood starts. The other three are about when to harvest or when heartwood is developed.')


# each bar's detail: how strong the claim is, then what its entry in the Sources says
POP_SOURCES = [(0, 'opinion'), (3, 'opinion'), (4, 'opinion'), (5, 'claim')]
POPS = [f'{tag(k)}<span>{SOURCES[j][1]}</span>' for j, k in POP_SOURCES]
RANGE = ('<figure class="dw hl-fig hl-range" data-see data-pops aria-label="Four sources, four ages"><div class="wrap">'
         '<p class="hl-cap"><b>Four sources, four ages</b><span>What each one says, in years after planting. They answer different questions, and none of them weighed the same trees at two ages. The bars show the words quoted, not a measured window.</span></p>'
         '<p class="hl-hint" data-pops-hint hidden>Tap a bar to see how strong the claim is.</p>'
         '<ol class="hl-rows"><li class="hl-axis" aria-hidden="true"><span></span><span class="hl-t">' + ''.join(f'<em style="left:{y / SCALE * 100:.2f}%">{y}</em>' for y in (0, 10, 20, 30)) + '</span><span></span></li>'
         + ''.join(age_row(i, *a) for i, a in enumerate(AGES))
         + '</ol><p class="hl-key"><span><i class="hl-k hl-ki"></i>When heartwood starts</span><span><i class="hl-k hl-km"></i>A harvest age, or when heartwood has developed</span></p></div></figure>')


# ------------------------------------------------------------------ drawing 4: how many trees had none (counts from the lines below)
def dots(total, none):
    return '<span class="hl-dots" aria-hidden="true">' + ''.join(f'<i class="{"n" if i >= total - none else ""}" style="--i:{i - (total - none)}"></i>' for i in range(total)) + '</span>'


DOTS = ('<figure class="dw hl-fig hl-dotsfig" data-see aria-label="Two counts of trees, with the trees that had no heartwood drawn as empty rings"><div class="wrap">'
        '<p class="hl-cap"><b>Trees with none</b><span>Each dot is one tree. An empty ring is a tree with no heartwood.</span></p>'
        '<div class="hl-dr"><p><b>A Karnataka research collection</b><span>15 of 111 trees had none at about 20 years</span></p>' + dots(111, 15) + '</div>'
        '<div class="hl-dr"><p><b>Kununurra, Western Australia, watered</b><span>4 of 20 trees had none at 14 years</span></p>' + dots(20, 4) + '</div>'
        '<p class="hl-key"><span><i class="hl-k hl-kh"></i>Has heartwood</span><span><i class="hl-k hl-kn"></i>None</span></p></div></figure>')

# ------------------------------------------------------------------ the photograph: a trunk shows nothing of what is inside
TRUNK = ('<figure class="hl-photo">'
         + pic('p07-trunk', '(max-width:899px) 84vw, 320px', [640, 1080], 1080, 1440, 'The trunk of a mature tree, with dark, rough, cracked bark.')
         + '<figcaption>Trunk and bark of a mature tree in the Marayoor sandal forest, Kerala. Nothing on the outside shows how much heartwood is inside.'
         ' <small>Photograph: “<a class="link" href="https://commons.wikimedia.org/wiki/Special:Redirect/page/148975514">Munnar to Marayoor along sandal forests ksrtmun2k24 (20) ' + OUT + '</a>” by Vinayaraj, '
         '<a class="link" href="https://creativecommons.org/licenses/by-sa/4.0/">CC BY-SA 4.0 ' + OUT + '</a>, via Wikimedia Commons; resized.</small></figcaption></figure>')
CHECK_SPLIT_OPEN = '<div class="hl-split">' + TRUNK + '<div class="hl-splitc">'


def src(n, what, url):
    name = f'<a class="link" href="{url}">{n} {OUT}</a>' if url else f'<b>{n}</b>'
    return f'<li>{name}<span>{what}</span></li>'


PARTS = [
    wide('How long does sandalwood take to grow, year by year?',
         p('Published harvest ages run from 15 to 30 years or more, and heartwood is reported from about the 4th to the 13th year; the table gives each stage and who found it. These are single studies in different places. They are not a schedule for any farm.') + YEAR_TABLE
         + p(f'What it costs to keep trees through those years: <a href="{G}sandalwood-farming-cost-per-acre/">What one acre costs, line by line</a>'), 'years'),
    wide('When does sandalwood start to form heartwood?',
         p('Reports of the first heartwood run from about the 4th to the 13th year, and there is no one age; one report of natural trees in West Timor gives 14 to 46 years, from ring counts its own author calls unreliable. The line quoted most, 10 to 13 years, goes back to one 1990 paper that gave no sample. A 2011 paper calls it “speculated”. Measurements on farms and in plantations often find some heartwood earlier.') + GROWTH
         + p('Starting is not the same as ready. A young tree can have a thin core for years. IWST says what sets heartwood off is not well understood, and that a simple look at the bark gives some clues. IWST’s 2021 review reports that heartwood from 6-year-old trees had low oil and a santalol share (the main scented part of the oil) below the ISO standard. Older trees had more.')
         + p(f'Whether a tree is ready to cut is a separate question from when heartwood starts. See <a href="#harvest">which ages people give for harvest</a>.'), 'start'),
    wide('Why does heartwood differ from tree to tree?',
         p('The sources point to four causes: genetics, host, water and soil, and stress or wounds. None has been measured well enough to give a rule. Trees of the same age, in the same field, can be very different.')
         + cards('<b>Genetics.</b> IWST’s review says that in a known-age plantation 5 to 10% of trees formed heartwood at 8 years while 15 to 20% had none after 20, “mainly due to genetic makeup”. We found no trial that tested whether improved or cloned stock forms heartwood sooner.',
              '<b>Host.</b> Studies compare heartwood beside different hosts, but their results mix host with tree age and site, so no host can be named as better. <a href="' + G + 'sandalwood-host-plants/">What are sandalwood host plants?</a>',
              '<b>Water, soil and site.</b> IWST says that where rain is high, sandalwood grows luxuriantly with negligible or no heartwood, and that trees on shallow, stony soil form it sooner. At Geraldton, the coldest and least-watered of three Western Australian sites, where trees grew very slowly, drilling found no heartwood by year 14. At the two warmer, watered sites it found some. Cold, water and slow growth can’t be told apart here.',
              '<b>Stress and wounds.</b> In another sandalwood species, wounding made dark wood that isn’t the same as age-related heartwood. Lab studies have induced heartwood in young Indian sandalwood with gases and chemicals. These are not farm methods.')
         + p('These causes mix, and most studies can’t pull them apart.'), 'why'),
    wide('Why do some sandalwood trees have little heartwood, or none?',
         p('In the counts we found, 2.5% to 25% of trees had none at 12 to 14 years, and about 14% to 20% at about 20 years. None of these counts describes a farm you could stand on:') + DOTS
         + evidence(('preprint', 'Queensland (12 years) and Timor-Leste (14 years), cores at 30 cm above the ground, one preprint: 2.5% of trees had none at 12 years and 9.4% at 14.'),
              ('measured', 'Kununurra, Western Australia, 14 years, watered: 4 of 20 trees had none at 30 cm above the ground, and 5 of 20 at 1 m. Reports of this count differ by one tree, and an expert check of it is still open.'),
              ('measured', 'A Karnataka research collection at about 20 years: 15 of 111 trees had none, about 14%. These were selected survivors on one site.'),
              ('review', 'IWST’s review: 15 to 20% have none after 20 years, and surviving trees can hold as little as 10% heartwood, against 50 to 60% in good trees. It doesn’t name the plantation.'),
              ('claim', 'An unsupported claim, not a finding: officials of a Karnataka state company told a magazine in 2025 that only 2 to 3% of the farm trees they receive have good-quality heartwood. No sample was given, and “good quality” wasn’t defined.'))
         + p('So age alone is not a promise. A tree of 20 can have none. In one watered plantation at Jhansi, 20 trees chosen by the researchers all had some heartwood at 15 years. They were chosen, so that is not a rate. This is why growers check before they decide.'), 'little'),
    wide('Which ages do people give for harvest, and who says them?', p('People give harvest ages from 15 to 30 years or more, and none of them is a measurement of the best age to cut.') + RANGE
         + p('The four bars are not the same kind of claim. The first is when heartwood starts, from one 1990 paper. The second is an assumption in a cost model, chosen because guarding costs rise. The third is a scientist’s opinion as a magazine reported it. The fourth is one unnamed official quoted in the press. None is a measurement of the best age to cut.')
         + p('Other published ages, all opinion or plan:')
         + evidence(('review', 'IWST’s 2021 review suggests 20 to 30 years for yield and quality, with at least 25 for top-grade heartwood. Another IWST author in the same issue says high-quality oil comes from trees at least 30 years old. A third IWST article, in the same issue, says research is still needed to find the best harvest age.'),
              ('opinion', 'Some Australian companies plan to harvest at 15 years because of upkeep costs and their investors’ contracts, as the IWST review reports it.'),
              ('opinion', 'The authors of the 2005 Pacific cores study think 25 to 30 years “could well be” more realistic than 15 to 20.'),
              ('review', 'A 2021 review says some people advise 15 years for financial reasons, but there is little published information on heartwood at that age.'))
         + p('Theft pushes the real age down. An IWST scientist told Down To Earth in 2025 that many growers cut before 15 years for fear of theft. <a href="' + G + 'protect-sandalwood-from-theft/">How to protect sandalwood from theft</a>')
         + p('Who may cut, and when, is set by your State, not by the tree’s age. See the law section below.')
         + p('Where do the “12 to 15 years” figures in videos come from? <a href="' + G + 'crore-per-acre-sandalwood/">Where do the “crore per acre” sandalwood figures come from?</a> goes through them. <a href="' + G + 'sandalwood-myths/">Sandalwood myths: what’s true and what isn’t</a> checks the “8 to 10 years” claim too.')
         + p('<a href="/learn/is-sandalwood-farming-worth-it/">Is sandalwood farming worth it?</a>'), 'harvest'),
    wide('How can you check heartwood without felling the tree?', p('A trained person can look for heartwood in a standing tree with a core sample, a drilled needle or an electrical scan. Each makes holes or marks, and we found no method proven for Indian plantations.') + SAMPLE
         + p('Four ways to look inside a standing tree, from simplest to costliest. Each one makes holes or marks, and each has limits.')
         + CHECK_SPLIT_OPEN + cards('<b>Size and look.</b> Trunk width 30 cm above the ground predicted heartwood weight at 16 years in one Australian stand, but not heartwood share at 21 years in IWST’s review. It tells you something about weight, not about what is inside.',
              '<b>A core sample.</b> A hollow steel bit, called a Pressler or Haglöf increment borer, is turned into the trunk and draws out a thin rod of wood. IWST describes manual or power boring with a core of 4.35 to 5.15 mm, and waxing the hole. The core shows bark, sapwood and heartwood by colour.',
              '<b>Resistance drilling.</b> A thin needle is drilled in and the force is recorded. Heartwood tends to resist more. A 2026 preprint says it can find heartwood in standing sandalwood, but it needs a baseline for each age.',
              '<b>An electrical scan.</b> IWST uses 8 to 24 nails round the trunk and software that draws a picture of the inside. The authors say each species needs calibrating. In one Australian rot study the scan didn’t match felled discs.') + '</div></div>'
         + p('Felling a sample tree is the surest way. You lose the tree.')
         + '<h3 id="watch">What to watch out for</h3>'
         + cards('<b>Coring can harm the tree.</b> Every core, needle or nail is a wound, and sandalwood plantations already carry rot (about 4 in 10 stem discs in one Western Australian study). We found no study of what coring does to a sandalwood tree, or of whether waxing the hole helps. Ask who will do it, how wide the core is, how many holes, and what is done afterwards.',
              '<b>One core is one line.</b> It shows one tree at one height and one side. A core taken too high can miss heartwood that sits low. Studies take two cores at right angles.',
              '<b>Heartwood present is not heartwood enough.</b> A core says whether heartwood is there and how wide it is. It doesn’t say how much the whole tree holds.',
              '<b>Oil.</b> In 22 ten-year trees, core estimates of oil differed a lot from the distilled oil. Oil needs a laboratory test.',
              '<b>A few trees don’t describe a plantation.</b> Ask how many trees were sampled, how they were chosen, and at what height.',
              '<b>No method is proven here.</b> We found no study in India that checked any of these against felled trees. Be careful of anyone who promises a precise reading.',
              '<b>Ask to see the report.</b> It should say the date, the height, the side, how many trees, and who measured.',
              '<b>A buyer who hasn’t checked is guessing too.</b> Age and size alone don’t say what a tree holds, in either direction. If someone offers a price for standing trees, ask what they checked, at what height, and on how many trees.')
         , 'check'),
    part('Is there a legal age at which sandalwood can be cut?',
         p('We found no age or size in our State pages or the legal guide, and we did not search for a legal definition, so please ask a lawyer.')
         + p('In Karnataka, Maharashtra and Gujarat, cutting needs the forest department’s permission and moving the wood needs a pass. In Tamil Nadu and Kerala, the forest department does the cutting. We couldn’t find the rules for Andhra Pradesh or Telangana.')
         + p('Tamil Nadu’s Citizen Charter for 2019 to 2020 says no matured sandalwood trees are available for the department to extract at present, and that only dead and drying trees are uprooted. It doesn’t say what matured means. We did not read how the timing is set.')
         + p('So “mature” in this guide means the growers’ and scientists’ sense of enough heartwood, not a legal age.')
         + p(f'<a href="{G}is-sandalwood-farming-legal-in-india/">Is sandalwood farming legal in India?</a> and <a href="/sandalwood-farming/">Sandalwood farming by State</a>'), 'law'),
    part('What we couldn’t confirm', ul('A measured heartwood age for any one Indian farm, with the same trees weighed at two ages. We found none.', 'Whether improved or cloned stock forms heartwood sooner.', 'How well coring, drilling or scanning match felled trees in India.', 'The sources behind some quoted ages: the IWST figures come from a magazine, and the 2025 and 2022 quotes are unnamed.', 'Anything in Kannada or Hindi extension writing. We searched in English only.')),
    part('Sources', '<details class="hl-src"><summary><span>All 19 sources, with what each one says</span></summary><ol class="src-list">' + ''.join(src(*s) for s in SOURCES) + '</ol></details>'
         + p('Not sure of a word? <a href="/learn/glossary/">Sandalwood words, explained</a> gives plain meanings.')
         + p('Want to read the papers? <a href="/learn/research/">Research on Indian sandalwood, in plain words</a> summarises 18 of them.')
         + p('We read these between 17 and 19 November 2026, and the web pages on 12 December 2026. Most are summaries, single studies or reports from other countries.'), 'sources'),
]

# the page's script (shared/visual-guide.js) is bundled by build.py for every page whose <main> has class hl-g
PARTS.append(DEFS)
AFTER = ('Weighing it up?', 'Is sandalwood farming worth it?', '/learn/is-sandalwood-farming-worth-it/', 'offer')
ARGS = ('how-long-sandalwood-takes', 'How long does sandalwood take?', 'How long does sandalwood take to grow, and when does it have heartwood?',
        'Published harvest ages run from 15 to 30 years or more. Heartwood, the valuable part, can start forming from about the 4th to the 13th year, and some trees form little or none.',
        GLANCE + SHORT + INDEX, PARTS, AFTER, 'How Long Does Sandalwood Take to Grow? Heartwood Age | RISPL',
        'Harvest ages run 15 to 30 years or more; heartwood is reported from year 4 to 13, and some trees form little. What studies found and how it is checked.', 'long crore-g legal-g hl-g')

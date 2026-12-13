"""Learn: "Sandalwood words, explained", a glossary of the terms in the Learn guides. Copy: v3/learn-build/14-glossary/copy-en.md.
Every definition is taken from a finished guide (01 to 13) and its sources, and links back to it. CSS: block-print/inner_p14.css (gl- classes).
Held from going live until a scientist and a lawyer check it: see HOLD_PAGES in build.py. The page is an article-type page (Article data: block_site.py).
"""
from guide_crore import OUT, p, part
from vg import cards
from kit import ARW, more, next_step, talk, trail
from pages_services import planting, trunk_edge
import learn_ui

HUB = ('Learn', '/learn/')
PAGE_URL = '/learn/glossary/'
G = '/learn/guides/'
H1 = 'Sandalwood glossary: the words, explained'
CRUMB = 'Sandalwood words, explained'
TITLE = 'Sandalwood Glossary: Heartwood, Haustorium and Other Terms | RISPL'
DESC = 'What sandalwood words mean: heartwood, haustorium, chandan, transit pass, billet, reserve price and more, in plain English with Kannada and Hindi words.'
UPDATED = 'Meanings checked 12 December 2026. For any price, date or rule, the guide each entry links to is the current source.'

# the guides each term points to: short name, address
GUIDE = {
    'howlong': ('How long sandalwood takes, and when it has heartwood', G + 'how-long-sandalwood-takes/'),
    'hosts': ('What are sandalwood host plants?', G + 'sandalwood-host-plants/'),
    'young': ('Why young sandalwood plants die', G + 'why-young-sandalwood-plants-die/'),
    'cost': ('What one acre costs, line by line', G + 'sandalwood-farming-cost-per-acre/'),
    'price': ('What sandalwood sells for', '/learn/sandalwood-price/'),
    'legal': ('Is sandalwood farming legal in India?', G + 'is-sandalwood-farming-legal-in-india/'),
    'karnataka': ('Sandalwood farming in Karnataka', '/sandalwood-farming/karnataka/'),
    'redwhite': ('White or red sandalwood', G + 'sandalwood-or-red-sandalwood/'),
    'spike': ('Sandalwood spike disease', G + 'sandalwood-spike-disease/'),
    'crore': ('Crore-per-acre figures', G + 'crore-per-acre-sandalwood/'),
    'worth': ('Is sandalwood farming worth it?', '/learn/is-sandalwood-farming-worth-it/'),
    'ask': ('What to ask a sandalwood company', G + 'what-to-ask-a-sandalwood-company/'),
    'myths': ('Sandalwood myths', G + 'sandalwood-myths/'),
}

BOTANY, GROWING, TRADE, LAW, RESEARCH = 'Botany', 'Growing', 'Trade', 'Law', 'Research'
GROUPS = [BOTANY, GROWING, TRADE, LAW, RESEARCH]

# (name, group, meaning, Kannada, Hindi, guides). The Kannada and Hindi words are the ones the site's own Kannada and Hindi pages use.
TERMS = [
    ('Auction (e-auction)', TRADE, 'An auction is a sale where buyers bid against each other. An e-auction is held online. An auction price is what a buyer bid, not a price list. Kerala sold private-land wood at an e-auction in September 2023.',
     'ಹರಾಜು (ಇ-ಹರಾಜು)', 'नीलामी (ई-नीलामी)', ['price', 'crore']),
    ('Bark', BOTANY, 'Bark is the outer skin of the trunk. A core sample shows it first, then the sapwood, then the heartwood, each by colour.',
     'ತೊಗಟೆ', 'छाल', ['howlong', 'price']),
    ('Billet', TRADE, 'A billet is a straight, trimmed piece of heartwood. Karnataka’s price lists grade billets by weight, and the heaviest pieces fall in the top class. The price page shows the list with its date.',
     'ದಿಮ್ಮಿ (ಬಿಲೆಟ್)', 'बिलेट', ['price']),
    ('Chandan, srigandha', BOTANY, 'Chandan and srigandha are Indian names for white sandalwood, Santalum album. Srigandha is the Kannada name, and chandan is used in Hindi and in much of India. Chandan alone can also mean red sanders or the paste, so say white: in Hindi, safed chandan.',
     'ಶ್ರೀಗಂಧ', 'सफ़ेद चंदन', ['redwhite']),
    ('Chilta', TRADE, 'Chilta is a word in Karnataka’s price list for pieces and chips of heartwood. “Ain chilta” is pieces of heartwood, and “Milvachilta” is heartwood and sapwood together. Which class a lot falls into is the grader’s call.',
     'ಚಿಲ್ತ', 'चिलता', ['price']),
    ('Chips', TRADE, 'Chips are small pieces of wood. Chips of heartwood sell for far less than billets, and sapwood chips for less again.',
     'ಚೂರು', 'लकड़ी के चिप्स', ['price']),
    ('CITES Appendix II', LAW, 'CITES Appendix II is a list under CITES, the Convention on International Trade in Endangered Species of Wild Fauna and Flora, the international treaty on trade in wild plants and animals. Appendix II means trade across borders needs permits, which governments give. It does not mean no trade. Red sanders is in Appendix II. This glossary doesn’t cover white sandalwood’s export.',
     'CITES ಅನುಬಂಧ II', 'CITES परिशिष्ट II', ['redwhite']),
    ('Core sample', GROWING, 'A core sample is a thin rod of wood drawn from a standing tree. It shows bark, sapwood and heartwood by colour, so it says whether heartwood is there and how wide it is. It doesn’t say how much the whole tree holds, or how much oil.',
     'ಕಡ್ಡಿ ಮಾದರಿ', 'कोर नमूना', ['howlong']),
    ('Coring', GROWING, 'Coring is taking a core sample. Every core leaves a hole in the trunk, and we found no study of what coring does to a sandalwood tree.',
     'ಕಡ್ಡಿ ತೆಗೆಯುವುದು', 'कोर निकालना', ['howlong', 'myths']),
    ('Crore-per-acre claim', TRADE, 'A crore-per-acre claim is a claim that one acre, or one tree, will bring a crore of rupees. It multiplies trees per acre, kilograms of heartwood per tree and price per kilogram, and it comes before any cost, tax or wait. None of the three numbers is settled.',
     'ಎಕರೆಗೆ ಕೋಟಿ ಎನ್ನುವ ಮಾತು', 'करोड़ प्रति एकड़ का दावा', ['crore', 'myths']),
    ('Depot', TRADE, 'A depot is a government yard where wood is sorted into classes and priced. In Karnataka a grower may sell to the government depot, to a State undertaking the government has notified, or, since 31 December 2022, to “any other entity”, with the Deputy Conservator’s permission.',
     'ಡಿಪೋ', 'डिपो', ['price', 'legal']),
    ('Deputy Conservator of Forests', LAW, 'The Deputy Conservator of Forests is a senior forest officer. In Karnataka you apply to the Range Forest Officer to cut a sandalwood tree, and the Deputy Conservator of Forests decides.',
     'ಉಪ ಅರಣ್ಯ ಸಂರಕ್ಷಣಾಧಿಕಾರಿ', 'डिप्टी कंज़र्वेटर ऑफ़ फ़ॉरेस्ट्स (उप वन संरक्षक)', ['karnataka', 'legal']),
    ('Grade, class', TRADE, 'A grade, or class, is how the forest department sorts sandalwood for pricing. Karnataka’s 1976 Forest Manual has 18 classes, and the first six are heartwood. The March 2021 price list has 20 rows. Each State has its own: Kerala has 15 classes, and we found no open list for Tamil Nadu.',
     'ಕ್ಲಾಸ್', 'क्लास', ['price']),
    ('Hardening', GROWING, 'Hardening is getting a nursery seedling used to full sun before it is planted out. One guide does it over about three months: 50% shade for a month, then 25%, then open sun. Seedlings moved straight from shade into full sun usually do badly.',
     'ಬಿಸಿಲಿಗೆ ಒಗ್ಗಿಸುವುದು', 'धूप की आदत डालना', ['young']),
    ('Haustorium', BOTANY, 'A haustorium is a small outgrowth on a fine sandalwood root that grows into a host’s root and takes water and minerals. One root has many; the plural is haustoria. The word comes from a Latin word for drawing up water.',
     'ಹಾಸ್ಟೋರಿಯಂ', 'हॉस्टोरियम', ['hosts']),
    ('Heartwood', BOTANY, 'Heartwood is the dark, scented core of the trunk, and the part that is sold. Reports of when it first forms run from about the 4th to the 13th year. Some trees form little or none. Starting is not the same as ready: a young tree can have a thin core for years.',
     'ಚೇಗು', 'हार्टवुड', ['howlong']),
    ('Hiduvali', LAW, 'Hiduvali is the Kannada word for a landholding. Karnataka’s 2022 rule on cutting uses it: the revenue office’s opinion on who owns the land and trees isn’t needed if the land is hiduvali land, fully surrounded by hiduvali land, and the trees are recorded in the RTC. We couldn’t confirm exactly which plots count.',
     'ಹಿಡುವಳಿ', 'हिडुवली', ['karnataka']),
    ('Host plant', BOTANY, 'A host plant is a plant grown beside sandalwood so that the sandalwood’s roots can join its roots. Sandalwood makes its own food from sunlight but takes some water and minerals from its host.',
     'ಹೋಸ್ಟ್ ಗಿಡ (ಜೊತೆ ಗಿಡ)', 'होस्ट पौधा', ['hosts']),
    ('Host ratio', GROWING, 'A host ratio is how many hosts go with each sandalwood. Most Indian plans use one. A 2021 review says two or three deserve consideration, and that four round each sandalwood is now being practised (on a 5 m × 5 m grid each host serves four sandalwood, so it comes to about one host for each sandalwood overall). We found no field trial that compares ratios.',
     'ಹೋಸ್ಟ್ ಅನುಪಾತ', 'होस्ट का अनुपात', ['hosts', 'cost']),
    ('Intercrop', GROWING, 'An intercrop is another crop grown in the space between rows of trees. It can be a host, but need not be: red gram and fruit trees are used as both. A host is chosen because the sandalwood’s roots join it. A World Agroforestry species profile describes sandalwood intercropped on farms. We haven’t reviewed trials of intercrops, so we don’t recommend any.',
     'ಅಂತರ ಬೆಳೆ', 'बीच की फ़सल (अंतरवर्ती फ़सल)', ['cost', 'hosts', 'myths']),
    ('IUCN categories', LAW, 'IUCN categories are the ranks the International Union for Conservation of Nature gives to how threatened a species is, such as Near Threatened, Vulnerable and Endangered. White sandalwood is listed Vulnerable (2019, as Wikipedia reports it). Red sanders was Near Threatened in 2018 and Endangered again in the 2021 assessment. A category is a conservation ranking, not a trade rule.',
     'IUCN ದರ್ಜೆಗಳು', 'IUCN के दर्जे', ['redwhite']),
    ('IWST', RESEARCH, 'IWST is the Institute of Wood Science and Technology in Bengaluru, a body under ICFRE, the Indian Council of Forestry Research and Education. Many of our guides quote its research and its magazine “Wood is Good”.',
     'ಐಡಬ್ಲ್ಯೂಎಸ್‌ಟಿ', 'आईडब्ल्यूएसटी', ['howlong']),
    ('KSDL', TRADE, 'KSDL is Karnataka Soaps and Detergents Limited, owned by the Karnataka government. It is a state buyer of sandalwood.',
     'ಕೆಎಸ್‌ಡಿಎಲ್', '', ['price']),
    ('Long-term host', GROWING, 'A long-term host is a tree that stays beside the sandalwood for the rest of the rotation, such as Pongamia, babul or a fruit tree. Reports run from 3 years to 20 and more. Which one is best for your district isn’t settled.',
     'ದೀರ್ಘಕಾಲದ ಹೋಸ್ಟ್', 'लंबे समय का होस्ट', ['hosts']),
    ('Phytoplasma', BOTANY, 'A phytoplasma is a kind of bacterium with no cell wall that lives only inside a plant’s food-carrying tubes and inside insects. It causes sandalwood spike disease. It can’t be grown in a dish, which makes it hard to study.',
     'ಫೈಟೋಪ್ಲಾಸ್ಮಾ', 'फ़ाइटोप्लाज़्मा', ['spike']),
    ('Pit', GROWING, 'A pit is the hole a young plant goes into. One IWST guide gives a 45 cm cube, dug 3 to 4 months before planting. One 2018 IWST cost paper counts digging at ₹17.50 a pit, labour only; other sources differ.',
     'ಗುಂಡಿ', 'गड्ढा', ['young', 'cost']),
    ('Pith', BOTANY, 'Pith is the soft, spongy tissue at the very middle of a young stem, from general botany. We found no source on sandalwood pith. The drawing on this page marks it as a dot to show where the middle is.',
     'ಪಿತ್', 'पिथ', []),
    ('Polybag (nursery bag)', GROWING, 'A polybag, or nursery bag, is the bag a seedling grows in at the nursery, often with a small host plant beside it. One IWST specification (undated) is a six-month seedling, 30 to 50 cm tall, raised in a root-trainer cup, a stiff nursery cup used in place of a soft bag.',
     'ನರ್ಸರಿ ಬ್ಯಾಗ್', 'नर्सरी की थैली', ['young']),
    ('Pot host', GROWING, 'A pot host is a small host plant that grows in the nursery bag with the seedling, such as pigeon pea. In India it stays 6 months to 2 years, and then a long-term host takes over.',
     'ಬ್ಯಾಗ್ ಹೋಸ್ಟ್', 'थैली वाला होस्ट', ['hosts']),
    ('Powder (saw dust)', TRADE, 'Powder, or saw dust, is fine wood from sawing. It sells for far less than heartwood pieces.',
     'ಪುಡಿ', 'बुरादा', ['price']),
    ('Preprint', RESEARCH, 'A preprint is a research paper shared before other experts have checked it. A 2026 preprint on heartwood in trees from Queensland and Timor-Leste is one of the studies on the how-long guide, and we say where it is not peer reviewed.',
     'ಪ್ರಿಪ್ರಿಂಟ್', 'प्रीप्रिंट', ['howlong']),
    ('Presumption rule (section 84)', LAW, 'The presumption rule is a section of Karnataka’s Forest Act (section 84). It says sandalwood “shall until the contrary is proved be presumed to be the property of the State Government”, and in a prosecution the burden of proving otherwise lies on the accused. The same Act (section 83) says the land holder is “legally entitled” to the tree unless a grant, lease or other paper says it is State property. How a court reads the two is for a lawyer. Keep your land papers and your own dated tree records.',
     'ಸರ್ಕಾರದ್ದು ಎಂದು ಭಾವಿಸುವ ನಿಯಮ', 'मान लेने का नियम (उपधारणा)', ['legal', 'karnataka']),
    ('Pressler borer', GROWING, 'A Pressler borer is a hollow steel bit, also called a Haglöf increment borer, that is turned into the trunk to draw out a core. IWST describes manual or power boring, with a core 4.35 to 5.15 mm wide.',
     'ಪ್ರೆಸ್ಲರ್ ಬೋರರ್', 'प्रेस्लर बोरर', ['howlong']),
    ('Pterocarpus santalinus', BOTANY, 'Pterocarpus santalinus is the Latin name of red sandalwood, or red sanders, in India also called rakta chandan. It is a different tree, in the pea family, valued for its red wood and not for scent.',
     'ರಕ್ತಚಂದನ', 'लाल चंदन', ['redwhite']),
    ('Range Forest Officer', LAW, 'The Range Forest Officer is the forest officer for your area. In Karnataka you apply to the Range Forest Officer to cut a sandalwood tree. The officer visits and asks the revenue office about ownership.',
     'ವಲಯ ಅರಣ್ಯಾಧಿಕಾರಿ', 'रेंज फ़ॉरेस्ट ऑफ़िसर (वन क्षेत्राधिकारी)', ['karnataka', 'legal']),
    ('Reserve price', TRADE, 'A reserve price is the lowest price the seller will take at an auction.',
     'ಕನಿಷ್ಠ ಬೆಲೆ', 'रिज़र्व प्राइस', ['price']),
    ('Root parasite', BOTANY, 'A root parasite is a plant that takes some of what it needs through another plant’s roots. Sandalwood is a partial one, called a hemiparasite: it makes its own food from sunlight but takes water and minerals from a host.',
     'ಬೇರಿನ ಅರೆ-ಪರಾವಲಂಬಿ', 'जड़ का अर्ध-परजीवी', ['hosts']),
    ('Rotation', GROWING, 'A rotation is the years a planting stays in the ground until it is cut. Published harvest ages for sandalwood run from 15 to 30 years or more. They are opinions, cost assumptions and a few studies, not a measured best age, and in some States the forest department, not the grower, chooses the year.',
     'ಕಟಾವಿನ ಚಕ್ರ', 'रोपाई से कटाई तक का समय', ['howlong']),
    ('RTC (pahani)', LAW, 'The RTC is Karnataka’s land record, short for Record of Rights, Tenancy and Crops. It is called pahani in Kannada. Keep your RTC, your survey number and your own dated list and photos of what you planted. We couldn’t confirm how to get trees written into the RTC.',
     'ಪಹಣಿ', 'पहणी (कर्नाटक का भूमि रिकॉर्ड, RTC)', ['karnataka', 'legal']),
    ('Santalol', BOTANY, 'Santalols are the main scented compounds in sandalwood oil, in two forms, alpha and beta. The ISO standard for Santalum album oil sets a range for each. IWST’s 2021 review reports that heartwood from 6-year-old trees had low oil and a santalol share below the standard. Older trees had more.',
     'ಸ್ಯಾಂಟಲೋಲ್', 'सैंटालोल', ['howlong']),
    ('Santalum album', BOTANY, 'Santalum album is the Latin name of white sandalwood, the tree this site is about. It is in the sandalwood family, and only its heartwood is scented.',
     'ಶ್ರೀಗಂಧ', 'सफ़ेद चंदन', ['redwhite']),
    ('Sapwood', BOTANY, 'Sapwood is the pale outer wood under the bark. Heartwood is the dark wood inside it. Sapwood sells for far less.',
     'ಬಿಳಿ ಭಾಗ (ಹೊರಗಿನ ಬಿಳಿ ಕಟ್ಟಿಗೆ)', 'सफ़ेद लकड़ी', ['howlong', 'price']),
    ('Short-term host', GROWING, 'A short-term host is a short-lived host in the field for the first years, such as pigeon pea or sesbania. Reports run from 1 to 5 years. A 2021 review says growers in India mostly use two stages, a pot host and then long-term hosts, so in India this stage is often folded into the other two.',
     'ಕಡಿಮೆ ಕಾಲದ ಹೋಸ್ಟ್', 'कम समय का होस्ट', ['hosts']),
    ('Spacing', GROWING, 'Spacing is the distance between plants. Plans name the grid for the sandalwood, with hosts added between. At 5 m × 4 m an acre holds about 202 sandalwood and 202 hosts, and at 6 m × 3 m, 225 of each. Hosts go about 2 to 4 metres from each sandalwood in the Indian plans we found; a 2021 review gives 1.5 to 3 metres.',
     'ಅಂತರ', 'पौधों के बीच की दूरी', ['cost', 'hosts']),
    ('Spike disease', BOTANY, 'Spike disease is a lethal sandalwood disease caused by a phytoplasma and carried mainly by sap-sucking insects, and also through joined roots and infected plants. The leaves become small, narrow and stiff, and the tree declines. We found no cure.',
     'ಸ್ಪೈಕ್ ರೋಗ', 'स्पाइक रोग', ['spike']),
    ('Tahsildar', LAW, 'The Tahsildar is the taluk’s revenue officer. The revenue office, headed by the Tahsildar, is one place to ask for your RTC.',
     'ತಹಶೀಲ್ದಾರ್', 'तहसीलदार', ['karnataka']),
    ('Transit pass', LAW, 'A transit pass is the forest department’s paper that lets wood travel. Karnataka, Maharashtra and Gujarat need one, and Maharashtra also asks for a registered property mark for scented sandalwood. Moving wood without the right pass can be an offence, so ask your forest office first.',
     'ಸಾಗಣೆ ಪಾಸ್', 'ट्रांज़िट पास (ढुलाई का पास)', ['legal', 'karnataka']),
    ('Yield', GROWING, 'In farming, a yield is how much a crop gives. For sandalwood the figure that can be checked is kilograms of heartwood per tree, and who weighed it. The crore guide shows how widely weighed trees varied, and where they grew.',
     'ಇಳುವರಿ', 'पैदावार', ['crore']),
]


# other spellings people type (the search matches these as well as the English, Kannada and Hindi words)
VARIANTS = {
    'Chandan, srigandha': 'chandana chandanam sandal sandalwood shrigandha sri gandha sirigandha srigandhada safed chandan white sandalwood',
    'RTC (pahani)': 'pahani pahni pahanee record of rights tenancy crops land record',
    'Haustorium': 'haustoria hastorium',
    'Hiduvali': 'hiduvalli haduvali hiduvali',
    'Tahsildar': 'tehsildar tahasildar tahsildhar',
    'Transit pass': 'tp permit transport pass',
    'KSDL': 'karnataka soaps detergents mysore sandal soap',
    'Pterocarpus santalinus': 'red sanders red sandalwood rakta chandan raktachandana',
    'Heartwood': 'cheegu chegu kernel',
    'Billet': 'dimmi dimme',
    'IWST': 'institute of wood science technology',
    'Santalum album': 'white sandalwood',
    'Host plant': 'hosts host tree',
    'Crore-per-acre claim': 'crore per acre karod',
    'Spike disease': 'spike sandal spike',
    'Presumption rule (section 84)': 'section 84 forest act',
    'Core sample': 'core boring increment',
}


def slug(name):
    return 't-' + ''.join(c if c.isalnum() else '-' for c in name.lower().split(' (')[0].split(',')[0]).strip('-').replace('--', '-')


def term(name, group, meaning, kn, hi, guides):
    words = ''
    if kn or hi:
        bits = (f'<span><b>Kannada</b> <span lang="kn">{kn}</span></span>' if kn else '') + (f'<span><b>Hindi</b> <span lang="hi">{hi}</span></span>' if hi else '')
        words = f'<p class="gl-w">{bits}</p>'
    see = ''.join(f'<li>{more(*GUIDE[g])}</li>' for g in guides)
    nat = (f'<span class="gl-nv" lang="kn">{kn}</span>' if kn else '') + (f'<span class="gl-nv" lang="hi">{hi}</span>' if hi else '')
    q = f'{name} {group} {VARIANTS.get(name, "")}'
    return (f'<div class="gl-t" id="{slug(name)}" data-lf-item data-lf-text="dt" data-tags="topic:g{GROUPS.index(group)} letter:{name[0].lower()}" data-q="{q}"><dt>{nat}<span class="gl-n" lang="en"><!--en-->{name}<!--/en--></span> <span class="gl-tag">{group}</span></dt>'
            f'<dd><p>{meaning}</p>{words}<ul class="gl-see">{see}</ul></dd></div>')


ORDERED = sorted(TERMS, key=lambda t: t[0].lower().replace('(', '').replace('“', ''))
LETTERS = sorted({t[0][0].upper() for t in ORDERED})
COUNT = len(ORDERED)
ALPHABET = [chr(c) for c in range(65, 91)]


def jump_bar():
    items = ''.join(f'<li><a href="#l-{c.lower()}">{c}</a></li>' for c in ALPHABET if c in LETTERS)
    return f'<nav class="gl-az wrap lu-nojs" aria-label="Jump to a letter"><ol>{items}</ol></nav>'


def group_links():
    first = {g: next(slug(t[0]) for t in ORDERED if t[1] == g) for g in GROUPS}
    links = ''.join(f'<li><a href="#{first[g]}">{g}</a></li>' for g in GROUPS)
    return f'<nav class="gl-grp wrap lu-nojs" aria-labelledby="gl-grp-h"><b id="gl-grp-h">By topic</b><ul>{links}</ul></nav>'


def native_index():
    def part(code, label, pick):
        words = sorted({(pick(t), slug(t[0]), t[0]) for t in TERMS if any(ord(c) > 127 for c in pick(t))})
        shared = {w for w, _, _ in words if sum(1 for x, _, _ in words if x == w) > 1}
        links = ''.join(f'<li><a href="#{a}"><span lang="{code}">{w}</span>' + (f' <span lang="en" class="gl-nat-en">(<!--en-->{n}<!--/en-->)</span>' if w in shared else '') + '</a></li>' for w, a, n in words)
        return f'<div><b>{label}</b><ul>{links}</ul></div>'
    return ('<details class="gl-nat wrap lu-nojs"><summary>Find a word by its Kannada or Hindi spelling</summary><div class="gl-nat-g">'
            + part('kn', 'Kannada', lambda t: t[3]) + part('hi', 'Hindi', lambda t: t[4]) + '</div><p class="gl-nat-note">Entries are in English order. Use this list to find them by Kannada or Hindi spelling.</p></details>')


def letter_sections():
    out = []
    for c in LETTERS:
        rows = ''.join(term(*t) for t in ORDERED if t[0][0].upper() == c)
        out.append(f'<section id="l-{c.lower()}" class="gl-sec"><h2>{c}</h2><div><dl>{rows}</dl></div></section>')
    return out


# ---------------------------------------------------------------- the short answer
TOPICS = [(BOTANY, 'the tree and its parts: heartwood, sapwood, host plants, haustoria'), (GROWING, 'the nursery and the field: pits, spacing, hardening, core samples'),
          (TRADE, 'the wood and how it is sold: billets, chips, grades, depots, auctions, and the crore-per-acre claim'), (LAW, 'the paper and the officers: transit pass, RTC, the presumption rule, CITES'),
          (RESEARCH, 'two words you meet in the studies')]
SHORT = (f'<section class="short-ans wrap" id="short-answer"><h2>What do the common sandalwood words mean? The short answer</h2>'
         f'<p>This glossary explains {COUNT} words you meet in sandalwood guides and sandalwood talk. Each has a meaning in a sentence or two, the Kannada and Hindi word where people use a different one, and a link to the guide with the details and sources.</p>'
         + cards(*[f'<b>{g}:</b> {d}.' for g, d in TOPICS], cls='hl-facts')
         + f'<p class="upd">{UPDATED}</p></section>')

def finder_ui():
    topics = [(f'g{i}', g) for i, g in enumerate(GROUPS)]
    letters = [(c.lower(), c) for c in ALPHABET if c in LETTERS]
    return (learn_ui.finder([learn_ui.search('gl-q', 'Search the words', 'Type in English, Kannada or Hindi. Other spellings work too, such as “pahani” or “chandana”.'),
                             learn_ui.chips('gl-fg', 'By topic', topics, 'topic'), learn_ui.chips('gl-fl', 'By letter', letters, 'letter')], 'words shown', COUNT, 'Clear the search and filters')
            + learn_ui.none('No word matches. Try another spelling, or clear the filters.'))


# ---------------------------------------------------------------- drawing 1: one cut trunk, labelled (same colours and shapes as the how-long guide)
TRUNK_PARTS = [('Bark', 'The outer skin, drawn thinner than real bark and not to scale.'), ('Sapwood', 'The pale wood under the bark.'), ('Heartwood', 'The dark, scented core. This is the part that is sold.'), ('Pith', 'The soft middle, drawn as a dot.')]
# where each leader line starts on the trunk (x, y in the 300 by 240 drawing) and where its badge sits (y)
LEADS = [((179, 36), 30), ((188, 95), 90), ((149, 128), 150), ((120, 120), 210)]


def trunk_svg():
    layers = (f'<path class="hl-bk" data-part="1" d="{trunk_edge(108, 1.2)}"/><path class="hl-sap" data-part="2" d="{trunk_edge(98, 1.4)}"/><path class="hl-heart" data-part="3" d="{trunk_edge(41, 2)}"/>'
              '<circle class="gl-pith" data-part="4" cx="120" cy="120" r="5"/>')
    lines = ''.join(f'<path class="gl-halo" d="M{x} {y}L258 {by}"/><path class="gl-lead" d="M{x} {y}L258 {by}"/><circle class="gl-dot" cx="{x}" cy="{y}" r="4"/>' for (x, y), by in LEADS)
    return f'<svg viewBox="0 0 300 240" aria-hidden="true" focusable="false">{layers}{lines}</svg>'


def badges(spots):
    return ''.join(f'<i class="gl-b" data-part="{i}" style="left:{x:g}%;top:{y:g}%"></i>' for i, (x, y) in enumerate(spots, 1))


TRUNK_LABEL = ('A sandalwood trunk cut across, with four parts labelled from the outside in. Bark, the outer skin. Sapwood, the pale wood under the bark. '
               'Heartwood, the dark, scented core, the part that is sold. Pith, the soft middle, drawn as a dot. The heartwood is drawn at about 42% of the trunk’s width, one study’s average and not a typical tree. The bark is not to scale. A real trunk differs from tree to tree.')
TRUNK_FIG = ('<figure class="dw gl-fig gl-cut" data-see data-parts data-start="3"><div class="wrap"><p class="vh">' + TRUNK_LABEL + '</p>'
             '<p class="gl-cap"><b>Inside a sandalwood trunk</b><span>A trunk cut across, from the outside in, with one study’s heartwood width.</span></p>'
             '<div class="gl-draw"><div class="gl-pic" aria-hidden="true">' + trunk_svg() + badges([(86.3, 12.5), (86.3, 37.5), (86.3, 62.5), (86.3, 87.5)]) + '</div>'
             '<ol class="gl-key">' + ''.join(f'<li data-part="{i}"><b>{n}</b><span>{d}</span></li>' for i, (n, d) in enumerate(TRUNK_PARTS, 1)) + '</ol></div>'
             '<p class="gl-note">One study’s average, not a typical tree: in a Karnataka research collection at about 20 years, trees that had heartwood averaged 4.8 cm of it in a trunk of 11.5 cm. The bark is not to scale. The how-long guide shows six studies, from about 30% to 52%.</p></div></figure>')

# ---------------------------------------------------------------- drawing 2: roots and host, the guide's own roots drawing with labels
ROOT_PARTS = [('Sandalwood roots', 'Red lines.'), ('Host roots', 'Blue lines.'), ('Haustorium', 'The red oval, where a sandalwood root grips a host root and takes water and minerals.'), ('The ground', 'Both plants’ roots lie under it.')]


def roots_pic():
    s = planting[planting.index('<figure role="img"'):planting.index('</figure>') + 9]
    inner = s[s.index('>') + 1:s.rindex('</figure>')].replace('>Helper plant<', '>Host plant<')
    cut = inner.index('<svg class="under"')
    ground, under = inner[:cut], inner[cut:]
    under = under.replace('</svg>', '<line class="gl-tick" x1="300" y1="118" x2="300" y2="172"/></svg>')
    under = under.replace('<g class="a">', '<g class="a" data-part="1">').replace('<g class="b">', '<g class="b" data-part="2">').replace('<g class="j">', '<g class="j" data-part="3">')
    return f'{ground}<div class="gl-ug">{under}{badges([(28.5, 20), (71.7, 25), (50, 71.7), (90, 0)])}</div>'


ROOTS_LABEL = ('A sandalwood plant and a host plant side by side, with their roots under the ground. Four parts are labelled. Sandalwood roots are the red lines. Host roots are the blue lines. '
               'The haustorium is the red oval where a sandalwood root grips a host root and takes water and minerals. The ground is the line across the top of the roots. A real root has many haustoria. The drawing is a sketch.')
ROOTS_FIG = ('<figure class="dw gl-fig gl-roots" data-see data-parts data-start="3"><div class="wrap"><p class="vh">' + ROOTS_LABEL + '</p>'
             '<p class="gl-cap"><b>Roots and host, under the ground</b><span>How a sandalwood plant joins its host.</span></p>'
             '<div class="gl-draw"><div class="gl-pic" aria-hidden="true">' + roots_pic() + '</div>'
             '<ol class="gl-key">' + ''.join(f'<li data-part="{i}"><b>{n}</b><span>{d}</span></li>' for i, (n, d) in enumerate(ROOT_PARTS, 1)) + '</ol></div>'
             '<p class="gl-note">A real root has many haustoria. The host guide explains how to choose hosts.</p></div></figure>')

DRAWINGS = (jump_bar() + group_links() + native_index()
            + '<p class="gl-skip wrap lu-nojs"><a class="link" href="#l-a">Jump to the terms</a> <a class="link" href="#drawings">See the two drawings</a></p>')
FIGS = f'<div class="gl-figs" id="drawings">{TRUNK_FIG}{ROOTS_FIG}</div>'

SOURCES = [
    ('The Learn guides, last checked 12 December 2026', 'Every meaning here is taken from the guide it links to, and from that guide’s own sources, with their strengths and limits. Where two guides count differently, as with Karnataka’s 18 classes and 20 price rows, this page says both.', ''),
    ('Wikipedia, “Sandalwood oil”, read 12 December 2026', 'Santalols as the main compounds of the oil, in alpha and beta forms, and the ISO 3518 range for Santalum album oil. A general reference.', 'https://en.wikipedia.org/wiki/Sandalwood_oil'),
    ('Wikipedia, “Mysore Sandal Soap”, read 12 December 2026', 'The full name of KSDL and its owner. A general reference.', 'https://en.wikipedia.org/wiki/Mysore_Sandal_Soap'),
    ('Wikipedia, “Pith”, read 12 December 2026', 'What pith is in a woody stem. A general reference. Our guides don’t measure pith.', 'https://en.wikipedia.org/wiki/Pith'),
]


def src(n, what, url):
    name = f'<a class="link" href="{url}">{n} {OUT}</a>' if url else f'<b>{n}</b>'
    return f'<li>{name}<span>{what}</span></li>'


NEXT = [('Weighing it up?', 'Is sandalwood farming worth it?', '/learn/is-sandalwood-farming-worth-it/', 'offer')]
SOURCE_PART = part('Sources', '<ol class="src-list">' + ''.join(src(*s) for s in SOURCES) + '</ol>'
                   + p('The Kannada and Hindi words are the ones our Kannada and Hindi pages use. Where a word is left out, people use the English or Latin word. We found no source for a better one. The studies behind these words are summarised in <a href="/learn/research/">Research on Indian sandalwood, in plain words</a>.'), 'sources')


def main():
    q, n, u, mark = NEXT[0]
    return f'''<main id="main" class="guide long crore-g legal-g gl-g hl-g hl-u">
  <section class="gd-top"><div class="wrap">{trail(CRUMB, HUB)}<h1>{H1}</h1><p class="lead">Plain meanings for the words in sandalwood guides and talk, with the Kannada and Hindi words and the guide for each.</p></div></section>
  {SHORT}{finder_ui()}{DRAWINGS}
  <div class="gd wrap">{''.join(letter_sections())}</div>
  {FIGS}
  <div class="gd wrap">{SOURCE_PART}</div>
  {next_step(q, n, u, mark, 'dark')}
  {talk()}
</main>'''


def page():
    return {'headline': H1, 'path': PAGE_URL, 'name': CRUMB, 'title': TITLE, 'desc': DESC, 'main': main(), 'crumbs': [HUB]}

"""Learn: "Research on Indian sandalwood, in plain words", summaries of published research on Santalum album. Copy: v3/learn-build/15-open-research/copy-en.md.
Sixteen of the 18 studies are in the Sources lists of the finished guides (01 to 14); the other two say why they are here. Authors are named; RISPL is not an author of any of them.
CSS: block-print/inner_p15.css (rs- classes). The page is an article-type page (Article data: block_site.py).
"""
from guide_crore import OUT, p, part
from kit import more, next_step, talk, trail
from learn_glossary import GUIDE
import learn_ui

HUB = ('Learn', '/learn/')
PAGE_URL = '/learn/research/'
H1 = 'Research on Indian sandalwood, in plain words'
TITLE = 'Sandalwood Research Papers, Summarised: 18 Studies | RISPL'
DESC = 'Plain summaries of 18 research papers on Indian sandalwood (Santalum album): heartwood, hosts, survival, spike disease, oil, markets. Limits and links.'
UPDATED = 'This is a list chosen on 12 December 2026, not a search of all the research. Papers published since are not in it.'

FIELD, POT, REVIEW, GROWERS, MODEL = 'Trees measured or cut', 'Pot study', 'Review', 'Grower survey', 'Model or forecast'
TYPES = [FIELD, POT, REVIEW, GROWERS, MODEL]
TYPE_NOTE = {FIELD: 'trees in the ground were measured, cored, counted or felled', POT: 'plants grown in pots', REVIEW: 'a writer collects and weighs earlier papers',
             GROWERS: 'farmers were asked what happened on their farms', MODEL: 'a calculation or forecast built on chosen inputs'}
HEART, HOSTS, CARE, SPIKE, OIL, MARKET = 'Heartwood and growth', 'Hosts', 'Survival and care', 'Spike disease', 'Oil and quality', 'Markets and policy'
TOPICS = [HEART, HOSTS, CARE, SPIKE, OIL, MARKET]
TOPIC_Q = {HEART: 'What does research say about heartwood and growth?', HOSTS: 'What does research say about host plants?', CARE: 'What does research say about survival and care?',
           SPIKE: 'What does research say about spike disease?', OIL: 'What does research say about oil and checking quality?', MARKET: 'What does research say about markets and prices?'}

# (id, short name, year, topic, type, heading, citation, access, studied, found, limits, guides, link text, link url)
S = [
    ('kumar11', 'Arun Kumar and others', 2011, HEART, FIELD, '111 trees at 20 years, one research site',
     'Arun Kumar AN, Srinivasa YB, Joshi G and Seetharam A (2011). “Variability in and relation between tree growth, heartwood and oil content in sandalwood (Santalum album L.)”. Current Science 100(6): 827–830.',
     'Free to read: the journal’s PDF is open. We read all four pages. It is a short research note, not a full paper.',
     'Trees in a research collection that the Institute of Wood Science and Technology (IWST) planted in 1982–83 at Hoskote, near Bengaluru. In 2002–2003, when the trees were 20 years old, the authors took cores from 111 trees, three picked at random from each of 37 collections. Each collection came from a different natural tree. Pongamia was the host, and the trees were watered for the first two years only.',
     ['Heartwood had not started in about 14% of the trees. In the rest, the heartwood measured from 1.3 to 9.6 cm across and averaged about 5 cm, and the oil ran from 0.4% to 2.6% of the heartwood. The trees themselves were small, 8 to 15 cm across.',
      'A thicker tree usually had a wider heartwood core. A thicker tree did not usually have more oil.'],
     'The mother trees were picked for good growth and heartwood, and high deaths meant only 37 of the 51 collections could be used, so this is a group of survivors. It is one site, and the collection was lost to thieves in 2003–2004, so no one can re-measure it. The authors cored about 60 cm above the ground, not at chest height.',
     ['howlong', 'crore', 'myths', 'worth'], 'Open the PDF', 'https://www.currentscience.ac.in/Volumes/100/06/0827.pdf'),
    ('brand12', 'Brand, Norris and Dumbrell', 2012, HEART, FIELD, '32 felled trees at 16 years, Western Australia',
     'Brand JE, Norris LJ and Dumbrell IC (2012). “Estimated heartwood weights and oil concentrations within 16-year-old Indian sandalwood trees planted near Kununurra, Western Australia”. Australian Forestry 75(4): 225–232.',
     'Abstract only. The paper is behind a paywall, and we read its abstract (the short summary the authors print at the top), not the paper.',
     '32 Indian sandalwood trees on one plantation near Kununurra, Western Australia, felled at 16 years, with the heartwood weight estimated from cut sections. Kununurra is in the Ord River Irrigation Area, so the trees were watered (Barbour and others, 2010). The site held about 260 trees a hectare.',
     ['The estimated average was 5.8 kg of dried heartwood a tree. The three largest trees held 24 to 30 kg each, and nine trees held 1 kg or less.',
      'Thicker trees held much more heartwood: trunk width explained about 87% of the difference in heartwood weight.',
      'The oil in the heartwood averaged 5.0%, and the authors report that its main scent compounds met the ISO standard for the oil. That is one site.',
      'It is the one felled-tree average at near-harvest age that we found. It also shows why an average hides so much: the trees ran from almost none to 30 kg.'],
     'One watered site in Australia, not an Indian farm. The heartwood weights were calculated from cross-sections cut at five heights, so they are estimates, and we read the abstract only.',
     ['howlong', 'crore', 'hosts', 'myths'], 'Publisher page (DOI)', 'https://doi.org/10.1080/00049158.2012.10676406'),
    ('sridhar26', 'Sridhar and others', 2026, HEART, FIELD, '20 felled trees at 15 years, one farm in Jhansi',
     'Sridhar KB and others (2026). “Sandalwood based agroforestry systems in Bundelkhand region of central India”. Plant Science Today 13(1).',
     'Free to read. We read the whole paper.',
     'A survey of sandalwood in the dry Bundelkhand region of central India found one well-established private plantation at Deligaon, Jhansi, planted in 2000. The survey was in 2015–2016, and the authors identified, marked and felled 20 mature trees from it at 15 years, to weigh the heartwood and test the oil.',
     ['Heartwood ran from 5 kg to 30 kg a tree, and oil from 1.7% to 4.0%.',
      'It is the first felled-tree set from an Indian farm that we found. The researchers marked the trees, so this is not a farm average. All 20 trees had some heartwood at 15 years.'],
     'It is one farm. The paper gives a range, and no average we could use. It gives no count of how many trees were planted and how many lived, and the plantation was watered by tanker in summer. Two of its authors also wrote the 2024 review on this page.',
     ['crore', 'myths', 'worth'], 'Publisher page (DOI)', 'https://doi.org/10.14719/pst.9637'),
    ('ds26', 'Divakara and Sankar', 2026, HEART, FIELD, '73 farm plots in Karnataka, heartwood by electrical scan',
     'Divakara BN and Sankar GM (2026). “Assessment of performance of sandalwood grown under different agro-climatic zones of Karnataka”. Open Journal of Forestry 16(3): 305–346.',
     'Free to read. We read the abstract, methods, plot table and results, not every page.',
     '73 sandalwood plots on farms across the agro-climatic zones of Karnataka, with an average age of about 10 years. The authors measured heartwood with electrical resistance tomography (ERT), a scan that sends a small current through the trunk.',
     ['Heartwood share was linked to tree age in some zones and in the combined data.',
      'It shows the scan can be run on standing farm trees. It does not show the scan measures heartwood correctly, and the authors say ERT needs calibration and validation for each species.'],
     'The tree ages came from what the farmers remembered. The version we read doesn’t show the scan checked against felled trees. An earlier Australian test found a scan did not match felled discs (Barbour, Norris and Burgess, 2010, a government report in our records).',
     ['howlong'], 'Publisher page (DOI)', 'https://doi.org/10.4236/ojf.2026.163019'),
    ('dodd20', 'Doddabasawa, Chittapur and Lokesh', 2020, HOSTS, FIELD, 'Which plants stood beside wild sandalwood near one town in Yadgir',
     'Doddabasawa, Chittapur BM and Lokesh R (2020). “Parasitism ecology of sandalwood (Santalum album L.) for commercial production in the semi-arid tropics”. Current Science 119(4): 699–703.',
     'Free to read: the journal’s PDF is open. We read the whole paper.',
     'Wild sandalwood trees within a few kilometres of Bheemarayanagudi, in the north-east dry zone of Karnataka, in 2019–2020. The authors recorded which plant stood beside each sandalwood and how far away. The paper does not say how many trees were recorded.',
     ['Sandalwood was found joined to nine tree species in four plant families. Six were legumes, plants of the pea family, and the most common was babul (Acacia nilotica), with 16 sightings.',
      'The authors also compared sandalwood size by host, and found the biggest trees beside babul (about 31 cm round) and the smallest beside neem (about 13 cm). They suggest babul and Cassia siamea as hosts about 2.5 m away in this dry zone, and a spacing of 6 m × 6 m or 5 m × 5 m with sandalwood 2.5 to 3 m from each host.'],
     'These are wild trees of unknown age, not plantations, so a bigger tree beside babul may simply be an older tree. Seeing two plants side by side doesn’t show that the host helped the sandalwood grow.',
     ['hosts'], 'Publisher page (DOI)', 'https://doi.org/10.18520/cs/v119/i4/699-703'),
    ('rocha17', 'Rocha and others', 2017, HOSTS, FIELD, 'Two six-year-old trees, one with a host and one without',
     'Rocha D, Ashokan PK, Santhoshkumar AV, Anoop EV and Sureshkumar P (2017). “Anatomy and functional status of haustoria in field grown sandalwood tree (Santalum album L.)”. Current Science 113(1): 130–133.',
     'Free to read: the journal’s PDF is open. We read the abstract and the opening pages.',
     'Two six-year-old sandalwood trees at the Kerala Agricultural University in Thrissur: one grown alone and one beside a casuarina host. The authors looked at the roots, and labelled the host with a radioactive form of phosphorus to see whether it passed into the sandalwood.',
     ['The sandalwood grown with a host had the most root joins (haustoria). Even so, the sandalwood also joined other plants, including grass, up to 3 m away.',
      'The labelled phosphorus reached the sandalwood within six hours, so the joins do carry material. In a test with several host combinations, between about 29% and 79% of it reached the sandalwood, and the joins were not direct pipe to pipe. The authors saw some pass back from sandalwood to host, and they conclude a host is not strictly needed.'],
     'The comparison of alone against with a host rests on one tree each, so the numbers are tiny. The conclusion that a host is not needed goes against the other host studies we read, and we do not rely on it.',
     ['hosts'], 'Publisher page (DOI)', 'https://doi.org/10.18520/cs/v113/i01/130-133'),
    ('verma24', 'Verma and others', 2024, HOSTS, POT, 'Ten hosts in pots for six months, Haryana',
     'Verma K, Kumar A, Kumar R, Bhardwaj AK, Devi S, Sharma A and others (2024). “Host–parasite interaction: an insight into the growth and physiological responses of sandalwood and associated host species”. Frontiers in Forests and Global Change 7: 1395394.',
     'Free to read. We read the full text on 12 December 2026.',
     'A pot trial at the ICAR Central Soil Salinity Research Institute, Karnal, Haryana. Sandalwood and ten host species were transplanted into 15-kg plastic pots in October 2020, in a rain-free pothouse. The nursery host was taken out after two months, and the plants were measured in March 2021. The paper says 50 plants of each, in five blocks, with a sandalwood-alone control, and doesn’t say how many pots went to each host.',
     ['Sandalwood grew best with sissoo (Dalbergia sissoo) and casuarina (Casuarina equisetifolia). Among the hosts themselves, jamun (Syzygium cumini) grew best, then citrus and subabul (Leucaena).',
      'The authors say the host and the sandalwood affect each other’s growth and water use, and that plantations can be developed with sissoo and casuarina.'],
     'It lasted six months, in pots, at one site in the north, and the sandalwood had a host joined for about four of the six. A plant that does well in a pot for six months may not do well in a field for ten years, and the paper states no limits of its own.',
     ['hosts'], 'Publisher page (DOI)', 'https://doi.org/10.3389/ffgc.2024.1395394'),
    ('chavan24', 'Chavan and others', 2024, HOSTS, REVIEW, 'A review of Indian sandalwood cultivation',
     'Chavan SB, Uthappa AR and others (2024). “Past, present and future of Indian sandalwood (Santalum album) cultivation and commercial prospects”. Discover Applied Sciences 6: 627.',
     'Free to read. We read the heartwood, yield, protection and host sections and the reference list, not every page.',
     'A review of earlier papers on Indian sandalwood. It covers hosts, growing, heartwood, protection and markets, and includes a table of favourable and unfavourable hosts.',
     ['It gathers in one place what Indian studies say about hosts, and it is a good way to find the original papers.',
      'It also states that a 15-year rotation “can yield at least 15 kg” of heartwood a tree, citing Mishra and others (2018), which we could not read. The same 15 kg is an input in the 2018 cost model on this page.'],
     'We found no weighed Indian set that supports the 15 kg: the one Indian felled set, Sridhar above, ran from 5 to 30 kg. A review adds no new measurements. Its method is a Google Scholar search (the first 97 results, English only), so papers outside that search are missed.',
     ['hosts'], 'Publisher page (DOI)', 'https://doi.org/10.1007/s42452-024-06337-8'),
    ('dodd21', 'Doddabasawa and Chittapur', 2021, CARE, REVIEW, 'A review of hosts, spacing and early survival',
     'Doddabasawa and Chittapur BM (2021). “Sandalwood plantations: points to ponder”. Current Science 120(7): 1184–1193.',
     'Free to read: the journal’s PDF is open. We read it all, except the two host tables, which are images.',
     'A review of papers on how sandalwood and its hosts work together, with a table of spacings and host counts used in Indian plantations.',
     ['It says sandalwood can live up to about a year without a host, and that survival is poor after the second and third years. It says establishment is better with a pot host in the nursery and a second host in the field.',
      'For spacing it gives 2.5 to 3 m between sandalwood and host. Its abstract says two or three hosts to each sandalwood, though its own table of Indian plantations lists one host for each. It says the best age to harvest would be 25 to 30 years, and that trees should grow over 15 years for heartwood and oil.'],
     'A narrative review, with no stated search method. The harvest age is the authors’ opinion, not a measurement, and they say there are no long-term studies to confirm it.',
     ['young', 'hosts', 'cost', 'howlong'], 'Publisher page (DOI)', 'https://doi.org/10.18520/cs/v120/i7/1184-1193'),
    ('mccomb09', 'McComb', 2009, CARE, FIELD, 'Clones on different hosts at three Australian sites, to 14 years',
     'McComb JA (2009). “Clonal Santalum album growth, oil content and composition on different hosts and at different locations”. Journal of the Royal Society of Western Australia 92: 15–25.',
     'Free to read in a university repository copy, which we read in full. The link is to the repository page.',
     'Two trials in Western Australia, followed for 14 years. In the first, two clones of Indian sandalwood grew on two hosts at Kununurra, Carnarvon and Geraldton, with three or four groups of 5 to 10 plants at each site. In the second, one clone grew at Kununurra on three different hosts.',
     ['Survival differed by site and clone. One clone at Kununurra had only 33% alive at the end, with most deaths at 4 to 6 years. The same clone had 80% to 90% alive at Carnarvon and Geraldton. The other clone had 60% at Carnarvon and 41% at Geraldton.',
      'Heartwood was first found in year 10 at Carnarvon. None had formed by year 14 at Geraldton, the coolest and driest site. Oil in the heartwood was highest at Kununurra, up to 4.4%.',
      'In the second trial, growth was best on sissoo (Dalbergia sissoo) and oil was highest with Acacia mangium as host.'],
     'Watered research plots in Australia, with clones, so the results can’t be carried over to Indian farms. The groups are small, and there are two clones in one trial and one in the other.',
     ['howlong', 'young', 'crore', 'hosts', 'myths'], 'Repository page', 'https://researchportal.murdoch.edu.au/esploro/outputs/journalArticle/Clonal-Santalum-album-growth-oil-content/991005544246707891'),
    ('soundarya23', 'Soundarya', 2023, CARE, GROWERS, '200 Karnataka growers: survival and theft',
     'Soundarya SR (2023). “An economic assessment of sandalwood cultivation in Karnataka”. PhD thesis in agricultural economics, University of Agricultural Sciences, Dharwad.',
     'Open: the thesis is on the university’s Krishikosh repository. We read the methods and the summary closely, and the results tables more quickly.',
     'A survey of 200 sandalwood growers in Karnataka, found by asking one grower to name the next (snowball sampling) through IWST and growers’ associations. It also builds cost-and-sales models for six farm set-ups. It is a thesis, not a journal paper.',
     ['On average about 82% of the trees were still alive, at about 7 years. This is survival so far, not survival to harvest.',
      'Theft was the greatest worry: 183 of the 200 growers ranked it first. In the same survey, 8% had actually had trees stolen, mostly young trees.'],
     'The growers are not a random sample, and all counts are what the growers reported. Growers who lost all their trees are less likely to have been named by other growers, so the survival figure may be too high. Its yield and price inputs come from interviews with IWST scientists, so we use only its survival, theft and cost counts.',
     ['crore', 'young', 'cost', 'worth'], 'Repository page', 'https://krishikosh.egranth.ac.in/handle/1/5810244445'),
    ('shanbhag26', 'Shanbhag and others', 2026, CARE, FIELD, 'A borer survey of plantations in five States',
     'Shanbhag RR, Kavya N, Manjula KN, Sundararaj R and Padma S (2026). “Incidence of Polyphagozerra coffeae infestation to sandalwood plantations of southern India”. Current Science 130(5): 458–460.',
     'Free to read: the journal’s PDF is open. We read the abstract, introduction and survey passages and skimmed the rest.',
     'A roving survey in 2022–2024 by IWST’s forest protection division of sandalwood plantations in Karnataka, Tamil Nadu, Telangana, Andhra Pradesh and Kerala, for the red stem borer, a moth whose grubs bore into stems.',
     ['The borer was found in all five States, but the counts differ: Telangana 10.3% of plants attacked (8 plantations), Andhra Pradesh 8.8% (10), Karnataka 7.3% (33), Tamil Nadu 4.9% (16) and Kerala 2% (one plantation). The authors report up to 13% plant loss in large Karnataka plantations.',
      'Pruned plantations (44) averaged 7% attacked and unpruned plantations (24) 3%. The authors read this as pruning making plants easier to attack, but the plantations differ in other ways too.'],
     'A roving survey, not a random sample. We have not checked how plant ages were handled, and borer deaths are not separated from other deaths in the passages we read.',
     [], 'Open the PDF', 'https://www.currentscience.ac.in/Volumes/130/05/0458.pdf'),
    ('selvaraj23', 'Selvaraj and others', 2023, SPIKE, REVIEW, 'A review of how spike disease is tested',
     'Selvaraj V, Suryanarayana V, Venkataravanappa V, Rao GP and Mandal B (2023). “Diagnosis of phytoplasma associated with the sandalwood spike disease”. Indian Journal of Entomology 85(4): 1115–1126.',
     'Free to read: the journal’s PDF is open. We read it in full.',
     'A review of what is known about spike disease and the tests used to find its cause in a tree. It lists the gene sequences published so far.',
     ['Spike is caused by a phytoplasma, a bacterium with no cell wall that lives in the plant’s food tubes. The review puts it in the aster yellows group, subgroup 16SrI-B; its abstract also names 16SrXI-B.',
      'It says leafhoppers carry the disease and that it also passes through grafted roots. Infected plants take a long time to show signs and then die. The leaves turn small, crowded and stiff.',
      'Of the tests, the biological and microscope tests are slow and ambiguous. Tests that look for the germ’s proteins (ELISA) or its genes (PCR) are better.'],
     'It is a review of other people’s work. Very few sequences exist: of the 16 it lists, 15 fall in one group, which is why we leave the exact group open. We found no field trial of a cure in it.',
     ['spike'], 'Publisher page (DOI)', 'https://doi.org/10.55446/ije.2022.456'),
    ('teixeira16', 'Teixeira da Silva and others', 2016, SPIKE, REVIEW, 'A short review of what is known about spike disease',
     'Teixeira da Silva JA, Kher MM, Soner D and Nataraj M (2016). “Sandalwood spike disease: a brief synthesis”. Environmental and Experimental Biology 14(4): 199–204.',
     'Free to read. We read the whole review.',
     'A six-page review of a century of papers on spike disease, written to stir more interest in it, with a note that sandalwood growing has spread to mainland China and Australia.',
     ['It says most early work only described the disease, that three groups confirmed a phytoplasma as the cause in 1969, and that only one group has named it by gene tests, as aster yellows subgroup 16SrI-B.',
      'The authors think tissue culture to make disease-free clones, and gene-engineered resistant trees, may be the only realistic ways to rid forests of spike. That is their view, not a finished remedy.'],
     'A brief review with no stated search method. It describes no trial of a cure on farms.',
     ['spike'], 'Publisher page (DOI)', 'https://doi.org/10.22364/eeb.14.26'),
    ('mondal20', 'Mondal, Sundararaj and Yashavantha Rao', 2020, SPIKE, REVIEW, 'A review of spike disease, its cause and the case for tissue culture',
     'Mondal S, Sundararaj R and Yashavantha Rao HC (2020). “A critical appraisal on the recurrence of sandalwood spike disease and its management practices”. Forest Pathology 50(6).',
     'Abstract only. We read the publisher’s abstract and couldn’t open the full paper.',
     'A review whose title is about why spike disease recurs and how it is managed. Its abstract speaks of the cause, a century of papers that mostly described the disease, and ways to make resistant or disease-free plants; it says it was written to explain the disease to plant pathologists and encourage more research.',
     ['The abstract says three research groups reported in 1969 that a phytoplasma causes the disease, but that its identity was confirmed by gene tests only recently, and that the germ is very like the aster yellows subgroup 16SrI-B.',
      'The authors think tissue culture, to make disease-resistant or disease-free plants, may be the most realistic solution. That is their view, not a finished remedy.'],
     'We have the abstract only, so we can’t say what the paper weighs and what it leaves out. A line in an abstract is not a trial result.',
     [], 'Publisher page (DOI)', 'https://doi.org/10.1111/efp.12648'),
    ('jones07', 'Jones, Plummer and Barbour', 2007, OIL, FIELD, 'Can a core sample predict oil? 22 trees at 10 years',
     'Jones CG, Plummer JA and Barbour EL (2007). “Non-destructive sampling of Indian sandalwood (Santalum album L.) for oil content and composition”. Journal of Essential Oil Research 19(2): 157–164.',
     'Abstract only. We read the abstract, not the paper.',
     '22 trees of about 10 years. The authors took core samples from standing trees, and compared what the cores suggested with the oil they got by distilling the wood.',
     ['The cores could show only which trees held more oil, not how much: against the oil actually distilled, the estimates had large gaps. Oil generally fell with height up the trunk, and varied a lot from tree to tree.',
      'Gas chromatography of the cores gave the most useful information: the make-up of the oil changed little between 30 cm and 100 cm up the tree. The authors begin by saying that current ways of judging oil in standing trees are largely untested and unreliable.'],
     '22 trees of about 10 years. The abstract does not say where; the authors are in Western Australia. The paper dates from 2007. It tests coring for oil, not for the amount of heartwood.',
     ['howlong', 'myths'], 'Publisher page (DOI)', 'https://doi.org/10.1080/10412905.2007.9699250'),
    ('div18', 'Divakara and others', 2018, MARKET, MODEL, 'An IWST cost model; its 15 kg yield is taken from another paper',
     'Divakara BN, Viswanath S, Nikhitha CU and Kumar S (2018). “Economics of Santalum album L. cultivation under semiarid tropics of Karnataka, India”. Forest Research 7: 223.',
     'We hold a PDF and read it in part: abstract, methods, assumptions, cost tables and conclusion. We found no open copy. The DOI printed in the paper (10.4172/2168-9776.1000223) did not work on 12 December 2026.',
     'A cost-and-sales calculation by IWST scientists. Costs came from farmers in Karnataka and prices from Karnataka’s state soap company. It assumes 400 trees a hectare and works out costs year by year.',
     ['The yield (15 kg of heartwood a tree at 15 years) is not measured in this paper. It cites Mishra and others (2018), which we could not read. The loss (10% of trees over 15 years) is stated without a source in the passages we read. The paper reports a benefit-cost ratio and a rate of return that follow from those inputs. We don’t repeat them, because they can be no better than the inputs.',
      'Chavan and others (2024) also cite Mishra for the 15 kg. We found no weighed set behind it. The only felled-tree average we found is 5.8 kg at 16 years, in Australia.'],
     'A model shows what follows from its inputs, and says nothing about whether the inputs are true. We could not confirm the journal’s peer-review standing, and the paper says only “recent” prices, with no year.',
     ['cost', 'crore', 'howlong'], '', ''),
    ('thomson20', 'Thomson', 2020, MARKET, MODEL, 'A forecast of the world sandalwood market to 2040',
     'Thomson LAJ (2020). “Looking ahead: global sandalwood production and markets in 2040, and implications for Pacific Island producers”. Australian Forestry 83(4): 245–254.',
     'We read it in full from a university repository copy. We have no free link to give you, and the publisher’s page may ask for payment.',
     'A forecast of how much sandalwood the world will grow and sell by 2040, built from company prospectuses, websites and industry sources. It is written mainly for Pacific Island growers.',
     ['The author expects the fast rise in sandalwood prices of recent decades to slow, as plantation wood arrives. He also expects demand to stay strong to 2040 and beyond, and judges a sudden, lasting price fall unlikely.',
      'These are his forecasts, not measurements.'],
     'His own disclosure says he is a scientific adviser to, and a shareholder in, a sandalwood company in Fiji, and the work was funded by ACIAR, an Australian research agency. A forecast by one author from industry material is a view of the future, not a measurement. We quote no prices from it, because they are world wholesale prices, not what an Indian grower is paid.',
     [], 'Publisher page (DOI)', 'https://doi.org/10.1080/00049158.2020.1841441'),
]
N = len(S)
assert N == 18

# why a study is here when no guide relies on it, and date conflicts the reader may meet
WHY = {
    'shanbhag26': 'No guide uses it yet. It is here because it is the only multi-State count of a pest on plantations that we found, and growers ask about borers.',
    'thomson20': 'No guide uses it yet. It is here because it is the one published forecast of the world market.',
    'mondal20': 'Named in the spike guide’s Sources. No line there rests on it.',
}
DATES = {
    'selvaraj23': 'The DOI and the publisher’s online-first record say 2022. The journal issue is December 2023.',
    'div18': 'The journal volume is dated 2017. The paper was published on 30 December 2018.',
    'sridhar26': 'Published online on 26 December 2025. The issue is dated 2026.',
}


# ---------------------------------------------------------------- drawing 1: the research map (a real table)
def counts():
    return {(t, y): sum(1 for s in S if s[3] == t and s[4] == y) for t in TOPICS for y in TYPES}


NUMW = {i: w for i, w in enumerate(['Zero', 'One', 'Two', 'Three', 'Four', 'Five', 'Six', 'Seven', 'Eight', 'Nine', 'Ten', 'Eleven', 'Twelve'])}


def cell(t, y, c):
    n = c[(t, y)]
    first = next((s[0] for s in S if s[3] == t and s[4] == y), '')
    num = f'<a href="#{first}" id="rs-l{TOPICS.index(t)}{TYPES.index(y)}" aria-labelledby="rs-l{TOPICS.index(t)}{TYPES.index(y)} rs-r{TOPICS.index(t)} rs-c{TYPES.index(y)}">{n}</a>' if n else '–'
    return (f'<td role="cell" class="rs-cell{" rs-on" if n else ""}"{f" data-f={chr(34)}topic:{TOPICS.index(t)} kind:{TYPES.index(y)}{chr(34)}" if n else ""}><span class="rs-kn">{y}</span>'
            f'<b>{num}</b><i aria-hidden="true">' + '<u></u>' * n + '</i></td>')


def map_fig():
    c = counts()
    head = '<tr role="row"><td role="presentation"></td>' + ''.join(f'<th role="columnheader" scope="col" id="rs-c{i}">{y}</th>' for i, y in enumerate(TYPES)) + '</tr>'
    rows = ''
    for t in TOPICS:
        cells = ''.join(cell(t, y, c) for y in TYPES)
        rows += f'<tr role="row"><th role="rowheader" scope="row" id="rs-r{TOPICS.index(t)}">{t}</th>{cells}</tr>'
    foot = '<tr role="row" class="rs-mtot"><th role="rowheader" scope="row">All studies</th>' + ''.join(f'<td role="cell" class="rs-cell"><span class="rs-kn">{y}</span><b>{sum(c[(t, y)] for t in TOPICS)}</b></td>' for y in TYPES) + '</tr>'
    key = '<ul class="rs-key">' + ''.join(f'<li><b>{y}:</b> {TYPE_NOTE[y]}.</li>' for y in TYPES) + '</ul>'
    nf = sum(c[(t, FIELD)] for t in TOPICS)
    return ('<figure class="dw rs-fig" data-see aria-labelledby="rs-mapcap"><div class="wrap">'
            '<p class="rs-cap"><b id="rs-maptitle">The research map</b><span id="rs-mapcap">The studies on this page, by topic and by kind of evidence. Each block is one study, and each number links to the first of them.</span></p>'
            f'<p class="rs-hint">Slide the table sideways to see all columns.</p><div class="rs-tw" tabindex="0" role="region" aria-labelledby="rs-maptitle"><table role="table" class="rs-map"><caption class="vh">Number of studies on this page by topic and kind of evidence</caption><thead>{head}</thead><tbody>{rows}{foot}</tbody></table></div>{key}'
            f'<p class="rs-note">The kinds are our own grouping. {NUMW[nf]} of the {N} studies measured or counted trees in the ground. Only two, Brand and Sridhar, felled trees to find the heartwood weight.</p></div></figure>')


# ---------------------------------------------------------------- drawing 2: the timeline (a real list)
def tl_fig():
    years = sorted({s[2] for s in S})
    items = ''
    for y in years:
        chips = ''.join(f'<a class="rs-chip rs-k{TYPES.index(s[4])}" href="#{s[0]}"><b>{s[1]}</b><span>{s[3]}, {s[4].lower()}</span></a>' for s in S if s[2] == y)
        items += f'<li><span class="rs-y">{y}</span><span class="rs-cs">{chips}</span></li>'
    n26 = sum(1 for s in S if s[2] == 2026)
    return ('<figure class="dw rs-fig rs-tlf" data-see aria-labelledby="rs-tlcap"><div class="wrap">'
            f'<p class="rs-cap"><b>The studies, year by year</b><span id="rs-tlcap">From a 2007 oil test to {n26} papers dated 2026. Each box links to its summary.</span></p>'
            f'<ol class="rs-tl">{items}</ol>'
            '<p class="rs-note">The years are the years in each paper’s citation. Where records disagree, the card says so. The Hoskote trees in the 2011 study were planted in 1982, and the Jhansi trees in the 2026 paper were felled in 2015–2016.</p></div></figure>')


# ---------------------------------------------------------------- the short answer
def short():
    return _cards(_short())


def _cards(html):
    import re
    def one(m):
        return '<ul class="hl-cards hl-facts">' + m[1].replace('<li>', '<li class="hl-lift">') + '</ul>'
    return re.sub(r'<ul>(<li>.*?)</ul>', one, html, count=1, flags=re.S)


def _short():
    c = counts()
    nf = sum(c[(t, FIELD)] for t in TOPICS)
    return ('<section class="short-ans wrap" id="short-answer"><h2>What does the published research on Indian sandalwood say? The short answer</h2>'
            f'<p>Less than people often claim, going by the {N} studies we chose. This page summarises {N} published studies of Indian sandalwood (Santalum album), in six groups. Sixteen are in the Sources lists of the Learn guides. The other two say on their cards why they are here. Each summary gives the full citation, whether you can read it free, what was studied, what it found and where it stops.</p><ul>'
            f'<li>{NUMW[nf]} of the {N} studies measured or counted trees in the ground. Only two felled trees to find the heartwood weight: Brand (32 trees, estimated from cut sections, Western Australia) and Sridhar (20 chosen trees, weighed, one Indian farm).</li>'
            '<li>The one felled-tree average we found is 5.8 kg of heartwood at 16 years, estimated from cut sections, on one watered site in Australia. The Indian set ran from 5 to 30 kg a tree.</li>'
            '<li>Among these 18, we found no study that weighs the same trees at two ages, counts survival to harvest on Indian farms, or shows a working cure for spike disease.</li></ul>'
            '<p>RISPL did not carry out, pay for or write any of these studies. They are other people’s work, and the summaries are ours. The authors and their institutions have not endorsed RISPL. <a class="link" href="/contact/">Authors: use the contact form and choose “Correct a page” if we’ve got your work wrong.</a></p>'
            f'<p><a class="link" href="#map">Jump to the research map</a></p><p class="upd">{UPDATED}</p></section>')


def card(s):
    sid, name, year, topic, typ, head, cite, access, studied, found, limits, guides, ltext, lurl = s
    if guides:
        uses = ''.join(f'<li>{more(GUIDE[g][0], GUIDE[g][1])}</li>' for g in guides)
    else:
        uses = f'<li>{WHY[sid]}</li>'
    link = (f'<p class="rs-orig"><a class="link" id="{sid}-l" aria-labelledby="{sid}-l {sid}-h" href="{lurl}">{ltext} {OUT}</a></p>' if lurl
            else '<p class="rs-orig">We found no working open link. Search for the title above.</p>')
    date = f'<p class="rs-date"><b>Dates</b> {DATES[sid]}</p>' if sid in DATES else ''
    return (f'<article class="rs-c" id="{sid}" data-lf-item data-tags="topic:{TOPICS.index(topic)} kind:{TYPES.index(typ)} year:{year}"><h3 id="{sid}-h">{name}, {year}: {head}</h3><p class="rs-cite"><span lang="en">{cite}</span></p>{date}'
            f'<p class="rs-acc"><b>Can you read it?</b> {access}</p><p class="rs-ty"><b>Kind of evidence</b> {typ}</p>'
            f'<dl class="rs-d"><dt>What was studied</dt><dd><p>{studied}</p></dd>'
            '<dt>What it found</dt><dd>' + ''.join(f'<p>{x}</p>' for x in found) + '</dd>'
            f'<dt>The limits</dt><dd><p>{limits}</p></dd><dt>Used in</dt><dd><ul>{uses}</ul></dd></dl>{link}</article>')


def gid(t):
    return 'g-' + t.lower().replace(' ', '-')


def group_parts():
    return [part(TOPIC_Q[t], ''.join(card(s) for s in S if s[3] == t), gid(t)) for t in TOPICS]


SOURCES = [
    ('The 18 studies above, each with its full citation and link', 'Every summary says how much of the paper we read. Where we read only the abstract, it says so. We read the papers between 17 November and 12 December 2026.', ''),
    ('Crossref, record for each DOI, read 12 December 2026', 'The titles, authors, years, journals and DOIs on this page, and the publisher’s abstract for the three papers where we read only the abstract.', 'https://www.crossref.org/'),
    ('Current Science, open PDFs, read 12 December 2026', 'The five papers from this journal, read in full or in part as each card says.', 'https://www.currentscience.ac.in/Volumes/100/06/0827.pdf'),
    ('The Sources lists of the Learn guides', 'Sixteen of the studies were picked from the Sources of the heartwood, hosts, young plants, spike disease, cost, crore-per-acre and myths guides. Open any guide to see which studies sit behind its lines.', ''),
]
READ_PART = part('How should you read these summaries?',
                 p('We did not search all the literature. We started from the studies our own guides cite, then added a few that readers ask about. That means this page can miss papers, including ones that say less, or more, than these do. We kept Soundarya’s thesis because it is the only count of survival and theft on Karnataka farms that we found.')
                 + p('Reading a study takes care. Ask how many trees, how old, where, who chose them, whether they were watered, and who paid.')
                 + p('Please don’t multiply. None of these numbers is a yield for an acre or a farm, and none says what anyone will earn. The biggest trees in a study are the ones a few people pick out; the average, where there is one, is far lower (5.8 kg in the Australian study). This page gives no prices on purpose.')
                 + p('Not sure of a word? <a href="/learn/glossary/">Sandalwood words, explained</a> gives plain meanings.'), 'how')
COULDNT = part('What we could not read, confirm or include',
               '<ul><li>Paywalled papers: we read only the abstracts of Brand 2012, Jones 2007 and Mondal 2020, and each summary says so.</li>'
               '<li>Dates: three papers carry different years in different records, and each card says which.</li>'
               '<li>Read in part only: Rocha 2017, Shanbhag 2026, Chavan 2024, Divakara and Sankar 2026, Divakara 2018 and Soundarya 2023, as their cards say.</li>'
               '<li>The tree count in the 2020 host survey, and the number of pots for each host in the 2024 trial: the papers we read don’t state them.</li>'
               '<li>Papers in Kannada and Hindi: we looked at English-language sources only.</li></ul>', 'unread')
NOT_HERE = part('Studies the guides use that are not summarised here',
                p('Some papers our guides use are not summarised on this page, and three of them carry findings that are bad news for growers. We list all five here, with what each found.')
                + '<ul>'
                + '<li>Barbour, Norris and Burgess (2010, a government-funded report): in irrigated Western Australian trees, between 37% and 47% of cut stem discs showed wood rot at 8 years, and about 40% at 15 years. An electrical scan did not match the discs.</li>'
                + '<li>Srivastava (2003, abstract only): in one 10-hectare plantation in Tamil Nadu in 1999–2000, 86.7% of plants in the 1 to 3 month age group died, against 7.7% at 3 to 4 years.</li>'
                + '<li>Dutt (2000, a thesis): in a one-year trial at one hill site in Himachal Pradesh, 28% of sandalwood planted without a host was alive at 12 months, and 44% to 67% with one.</li>'
                + '<li>Brand, Evans and Sawyer (2023, a government report): wood from a second Western Australian stand was felled and weighed at 13 and 16 years, without the heartwood being weighed on its own.</li>'
                + '<li>Bui and others (2026, a preprint, not peer reviewed): a test of resistance drilling to find heartwood in standing trees.</li></ul>', 'left-out')


def src(n, what, url):
    name = f'<a class="link" href="{url}">{n} {OUT}</a>' if url else f'<b>{n}</b>'
    return f'<li>{name}<span>{what}</span></li>'


SOURCE_PART = part('Sources', '<ol class="src-list">' + ''.join(src(*s) for s in SOURCES) + '</ol>', 'sources')
NEXT = ('Want to talk it through?', 'Ask an expert', '/services/expert-advice/', 'advise')


def finder_ui():
    topics = [(str(i), t) for i, t in enumerate(TOPICS)]
    kinds = [(str(i), t) for i, t in enumerate(TYPES)]
    both = ('<button type="button" class="hl-btn" data-rs-all="open" hidden>Open every summary</button>'
            '<button type="button" class="hl-btn" data-rs-all="close" hidden>Close every summary</button>')
    return (learn_ui.finder([learn_ui.chips('rs-ft', 'By topic', topics, 'topic'), learn_ui.chips('rs-fk', 'By kind of evidence', kinds, 'kind')], 'studies shown', N, 'Clear the filters', both)
            + learn_ui.none('No study matches those filters. Clear the filters to see all of them.'))


def jump():
    return '<nav class="rs-jump wrap lu-nojs" aria-label="The six groups"><ol>' + ''.join(f'<li><a href="#{gid(t)}">{t}</a></li>' for t in TOPICS) + '</ol></nav>'


def main():
    q, n, u, mark = NEXT
    return f'''<main id="main" class="guide long crore-g legal-g rs-g hl-g hl-u">
  <section class="gd-top"><div class="wrap">{trail('Research on Indian sandalwood', HUB)}<h1>{H1}</h1><p class="lead">Plain summaries of research papers on Indian sandalwood (Santalum album), with what each found, where it stops, and whether you can read it free.</p></div></section>
  {short()}
  {finder_ui()}{jump()}
  <div class="rs-figs" id="map">{map_fig()}{tl_fig()}</div>
  <div class="gd wrap">{READ_PART}{''.join(group_parts())}{NOT_HERE}{COULDNT}{SOURCE_PART}</div>
  {next_step(q, n, u, mark, 'dark')}
  {talk()}
</main>'''


def page():
    return {'headline': H1, 'path': PAGE_URL, 'name': 'Research on Indian sandalwood', 'title': TITLE, 'desc': DESC, 'main': main(), 'crumbs': [HUB]}

"""Learn: the front page, the basics, the money pages, videos, questions and answers."""
from kit import ARW, I, more, next_step, page_top, pic, prnt, shot, talk, trail
from pages_services import tree
from pages_work import PLAY, PROJECTS, full_name
import learn_cycle
import learn_glossary
import learn_govt
import learn_research
import learn_price
import learn_worth
import learn_ui

HUB = ('Learn', '/learn/')
G = '/learn/guides/'
OUT = ARW.replace('arw"', 'arw up"')


def short_answer(text):
    return f'<section class="short-answer"><div class="wrap"><h2>Short answer</h2><p class="big">{text}</p></div></section>'


# ------------------------------------------------------------------ Learn
SHELVES = [('Can I grow it?', [('Is it legal?', G + 'is-sandalwood-farming-legal-in-india/'), ('Sandalwood farming by State', '/sandalwood-farming/'), ('Sandalwood farming in Karnataka', '/sandalwood-farming/karnataka/'), ('What soil is best for sandalwood?', G + 'best-soil-for-sandalwood/'), ('Sandalwood or red sandalwood?', G + 'sandalwood-or-red-sandalwood/')]),
           ('Growing it', [('What are sandalwood host plants?', G + 'sandalwood-host-plants/'), ('How to care for young sandalwood', G + 'young-sandalwood-care/'), ('Why young plants die', G + 'why-young-sandalwood-plants-die/'), ('Spike disease', G + 'sandalwood-spike-disease/'), ('How long does sandalwood take?', G + 'how-long-sandalwood-takes/')]),
           ('Keeping it safe', [('How to protect sandalwood from theft', G + 'protect-sandalwood-from-theft/'), ('What to ask a sandalwood company', G + 'what-to-ask-a-sandalwood-company/')]),
           ('Money and rules', [('Is sandalwood farming worth it?', '/learn/is-sandalwood-farming-worth-it/'), ('What sandalwood sells for', '/learn/sandalwood-price/'), ('Crore-per-acre figures', '/learn/guides/crore-per-acre-sandalwood/'), ('What one acre costs, line by line', G + 'sandalwood-farming-cost-per-acre/'), ('What it costs to plant', '/services/sandalwood-planting/'), ('Government support', '/learn/government-support/'), ('What’s changed in the rules', '/learn/articles/sandalwood-rules-since-2022/')]),
           ('Research', [('Sandalwood words, explained', learn_glossary.PAGE_URL), ('Research on Indian sandalwood, in plain words', learn_research.PAGE_URL)]),
           ('Watch and ask', [('Videos', '/learn/videos/'), ('Questions and answers', '/learn/questions/'), ('Sandalwood myths: what’s true', G + 'sandalwood-myths/'), ('Meet the two scientists behind RISPL', '/learn/articles/meet-our-scientists/'), ('Ten acres for Kanchi Peetam', '/learn/articles/kanchi-peetam-plantation/'), ('Why a Kanpur doctor came back', '/learn/articles/kanpur-doctor-plantation/')])]
EXTRA = [('Sandalwood basics', '/learn/sandalwood-basics/'), ('Seed to heartwood', '/learn/seed-to-heartwood/'), ('Land Suitability Check', '/services/land-suitability-check/'), ('Plantation Care', '/services/plantation-care/'), ('Tree Maturity Check', '/services/tree-maturity-check/'), ('Sandalwood Training', '/services/training/'), ('Expert Advice', '/services/expert-advice/'), ('Ownership and fees', '/about/ownership-and-fees/')]
START = [('sprig', '/learn/sandalwood-basics/', 'Sandalwood basics', 'New to sandalwood? Five minutes.'), ('elephant', '/learn/seed-to-heartwood/', 'Seed to heartwood', 'The whole journey, step by step.'), ('offer', '/learn/is-sandalwood-farming-worth-it/', 'Is sandalwood farming worth it?', 'What has to go right, and what it ties up.')]
every = [link for _, links in SHELVES for link in links] + EXTRA
LINK = {n: u for n, u in every}
NEEDS = [('What it costs', 'need-cost', ['What one acre costs, line by line', 'What it costs to plant', 'Government support', 'Ownership and fees', 'Is sandalwood farming worth it?']),
         ('The rules', 'need-rules', ['Is it legal?', 'Sandalwood farming by State', 'Sandalwood farming in Karnataka', 'What’s changed in the rules', 'Government support']),
         ('Growing it', 'need-grow', ['Sandalwood basics', 'Seed to heartwood', 'What are sandalwood host plants?', 'What soil is best for sandalwood?', 'How to care for young sandalwood', 'How long does sandalwood take?']),
         ('Problems', 'need-problems', ['Why young plants die', 'Spike disease', 'How to protect sandalwood from theft', 'Sandalwood myths: what’s true']),
         ('Money questions', 'need-money', ['Is sandalwood farming worth it?', 'What sandalwood sells for', 'Crore-per-acre figures', 'What to ask a sandalwood company', 'What one acre costs, line by line']),
         ('Research', 'need-research', ['Research on Indian sandalwood, in plain words', 'Sandalwood words, explained', 'Meet the two scientists behind RISPL', 'Videos', 'Questions and answers'])]


def need_picker():
    btns = ''.join(f'<button type="button" class="hl-btn" data-need-to="{i}" aria-pressed="false" aria-controls="{i}">{t}</button>' for t, i, _ in NEEDS)
    panels = ''.join(f'<ul class="lu-go" id="{i}" hidden>' + ''.join(f'<li class="hl-lift"><a href="{LINK[n]}">{n}</a></li>' for n in names) + '</ul>' for _, i, names in NEEDS)
    return (f'<section class="lu-need wrap" data-need aria-labelledby="lu-need-h" hidden><h2 id="lu-need-h">What do you want to know?</h2>'
            f'<div class="lu-needs" role="group" aria-labelledby="lu-need-h">{btns}</div><div class="lu-panels">{panels}</div></section>')


def shelf(h, links):
    return (f'<section class="shelf lu-shelf"><h2>{h}</h2><ul>' + ''.join(f'<li class="hl-lift"><a href="{u}">{n}</a></li>' for n, u in links) + '</ul></section>')


hub = f'''<main id="main" class="learn-hub hl-g hl-u">
  <section class="lh-top"><div class="wrap">
    <div>{trail('Learn')}<h1>Everything about sandalwood, in plain words</h1></div>
    <form class="find" role="search" data-find hidden><label for="find">Search the guides</label><input id="find" type="search" autocomplete="off" aria-controls="found"><p class="vh" role="status"></p><ul id="found" hidden>{''.join(f'<li hidden><a href="{u}">{n}</a></li>' for n, u in every)}</ul><p class="none" hidden>Nothing found. <a href="#talk">Ask an expert</a></p></form>
  </div></section>
  {need_picker()}
  <section class="first-three" aria-label="Start here"><ul>{''.join(f'<li><a href="{u}">{prnt(k)}<span><b class="big">{t}</b><span>{d}</span></span></a></li>' for k, u, t, d in START)}</ul></section>
  <section class="shelves"><div class="wrap">{''.join(shelf(h, links) for h, links in SHELVES)}</div></section>
  {next_step('Can’t find your answer?', 'Ask an expert', '/services/expert-advice/', 'advise', 'dark')}
  {talk('Get expert advice', 'Ask an expert', mark='advise')}
</main>'''

# ------------------------------------------------------------------ Sandalwood basics
basics = learn_cycle.basics()  # the page lives in learn_cycle.py

# ------------------------------------------------------------------ Is sandalwood farming worth it? (URL kept: /learn/is-sandalwood-farming-worth-it/)
invest = learn_worth.main()  # the page lives in learn_worth.py

# ------------------------------------------------------------------ Seed to heartwood: the page darkens like the wood, from the edge to the heart
journey = learn_cycle.journey()  # the page lives in learn_cycle.py

# ------------------------------------------------------------------ What sandalwood sells for
price = learn_price.main()  # the page lives in learn_price.py

# ------------------------------------------------------------------ Government support
govt = learn_govt.main()  # the page lives in learn_govt.py

# ------------------------------------------------------------------ Videos
FILMED = [p for p in PROJECTS if p['films']]


def reel(p):
    vid, length = p['films'][0]
    return (f'<li class="lu-vc hl-lift" data-video="{vid}"><a class="lu-vlink" href="https://youtu.be/{vid}">{shot(*p["pics"][0])}<span class="cap">{PLAY}<b>{full_name(p)}</b><span>{length}</span></span></a>'
            f'<a class="link lu-yt" href="https://youtu.be/{vid}">Watch on YouTube {OUT}</a></li>')


def feature(vid, img, w, h, alt, name, length, text, extra):
    return (f'<li class="lu-vc hl-lift" data-video="{vid}"><a class="lu-vlink" href="https://youtu.be/{vid}"><span class="ph"><img src="{I}{img}" width="{w}" height="{h}" alt="{alt}" decoding=async></span>'
            f'<span class="cap">{PLAY}<b>{name}</b><span>{length}</span></span></a><p>{text}</p>{extra}<a class="link lu-yt" href="https://youtu.be/{vid}">Watch on YouTube {OUT}</a></li>')


videos = f'''<main id="main" class="videos hl-g hl-u">
  <section class="vd-top"><div class="wrap">{trail('Videos', HUB)}<h1>Watch and learn</h1><p class="lead">Short videos from our scientists and the Sandalwood Society of India.</p></div></section>
  <section class="two-up"><div class="wrap"><ul>
    {feature('U8xruCUYrKQ', 'f-core-1280.webp', 1280, 720, 'A thin core of wood taken from a sandalwood tree, pale with darker bands', 'Finding heartwood', '1:41', 'Dr K T Chandrashekar tests a young tree’s core. Video: Sandalwood Society of India.', more('Tree Maturity Check', '/services/tree-maturity-check/'))}
    {feature('J83Sx6h1T_E', 'f-training-1280.webp', 1280, 576, 'A training group walking beside rows of young trees', 'Sandalwood Training', '2:27', 'Inside one of our trainings: the class, the field and the certificates.', more('Join a training', '/services/training/'))}
  </ul></div></section>
  <section class="reels"><div class="wrap"><h2>Our projects</h2><ul>{''.join(map(reel, FILMED))}</ul><p class="safe">Videos come from YouTube. Nothing loads from YouTube until you tap a video.</p></div></section>
  {next_step('Rather read?', 'Questions and answers', '/learn/questions/', 'advise', 'dark')}
  {talk()}
</main>'''

# ------------------------------------------------------------------ Questions and answers
QA = [('Starting out', [('Can I grow sandalwood on my land?', 'Often, if the soil drains well and young trees get water. We can visit and check.', 'Land Suitability Check', '/services/land-suitability-check/'), ('Is sandalwood farming legal?', 'Private landowners grow sandalwood in India today, but each State has its own rules for planting, cutting and selling.', 'Check your State', '/sandalwood-farming/'), ('How much land do I need?', 'Our planting plans start at 5 acres. Have less? Ask us.', '', ''), ('What’s a host plant?', 'A plant that grows beside sandalwood and helps feed it through its roots. Sandalwood struggles without one.', 'What are sandalwood host plants?', G + 'sandalwood-host-plants/')]),
      ('Money', [('How much does it cost?', 'Planting starts at ₹1.3 lakh an acre, for 5 acres or more. You’ll get the full price in writing before any work starts.', 'Planting plans', '/services/sandalwood-planting/'), ('How much will I earn?', 'Nobody can tell you that honestly. Prices change, and every tree is different.', 'Is it worth it?', '/learn/is-sandalwood-farming-worth-it/'), ('Will you buy my wood?', 'No. We don’t buy back wood or seed.', '', '')]),
      ('Time and care', [('How long until I can harvest?', 'Experts suggest 15 to 30 years or more.', 'How long does sandalwood take?', G + 'how-long-sandalwood-takes/'), ('Can you look after trees you didn’t plant?', 'Yes. Tell us their age and how many you have.', 'Plantation Care', '/services/plantation-care/'), ('Can you help protect my trees from theft?', 'Yes. We can help you set up security, though nothing removes the risk completely.', 'How to protect sandalwood from theft', G + 'protect-sandalwood-from-theft/')]),
      ('Ownership and rules', [('Who owns the trees?', 'You do, if you own the land.', 'Ownership and fees', '/about/ownership-and-fees/'), ('Do you handle government permits?', 'No. That isn’t part of our services.', '', ''), ('Is this the same as red sandalwood?', 'No. We grow Indian sandalwood, also called chandan. Red sandalwood is a different tree.', 'Sandalwood or red sandalwood?', G + 'sandalwood-or-red-sandalwood/')]),
      ('Visiting and buying', [('Can I visit a plantation?', 'Ask us. We’ll check with the owner first.', '', ''), ('Do you sell plants or products?', 'You’ll find them at Sandaura.', 'Visit Sandaura', 'https://sandaura.co.in/')])]


def qa(q, a, n, u, g):
    return (f'<details class="lu-q" data-lf-item data-lf-text="summary" data-tags="group:{g}"><summary><span class="big">{q}</span></summary>'
            f'<div><p class="lead">{a}</p>{more(n, u) if n else ""}</div></details>')


def qa_ui():
    return (learn_ui.finder([learn_ui.search('qa-q', 'Search the questions'), learn_ui.chips('qa-fg', 'By topic', [(str(i), h) for i, (h, _) in enumerate(QA)], 'group')],
                            'questions shown', sum(len(qs) for _, qs in QA), 'Clear the search and filters')
            + learn_ui.none('No question matches. Try another word, or clear the search.'))


questions = f'''<main id="main" class="questions hl-g hl-u">
  <section class="qa-top"><div class="wrap"><div>{trail('Questions and answers', HUB)}<h1>Questions and answers</h1><p class="lead">Can’t find yours? <a href="#talk">Ask us</a></p></div>{prnt('advise')}</div></section>
  {qa_ui()}
  <section class="qa"><div class="wrap">{''.join(f'<div class="qa-set" data-lf-sec><h2>{h}</h2><div>{"".join(qa(*x, gi) for x in qs)}</div></div>' for gi, (h, qs) in enumerate(QA))}</div></section>
  {next_step('Still thinking?', 'Ask an expert', '/services/expert-advice/', 'teach', 'dark')}
  {talk('Get expert advice', 'Ask an expert', mark='advise')}
</main>'''


def page(name, path, title, desc, main):
    return {'path': path, 'name': name, 'title': title, 'desc': desc, 'main': main, 'crumbs': [HUB] if path != '/learn/' else []}


PAGES = [
    page('Learn', '/learn/', 'Learn Sandalwood Farming: Guides and Videos | RISPL', 'Simple guides and videos on sandalwood farming in India: how to start, how long it takes, the law in your State and the risks.', hub),
    page('Sandalwood basics', '/learn/sandalwood-basics/', 'How to Start Sandalwood Farming in India | RISPL', 'A simple guide to sandalwood farming: checking your land, planting with host plants, caring for trees and how long it takes.', basics),
    page('Is it worth it?', learn_worth.PAGE_URL, learn_worth.TITLE, learn_worth.DESC, invest),
    page('Is it worth it?', learn_worth.OLD_PATH, 'Page moved: Is Sandalwood Farming Worth It? | RISPL', 'This page has moved. Is sandalwood farming worth it? The answer now lives at a new address, linked here.', learn_worth.pointer()),
    page('Seed to heartwood', '/learn/seed-to-heartwood/', 'Sandalwood Life Cycle: From Seed to Heartwood | RISPL', 'How a sandalwood tree grows, step by step: soil, seed, helper plants, care, heartwood and harvest.', journey),
    learn_glossary.page(),
    learn_research.page(),
    page('Sandalwood price per kg', '/learn/sandalwood-price/', learn_price.TITLE, learn_price.DESC, price),
    page('Government support', '/learn/government-support/', 'Sandalwood Subsidy and Government Support in 2026 | RISPL', 'What the 2026 Union Budget said about sandalwood, in the government’s own words, and what it doesn’t promise.', govt),
    page('Videos', '/learn/videos/', 'Sandalwood Farming Videos by Scientists | RISPL', 'Short videos of sandalwood training, heartwood checks and planting projects across India.', videos),
    page('Questions and answers', '/learn/questions/', 'Sandalwood Farming Questions and Answers | RISPL', 'Is sandalwood farming legal? What does it cost? How long does it take? Short answers to common questions.', questions),
]

for _p in PAGES:  # the price page's heading for the Article data
    if _p['path'] == '/learn/sandalwood-price/':
        _p['headline'] = learn_price.H1
        _p['image_alt'] = learn_price.IMAGE_ALT
    if _p['path'] == '/learn/is-sandalwood-farming-worth-it/':
        _p['headline'] = learn_worth.H1

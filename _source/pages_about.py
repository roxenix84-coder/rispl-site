"""About: the company, the people, the Society, the logo, reviews, ownership and fees."""
import re

import block_print as bp
from kit import ARW, I, more, next_step, page_top, pic, prnt, talk, trail

HUB = ('About', '/about/')
OUT = ARW.replace('arw"', 'arw up"')
PLAY = '<svg class="play" viewBox="0 0 48 48" aria-hidden="true"><circle cx="24" cy="24" r="23"/><path d="M19 15l15 9-15 9z"/></svg>'
EMBLEM = re.sub(r'<title>.*?</title>|<rect [^>]*/>|</?a\b[^>]*>', '', bp.emblem)
EMBLEM = re.sub(r'<svg [^>]*viewBox', '<svg class="print" aria-hidden="true" viewBox', EMBLEM)
EMBLEM = re.sub(r' role="group" aria-label="[^"]*"', '', EMBLEM)

# ------------------------------------------------------------------ About RISPL: four scattered helpers become one team
APART = [('seed', 'A soil tester'), ('sprig', 'A nursery'), ('planter', 'A planter'), ('advise', 'An adviser')]
BELIEVE = [('seed', 'Test first', 'We check the land before we plant.'), ('teach', 'Science first', 'Scientists guide the work.'), ('planter', 'Your land, your trees', 'You own both.'), ('offer', 'No false promises', 'We won’t guarantee returns.')]
GLANCE = [('Founded', '2023, Bengaluru'), ('Led by', 'Dr K T Chandrashekar, G Ravikumar and Rajan B Shetty'), ('Services', 'Land checks, planting, care, heartwood checks, training and advice'), ('Projects', '11 projects in 6 States'), ('Training and science', 'Shares its leaders with the Sandalwood Society of India, a non-profit'), ('Products', 'Sandaura, a separate shop for sandalwood products')]
about = f'''<main id="main" class="about">
  {page_top('About', (), 'One team for sandalwood, from start to finish', 'Royal Indian Sandalwood helps people grow sandalwood on their own land. Scientists guide the work, and one team stays with you from bare land to mature trees.', '', 'top-photo top-left', f'<div class="ph">{pic("planting-hands", "(max-width:800px) 100vw, 46vw", [640, 1200], 1200, 2133, "A woman pressing soil around a newly planted sandalwood plant", False)}</div>')}
  <section class="joined"><div class="wrap"><h2>Why we exist</h2><p class="lead">Growing sandalwood takes years, and mistakes made early can cost you later. Most people have to find a soil tester, a nursery, a planter and an adviser on their own.</p>
    <div class="join" data-see><ul>{''.join(f'<li>{prnt(k)}<span>{t}</span></li>' for k, t in APART)}</ul><svg viewBox="0 0 1200 120" preserveAspectRatio="none" aria-hidden="true"><path d="M150 0C150 70 600 40 600 120M450 0C450 60 600 60 600 120M750 0C750 60 600 60 600 120M1050 0C1050 70 600 40 600 120"/></svg></div></div>
    <p class="one big">We brought them together.</p></section>
  <section class="tiles"><h2 class="wrap">What we believe</h2><ul>{''.join(f'<li data-see>{prnt(k)}<h3 class="big">{t}</h3><p>{d}</p></li>' for k, t, d in BELIEVE)}</ul></section>
  <section class="glance wrap"><h2>RISPL at a glance</h2><dl>{''.join(f'<div><dt>{a}</dt><dd>{b}</dd></div>' for a, b in GLANCE)}</dl>
    <p class="paper">Want to check our papers? Ask us for the registration certificate or a sample agreement.</p></section>
  <section class="learn"><div class="wrap"><h2>More about us</h2><ul><li><a href="/about/people/">Meet our people {ARW}</a></li><li><a href="/our-work/">See our work {ARW}</a></li><li><a href="/about/our-logo/">What our logo means {ARW}</a></li><li><a href="/about/ownership-and-fees/">Ownership and fees {ARW}</a></li></ul></div></section>
  {talk()}
</main>'''

# ------------------------------------------------------------------ Our people
PEOPLE = [('chandrashekar', 'Dr K T Chandrashekar', 'Founder Director', 'Knows sandalwood from the inside: how it grows, feeds and forms heartwood.', 'Has spent over 30 years in sandalwood anatomy and forest botany.', 'Srigandhavana Award for sandalwood research, from the Chief Minister of Karnataka'),
          ('ravikumar', 'G Ravikumar', 'Founder Director', 'A forest chemist, and a specialist in sandalwood oil.', 'Has over 30 years’ experience and 31 published research works.', 'Santalum Award for sandalwood research'),
          ('shetty', 'Rajan B Shetty', 'CEO and Managing Director', 'An engineer who became a sandalwood farmer.', 'Spent 24 years in senior corporate roles. Now grows more than 1,000 sandalwood trees.', ''),
          ('ramaiah', 'Kodandaram Ramaiah', 'Chairman', 'Managing Director of Ramaiah Capital.', 'Also Director of Ramaiah Educational Institutions.', '')]


def person(k, name, role, say, bio, award):
    prize = f'<p class="prize">{award}</p>' if award else ''
    return f'<li><span class="ph"><img src="{I}p-{k}-640.webp" width="640" height="640" alt="Portrait of {name}" loading=lazy decoding=async></span><div><h2>{name}</h2><p class="role">{role}</p><p class="big say">{say}</p><p class="lead">{bio}</p>{prize}</div></li>'


people = f'''<main id="main" class="people">
  <section class="gd-top"><div class="wrap">{trail('Our people', HUB)}<h1>The people behind your plantation</h1><p class="lead">Two scientists, one grower, and a team that loves sandalwood.</p></div></section>
  <section class="folk"><ul>{''.join(person(*x) for x in PEOPLE)}</ul></section>
  {next_step('Have a question for them?', 'Ask an expert', '/services/expert-advice/', 'advise', 'dark')}
  {talk('Get expert advice', 'Ask an expert', mark='advise')}
</main>'''

# ------------------------------------------------------------------ The Society: one page, two halves
society = f'''<main id="main" class="society">
  <section class="halves"><div class="hv-t">{trail('Sandalwood Society of India', HUB)}</div>
    <h1><span class="a" data-see>{prnt('teach')}<span>The Society teaches.</span></span> <span class="b" data-see>{prnt('planter')}<span>RISPL plants.</span></span></h1></section>
  <section class="told wrap"><div class="ss"><img src="{I}ssi-logo.webp" width="365" height="365" alt="Sandalwood Society of India" loading=lazy></div><div><p class="big say">The Sandalwood Society of India is a non-profit that helps people learn about sandalwood. It shares its leaders with RISPL.</p></div></section>
  <section class="ss-film wrap"><a href="https://youtu.be/3zfA_wNcupY"><span class="ph"><img src="{I}f-iwst-640.webp" width="640" height="360" alt="Two men signing papers at a table" loading=lazy decoding=async></span><span class="cap">{PLAY}<b>The Society and IWST sign an agreement, 4 July 2019</b></span></a>
    <div><h2>What the Society has done</h2><p class="lead">In 2015 it met about 250 farmers with the Institute of Wood Science and Technology (IWST), the government’s wood science institute.</p>{more('Videos', '/learn/videos/')}</div></section>
  <section class="duo wrap"><div><h2>The people we share</h2><p class="lead">Dr K T Chandrashekar, our founding scientist, has been the Society’s Executive Director. RISPL’s Chairman has also been the Society’s Chairman.</p></div><div><h2>What it means for you</h2><p class="lead">The people who teach sandalwood guide your plantation.</p></div></section>
  {next_step('Learn from them', 'Sandalwood Training', '/services/training/', 'teach', 'dark')}
  {talk('Get expert advice', 'Ask an expert', mark='advise')}
</main>'''

# ------------------------------------------------------------------ Our logo: the seven pictures, one by one
SEVEN = [('sun', 'The sun', 'The sun and the earth, where everything starts.'), ('seed', 'The seed', 'The hands that plant the seed.'), ('planter', 'The tree', 'The tree, cared for over many years.'), ('elephant', 'The elephant', 'The elephant that carried the wood, as it was done long ago.'),
         ('oil', 'The oil', 'The heartwood and its oil.'), ('teach', 'The teacher', 'The teacher, because knowledge comes first.'), ('offer', 'The offering', 'The offering, because sandalwood has always been sacred.')]
logo = f'''<main id="main" class="logo-page">
  <section class="lg-top"><div class="lg-tx">{trail('Our logo', HUB)}<h1>The whole story in one mark</h1><p class="lead">Seven pictures, carved as one block.</p></div><div class="lg-mk">{EMBLEM}</div></section>
  <section class="seven"><ol>{''.join(f'<li data-see>{prnt(k)}<div><h2>{n}</h2><p class="lead">{t}</p></div></li>' for k, n, t in SEVEN)}</ol></section>
  {next_step('See it in real life', 'Our work', '/our-work/', 'sprig')}
  {talk()}
</main>'''

# ------------------------------------------------------------------ Reviews
QUOTES = [('“Their quality of plants and in-depth knowledge of senior scientists… is amazing.”', 'Yash Mehra', 'Kanpur'), ('“They provided detailed insights into sandalwood cultivation and managed the plantation work efficiently from start to finish.”', 'Venkatesh Venky', ''), ('“They did a fantastic plantation job.”', 'Vishweshwar Badgeri', 'Mysore'),
          ('“We felt like we can grow the Sandalwood in a very confident manner.”', 'Prajwal M B', ''), ('“Their team ensured proper spacing, quality saplings, and overall good planning.”', 'Macha Bindhu', ''), ('“Their technical knowledge and support made the entire process smooth.”', 'Bunny Sudhagoni', '')]
said = ''.join(f'<li><blockquote><p class="big">{q}</p></blockquote><p class="by"><b>{n}</b>{f"<span>{c}</span>" if c else ""}</p></li>' for q, n, c in QUOTES)
reviews = f'''<main id="main" class="reviews">
  <section class="rv-top"><div class="wrap"><div>{trail('Reviews', HUB)}<h1>What our clients say</h1></div><p class="five"><b>5.0</b><span>on Google, from 33 reviews (October 2026)</span></p><p class="pick-note">Some of our Google reviews, chosen by us. All of them are on Google.</p></div></section>
  <section class="said"><ul>{said}</ul></section>
  <section class="told wrap share"><div><h2>Worked with us? Tell us how it went</h2></div><div><p class="lead">Good or bad, we’d like to know. Write it, film it or send a photo. We’ll ask before we show it to anyone.</p><p class="acts"><a class="btn" href="https://wa.me/919004013140">WhatsApp us</a><a class="link" href="mailto:info@royalindiansandalwood.com">Email us</a></p></div></section>
  {next_step('See it for yourself', 'Our work', '/our-work/', 'planter', 'dark')}
  {talk()}
</main>'''

# ------------------------------------------------------------------ Ownership and fees: one sheet of paper
OWN = [('Land', 'Your land is yours.'), ('Trees', 'The trees you plant on it are yours.'), ('Wood', 'The wood is yours too, but your State’s rules decide how it’s cut and who can buy it. In Karnataka sandalwood is presumed to be the State’s until the contrary is proved, so check your land papers.'), ('Agreement', 'It’s all in writing: a signed agreement, or a quote you accept. Ask us for a sample.')]
PAY = [('Land Suitability Check', 'One fee for the visit and written advice'), ('Sandalwood Planting, Gold', '₹1.3 lakh an acre, from 5 acres. Transport, machines, workers and our trainer’s travel, food and stay are extra.'), ('Sandalwood Planting, Premium', '₹1.8 lakh an acre, from 5 acres'), ('Plantation Care', 'A yearly fee, only if you want it'), ('Tree Maturity Check', 'One fee for the check and report'), ('Sandalwood Training', 'One fee for the two days'), ('Expert Advice', 'One fee for each session')]
WONT = ['We don’t guarantee returns.', 'We don’t buy back wood or seed.', 'We don’t handle government permits.']
owner = f'''<main id="main" class="owner">
  <section class="desk"><div class="wrap"><div class="desk-top"><div>{trail('Ownership and fees', HUB)}<h1>Who owns what, and what you pay for</h1><p class="lead">One page to share with your family, CA or trustees.</p></div><button class="btn" type="button" data-print hidden>Print this page</button></div>
    <article class="leaf">
      <section><h2>Who owns what</h2><dl class="own">{''.join(f'<div><dt>{a}</dt><dd>{b}</dd></div>' for a, b in OWN)}</dl>{more('Check your State', '/sandalwood-farming/')}</section>
      <section><h2>What you pay for</h2><dl class="pay">{''.join(f'<div><dt>{a}</dt><dd>{b}</dd></div>' for a, b in PAY)}</dl><p>We’ll tell you the fee before any work starts. You won’t pay anything on this website.</p></section>
      <section><h2>What we don’t promise</h2><ul>{''.join(f'<li>{w}</li>' for w in WONT)}</ul><p>Nobody knows today what wood will sell for in 15 years. We’d rather say so now.</p></section>
      <section><h2>One owner, one agreement</h2><p>Each agreement is with one landowner, for that owner’s land only. We don’t pool land, trees or money from different owners. <mark data-fill>RISPL to fill in: confirm this is true of every agreement, or remove it</mark></p></section>
      <section><h2>If RISPL ever stops working</h2><p>The trees are on your land, so they stay yours.</p></section>
    </article></div></section>
  {next_step('Still deciding?', 'Is it worth it?', '/learn/is-sandalwood-farming-worth-it/', 'offer', 'dark')}
  {talk()}
</main>'''


def page(name, path, title, desc, main):
    return {'path': path, 'name': name, 'title': title, 'desc': desc, 'main': main, 'crumbs': [HUB] if path != '/about/' else []}


PAGES = [
    page('About', '/about/', 'About Royal Indian Sandalwood Private Limited (RISPL)', 'Royal Indian Sandalwood is a Bengaluru company that helps people grow sandalwood, guided by sandalwood scientists.', about),
    page('Our people', '/about/people/', 'Our Sandalwood Scientists and Leaders | RISPL', 'Meet Dr K T Chandrashekar, G Ravikumar and Rajan B Shetty, the people who lead Royal Indian Sandalwood.', people),
    page('Sandalwood Society of India', '/about/sandalwood-society-of-india/', 'RISPL and the Sandalwood Society of India', 'How Royal Indian Sandalwood and the Sandalwood Society of India are connected, and the scientists they share.', society),
    page('Our logo', '/about/our-logo/', 'What Our Logo Means | RISPL', 'The seven pictures in the Royal Indian Sandalwood logo, and what each one means.', logo),
    page('Reviews', '/about/reviews/', 'Royal Indian Sandalwood Reviews | RISPL', 'What landowners, temples, builders and growers say about working with Royal Indian Sandalwood.', reviews),
    page('Ownership and fees', '/about/ownership-and-fees/', 'Ownership and Fees: Who Owns the Trees? | RISPL', 'Who owns the land, trees and wood, what each RISPL fee covers, and what we don’t promise.', owner),
]

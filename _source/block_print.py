"""Builds ../block-print/index.html. Run: python block_print.py"""
import json, pathlib, html
HERE = pathlib.Path(__file__).parent
EMB = json.loads((HERE / 'emb.json').read_text())
V5 = (HERE / '../../homepages-v5/6-treetops/index.html').read_text(encoding='utf-8')
I = '../shared/img/'
ARW = '<svg class="arw" viewBox="0 0 24 24" aria-hidden="true"><path d="M4 12h15M13 6l6 6-6 6"/></svg>'
OUT = ARW.replace('arw"','arw up"')
CHEV = '<svg viewBox="0 0 12 8" aria-hidden="true"><path d="M1 1.5l5 5 5-5"/></svg>'

def pic(n, sizes, ws, w, h, alt, lazy=True):
    ss = ', '.join(f'{I}{n}-{x}.webp {x}w' for x in ws)
    return f'<img src="{I}{n}-{ws[-1]}.webp" srcset="{ss}" sizes="{sizes}" width="{w}" height="{h}" alt="{alt}"{" loading=lazy" if lazy else ""} decoding=async>'

HERO_PICS = {"sun","seed","planter","offer","elephant","oil","teach"}
def shape(k):
    return f'<use href="#p-{k}"/>' if k in HERO_PICS else f'<path fill-rule="evenodd" d="{EMB[k]["d"]}"/>'

def prnt(k, pad=4, cls=''):
    x0, y0, x1, y1 = EMB[k]['box']
    vb = f'{x0-pad:g} {y0-pad:g} {x1-x0+2*pad:g} {y1-y0+2*pad:g}'
    return f'<svg class="print {cls}" viewBox="{vb}" aria-hidden="true">{shape(k)}</svg>'

NAV = [('Services', [('All services','/services/'),('Land Suitability Check','/services/land-suitability-check/'),('Sandalwood Planting','/services/sandalwood-planting/'),('Plantation Care','/services/plantation-care/'),('Tree Maturity Check','/services/tree-maturity-check/'),('Sandalwood Training','/services/training/'),('Expert Advice','/services/expert-advice/')]),
 ('Who We Help', [('Landowners','/who-we-help/landowners/'),('Temples, maths and trusts','/who-we-help/temples-maths-and-trusts/'),('Real estate and builders','/who-we-help/real-estate/'),('Sandalwood growers','/who-we-help/sandalwood-growers/'),('Companies and NGOs','/who-we-help/companies-and-ngos/')]),
 ('Our Work','/our-work/'),
 ('Learn', [('Start here','/learn/'),('Seed to heartwood','/learn/seed-to-heartwood/'),('Is it worth it?','/learn/is-sandalwood-farming-worth-it/'),('Sandalwood farming by State','/sandalwood-farming/'),('Videos','/learn/videos/'),('Questions and answers','/learn/questions/')]),
 ('About', [('About RISPL','/about/'),('Our people','/about/people/'),('Sandalwood Society of India','/about/sandalwood-society-of-india/'),('Our logo','/about/our-logo/'),('Reviews','/about/reviews/'),('Ownership and fees','/about/ownership-and-fees/'),('Contact','/contact/')]),
 ('Sandaura '+OUT,'https://sandaura.co.in/')]
nav = ''
for i,(t,x) in enumerate(NAV):
    if isinstance(x,str): nav += f'<li><a href="{x}">{t}</a></li>'
    else: nav += f'<li class="has-sub"><button type="button" aria-expanded="false" aria-controls="sub{i}">{t}{CHEV}</button><ul id="sub{i}">' + ''.join(f'<li><a href="{u}">{n}</a></li>' for n,u in x) + '</ul></li>'

# Hero: the whole emblem, each picture a link to the part of the page it stands for
LINKS = [('sun','s-care','Plantation Care'),('seed','s-land','Land Suitability Check'),('planter','s-plant','Sandalwood Planting'),('offer','why','Why sandalwood'),('elephant','s-mature','Tree Maturity Check'),('oil','sandaura','Sandaura, sandalwood products'),('teach','s-train','Sandalwood Training')]
rest = ''.join(f'<path fill-rule="evenodd" d="{EMB[k]["d"]}"/>' for k in ('orn',))
emblem = '<svg class="emblem" data-preloader-land viewBox="10 10 980 980" role="group" aria-label="The pictures in our logo">' + f'<g aria-hidden="true">{rest}</g>' + ''.join(
    f'<a href="#{to}" aria-label="{name}"><title>{name}</title><rect x="{EMB[k]["box"][0]}" y="{EMB[k]["box"][1]}" width="{EMB[k]["box"][2]-EMB[k]["box"][0]}" height="{EMB[k]["box"][3]-EMB[k]["box"][1]}" fill="none" pointer-events="all"/><path id="p-{k}" fill-rule="evenodd" d="{EMB[k]["d"]}"/></a>' for k,to,name in LINKS) + '</svg>'

SVC = [('s-land','land','seed','Land Suitability Check','land-suitability-check','Find out if sandalwood will grow well on your land',''),
 ('s-plant','plant','planter','Sandalwood Planting','sandalwood-planting','We bring the plants. You plant with our help, or we do it all.','From ₹1.3 lakh an acre'),
 ('s-care','care','sun','Plantation Care','plantation-care','We help keep your trees healthy as they grow',''),
 ('s-mature','mature','elephant','Tree Maturity Check','tree-maturity-check','Find out how much heartwood your trees have formed',''),
 ('s-train','train','teach','Sandalwood Training','training','Learn to grow sandalwood from people who study it',''),
 ('s-advice','advice','advise','Expert Advice','expert-advice','Ask a sandalwood scientist before you decide','')]
svc = ''.join(f'<li id="{i}" class="sv sv-{c}" data-see><a href="/services/{u}/">{prnt(p)}<div class="sv-tx"><h3>{n}</h3><p>{d}</p>{f"<p class=price>{pr}</p>" if pr else ""}</div></a></li>' for i,c,p,n,u,d,pr in SVC)

WHO = [('landowners','ourland',[800,1200,1600],1600,900,'Red farmland prepared for planting, with a line of trees behind','Landowners','Grow sandalwood on land you own'),
 ('temples-maths-and-trusts','temple-blessing',[800,1200,1600],1600,902,'A blessing ceremony for sandalwood plants at a temple','Temples, maths and trusts','Grow sandalwood on your institution’s land'),
 ('real-estate','w-karnashree-v7',[480,720],720,1280,'Painting a RISPL boundary stone','Real estate and builders','Make sandalwood part of your villas, farmland or estate'),
 ('sandalwood-growers','measuring',[640,1200],1200,675,'Hands measuring around a tree trunk with a tape','Sandalwood growers','Already have trees? We’ll check them and help you care for them.')]
who = ''.join(f'<li><a href="/who-we-help/{u}/"><span class="ph">{pic(n,"(max-width:800px) 76vw, 24vw" if h>w else "(max-width:800px) 120vw, 45vw",ws,w,h,a)}</span><h3>{t}</h3><p>{d}</p></a></li>' for u,n,ws,w,h,a,t,d in WHO)

WORK = [('kanchi','Sri Kanchi Kamakoti Peetam, Tamil Nadu','10 acres on the Peetam’s land',[('kanchi1',.8,'People planting a sandalwood plant in a pit ringed with flowers'),('kanchi2',.8,'A planting ceremony among tall trees'),('kanchi3',.8,'A prayer beside flower-ringed planting pits')]),
 ('saptha','Saptha Ventures, Andhra Pradesh','A 40-acre plantation planned under a formal agreement',[('saptha1',1.5,'Rows of young plants laid out on site'),('saptha2',.75,'Workers planting along a line on red earth')]),
 ('kumb','Kumbakonam, Tamil Nadu','Temple planting, 2026',[('kumb2',.75,'Three men holding a sandalwood plant beside a pit ringed with flowers'),('kumb1',1.5,'A group blessing young sandalwood plants before planting')]),
 ('odisha','Kalinga Farms, Odisha','5-acre pilot',[('odisha2',.75,'A worker dipping a young plant’s roots in water'),('odisha1',1.5,'Three men standing on cleared land ringed by trees')]),
 ('karna','Karnashree Farms, Karnataka','300-plot villa project',[('karna1',1.5,'A line of young trees on red land at dusk'),('karna2',.75,'A worker watering a newly planted sandalwood plant')])]
SLUG = {'kanchi':'kanchi-kamakoti-peetam','saptha':'saptha-ventures','kumb':'kumbakonam','odisha':'kalinga-farms','karna':'karnashree-farms'}
def shot(n,a,alt):
    ws = [480,720] if a<1 else [640,1080 if n=='karna1' else 1280]
    return f'<span class="ph" style="--a:{a:g}">{pic("v-"+n,"(max-width:800px) 84vw, 30vw" if a>1 else "(max-width:800px) 60vw, 23vw",ws,ws[-1],round(ws[-1]/a),alt)}</span>'
work = ''.join(f'<li class="w-{k}"><div class="phs" role="group" aria-label="Photos of {t}">{"".join(shot(*x) for x in ph)}</div><h3><a href="/our-work/{SLUG[k]}/">{t}</a></h3><p>{d}</p></li>' for k,t,d,ph in WORK)
kanpur = f'<li class="w-c" data-see><a href="/our-work/kanpur/">{prnt("sprig")}<div class="w-tx"><h3>Kanpur, Uttar Pradesh</h3><p>10 acres, planted in 2023. The owner later planted more.</p></div></a></li>'
i = work.index('</li>')+5
work = work[:i]+kanpur+work[i:]

PPL = [('chandrashekar','Dr K T Chandrashekar','Founder Director','Over 30 years in sandalwood anatomy and forest botany'),('ravikumar','G Ravikumar','Founder Director','Over 30 years in forest chemistry, with 31 research works'),('shetty','Rajan B Shetty','CEO and Managing Director','Grows more than 1,000 sandalwood trees'),('ramaiah','Kodandaram Ramaiah','Chairman','Managing Director of Ramaiah Capital')]
ppl = ''.join(f'<li><span class="ph"><img src="{I}p-{k}-640.webp" width="640" height="640" alt="Portrait of {n}" loading=lazy decoding=async></span><h3>{n}</h3><p class="role">{r}</p><p>{d}</p></li>' for k,n,r,d in PPL)

REV = [('Their quality of plants and <span class="nb">in-depth</span> knowledge of senior scientists… is amazing.','Yash Mehra','Kanpur'),('They did a fantastic plantation job.','Vishweshwar Badgeri','Mysore'),('They provided detailed insights into sandalwood cultivation and managed the plantation work efficiently from start to finish.','Venkatesh Venky','')]
rev = ''.join(f'<li><blockquote><p>“{q}”</p></blockquote><p class="by"><b>{n}</b>{", "+c if c else ""}</p></li>' for q,n,c in REV)

NUM = [('11','projects'),('6','States'),('50+','acres'),('31','research works'),('5.0','on Google'),('40,000+','people trained, by our scientists and the Sandalwood Society of India')]
num = ''.join(f'<div><dt>{t}</dt><dd>{n}</dd></div>' for n,t in NUM)

WORDS = ['We check your land','We bring the plants','We plant them','We look after them','We teach you','You own every tree']
row = ''.join(f'<li>{w}</li>' for w in WORDS)
OPT = ''.join(f'<option value="{o}">{o}</option>' for o in ['Check my land','Plant sandalwood','Plan a project','Care for my trees','Check how mature my trees are','Join a training','Get expert advice','Correct a page'])

head = V5[:V5.index('<link rel="preload" as="font"')].replace('#0a1b0d','#f6e6db')
ld = V5[V5.index('<script type="application/ld+json">'):V5.index('</head>')]
foot = V5[V5.index('<footer'):]
for a,b in [('logo-dark.png','logo-dark.webp'),('/services/complete-plantation/">Complete Plantation','/services/sandalwood-planting/">Sandalwood Planting'),(' Forest photo: Pablo Jimenez, CC0.',''),('<p class="credit">Tree ring photo: James St. John, <a href="https://creativecommons.org/licenses/by/2.0/">CC BY 2.0</a>.</p>',''),(' novalidate data-news',' data-news'),('role="status" hidden','role="status"'),('<p>Guides, projects and updates by email. Unsubscribe anytime.</p>','<p>Guides, projects and updates from RISPL, once a month by email. Stop any time with one click. We keep your email until you stop.</p>'),('<p class="msg" id="email-msg" role="status"></p>','<p class="msg" id="email-msg" role="status"></p><p class="priv"><a href="/privacy/">Read our privacy notice</a></p>')]:
    assert a in foot; foot = foot.replace(a,b)

sprig = EMB['sprig']
page = f'''{head}<link rel="preload" as="font" type="font/woff2" href="../shared/fonts/saudagar.woff2" crossorigin>
<link rel="preload" as="font" type="font/woff2" href="../shared/fonts/anek-latin-400-700-latin.woff2" crossorigin>
<link rel="stylesheet" href="../shared/fonts/fonts.css">
<link rel="stylesheet" href="../shared/base.css">
<link rel="stylesheet" href="ink.css">
<link rel="stylesheet" href="style.css">
<script>document.documentElement.classList.add('js')</script>
<script src="../shared/app.js" defer></script>
{ld}</head>
<body>
<a class="skip" href="#main">Skip to main content</a>
<header class="site-header" data-header>
  <a class="logo" href="/" aria-label="Royal Indian Sandalwood, home"><img src="{I}logo-dark.webp" width="260" height="260" alt=""></a>
  <button class="menu-btn" type="button" aria-expanded="false" aria-controls="nav" data-menu>Menu</button>
  <nav id="nav" aria-label="Main"><ul class="nav">{nav}</ul><div class="nav-act"><a class="btn" href="#talk">Tell us about your land</a><a class="link" href="tel:+919004013140">Call +91 90040 13140</a></div></nav>
  <a class="btn btn-head" href="#talk">Tell us about your land</a>
</header>
<main id="main">
  <section class="hero">
    <div class="hero-tx">
      <h1>From bare land to mature sandalwood, with one team</h1>
      <p class="lead">Everything for sandalwood in one place: land checks, planting, care, training and expert advice.</p>
      <div class="acts"><a class="btn" href="#talk">Tell us about your land</a><a class="link" href="/our-work/">See our work</a></div>
    </div>
    <div class="press">{emblem}
      <img class="block" src="{I}block-1400.webp" srcset="{I}block-480.webp 480w, {I}block-v7-800.webp 800w, {I}block-1400.webp 1400w" sizes="(max-width:800px) 60vw, 46vw" width="1400" height="1400" alt="" aria-hidden="true" fetchpriority="high">
    </div>
  </section>

  <section class="cloth" aria-label="RISPL in numbers">
    <dl class="wrap">{num}</dl>
    <div class="strip" data-strip><div class="strip-in"><ul>{row}</ul><ul aria-hidden="true">{row}</ul></div><button type="button" hidden>Pause</button></div>
  </section>

  <section class="who">
    <h2 class="wrap">Which one are you?</h2>
    <ul class="swipe">{who}</ul>
  </section>

  <section class="svc"><div class="wrap">
    <h2>Everything your sandalwood needs</h2>
    <ul class="svc-grid">{svc}</ul>
  </div></section>

  <section class="plans"><div class="wrap">
    <h2>Choose how you want to plant</h2>
    <ul>
      <li><h3>Gold</h3><p class="amt"><b>₹1.3 lakh</b> an acre</p><p>We bring the plants and show your team how to plant them.</p><p><b>Good if</b> you have your own workers.</p><p class="min">5 acres or more</p><p class="x">Transport, machines, workers and our trainer’s travel, food and stay are extra.</p></li>
      <li><h3>Premium</h3><p class="amt"><b>₹1.8 lakh</b> an acre</p><p>We bring the plants, the machines and the people. Our team does the planting.</p><p><b>Good if</b> you want it done for you.</p><p class="min">5 acres or more</p></li>
    </ul>
    <div class="plans-end"><p>You’ll get the full price in writing before any work starts.</p><a class="link" href="/services/sandalwood-planting/">See both plans side by side {ARW}</a></div>
  </div></section>

  <section class="why" id="why">
    <div class="why-tx">
      <h2>Sandalwood on land you own</h2>
      <p class="lead">Sandalwood is one of the world’s most valued woods. It grows slowly, and that is part of its value.</p>
      <ul>
        <li>Your land. Your trees. Your State’s rules decide when and how they’re cut.</li>
        <li>The value is in the heartwood, the scented wood at the centre of the tree.</li>
        <li>It takes patience. Experts suggest harvesting at 15 to 30 years or more.</li>
      </ul>
      <a class="link" href="/learn/is-sandalwood-farming-worth-it/">Is sandalwood right for you? {ARW}</a>
    </div>
    <div class="why-pr" data-see>{prnt('offer')}</div>
    <figure class="quote"><blockquote><p>“Restore the glory of the Indian Sandalwood ecosystem.”</p></blockquote><figcaption>Union Budget speech, Government of India, 1&nbsp;February&nbsp;2026<br><small>RISPL isn’t part of any government scheme.</small></figcaption></figure>
  </section>

  <section class="work"><div class="wrap">
    <h2>See what we’ve planted</h2>
    <ul>{work}</ul>
    <a class="link" href="/our-work/">See all our projects {ARW}</a>
  </div></section>

  <section class="rev"><div class="wrap">
    <h2>What our clients say</h2>
    <ul>{rev}</ul>
    <a class="link" href="/about/reviews/">See all reviews {ARW}</a>
  </div></section>

  <section class="ppl"><div class="wrap">
    <div class="row-head"><h2>The people behind your plantation</h2><a class="link" href="/about/people/">Meet the team {ARW}</a></div>
    <ul class="ppl-grid">{ppl}</ul>
    <a class="ssi" href="/about/sandalwood-society-of-india/"><img src="{I}ssi-logo.webp" width="365" height="365" alt="Sandalwood Society of India" loading=lazy><span><b>The Sandalwood Society of India teaches people to grow sandalwood. RISPL plants it.</b><span>Same people, same science.</span></span></a>
  </div></section>

  <section class="learn"><div class="wrap">
    <h2>New to sandalwood? Start here</h2>
    <ul><li><a href="/learn/is-sandalwood-farming-worth-it/">Is sandalwood farming worth it? {ARW}</a></li><li><a href="/sandalwood-farming/">Can I grow it in my State? {ARW}</a></li><li><a href="/learn/videos/">Watch our scientists explain {ARW}</a></li></ul>
  </div></section>

  <section class="sand" id="sandaura">
    <div class="sand-tx"><img class="sand-word" src="{I}sandaura-word.png" width="429" height="90" alt="Sandaura" loading="lazy"><h2>Want sandalwood at home?</h2><p class="lead">We help you grow it. Sandaura brings it home.</p><p>Your one-stop shop for sandalwood and sandalwood products</p><a class="btn" href="https://sandaura.co.in/">Visit Sandaura {OUT}</a></div>
    <div class="sand-pic">{pic('sa-hand','(max-width:800px) 100vw, 50vw',[900,1733],1733,2600,'A hand holding a Sandaura perfume bottle among green leaves')}</div>
  </section>

  <section class="talk" id="talk"><div class="wrap">
    <div class="talk-tx"><h2>Ready to talk?</h2><p class="lead">Share a few details and our team will call you.</p><p class="or"><a class="link" href="tel:+919004013140">Call +91 90040 13140</a><a class="link" href="https://wa.me/919004013140">WhatsApp us</a></p>{prnt('planter')}</div>
    <form class="enq" action="/contact/thank-you/" method="post" data-enq aria-labelledby="enq-h">
      <h3 id="enq-h">Tell us about your land</h3><p>Five quick questions. Our team will call you.</p>
      <p class="hp" aria-hidden="true"><label for="q0">Leave this empty</label><input id="q0" name="website" tabindex="-1" autocomplete="off"></p>
      <label for="q1">Your name</label><input id="q1" name="name" autocomplete="name" maxlength="100" required data-miss="Please add your name.">
      <label for="q2">Phone or WhatsApp number</label><input id="q2" name="phone" type="tel" maxlength="20" inputmode="tel" autocomplete="tel" required data-miss="Please add your phone number so we can call you.">
      <label for="q3">State and district</label><input id="q3" name="place" autocomplete="address-level1" maxlength="100" required data-miss="Please add your State and district.">
      <label for="q4">What do you need help with?</label><select id="q4" name="need" required data-miss="Please choose one."><option value="">Choose one</option>{OPT}</select>
      <label for="q5">How many acres? (optional)</label><input id="q5" name="acres" inputmode="decimal" maxlength="8">
      <p class="priv">By tapping Send, you agree that RISPL may use these details to call or WhatsApp you about your request, send a quote or plan a visit. We never sell them. To see, correct or delete them, or to take back your agreement, call +91 90040 13140 or <a href="/contact/choices/">change how we contact you</a>. For adults only. <a href="/privacy/">Read our privacy notice</a></p>
      <button class="btn" type="submit">Send</button><p class="msg" role="status"></p>
    </form>
  </div></section>
</main>
{foot}'''


if __name__ == '__main__':
    (HERE / '../block-print/index.html').write_text(page, encoding='utf-8', newline='\n')
    x0,y0,x1,y1 = sprig['box']
    (HERE / '../shared/img/sprig.svg').write_text(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="{x0-22:g} {y0-10:g} {x1-x0+44:g} {y1-y0+20:g}"><path fill-rule="evenodd" d="{sprig["d"]}"/></svg>')
    print(len(page))

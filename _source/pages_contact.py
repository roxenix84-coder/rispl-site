"""Contact, the newsletter, and the small pages every site needs. Keep this last in PAGE_FILES: the site map lists every other page."""
import importlib
from urllib.parse import quote

from kit import ARW, STANDINS, more, next_step, prnt, talk, trail

CONTACT = ('Contact', '/contact/')
MAIL = 'info@royalindian<wbr>sandalwood.com'
WA = 'https://wa.me/919004013140'
REACH = f'''<section class="reach"><div class="wrap"><h2>Prefer to talk?</h2><ul>
    <li><a href="tel:+919004013140"><span>Call us</span><b class="big">+91 90040 13140</b></a></li>
    <li><a href="{WA}"><span>WhatsApp</span><b class="big">WhatsApp us</b></a></li>
    <li><a href="mailto:info@royalindiansandalwood.com"><span>Email</span><b class="em">{MAIL}</b></a></li></ul>
    <p class="safety">We’ll never ask for your OTP or PIN.</p></div></section>'''

# ------------------------------------------------------------------ Contact: the form is the top of the page
form = talk(mark='seed').replace('<h2>Ready to talk?</h2>', f'{trail("Contact")}<h1>Tell us about your land</h1>').replace('<p class="or"><a class="link" href="tel:+919004013140">Call +91 90040 13140</a><a class="link" href="https://wa.me/919004013140">WhatsApp us</a></p>', '')
form = form.replace('<p class="lead">Share a few details and our team will call you.</p>', '<p class="lead">Five quick questions. Our team will call you.</p>').replace('<h3 id="enq-h">Tell us about your land</h3><p>Five quick questions. Our team will call you.</p>', '<h2 id="enq-h" class="vh">Tell us about your land</h2>')
contact = f'''<main id="main" class="contact">
  {form}
  {REACH}
  <section class="told wrap visit"><div><h2>Visit our office</h2></div><div><address class="lead">7/1 MSRIT Road, MSR Boys Home,<br>next to City Union Bank, Mathikere,<br>Bengaluru, Karnataka 560054</address><p>Please call before you visit.</p><a class="link" href="https://www.google.com/maps/search/?api=1&amp;query=MSR+Boys+Home+MSRIT+Road+Mathikere+Bengaluru+560054">Get directions {ARW}</a></div></section>
</main>'''


def small(head, body, marks='sprig', cls='', crumb=None, steps=()):
    """A quiet page: one picture, one heading, a line or two."""
    return f'''<main id="main" class="small {cls}"><section class="sm"><div class="wrap">
    <div>{trail(crumb or head, *steps)}<h1>{head}</h1>{body}</div>{prnt(marks)}</div></section></main>'''


def links(*items):
    return f'<div class="learn"><ul>{"".join(f"<li><a href={chr(34)}{u}{chr(34)}>{n} {ARW}</a></li>" for n, u in items)}</ul></div>'


thanks = small('Thank you. We’ve got your request', f'<p class="lead">Our team will call you.</p><p>Made a mistake? <a href="{WA}">WhatsApp us</a></p><h2>While you wait</h2>' + links(('See the Kanpur project', '/our-work/kanpur/'), ('Read Sandalwood basics', '/learn/sandalwood-basics/'), ('Read questions and answers', '/learn/questions/')), 'planter', 'has-list', 'Thank you', (CONTACT,))
WAYS = [('Phone', 'Please contact me by phone.'), ('WhatsApp', 'Please contact me by WhatsApp.'), ('Email', 'Please contact me by email.'), ('Please don’t contact me', 'Please don’t contact me.')]
choices = small('How should we contact you?', '<p class="lead">Change this whenever you like. Choose one, and send us the message that opens in WhatsApp.</p><div class="ways">' + ''.join(f'<a href="{WA}?text={quote("Hello RISPL. " + m)}">{n}</a>' for n, m in WAYS) + f'</div><p>No WhatsApp? <a href="mailto:info@royalindiansandalwood.com">Email us</a></p><p>To stop the newsletter, use the link in any newsletter email. To remove a photo or review, email or call us.</p>', 'advise', '', 'Contact choices', (CONTACT,))

# ------------------------------------------------------------------ Newsletter
news = f'''<main id="main" class="small newsletter"><section class="sm"><div class="wrap">
    <div>{trail('Newsletter')}<h1>Sandalwood news, once a month</h1><p class="lead">Guides, projects and updates from RISPL, once a month by email. Stop any time with one click. We keep your email until you stop.</p>
      <form class="news" action="/newsletter/subscribed/" method="post" data-news><label for="nl-email">Your email</label>
      <div class="news-row"><input id="nl-email" name="email" type="email" autocomplete="email" required aria-describedby="nl-msg"><button class="btn" type="submit">Subscribe</button></div><p class="msg" id="nl-msg" role="status"></p><p class="priv"><a href="/privacy/">Read our privacy notice</a></p></form></div>{prnt('sun')}</div></section></main>'''
NEWS = ('Newsletter', '/newsletter/')
subscribed = small('Check your email', f'<p class="lead">We’ve sent you an email from RISPL. Tap Confirm in it to start the newsletter. No email? Look in your Spam folder. If you don’t confirm, we won’t email you again.</p>{more("Read our guides while you wait", "/learn/")}', 'sun', '', None, (NEWS,))
gone = small('You’ve unsubscribed', f'<p class="lead">You won’t get any more newsletters from us.</p>{more("Changed your mind? Subscribe again", "/newsletter/")}', 'sprig', '', None, (NEWS,))

# ------------------------------------------------------------------ Legal pages: short and plain, in English until the lawyer has read them
import legal_text as L
privacy = small('Privacy notice', L.LANG_NOTE + '<!--en--><div class="prose" lang="en">' + L.PRIVACY + '</div><!--/en--><p class="lead">' + more('How should we contact you?', '/contact/choices/') + '</p>', 'advise', 'text', 'Privacy')
terms = small('Terms of use', L.LANG_NOTE + '<!--en--><div class="prose" lang="en">' + L.TERMS + '</div><!--/en-->', 'offer', 'text')
access = small('Accessibility', '<p class="lead">We want everyone to be able to use this site. If something doesn’t work for you, tell us and we’ll fix it or find another way to help.</p><p class="acts"><a class="btn" href="' + WA + '">WhatsApp us</a><a class="link" href="tel:+919004013140">Call +91 90040 13140</a><a class="link" href="mailto:info@royalindiansandalwood.com">Email us</a></p>' + L.LANG_NOTE + '<!--en--><div class="prose" lang="en">' + L.ACCESS + '</div><!--/en-->', 'sun', 'text')


def page(name, path, title, desc, main, crumbs=(), quiet=False):
    return {'path': path, 'name': name, 'title': title, 'desc': desc, 'main': main, 'crumbs': list(crumbs), 'quiet': quiet}


PAGES = [
    page('Contact', '/contact/', 'Contact Royal Indian Sandalwood, Bengaluru | RISPL', 'Call, WhatsApp or send a message to Royal Indian Sandalwood about your land, trees, project or training.', contact),
    page('Thank you', '/contact/thank-you/', 'Thank You | RISPL', 'We’ve got your request. Our team will call you.', thanks, (CONTACT,), True),
    page('Contact choices', '/contact/choices/', 'How Should We Contact You? | RISPL', 'Choose how Royal Indian Sandalwood contacts you, or ask us to stop.', choices, (CONTACT,), True),
    page('Newsletter', '/newsletter/', 'Sandalwood Newsletter | RISPL', 'Sandalwood guides, projects and updates from RISPL, once a month by email.', news),
    page('Check your email', '/newsletter/subscribed/', 'Check Your Email | RISPL', 'Confirm your email to start the RISPL newsletter.', subscribed, (NEWS,), True),
    page('You’ve unsubscribed', '/newsletter/unsubscribed/', 'You’ve Unsubscribed | RISPL', 'You won’t get any more newsletters from us.', gone, (NEWS,), True),
    page('Privacy', '/privacy/', 'Privacy Notice | RISPL', 'What Royal Indian Sandalwood collects, why, who sees it, how long we keep it, and your rights.', privacy),
    page('Terms of use', '/terms/', 'Terms of Use | RISPL', 'The terms for using the Royal Indian Sandalwood website: information, prices, agreements, content and disputes.', terms),
    page('Accessibility', '/accessibility/', 'Accessibility | RISPL', 'How accessible this site is, the gaps we know about, and how to tell us if something doesn’t work for you.', access),
]


def site_map():
    others = [p for m in ('pages_services', 'pages_who', 'pages_work', 'pages_learn', 'pages_states', 'pages_guides', 'pages_about') for p in importlib.import_module(m).PAGES] + [p for p in PAGES if not p['quiet']]
    others = [p for p in others if p['path'] not in STANDINS]
    groups = [('Services', '/services/'), ('Who We Help', '/who-we-help/'), ('Our Work', '/our-work/'), ('Learn', '/learn/'), ('Sandalwood farming by State', '/sandalwood-farming/'), ('About', '/about/')]
    parts = []
    for name, start in groups:
        mine = [p for p in others if p['path'].startswith(start)]
        parts.append((name, mine))
    parts.append(('Contact', [p for p in others if not any(p['path'].startswith(s) for _, s in groups)]))
    lists = ''.join(f'<section><h2>{n}</h2><ul>{"".join(f"<li><a href={chr(34)}{p["path"]}{chr(34)}>{p["name"]}</a></li>" for p in ps)}</ul></section>' for n, ps in parts)
    return f'<main id="main" class="site-map"><section class="gd-top"><div class="wrap">{trail("Site map")}<h1>Site map</h1></div></section><div class="sm-list wrap">{lists}</div></main>'


PAGES.append(page('Site map', '/site-map/', 'Site Map | RISPL', 'Every page on the Royal Indian Sandalwood website.', site_map()))

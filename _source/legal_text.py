"""Privacy notice, terms of use and accessibility statement.

Drafted 12 Dec 2026 from v3/research-compliance. A lawyer checks them before the site goes live.
They stay in English until then (wrapped in <!--en-->); translate after the lawyer's changes.
<mark data-fill> marks a blank only RISPL can fill: the build lists them and refuses to go live while any remain.
"""

UPDATED = '12 December 2026'
MAIL = '<a href="mailto:info@royalindiansandalwood.com">info@royalindiansandalwood.com</a>'
TEL = '<a href="tel:+919004013140">+91 90040 13140</a>'
OFFICE = '7/1 MSRIT Road, MSR Boys Home, next to City Union Bank, Mathikere, Bengaluru, Karnataka 560054'
REG = ('Royal Indian Sandalwood Private Limited (RISPL), CIN U01301KA2023PTC172948. Registered office: 9 Swami Vivekananda, Ward 9, '
       'Block 65 2, Mayanna Layout, near Jindhal Srikanthapura, Nagasandra, Bengaluru North, Karnataka 560073.')


GRIEVANCE_WHO = '<mark data-fill>RISPL to fill in: the Grievance Officer’s name, role and direct phone</mark>'


def fill(what):
    return f'<mark data-fill>RISPL to fill in: {what}</mark>'


def toc(*items):
    return '<nav class="toc" aria-label="On this page"><ol>' + ''.join(f'<li><a href="#{i}">{t}</a></li>' for i, t in items) + '</ol></nav>'


LANG_NOTE = '<p class="lang-note">This page is in English for now. Call +91 90040 13140 and we’ll explain it in your language.</p>'


def part(i, head, body):
    return f'<h2 id="{i}">{head}</h2>{body}'


PRIVACY = f'''<p class="lead">We ask only for what we need to help you. We don’t sell your details, and we don’t use tracking or advertising tools.</p>
<p class="upd">Last updated {UPDATED}</p>
{toc(('p-who', 'Who we are'), ('p-what', 'What we collect'), ('p-use', 'What we use it for'), ('p-share', 'Who sees it'), ('p-keep', 'How long we keep it'), ('p-safe', 'How we keep it safe'), ('p-rights', 'Your rights'), ('p-ask', 'How to ask, and how fast we reply'), ('p-kids', 'Children'), ('p-cookies', 'Cookies and tracking'), ('p-other', 'Other websites'), ('p-change', 'Changes to this notice'))}
{part('p-who', 'Who we are', f'<p>We are Royal Indian Sandalwood Private Limited (RISPL), a company in Bengaluru. In this notice “we” means RISPL. We decide why and how your details are used, so India’s Digital Personal Data Protection Act 2023 makes us responsible for them.</p><p>Company details: {REG} Office: {OFFICE}.</p>')}
{part('p-what', 'What we collect', '''<ul>
<li><b>Our enquiry form:</b> your name, phone or WhatsApp number, State and district, the help you need and, if you give it, how many acres you have.</li>
<li><b>Our newsletter:</b> your email address, and when you joined or left.</li>
<li><b>When you call, WhatsApp or email us:</b> your number or email address and what you tell us.</li>
<li><b>If you become a client:</b> what we need for the work, such as where your land is, your agreement, invoices and payments, and our notes and photos of your land and trees.</li>
<li><b>Reviews and photos:</b> your words, name or photo, if you agree to share them or have published them yourself, for example as a Google review.</li>
<li><b>Our web host’s records:</b> the internet address of each device that visits, the page asked for and the time. Every website host keeps these.</li>
</ul><p>You don’t have to give us your details, but without them we may not be able to help you.</p><p>Please don’t send us Aadhaar, bank or other identity numbers through the form or WhatsApp. We’ll ask in a safer way if the work needs them.</p>''')}
{part('p-use', 'What we use it for', '''<p><b>With your agreement.</b> When you send our form, message us or join the newsletter, you agree that we may:</p><ul>
<li>call, WhatsApp or email you about what you asked, send you a quote or plan a visit,</li>
<li>send you the newsletter, if you asked for it. Each email has a link to stop it.</li>
</ul><p>You can take back your agreement at any time. That stops anything that depends on it, but it doesn’t undo what we did before.</p>
<p><b>Because we must, or to run the site safely.</b> If you become a client, we use your details to do the agreed work, bill for it and keep the accounts and tax records the law requires. Our web host keeps records to keep the site safe.</p>
<p>We’ll never ask for your OTP, PIN or password.</p>''')}
{part('p-share', 'Who sees it', f'''<ul>
<li>Only the RISPL people who need your details to help you.</li>
<li>Companies that run parts of this service for us: our website host, our form service and our email service. We choose companies that agree to use your details only for our work. {fill('the names of the host, form service and email service, and whether any store data outside India')}</li>
<li>WhatsApp (Meta), when you message us there, or when you tap to send your form answers by WhatsApp because the form didn’t send. WhatsApp’s own privacy policy also applies.</li>
<li>Government bodies or courts, but only when the law requires it.</li>
</ul><p>Some of these companies, such as WhatsApp (Meta), handle details outside India. The law allows this unless the Government restricts a country.</p><p>We don’t sell your details or give them to anyone for their own marketing. {fill('whether enquiries are ever passed to Sandaura or the Sandalwood Society of India; if never, say so here')}</p>''')}
{part('p-keep', 'How long we keep it', '''<ul>
<li><b>Enquiries:</b> up to 3 years after our last conversation, unless you become a client.</li>
<li><b>Client and accounts records:</b> as long as company, GST and income-tax law require, usually up to 8 years after the end of the financial year.</li>
<li><b>Newsletter:</b> until you unsubscribe. After that we keep only a note that you did, so we don’t email you again.</li>
<li><b>Web host records:</b> 1 year, then deleted. We keep them for security, and because Indian cyber-security rules ask for logs.</li>
</ul><p>When the time is up, we delete your details. If you ask us to delete them sooner, we do, except records the law asks us to keep, such as accounts and the host’s security records for the period the law requires.</p>''')}
{part('p-safe', 'How we keep it safe', '<p>The site uses an encrypted connection. Only the people who need your details can open them. If your details are ever exposed in a way that could harm you, we’ll tell you without delay and report it to the authorities the law names: CERT-In, India’s cyber-security agency, now, and the Data Protection Board of India once its rules take effect.</p>')}
{part('p-rights', 'Your rights', '''<p>You can ask us to:</p><ul>
<li>tell you what details we hold about you and how we use them,</li>
<li>correct them, complete them or bring them up to date,</li>
<li>delete them, unless the law asks us to keep them,</li>
<li>stop contacting you, or contact you only in the way you prefer,</li>
<li>deal with someone you name, if you can’t act yourself because of death or illness.</li>
</ul>''')}
{part('p-ask', 'How to ask, and how fast we reply', f'''<p>Write to {MAIL}, call {TEL} or <a href="/contact/choices/">choose how we contact you</a>. We may ask you to confirm who you are before we act.</p>
<p>Our Grievance Officer, the person who looks after every request and complaint: {GRIEVANCE_WHO}, {MAIL}, {OFFICE}.</p>
<p>We’ll reply within 30 days. When the Data Protection Board of India begins taking complaints (its rules take effect in 2027), you can complain to it if you’re not satisfied with our answer.</p>''')}
{part('p-kids', 'Children', '<p>This site and our services are for adults. If you’re under 18, please ask a parent or guardian to contact us. We don’t knowingly collect children’s details, and we never track or target children.</p>')}
{part('p-cookies', 'Cookies and tracking', '<p>We don’t use cookies, analytics or advertising tools. Your browser keeps one small note so the opening animation plays only once; it stays on your device and isn’t sent to us. If this ever changes, we’ll update this notice and ask you first.</p>')}
{part('p-other', 'Other websites', '<p>Our videos open on YouTube, directions open in Google Maps, and our social media links open those sites. They have their own privacy policies.</p>')}
{part('p-change', 'Changes to this notice', '<p>If we change this notice, we’ll update the date at the top. If a change affects how we use details you’ve already given us, we’ll tell you first.</p>')}'''

TERMS = f'''<p class="lead">This site explains what we do and how sandalwood is grown. It gives general information, not legal, financial or investment advice.</p>
<p class="upd">Last updated {UPDATED}</p>
{toc(('t-who', 'Who we are'), ('t-use', 'Using this site'), ('t-info', 'Information, not advice'), ('t-money', 'Prices and returns'), ('t-work', 'Enquiries and agreements'), ('t-reviews', 'Reviews and photos'), ('t-ip', 'Our content'), ('t-links', 'Other websites, Sandaura and the Society'), ('t-liab', 'Our responsibility'), ('t-law', 'Law and disputes'), ('t-lang', 'Languages'), ('t-contact', 'Questions and complaints'))}
{part('t-who', 'Who we are', f'<p>{REG} Contact us at {MAIL} or {TEL}.</p>')}
{part('t-use', 'Using this site', '<p>By using this site you accept these terms. Please don’t misuse it: don’t send false details or someone else’s details through our forms, don’t try to break into or overload the site, and don’t copy large parts of it automatically.</p>')}
{part('t-info', 'Information, not advice', '<p>We check what we write, but rules, prices and science change. Our State guides are our own reading of the rules on the date shown on each guide. Please ask a lawyer before you act on them, and check with your forest office.</p>')}
{part('t-money', 'Prices and returns', f'''<ul>
<li>Our service prices are a guide. {fill("whether the prices on this site include GST, and say so here")} Your written quote or agreement gives the full price, including taxes, and that is what counts.</li>
<li>Sandalwood prices on this site are past prices from public sources, with the source and date given. They aren’t a forecast, and they don’t tell you what your trees will earn.</li>
<li>We don’t promise any return or income. We don’t buy back wood or seed, and we don’t get government permissions for you.</li>
<li>Your land and your trees stay yours. We are paid a fee for our work.</li>
</ul>''')}
{part('t-work', 'Enquiries and agreements', '<p>Sending an enquiry doesn’t create an agreement or reserve anything. Our work starts only after we agree the work and the fee in writing, either in a signed agreement or in a quote you accept. If that says something different from this site, it counts.</p>')}
{part('t-reviews', 'Reviews and photos', '<p>Reviews are real people’s own words about their own experience, taken from Google or sent to us. What happened on their land may not happen on yours. We show a name or photo only with the person’s permission or as they published it on Google, and we remove it if they ask.</p>')}
{part('t-ip', 'Our content', '<p>The words, photos, videos, drawings and logo on this site belong to RISPL or are used with permission. You may share links and quote short parts with credit. Please ask us before copying anything else. If you think something here uses your work without permission, tell us and we’ll look into it quickly.</p>')}
{part('t-links', 'Other websites, Sandaura and the Society', f'<p>Links to YouTube, Google Maps, WhatsApp and social media take you to sites we don’t control. Sandaura sells sandalwood products on its own website, and its own terms apply to its orders. {fill("the legal name of the company that runs Sandaura and sells on it")} The Sandalwood Society of India is a separate non-profit organisation; some of our people also hold roles there.</p>')}
{part('t-liab', 'Our responsibility', '<p>We take care with what we write, but we can’t be responsible for decisions you make using only the general information on this site. Ask a lawyer and your forest office first. Our responsibility for our services is set out in your agreement or accepted quote. Nothing in these terms limits a right you have under Indian law, including consumer law, or our responsibility for fraud.</p>')}
{part('t-law', 'Law and disputes', '<p>Indian law applies to these terms. If we can’t settle a disagreement by talking, the courts at Bengaluru can hear it. You may also go to a consumer commission near where you live or work, or to any other forum the law gives you. A signed agreement may say something different for that agreement.</p><p>If any part of these terms can’t be enforced, the rest still applies. If we don’t act on a breach straight away, we can still act on it later.</p>')}
{part('t-lang', 'Languages', '<p>This site is in English, Kannada and Hindi. The privacy notice, these terms and the accessibility statement are in English for now. If a translation and the English differ, tell us, and we’ll follow the version that is better for you.</p>')}
{part('t-contact', 'Questions and complaints', f'<p>Write to {MAIL} or call {TEL}. Our Grievance Officer, {GRIEVANCE_WHO}, will reply within 30 days. We may change these terms; the date at the top shows the latest version.</p><p>See also our <a href="/privacy/">privacy notice</a> and <a href="/accessibility/">accessibility statement</a>.</p>')}'''

ACCESS = f'''<p class="upd">Last reviewed {UPDATED}</p>
<h2>What we aim for</h2><p>We follow the Web Content Accessibility Guidelines (WCAG) 2.2, level AA, an international standard. This site partly meets them: most things work, and the gaps we know about are listed below.</p>
<h2>What works</h2><ul>
<li>You can use every page with a keyboard alone, and you can always see where you are.</li>
<li>Pages fit any screen, from a small phone to a wide monitor, without sideways scrolling.</li>
<li>Each page tells screen readers which language it is in.</li>
<li>Pictures that carry meaning have a text description.</li>
<li>If you turn off motion on your device, the opening animation and other movement stop.</li>
<li>Forms have clear labels, and each error says what to fix.</li>
<li>The pages still show their words and links if JavaScript is off.</li>
</ul>
<h2>Known gaps</h2><ul>
<li>We haven’t yet tested the site with screen-reader users or with disabled people. We plan to.</li>
<li>Our videos are on YouTube and may not have captions in your language.</li>
<li>The privacy notice, these terms and this statement are in English only for now.</li>
<li>Our Kannada and Hindi words are still being checked by native readers.</li>
<li>Sandaura, YouTube, Google Maps and our social media pages are other companies’ sites. We don’t control how accessible they are.</li>
</ul>
<h2>Another way to get information</h2><p>If any page doesn’t work for you, call or WhatsApp us and we’ll explain it, read it out or send it in the form you need.</p>
<h2>How we tested</h2><p>In December 2026 we checked every page in all three languages with an automated tool (axe), at phone and desktop widths, and checked that nothing scrolls sideways from phone to wide screen. We also checked the English pages using a keyboard alone, with JavaScript off and with motion turned off. We have not yet tested with screen-reader users or disabled people.</p>
<h2>Tell us</h2><p>Write to {MAIL} or call {TEL}. We’ll reply within 2 working days, and fix the problem or explain what we’ll do within 10 working days.</p>
<p>If you’re not satisfied with our answer, you can contact the State Commissioner for Persons with Disabilities, Karnataka, or the Chief Commissioner for Persons with Disabilities, Government of India. They may be able to help; the law for private websites is still being settled.</p><p>Next review: June 2027.</p>'''

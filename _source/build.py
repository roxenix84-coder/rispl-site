"""Makes the folder that goes on the web: ../production/ (Block Print, every page in three languages), or ../production-<design>/ (a homepage) for the others.

  python build.py                 test copies of all four: search engines are told to stay away, forms don't send
  python build.py terracotta      just that one
  python build.py terracotta --live   the real thing: refuses until everything below is filled in
"""
import base64, datetime, hashlib, html.parser, json, pathlib, posixpath, re, subprocess, sys

import kit
import preloaders

HERE = pathlib.Path(__file__).resolve().parent
ROOT = HERE.parent
LIVE = '--live' in sys.argv

# ---- fill in before going live ----
BASE = 'https://royalindiansandalwood.com'
ENQUIRY_URL = ''      # where "Tell us about your land" sends its answers
NEWSLETTER_URL = ''   # where the newsletter sign-up sends the email
LANGS_CHECKED = set() # 'kn' and 'hi' once a native reader has corrected every line; only these go live
# -----------------------------------

# Each design's opening animation: paste, smoke, oil, first-light, cloth, screen, air, kolam, names, inlay. '' = none.
SITE_PRELOADER = False  # the owner removed the opening animation from the Block Print site (13 Dec 2026); True brings it back
PRELOADERS = {'block-print': 'paste', 'terracotta': 'first-light', 'bare-land': 'kolam', 'treetops': 'air'}
EXTRA_CSS = {'block-print': ['block-print/ink.css']}

NEVER = ['lorem', 'multibagger', '[ASK]', 'To be confirmed', 'TODO', 'localhost', 'Unsplash']
# Claims and pages that need proof or a written answer before going live (claims register, decision log).
# Test copies show them; --live refuses while any is left. Remove an entry only when its proof is on file.
HOLD_WORDS = {'40,000+': 'proof of people trained (claims register CL-05)', 'Srigandhavana': 'the award certificate (CL-31)',
              'Santalum Award': 'the award certificate (CL-31)', 'ver 30 years': 'start dates for each scientist (V-010)',
              '50+': 'planted acres for each project (CL-04)', 'Founder Director': 'MCA records of each director’s role (F-201)',
              'Ramaiah Capital': 'the Chairman’s roles, from RISPL', 'Educational Institutions': 'the Chairman’s roles, from RISPL',
              '1,000 sandalwood trees': 'Rajan B Shetty’s own wording (CL-533)'}
HOLD_PAGES = {'/learn/research/': 'a scientist’s check that each study is summarised fairly (findings, limits, tree counts), and a check of the DOIs and links, before it is published', '/learn/glossary/': 'a scientist’s check of the botany, growing and research definitions, and a lawyer’s reading of the law definitions (transit pass, Range Forest Officer, RTC, hiduvali, presumption rule, CITES, IUCN)',
              '/learn/guides/sandalwood-or-red-sandalwood/': 'a lawyer’s reading of the red sanders legal lines (CITES, export, Andhra Pradesh) and a botanist’s check of the identification lines',
              '/who-we-help/real-estate/': 'the lawyer’s and Rajan’s written answers (D-081)',
              '/our-work/karnashree-farms/': 'written consent and a blurred film (CL-04)',
              '/our-work/kanchi-kamakoti-peetam/': 'the Peetam’s written consent (CL-04)',
              '/learn/guides/crore-per-acre-sandalwood/': 'a RISPL scientist’s check of its figures (research rule ref 18 §6), and written confirmation that RISPL’s old “₹2 to ₹2.5 crore per acre” claim is gone everywhere (CL-547, CL-551)',
              '/learn/guides/is-sandalwood-farming-legal-in-india/': 'a lawyer’s reading of every legal line',
              '/learn/guides/sandalwood-host-plants/': 'a forest scientist’s check of the host species, ratios and trimming advice, and RISPL’s own host plan stated (row 42)',
              '/learn/guides/why-young-sandalwood-plants-die/': 'a scientist’s check of its figures and practical advice',
              '/learn/guides/sandalwood-myths/': 'a scientist’s check of the plantation, water, heartwood-check and harvest-age lines, and a lawyer’s reading of the State-rule lines',
              '/learn/guides/sandalwood-spike-disease/': 'a plant pathologist’s check of the cause, group, vector, symptom, test and control lines; a lawyer’s reading of the felling-permission lines; a verified sample route (row 46) and Rajan’s rows 44–45',
              '/learn/guides/sandalwood-farming-cost-per-acre/': 'a scientist’s check of the cost figures and a lawyer’s reading of the registration lines',
              '/learn/guides/how-long-sandalwood-takes/': 'a scientist’s check of the heartwood, onset and checking-method figures, and a lawyer’s reading of the State-rule lines',
              '/learn/sandalwood-price/': 'a scientist’s check of the grade and customs figures, a lawyer’s reading of the tax and State-rule lines, and a re-check of every figure by 18 February 2027',
              '/learn/is-sandalwood-a-good-investment/': 'it is only a pointer to /learn/is-sandalwood-farming-worth-it/; make it a 301 in the Next.js build',
              '/learn/is-sandalwood-farming-worth-it/': 'a lawyer’s reading of the whole page (SEBI collective-investment-scheme risk, research-compliance 04 and drafts/11) and a scientist’s check of its figures, and do not publish it before the guides it links to are live',
              '/learn/guides/what-to-ask-a-sandalwood-company/': 'a lawyer’s reading of the whole page (SEBI collective-investment-scheme and pooled-scheme lines, buy-back and permit lines, the Already signed section) and of the “How does RISPL answer” section; and Rajan’s answers to rows 28 to 31 of the go-live list',
              '/sandalwood-farming/karnataka/': 'a lawyer’s reading of every legal line (Karnataka Forest Act ss 83 to 87, rule 108 as changed on 31 Dec 2022, rules 154 to 157, the 2023 fee rules’ status) and confirmation of the Forest Department’s forms from the Range Forest Office',
              '/our-work/saptha-ventures/': 'written consent (CL-04)', '/our-work/kalinga-farms/': 'written consent (CL-04)'}
FORM_PAGES = {'/contact/thank-you/', '/newsletter/subscribed/'}


def squeeze_css(s):
    s = re.sub(r'/\*.*?\*/', '', s, flags=re.S)
    s = re.sub(r'\s+', ' ', s)
    return re.sub(r'\s*([{};,])\s*', r'\1', s).replace(';}', '}').strip()


def fingerprint(data):
    return hashlib.sha256(data).hexdigest()[:8]


def drop_unused_fonts(css):
    """Keeps only the fonts this design's own rules name."""
    faces = re.findall(r'@font-face\s*\{[^}]*\}', css)
    rules = css
    for f in faces:
        rules = rules.replace(f, '')
    unused = [f for f in faces if re.search(r"font-family:\s*'?([^;']+)", f)[1] not in rules]
    for f in unused:
        css = css.replace(f, '')
    return css


class Reader(html.parser.HTMLParser):
    """Collects what the page points at, so it can be checked."""

    def __init__(self):
        super().__init__()
        self.ids, self.links, self.hashes, self.bad, self.files = [], set(), set(), [], set()

    def handle_starttag(self, tag, attrs):
        a = dict(attrs)
        if 'id' in a:
            self.ids.append(a['id'])
        if tag == 'img' and 'alt' not in a:
            self.bad.append(f'picture without alt text: {a.get("src")}')
        refs = [a.get('src'), a.get('href')] + [p.split()[0] for p in (a.get('srcset') or '').split(', ') if p]
        for v in filter(None, refs):
            if v.startswith('#'):
                self.hashes.add(v[1:])
            elif v.startswith('/'):
                self.links.add(re.split('[?#]', v)[0])
            elif not re.match(r'[a-z]+:', v):
                self.files.add(v)


def add_assets(page, files, design):
    """Puts every style, script, font and picture in assets/. Names carry a fingerprint, so browsers can keep them and still get updates."""
    read = lambda p: (ROOT / p).read_text(encoding='utf-8')
    preloader = PRELOADERS[design]
    sheets = ['shared/fonts/fonts.css', 'shared/base.css', *EXTRA_CSS.get(design, ['shared/parts.css']), f'{design}/style.css']
    css = drop_unused_fonts(squeeze_css(''.join(map(read, sheets))))
    css += squeeze_css(preloaders.css(preloader)) if preloader else ''
    fonts = {}
    for f in sorted(set(re.findall(r"url\('?([\w-]+\.woff2)'?\)", css))):
        data = (ROOT / 'shared/fonts' / f).read_bytes()
        fonts[f] = f'{f[:-6]}.{fingerprint(data)}.woff2'
        files[f'assets/{fonts[f]}'] = data
        css = re.sub(rf"url\('?{re.escape(f)}'?\)", f'url({fonts[f]})', css)
    own = ROOT / design / 'page.js'
    js = (ROOT / 'shared/app.js').read_bytes() + (b'\n' + own.read_bytes() if own.exists() else b'')
    css_name = f'assets/site.{fingerprint(css.encode())}.css'
    js_name = f'assets/site.{fingerprint(js)}.js'
    files[css_name], files[js_name] = css.encode(), js
    # the styles go inside the page itself: one less trip before a slow phone can show anything
    inside = re.sub(r'url\(([\w.-]+\.woff2)\)', r'url(assets/\1)', css)
    page = re.sub(r'(<link rel="stylesheet"[^>]*>\n)+', lambda m: f'<style>{inside}</style>\n', page, count=1)
    page = page.replace('src="../shared/app.js"', f'src="{js_name}"').replace('<script src="page.js" defer></script>\n', '')
    page = re.sub(r'\.\./shared/fonts/([\w-]+\.woff2)', lambda m: f'assets/{fonts[m[1]]}', page)
    if preloader:
        data = preloaders.script(preloader).encode()
        name = f'assets/preloader.{fingerprint(data)}.js'
        files[name] = data
        page = preloaders.add_to_page(page, name, design, LIVE)
    for n in sorted(set(re.findall(r'\.\./shared/img/([\w.-]+)', page))):
        data = (ROOT / 'shared/img' / n).read_bytes()
        stem, ext = n.rsplit('.', 1)
        new = f'assets/{stem}.{fingerprint(data)}.{ext}'
        files[new] = data
        page = re.sub(rf'\.\./shared/img/{re.escape(n)}(?![\w.-])', new, page)
        css = re.sub(rf'\.\./shared/img/{re.escape(n)}(?![\w.-])', new[len('assets/'):], css)
    files[css_name] = css.encode()
    files['share.jpg'] = (ROOT / 'shared/img/share.jpg').read_bytes()
    return page, css_name


def add_meta(page, files):
    title = re.search('<title>(.*?)</title>', page)[1]
    desc = re.search('name="description" content="(.*?)"', page)[1]
    meta = f'''<link rel="canonical" href="{BASE}/">
<meta property="og:type" content="website">
<meta property="og:site_name" content="Royal Indian Sandalwood">
<meta property="og:locale" content="en_IN">
<meta property="og:title" content="{title}">
<meta property="og:description" content="{desc}">
<meta property="og:url" content="{BASE}/">
<meta property="og:image" content="{BASE}/share.jpg">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta property="og:image:alt" content="From bare land to mature sandalwood, with one team">
<meta name="twitter:card" content="summary_large_image">
<meta name="format-detection" content="telephone=no">
'''
    page = page.replace('<meta name="theme-color"', meta + '<meta name="theme-color"')
    ld = re.search(r'<script type="application/ld\+json">(.*?)</script>', page)[1]
    logo = next(f for f in files if f.startswith('assets/icon-192'))
    org = {k: v for k, v in json.loads(ld).items() if k != '@context'}
    org = {**org, '@id': f'{BASE}/#organization', 'url': f'{BASE}/', 'logo': f'{BASE}/{logo}'}
    site = {'@type': 'WebSite', '@id': f'{BASE}/#website', 'url': f'{BASE}/', 'name': 'Royal Indian Sandalwood', 'inLanguage': 'en-IN', 'publisher': {'@id': f'{BASE}/#organization'}}
    page = page.replace(ld, json.dumps({'@context': 'https://schema.org', '@graph': [org, site]}, ensure_ascii=False, separators=(',', ':')))
    if LIVE:
        page = page.replace('<meta name="robots" content="noindex">\n', '')
    if ENQUIRY_URL:
        page = page.replace('action="/contact/thank-you/"', f'action="{ENQUIRY_URL}"')
    if NEWSLETTER_URL:
        page = page.replace('action="/newsletter/subscribed/"', f'action="{NEWSLETTER_URL}"')
    return re.sub(r'\n\s*\n+', '\n', page)


def safety_headers(page):
    inline = re.findall(r'<script>(.*?)</script>', page, re.S)
    allowed = ' '.join(f"'sha256-{base64.b64encode(hashlib.sha256(i.encode()).digest()).decode()}'" for i in inline)
    hosts = ''.join(' ' + h for h in sorted({re.match(r'https://[^/]+', u)[0] for u in (ENQUIRY_URL, NEWSLETTER_URL) if u.startswith('https://')}))
    csp = (f"default-src 'self'; script-src 'self' {allowed}; style-src 'self' 'unsafe-inline'; img-src 'self' data:; "
           f"connect-src 'self'{hosts}; form-action 'self'{hosts}; base-uri 'self'; object-src 'none'; frame-ancestors 'none'; frame-src https://www.youtube-nocookie.com")
    heads = {'Content-Security-Policy': csp, 'X-Content-Type-Options': 'nosniff', 'Referrer-Policy': 'strict-origin-when-cross-origin',
             'Permissions-Policy': 'camera=(), microphone=(), geolocation=()', 'Strict-Transport-Security': 'max-age=31536000', 'Cross-Origin-Opener-Policy': 'same-origin'}
    return heads if LIVE else {**heads, 'X-Robots-Tag': 'noindex'}


def add_site_files(files, css_name, heads, pages=('/',)):
    def lost(h1, line, more):
        links = ''.join(f'<a class="link" href="{u}">{n}</a>' for n, u in more)
        return f'''<!doctype html>
<html lang="en-IN"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1"><title>{h1} | Royal Indian Sandalwood</title><meta name="robots" content="noindex"><link rel="stylesheet" href="/{css_name}"></head>
<body><main class="lost"><h1>{h1}</h1><p class="lead">{line}</p><p class="acts"><a class="btn" href="/">Go to the homepage</a>{links}</p></main></body></html>
'''.encode()
    # /410.html is for pages we take away on purpose: tell the web host to show it
    files['404.html'] = lost('We can’t find that page', 'It may have moved. Try one of these:', [('Services', '/services/'), ('Our Work', '/our-work/'), ('Learn', '/learn/'), ('Contact', '/contact/')])
    files['410.html'] = lost('This page is gone', 'We’ve removed it. If you were looking for sandalwood products, visit Sandaura.', [('Services', '/services/'), ('Visit Sandaura', 'https://sandaura.co.in/')])
    # security.txt (RFC 9116): who to tell about a security problem; renew before it expires
    expires = (datetime.date.today() + datetime.timedelta(days=365)).isoformat()
    files['.well-known/security.txt'] = (f'Contact: mailto:info@royalindiansandalwood.com\nExpires: {expires}T00:00:00.000Z\n'
                                         f'Preferred-Languages: en, kn, hi\nCanonical: {BASE}/.well-known/security.txt\n').encode()
    files['robots.txt'] = ('User-agent: *\nAllow: /\n' + (f'\nSitemap: {BASE}/sitemap.xml\n' if LIVE else '')).encode()
    if LIVE:  # a test copy is noindex, so it lists nothing; the sitemap and the noindex header flip together
        urls = ''.join(f'<url><loc>{BASE}{p}</loc></url>' for p in sorted(pages))
        files['sitemap.xml'] = f'<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">{urls}</urlset>\n'.encode()
    # .htaccess is for an Apache web host; _headers is for Cloudflare or Netlify
    rules = ''.join(f'Header always set {k} "{v}"\n' for k, v in heads.items())
    files['.htaccess'] = f'''ErrorDocument 404 /404.html
ErrorDocument 410 /410.html
Options -Indexes
<Files "_headers">
Require all denied
</Files>
AddType image/webp .webp
AddType font/woff2 .woff2
<IfModule mod_headers.c>
{rules}Header set Cache-Control "no-cache"
<FilesMatch "\\.(css|js|webp|png|woff2|mp4)$">
Header set Cache-Control "public, max-age=31536000, immutable"
</FilesMatch>
</IfModule>
<IfModule mod_deflate.c>
AddOutputFilterByType DEFLATE text/html text/css text/javascript application/javascript application/xml
</IfModule>
'''.encode()
    files['_headers'] = ('/*\n' + ''.join(f'  {k}: {v}\n' for k, v in heads.items()) + '\n/assets/*\n  Cache-Control: public, max-age=31536000, immutable\n').encode()


def check(page, files):
    r = Reader()
    r.feed(page)
    wrong = list(r.bad)
    wrong += [f'missing file: {f}' for f in r.files if f not in files]
    wrong += [f'id used twice: {i}' for i in set(r.ids) if r.ids.count(i) > 1]
    wrong += [f'link to nowhere on the page: #{h}' for h in r.hashes if h not in r.ids]
    wrong += [f'must not be published: "{w}"' for w in NEVER if w.lower() in page.lower()]
    todo = [] if ENQUIRY_URL else ['the enquiry form has nowhere to send answers (ENQUIRY_URL)']
    todo += [] if NEWSLETTER_URL else ['the newsletter form has nowhere to send emails (NEWSLETTER_URL)']
    unbuilt = sorted(r.links - {'/'} - FORM_PAGES)
    todo += [f'{len(unbuilt)} linked pages don’t exist yet: {", ".join(unbuilt)}'] if unbuilt else []
    return wrong, todo


def build(design):
    out = ROOT / ('production' if design == 'block-print' else f'production-{design}')
    files = {}
    page, css_name = add_assets((ROOT / design / 'index.html').read_text(encoding='utf-8'), files, design)
    page = add_meta(page, files)
    add_site_files(files, css_name, safety_headers(page))
    files['index.html'] = page.encode()
    wrong, todo = check(page, files)
    if LIVE:
        wrong += todo
    if wrong:
        sys.exit(f'{design} not built:\n- ' + '\n- '.join(wrong))
    save(out.name, files)
    print(f'{design}: {"LIVE" if LIVE else "TEST"} copy, {len(files)} files, {sum(map(len, files.values())) // 1024} KB; page {len(files["index.html"]) // 1024} KB')
    return todo


def site_styles(files):
    """One style file for every page, plus the part the homepage carries inside itself."""
    read = lambda n: squeeze_css((ROOT / n).read_text(encoding='utf-8'))
    shared = ''.join(map(read, ['shared/fonts/fonts.css', 'shared/base.css', 'block-print/ink.css', 'block-print/style.css', 'block-print/indic.css']))
    shared = drop_unused_fonts(shared)
    inner = ''.join(squeeze_css(f.read_text(encoding='utf-8')) for f in sorted((ROOT / 'block-print').glob('inner*.css')))
    fonts = {}
    for f in sorted(set(re.findall(r"url\('?([\w-]+\.woff2)'?\)", shared))):
        data = (ROOT / 'shared/fonts' / f).read_bytes()
        fonts[f] = f'{f[:-6]}.{fingerprint(data)}.woff2'
        files[f'assets/{fonts[f]}'] = data
        shared = re.sub(rf"url\('?{re.escape(f)}'?\)", f'url({fonts[f]})', shared)
    name = f'assets/site.{fingerprint((shared + inner).encode())}.css'
    files[name] = (shared + inner).encode()
    home = re.sub(r'url\(([\w.-]+\.woff2)\)', r'url(assets/\1)', shared + (squeeze_css(preloaders.css(PRELOADERS['block-print'])) if SITE_PRELOADER else ''))
    return name, home, fonts


def build_site():
    """Block Print: every page, every language."""
    import block_site as site
    langs = {c: n for c, n in site.LANGS.items() if not LIVE or c == 'en' or c in LANGS_CHECKED}
    files, missing, wrong, unbuilt, scripts = {}, set(), [], {}, set()
    css_name, home_css, fonts = site_styles(files)
    add = lambda n, data: files.__setitem__(n, data) or n
    js = (ROOT / 'shared/app.js').read_bytes()
    js_name = add(f'assets/site.{fingerprint(js)}.js', js)
    vg = (ROOT / 'shared/visual-guide.js').read_bytes()  # the visual-guide kit: only pages whose <main> has class hl-g load it
    vg_name = add(f'assets/visual-guide.{fingerprint(vg)}.js', vg)
    lu = (ROOT / 'shared/learn-ui.js').read_bytes()  # the second Learn kit (filters, tap-by-part, folding cards, video): only pages whose <main> has class hl-u
    lu_name = add(f'assets/learn-ui.{fingerprint(lu)}.js', lu)
    pl = preloaders.script(PRELOADERS['block-print']).encode() if SITE_PRELOADER else b''
    pl_name = add(f'assets/preloader.{fingerprint(pl)}.js', pl) if SITE_PRELOADER else ''
    pages = site.all_pages()
    built = {p['path'] for p in pages}
    if not LIVE:
        pages.append(site.BEING_BUILT)

    def picture(name):
        data = (ROOT / 'shared/img' / name).read_bytes()
        stem, ext = name.rsplit('.', 1)
        return add(f'assets/{stem}.{fingerprint(data)}.{ext}', data)

    logo = picture('icon-192.png')
    for p in pages:
        for code in langs:
            page, about = site.make(p, code, missing, langs)
            if code == 'hi':  # a sentence that ends on a link ends with the Hindi full stop
                page = re.sub(r'([\u0900-\u097F][^<>]*</a>)\.(?=\s|<|$)', '\\1\u0964', page)
            page = re.sub(r'<figure class="((?:dw|[a-z0-9]+-fig)\b)', r'<figure class="fig \1', page)  # shared figure style hook
            where = site.address(p['path'], code)
            up = '../' * where.strip('/').count('/') + ('../' if where != '/' else '')

            def link(m):
                path, tail = re.match(r'([^#?]*)(.*)', m[2]).groups()
                if m[1]:  # the language switch
                    target = path
                elif path in FORM_PAGES:
                    return m[0]
                elif path in built:
                    target = site.address(path, code)
                else:
                    unbuilt.setdefault(path, where)
                    target = site.address('/being-built/', code)
                # review copies open from a folder, so addresses lead to files; #home keeps the opening animation to the first look
                if LIVE:
                    return f'href="{target}{tail}"'
                return f'href="{up}{target.lstrip("/")}index.html{tail or ("#home" if target in ("/", "/kn/", "/hi/") else "")}"'

            if p['path'] == '/':
                page = page.replace('<!--styles-->', f'<style>{home_css.replace("url(assets/", f"url({up}assets/")}</style>')
                if SITE_PRELOADER:
                    page = preloaders.add_to_page(page, f'{up}{pl_name}', 'block-print', LIVE)
            else:
                page = page.replace('<!--styles-->', f'<link rel="stylesheet" href="{up}{css_name}">')
            page = page.replace('<!--about-->', f'<script type="application/ld+json">{about(logo)}</script>')
            page = page.replace('"../shared/app.js"', f'"{up}{js_name}"')
            if re.search(r'<main[^>]*class="[^"]*\bhl-g\b', page):
                page = page.replace(f'<script src="{up}{js_name}" defer></script>', f'<script src="{up}{js_name}" defer></script>\n<script src="{up}{vg_name}" defer></script>', 1)
            if re.search(r'<main[^>]*class="[^"]*\bhl-u\b', page):
                page = page.replace(f'<script src="{up}{js_name}" defer></script>', f'<script src="{up}{js_name}" defer></script>\n<script src="{up}{lu_name}" defer></script>', 1)
            page = re.sub(r'\.\./shared/fonts/([\w-]+\.woff2)', lambda m: f'{up}assets/{fonts[m[1]]}', page)
            page = re.sub(r'\.\./shared/img/([\w.-]+)', lambda m: up + picture(m[1]), page)
            page = re.sub(r'(?<![\w-])href="(lang:)?(/[^"]*)"', link, page)
            if LIVE and not p.get('quiet'):
                page = page.replace('<meta name="robots" content="noindex">\n', '')
            for url, stand_in in ((ENQUIRY_URL, '/contact/thank-you/'), (NEWSLETTER_URL, '/newsletter/subscribed/')):
                page = page.replace(f'action="{stand_in}"', f'action="{url}"') if url else page
            page = re.sub(r'\n\s*\n+', '\n', page)
            files[where.lstrip('/') + 'index.html'] = page.encode()
            scripts.update(re.findall(r'<script>(.*?)</script>', page, re.S))
    files['share.jpg'] = (ROOT / 'shared/img/share.jpg').read_bytes()
    for name in [n for n in files if n.endswith('.html')]:
        r = Reader()
        page = files[name].decode()
        r.feed(page)
        bad = list(r.bad) + [f'id used twice: {i}' for i in set(r.ids) if r.ids.count(i) > 1]
        bad += [f'link to nowhere on the page: #{h}' for h in r.hashes if h not in r.ids]
        bad += [f'must not be published: "{w}"' for w in NEVER if w.lower() in page.lower()]
        for f in r.files:
            f = posixpath.normpath(posixpath.join(posixpath.dirname(name), re.split('[?#]', f)[0]))
            bad += [] if f in files else [f'missing file: {f}']
        wrong += [f'{name}: {b}' for b in bad]
    addresses = [site.address(p['path'], c) for p in pages if not p.get('quiet') and p['path'] != '/being-built/' and p['path'] not in kit.STANDINS for c in langs]
    add_site_files(files, css_name, safety_headers(''.join(f'<script>{x}</script>' for x in sorted(scripts))), addresses)
    todo = [] if ENQUIRY_URL else ['the enquiry form has nowhere to send answers (ENQUIRY_URL)']
    todo += [] if NEWSLETTER_URL else ['the newsletter form has nowhere to send emails (NEWSLETTER_URL)']
    todo += [f'{len(unbuilt)} linked pages don’t exist yet: {", ".join(sorted(unbuilt))}'] if unbuilt else []
    blanks = sorted({m for n, d in files.items() if n.endswith('.html') for m in re.findall(r'<mark data-fill>RISPL to fill in: (.*?)</mark>', d.decode())})
    todo += [f'RISPL must fill in: {b}' for b in blanks]
    english = ''.join(d.decode() for n, d in files.items() if n.endswith('.html') and not n.startswith(('kn/', 'hi/')))
    todo += [f'needs proof before going live: "{w}", {why}' for w, why in HOLD_WORDS.items() if w in english]
    todo += [f'page held: {p}, until {why}' for p, why in HOLD_PAGES.items() if p in built]
    todo += [] if set(langs) == set(site.LANGS) else ['Kannada and Hindi stay off until a native reader has checked them (LANGS_CHECKED)']
    untranslated = [f'no {c} words for: {m}  ({path})' for c, path, m in sorted(missing)]
    if '--words' in sys.argv:
        print('\n'.join(untranslated))
    todo += [f'{len(untranslated)} lines have no Kannada or Hindi yet (see them with --words)'] if untranslated else []
    if LIVE:
        wrong += [t for t in todo if 'native reader' not in t]
    if wrong:
        sys.exit('block-print not built:\n- ' + '\n- '.join(wrong))
    save('production-live' if LIVE else 'production', files)
    print(f'block-print: {"LIVE" if LIVE else "TEST"} copy, {len(built)} pages in {len(langs)} languages, {len(files)} files, {sum(map(len, files.values())) // 1024} KB')
    return todo


def save(folder, files):
    out = ROOT / folder
    if LIVE and out.exists():  # a live build starts clean; the last one is moved aside, never deleted
        old = ROOT / '_old-live' / datetime.datetime.now().strftime('%Y%m%d-%H%M%S')
        old.parent.mkdir(exist_ok=True)
        out.rename(old)
    for name, data in files.items():
        p = out / name
        p.parent.mkdir(parents=True, exist_ok=True)
        p.write_bytes(data)
    old = [p.relative_to(out).as_posix() for p in out.rglob('*') if p.is_file() and p.relative_to(out).as_posix() not in files]
    if old:
        print(f'  {folder}: {len(old)} files left from earlier builds, not needed')


def main():
    chosen = [a for a in sys.argv[1:] if not a.startswith('--')] or list(PRELOADERS)
    if LIVE and len(chosen) != 1:
        sys.exit('Name the one design that goes live, for example: python build.py terracotta --live')
    for script in ('block_print.py', 'designs.py'):
        subprocess.run([sys.executable, str(HERE / script)], check=True, stdout=subprocess.DEVNULL)
    todo = [t for d in chosen for t in (build_site() if d == 'block-print' else build(d) * 0)]
    for t in todo if 'block-print' in chosen else []:
        print('before going live:', t)


if __name__ == '__main__':
    sys.stdout.reconfigure(encoding='utf-8')
    main()

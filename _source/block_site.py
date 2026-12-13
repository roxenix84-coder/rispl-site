"""Puts every Block Print page together: the same head, header, form and footer around each page's own middle part."""
import html, importlib, json, pathlib, re

import block_print as bp
import kit
import wording

HERE = pathlib.Path(__file__).parent
BASE = 'https://royalindiansandalwood.com'
LANGS = {'en': 'English', 'kn': 'ಕನ್ನಡ', 'hi': 'हिन्दी'}
HREFLANG = {'en': 'en-IN', 'kn': 'kn-IN', 'hi': 'hi-IN'}
PAGE_FILES = ['pages_services', 'pages_who', 'pages_work', 'pages_learn', 'pages_states', 'pages_guides', 'pages_about', 'pages_contact']  # each lists its pages in PAGES
WORDS = wording.load()

HEADER = bp.page[bp.page.index('<header'):bp.page.index('</header>') + len('</header>')]
HOME_MAIN = bp.page[bp.page.index('<main'):bp.page.index('</main>') + len('</main>')]
FOOTER = bp.foot[:bp.foot.index('</body>')]
ORG = json.loads(re.search(r'<script type="application/ld\+json">(.*?)</script>', bp.ld)[1])
HOME = {'path': '/', 'title': re.search('<title>(.*?)</title>', bp.head)[1],
        'desc': re.search('name="description" content="(.*?)"', bp.head)[1], 'main': HOME_MAIN, 'crumbs': []}

# only in review copies: where links to pages that aren't made yet go
BEING_BUILT = {'path': '/being-built/', 'name': 'We’re still building this page', 'title': 'We’re still building this page | RISPL', 'desc': 'We’re still building this page', 'crumbs': [],
               'main': '<main id="main" class="lost"><h1>We’re still building this page</h1><p class="acts"><a class="btn" href="/">Go to the homepage</a></p></main>'}


def all_pages():
    pages = [HOME]
    for name in PAGE_FILES:
        pages += importlib.import_module(name).PAGES
    return pages


def address(path, code):
    return path if code == 'en' else f'/{code}{path}'


def switch(path, now):
    items = ''.join(f'<li><a href="lang:{address(path, c)}" lang="{c}" data-lang{" aria-current=true" if c == now else ""}>{n}</a></li>' for c, n in LANGS.items())
    return f'<!--en--><ul class="langs" aria-label="Language">{items}</ul><!--/en-->'


def about_this_page(p, code, t, logo):
    """The notes search engines read."""
    here = BASE + address(p['path'], code)
    org = {**{k: v for k, v in ORG.items() if k != '@context'}, '@id': f'{BASE}/#organization', 'url': f'{BASE}/', 'logo': f'{BASE}/{logo}'}
    if p['path'] == '/':
        graph = [org, {'@type': 'WebSite', '@id': f'{BASE}/#website', 'url': here, 'name': 'Royal Indian Sandalwood', 'inLanguage': HREFLANG[code], 'publisher': {'@id': f'{BASE}/#organization'}}]
    else:
        trail = [('Home', '/')] + p['crumbs'] + [(p['name'], p['path'])]
        graph = [{'@type': 'BreadcrumbList', 'itemListElement': [{'@type': 'ListItem', 'position': i + 1, 'name': t(n), 'item': BASE + address(u, code)} for i, (n, u) in enumerate(trail)]}]
        if p['path'].startswith(('/learn/guides/', '/learn/articles/')) or p['path'] in ('/learn/sandalwood-price/', '/learn/is-sandalwood-farming-worth-it/', '/sandalwood-farming/karnataka/', '/learn/glossary/', '/learn/research/'):  # dates for search engines and AI answers; keep in step with the page
            graph.append({'@type': 'Article', 'headline': t(p.get('headline', p['name'])), 'image': f'{BASE}/share.jpg', 'mainEntityOfPage': here, 'datePublished': p.get('published', '2026-12-11'), 'description': t(p['desc']), 'url': here, 'inLanguage': HREFLANG[code],
                          'dateModified': p.get('modified', '2026-12-12'), 'author': {'@id': f'{BASE}/#organization'}, 'publisher': {'@id': f'{BASE}/#organization'}})
            graph.append(org)  # the Article names the organisation, so define it here too: crawlers read each page alone
        if p.get('service'):
            graph.append({'@type': 'Service', 'name': t(p['name']), 'description': t(p['desc']), 'url': here, 'areaServed': 'IN',
                          'provider': {'@type': 'Organization', '@id': f'{BASE}/#organization', 'name': 'Royal Indian Sandalwood', 'url': f'{BASE}/'}})
    return json.dumps({'@context': 'https://schema.org', '@graph': graph}, ensure_ascii=False, separators=(',', ':')).replace('<', '\\u003c')


def make(p, code, missing, langs=LANGS):
    """One finished page in one language, still with working-folder addresses. build.py turns those into real ones."""
    words = WORDS.get(code, {})
    page_missing = set()

    def t(text):
        if not words:
            return html.unescape(text)
        out = html.unescape(wording.translate(html.escape(html.unescape(text), quote=False), words, page_missing))
        return out

    attr = lambda text: html.escape(t(text), quote=True)
    here = BASE + address(p['path'], code)
    canon = BASE + address(kit.STANDINS.get(p['path'], p['path']), code)
    alts = ''.join(f'<link rel="alternate" hreflang="{HREFLANG[c]}" href="{BASE}{address(p["path"], c)}">\n' for c in langs) + f'<link rel="alternate" hreflang="x-default" href="{BASE}{p["path"]}">\n' if len(langs) > 1 else ''
    header = HEADER.replace(f'<a href="{p["path"]}">', f'<a href="{p["path"]}" aria-current="page">')
    if '<section class="talk"' not in p['main']:  # small pages have no form of their own
        header = header.replace('href="#talk"', 'href="/contact/"')
    body = header.replace('<button class="menu-btn"', (switch(p['path'], code) if len(langs) > 1 else '') + '\n  <button class="menu-btn"', 1) + '\n' + p['main'] + '\n' + FOOTER
    if words:
        body = wording.translate('<a class="skip" href="#main">Skip to main content</a>\n' + body, words, page_missing)
    else:
        body = '<a class="skip" href="#main">Skip to main content</a>\n' + body
    body = body.replace('<!--en-->', '').replace('<!--/en-->', '')
    for m in re.findall(r"say\('((?:[^'\\]|\\.)*)'\)", (HERE / '../shared/app.js').read_text(encoding='utf-8')):
        if words and m not in words:
            page_missing.add(m)
    said = {m: words[m] for m in re.findall(r"say\('((?:[^'\\]|\\.)*)'\)", (HERE / '../shared/app.js').read_text(encoding='utf-8')) if m in words}
    say = f'<script type="application/json" id="words">{json.dumps(said, ensure_ascii=False)}</script>\n' if said else ''
    title, desc = attr(p['title']), attr(p['desc'])
    missing.update((code, p['path'], m) for m in page_missing)
    fonts = ['saudagar', 'anek-latin-400-700-latin'] if code == 'en' else ['anek-latin-400-700-latin', 'anek-kannada' if code == 'kn' else 'anek-devanagari']
    preload = ''.join(f'<link rel="preload" as="font" type="font/woff2" href="../shared/fonts/{f}.woff2" crossorigin>\n' for f in fonts)
    page = f'''<!doctype html>
<html lang="{HREFLANG[code]}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title}</title>
<meta name="description" content="{desc}">
<meta name="robots" content="noindex">
<link rel="canonical" href="{canon}">
{"" if p["path"] in kit.STANDINS else alts}<meta property="og:type" content="{'article' if p['path'].startswith(('/learn/guides/', '/learn/articles/', '/learn/sandalwood-price/', '/learn/is-sandalwood-farming-worth-it/')) else 'website'}">
<meta property="og:site_name" content="Royal Indian Sandalwood">
<meta property="og:locale" content="{HREFLANG[code].replace('-', '_')}">
<meta property="og:title" content="{title}">
<meta property="og:description" content="{desc}">
<meta property="og:url" content="{here}">
<meta property="og:image" content="{BASE}/share.jpg">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta property="og:image:alt" content="{attr(p.get('image_alt', 'From bare land to mature sandalwood, with one team'))}">
<meta name="twitter:card" content="summary_large_image">
<meta name="format-detection" content="telephone=no">
<meta name="theme-color" content="#f6e6db">
<link rel="icon" href="../shared/img/icon-192.png" type="image/png">
<link rel="apple-touch-icon" href="../shared/img/icon-180.png">
{preload}<!--styles-->
<script>document.documentElement.classList.add('js')</script>
<script src="../shared/app.js" defer></script>
<!--about-->
</head>
<body{'' if p['path'] == '/' else ' class="inner"'}>
{body}{say}</body>
</html>
'''
    return page, lambda logo: about_this_page(p, code, t, logo)

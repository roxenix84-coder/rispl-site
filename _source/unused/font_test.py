"""Builds ../font-test/: the Block Print homepage in three languages and three font pairs. Run: python font_test.py"""
import json, pathlib, re, html
import block_print as bp
HERE = pathlib.Path(__file__).parent
OUT = HERE / '../font-test'
LANGS = {'en': 'English', 'kn': 'ಕನ್ನಡ', 'hi': 'हिन्दी'}


def load_words():
    table = {'en': {}, 'kn': {}, 'hi': {}}
    for line in (HERE / 'words.txt').read_text(encoding='utf-8').splitlines():
        if not line.strip() or line.startswith('#'):
            continue
        en, kn, hi = (x.strip() for x in line.removeprefix('! ').split('¦'))
        table['kn'][en], table['hi'][en] = kn, hi
    return table


STAYS_ENGLISH = re.compile(r'^[\d\W]*$|@|^sandalwood\.com|^RISPL|^Royal Indian Sandalwood Private|^Registered office|^(CIN|GST) |^©|^Your one-stop shop|^7/1 MSRIT|^next to City|^Bengaluru, Karnataka|^info@|^width=|^noindex|^\+91')
PUT_IN = ('alt', 'aria-label', 'data-miss')


def translate(page, words, missing):
    def one(text):
        key = re.sub(r'\s+', ' ', html.unescape(text).replace('\xa0', ' ')).strip()
        if not key or not words:
            return text
        if key in words:
            lead, tail = re.match(r'^\s*', text)[0], re.search(r'\s*$', text)[0]
            return lead + html.escape(words[key], quote=False) + tail
        if not STAYS_ENGLISH.search(key):
            missing.add(key)
        return text
    out, quiet = [], False
    for part in re.split(r'(<[^>]+>)', page):
        if part.startswith('<'):
            if re.match(r'<(script|style)\b', part):
                quiet = True
            elif re.match(r'</(script|style)', part):
                quiet = False
            else:
                part = re.sub(rf'\b({"|".join(PUT_IN)})="([^"]+)"', lambda m: f'{m[1]}="{one(m[2])}"', part)
                if 'name="description"' in part:
                    part = re.sub(r'content="([^"]+)"', lambda m: f'content="{one(m[1])}"', part)
            out.append(part)
        else:
            out.append(part if quiet else one(part))
    return ''.join(out)


def switch(now):
    items = ''.join(f'<li><a href="{c}.html" lang="{c}" data-lang{" aria-current=true" if c == now else ""}>{n}</a></li>' for c, n in LANGS.items())
    return f'<ul class="langs" aria-label="Language">{items}</ul>'


def make(code, words):
    missing = set()
    page = translate(bp.page, words[code], missing)
    page = re.sub(r'<html[^>]*>', f'<html lang="{code}">', page, count=1)
    page = re.sub(r'<link rel="preload"[^>]*>\n', '', page)
    page = page.replace('<link rel="stylesheet" href="ink.css">\n<link rel="stylesheet" href="style.css">', '<link rel="stylesheet" href="../block-print/ink.css">\n<link rel="stylesheet" href="../block-print/style.css">\n<link rel="stylesheet" href="fonts/fonts.css">\n<link rel="stylesheet" href="pairs.css">')
    page = page.replace("classList.add('js')</script>", "classList.add('js');document.documentElement.dataset.fonts=(location.search.match(/[?&]pair=([abc])/)||[,'a'])[1]</script>")
    page = page.replace('<button class="menu-btn"', switch(code) + '\n  <button class="menu-btn"', 1)
    page = page.replace('<section class="ppl">', '<section class="ppl" id="people">').replace('<section class="plans">', '<section class="plans" id="plans">').replace('<section class="rev">', '<section class="rev" id="reviews">')
    data = json.dumps(words[code], ensure_ascii=False).replace('<', '\\u003c')
    page = page.replace('</body>', f'<script type="application/json" id="words">{data}</script>\n<script src="test.js"></script>\n</body>')
    (OUT / f'{code}.html').write_text(page, encoding='utf-8', newline='\n')
    return missing


if __name__ == '__main__':
    words = load_words()
    for code in LANGS:
        for m in sorted(make(code, words)):
            print(code, 'not translated:', m)
    print('done:', len(words['kn']), 'lines')

"""Turns an English page into Kannada or Hindi, using words*.txt."""
import html, pathlib, re

HERE = pathlib.Path(__file__).parent
PUT_IN = ('alt', 'aria-label', 'data-miss')
# registered details, phone numbers, Google reviewers' own words, Sandaura's fixed tagline
STAYS_ENGLISH = re.compile(r'^[\d\W]*$|@|^sandalwood\.com|^RISPL$|^Royal Indian Sandalwood Private|^Registered office|^(CIN|GST) |^©|^Your one-stop shop|^7/1 MSRIT|^next to City|^Bengaluru, Karnataka|^info@|^\+91')


def load():
    table = {'kn': {}, 'hi': {}}
    for file in sorted(HERE.glob('words*.txt')):
        for line in file.read_text(encoding='utf-8').splitlines():
            if not line.strip() or line.startswith('#'):
                continue
            parts = [x.strip() for x in line.removeprefix('! ').split('¦')]
            if len(parts) != 3:
                raise ValueError(f'{file.name}: needs English ¦ Kannada ¦ Hindi: {line}')
            table['kn'][parts[0]], table['hi'][parts[0]] = parts[1], parts[2]
    return table


def key_of(text):
    return re.sub(r'\s+', ' ', html.unescape(text).replace('\xa0', ' ')).strip()


def translate(page, words, missing):
    """Anything between <!--en--> and <!--/en--> stays as it is."""
    def one(text):
        key = key_of(text)
        if not key:
            return text
        if key in words:
            lead, tail = re.match(r'^\s*', text)[0], re.search(r'\s*$', text)[0]
            return lead + html.escape(words[key], quote=False) + tail
        if not STAYS_ENGLISH.search(key):
            missing.add(key)
        return text

    out, quiet = [], False
    for part in re.split(r'(<!--.*?-->|<[^>]+>)', page):
        if part == '<!--en-->' or re.match(r'<(script|style)\b', part):
            quiet = True
        elif part == '<!--/en-->' or re.match(r'</(script|style)', part):
            quiet = False
        elif quiet:
            pass
        elif part.startswith('<'):
            part = re.sub(rf'\b({"|".join(PUT_IN)})="([^"]+)"', lambda m: f'{m[1]}="{one(m[2])}"', part)
        else:
            part = one(part)
        out.append(part)
    return ''.join(out)

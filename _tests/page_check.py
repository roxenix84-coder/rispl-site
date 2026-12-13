"""Checklist for one Learn page in all three languages. Run: python _tests/page_check.py learn/guides/<slug>
Checks title and description length, one h1, headings in order, lang, canonical and hreflang, Article data,
noindex while on test, numbers the same in every language, words the brief bans, and links to the page."""
import html, json, pathlib, re, sys

R = pathlib.Path(__file__).parent.parent / 'production'
BANNED = ['multibagger', 'multi-bagger', 'guaranteed return', 'assured return', 'you will earn', 'you’ll earn', 'investment opportunity']


def text(s):
    s = re.sub(r'<(script|style)\b.*?</\1>', ' ', s, flags=re.S)
    return html.unescape(re.sub(r'<[^>]+>', ' ', s))


def main(path):
    out, bad = [], 0
    nums = {}
    for code in ('', 'kn/', 'hi/'):
        f = R / code / path / 'index.html'
        s = f.read_text(encoding='utf-8')
        main_html = s[s.index('<main'):s.index('</main>')]
        title = html.unescape(re.search(r'<title>(.*?)</title>', s)[1])
        desc = html.unescape(re.search(r'<meta name="description" content="([^"]*)"', s)[1])
        h = [int(x) for x in re.findall(r'<h([1-6])', main_html)]
        jumps = [b for a, b in zip(h, h[1:]) if b > a + 1]
        ld = json.loads(re.search(r'<script type="application/ld\+json">(.*?)</script>', s, re.S)[1])
        types = [g['@type'] for g in ld['@graph']]
        checks = {
            'title 30-70 characters': 30 <= len(title) <= 70,
            'description 70-170 characters': 70 <= len(desc) <= 170,
            'one h1': h.count(1) == 1,
            'headings in order': not jumps,
            'html lang set': bool(re.search(r'<html lang="(en|kn|hi)-IN"', s)),
            'canonical': 'rel="canonical"' in s,
            'hreflang x3 + x-default': s.count('hreflang=') >= 4,
            'Article + BreadcrumbList data': {'Article', 'BreadcrumbList'} <= set(types),
            'noindex on test copy': 'name="robots" content="noindex"' in s,
            'no banned words': not any(w in text(main_html).lower() for w in BANNED),
        }
        for k, ok in checks.items():
            bad += not ok
            out.append(f'{"ok  " if ok else "FAIL"} [{code or "en/"}] {k}' + ('' if ok else f'  ({title if "title" in k else desc if "desc" in k else jumps if "order" in k else types if "Article" in k else ""})'))
        nums[code] = sorted(re.findall(r'\d+(?:,\d{2,3})*(?:\.\d+)?', text(main_html).replace('₹', '')))
    for code in ('kn/', 'hi/'):
        a, b = nums[''], nums[code]
        miss = sorted(set(a) - set(b))
        ok = not miss
        bad += not ok
        out.append(f'{"ok  " if ok else "FAIL"} [{code}] every number in the English is also here' + ('' if ok else f'  missing: {miss}'))
    inbound = [p.parent.relative_to(R).as_posix() for p in R.rglob('index.html') if not p.parent.relative_to(R).as_posix().startswith(('kn', 'hi', 'site-map'))
               and p.parent.relative_to(R).as_posix() != path and f'{path}/index.html' in p.read_text(encoding='utf-8')]
    ok = len(inbound) >= 2
    bad += not ok
    out.append(f'{"ok  " if ok else "FAIL"} linked from {len(inbound)} English pages: {", ".join(inbound)}')
    out.append(f'{bad} problems')
    return out


if __name__ == '__main__':
    lines = main(sys.argv[1].strip('/'))
    print('\n'.join(lines))
    log = pathlib.Path(__file__).parent / 'logs' / f'page-{sys.argv[1].strip("/").split("/")[-1]}.txt'
    log.parent.mkdir(exist_ok=True)
    log.write_text('\n'.join(lines) + '\n', encoding='utf-8')

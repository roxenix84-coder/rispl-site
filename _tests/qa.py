"""Checks every built page, writes a dated log to _tests/logs/. Run: python _tests/qa.py
- all languages: axe (WCAG 2.2 A/AA + best practice) at 390 and 1440 px; sideways scroll at 320, 390, 768, 1024, 1440, 1920
- English only: keyboard walk (focus visible and on screen), JavaScript off, motion off
"""
import datetime, pathlib
from playwright.sync_api import sync_playwright

HERE = pathlib.Path(__file__).parent
R = HERE.parent / 'production'
AXE = (HERE / 'axe.min.js').read_text(encoding='utf-8')
RUN = "axe.run({runOnly:['wcag2a','wcag2aa','wcag21a','wcag21aa','wcag22aa','best-practice']}).then(r=>r.violations.map(v=>[v.id,v.impact,v.nodes.length,v.nodes[0].html.slice(0,100)]))"
FOCUS = """()=>{const e=document.activeElement;if(!e||e===document.body)return null;const r=e.getBoundingClientRect(),s=getComputedStyle(e);
return [e.tagName,(s.outlineStyle!='none'&&parseFloat(s.outlineWidth)>=2)||s.boxShadow!='none',r.width>0&&r.bottom>0&&r.top<innerHeight]}"""
HIDDEN = """()=>[...document.querySelectorAll('main h1,main h2,main p,main li,main img')].filter(e=>{if(e.closest('.vh,[hidden],details:not([open]),noscript'))return false;let x=e,o=1;while(x&&x.tagName!='HTML'){o*=+getComputedStyle(x).opacity;x=x.parentElement}return o<.1&&e.getBoundingClientRect().width}).length"""


def main():
    pages = sorted(R.rglob('index.html'))
    stamp = datetime.datetime.now().strftime('%Y-%m-%d %H:%M')
    out, problems = [f'QA run {stamp}, {len(pages)} pages'], 0
    with sync_playwright() as p:
        b = p.chromium.launch(channel='chrome')
        g = b.new_page(reduced_motion='reduce')
        for f in pages:
            n = f.parent.relative_to(R).as_posix()
            for w in (320, 390, 768, 1024, 1440, 1920):
                g.set_viewport_size({'width': w, 'height': 900})
                g.goto(f.as_uri())
                g.wait_for_timeout(80)
                if g.evaluate('document.documentElement.scrollWidth>innerWidth+1'):
                    out.append(f'SIDEWAYS {n} {w}'); problems += 1
                if w in (390, 1440):
                    g.evaluate(AXE)
                    for v in g.evaluate(RUN):
                        out.append(f'AXE {n} {w} {v}'); problems += 1
        g.close()
        g = b.new_page(viewport={'width': 1280, 'height': 800}, reduced_motion='reduce')
        en = [f for f in pages if f.relative_to(R).parts[0] not in ('kn', 'hi')]
        for f in en:
            n = f.parent.relative_to(R).as_posix()
            g.goto(f.as_uri())
            bad, count = 0, 0
            for _ in range(150):
                g.keyboard.press('Tab')
                s = g.evaluate(FOCUS)
                if not s:
                    break
                count += 1
                bad += not (s[1] and s[2])
            hid = g.evaluate(HIDDEN)
            if bad or hid or count < 5:
                out.append(f'KEYBOARD {n} stops={count} unclear={bad} hidden={hid}'); problems += 1
        g.close()
        c = b.new_context(viewport={'width': 390, 'height': 844}, java_script_enabled=False)
        g = c.new_page()
        for f in en:
            g.goto(f.as_uri())
            if g.evaluate(HIDDEN):
                out.append(f'NO-JS hidden content {f.parent.relative_to(R).as_posix()}'); problems += 1
        b.close()
    out.append(f'Done: {problems} problems')
    (HERE / 'logs').mkdir(exist_ok=True)
    log = HERE / 'logs' / f'qa-{stamp[:10]}.txt'
    log.write_text('\n'.join(out) + '\n', encoding='utf-8')
    print('\n'.join(out[-40:]))
    print('log:', log)


if __name__ == '__main__':
    main()

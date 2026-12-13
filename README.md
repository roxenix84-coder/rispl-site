# v14

A copy of v13 (locked). Legal and compliance round, from the research in `../research-compliance/`.

- **Rewritten:** privacy notice, terms of use and accessibility statement (`_source/legal_text.py`); enquiry and newsletter notices; every sandalwood price now shows its source and date and is marked "not a forecast".
- **Added:** `/.well-known/security.txt` and one more security header.
- **Blanks RISPL must fill** are highlighted in yellow on the pages. The build lists them, and `--live` refuses until they're filled.
- **For the lawyer:** `../research-compliance/drafts/10-for-the-lawyer.md`. Other drafts sit beside it: investment wording options, data map, consent forms, incident plan, security set-up.
- Privacy, terms and the accessibility details stay in English until the lawyer has read them; then they get Kannada and Hindi.
- Kannada and Hindi copy: edit in `../copy-native/` and run `merge.py write`. It now writes to v14.

---
v13 notes follow.

# v13

A copy of v12 (locked). **Every page of the Block Print site is built, in English, Kannada and Hindi.** Open `production/index.html`; the language links are in the header.

- 69 pages in each language, counting small ones such as thank-you and newsletter.
- Kannada and Hindi are rewritten the way a native speaker would say them, not translated, then red-teamed twice. They still need a native reader before launch.
- Change Kannada or Hindi copy: edit the line in `../copy-native/` (a new `fix-kn-r9.txt` or `fix-hi-r9.txt` overrides what's there), then run `python ../copy-native/merge.py write` and `python _source/build.py block-print`. Don't edit `_source/words.txt` by hand.
- Privacy and Terms bodies stay in English until the lawyer has read them.

---
v12 notes follow.

# v12

A copy of v11 (locked). The service pages now lead on in order: Land Check, Planting, Care, Maturity, Training, Expert Advice.

---
v11 notes follow.

# v11

A copy of v10 (locked). Direction chosen: **Block Print, with Saudagar and Anek.** Its pages are built one at a time, each in English, Kannada and Hindi. The other three designs stay as homepages.

| Open this | Opening animation |
|---|---|
| `production/index.html` (Block Print site) | Sandalwood paste |
| `production-terracotta/index.html` | First light |
| `production-bare-land/index.html` | Kolam |
| `production-treetops/index.html` | From the air |

- In these review copies the animation plays every time. Live, it plays once per visitor.
- **Built:** Home, Services, and the six service pages. Links to pages not made yet lead to a "still building" page.
- Page words and layout: `_source/pages_*.py`. Shared head, header, footer: `_source/block_site.py`. Looks: `block-print/inner.css`.
- Kannada and Hindi: `_source/words*.txt`, a machine draft. List lines still missing: `python _source/build.py block-print --words`.
- Going live: `python _source/build.py block-print --live`. It refuses until the forms work and every linked page exists. Kannada and Hindi stay off until added to `LANGS_CHECKED`.
- The training fee is left off the Training page: it is still For review.

---
v10 notes follow.

# v10

A copy of v9 (locked). All four homepages now share the new page order, menu and copy.

| Open this | Opening animation |
|---|---|
| `production/index.html` (Block Print) | Sandalwood paste |
| `production-terracotta/index.html` | First light |
| `production-bare-land/index.html` | Kolam |
| `production-treetops/index.html` | From the air |

- The copy lives in one place, `_source/block_print.py`. `_source/designs.py` puts it into the other three designs.
- Rebuild all four: `python _source/build.py`. Change an animation: `PRELOADERS` near the top of that file.
- Play the animation again: add `?preloader` to the address.

**Fonts, side by side:** open `font-test/index.html` (3 pairs, English, Kannada, Hindi, phone or laptop). Words: `_source/words.txt`, a machine draft. Rebuild: `python _source/font_test.py`.

---
v9 notes follow.

# v9

A copy of v8 (locked). The ten preloaders are now finished code, and the homepage plays one.

- **See all ten:** open `preloaders/index.html` in Chrome.
- **Choose one:** change `PRELOADER = 'paste'` near the top of `_source/build.py`, then run `python _source/build.py`. `''` turns it off.
- **Play it again:** add `?preloader` to the homepage address. Otherwise it plays once per visitor.
- It never plays for people who turned motion off, save data, have a slow connection, or follow a link to part of a page. If anything fails, the page simply shows.
- Working files: `preloaders/scenes/` (the ten pictures), `engine.js` (player), `preloader.css`. `dist/` and `pages/` are made by the build; don't edit them.
- The words for sandalwood in idea 9 need a native reader's check in each language.

---
v7 notes follow.

# Homepages v7

v1 to v6 are untouched.

| Folder | What it is |
|---|---|
| `production/` | **Open this one.** `production/index.html` is the finished page, with only the files it needs |
| `preview/` | Pictures of the whole page, phone and desktop |
| `block-print/`, `shared/`, `_source/` | The working files the page is made from |

To change the page: edit the working files, then run `python _source/build.py`.

To go live: fill in the four lines at the top of `_source/build.py`, then run `python _source/build.py --live`. It refuses to build until the forms have somewhere to send their answers and every linked page exists.

Not real yet: the two forms don't send, and the other pages don't exist.

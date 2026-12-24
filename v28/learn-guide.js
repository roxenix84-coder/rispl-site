/* Visual guides: the interactive parts of a Learn guide. Pattern: v3/learn-build/VISUAL-PATTERN.md.
   Rules: no words are made here (every label is in the page's HTML, so it is translated with it); nothing loops;
   with no script the page is the composed static form; under reduced motion changes are instant (CSS) and counts do not run. */
(() => {
  'use strict';
  const calm = matchMedia('(prefers-reduced-motion: reduce)').matches;
  const $ = (s, e = document) => e.querySelector(s);
  const $$ = (s, e = document) => [...e.querySelectorAll(s)];
  const make = (tag, cls) => { const n = document.createElement(tag); if (cls) n.className = cls; return n; };
  const wrapInButton = (host, cls) => {
    const b = make('button', cls);
    b.type = 'button';
    b.append(...host.childNodes);
    host.append(b);
    return b;
  };

  /* Section index: the link for the section you are in is marked, and the bar sits below the site header while the header shows (the header slides away going down, back going up) */
  function sectionIndex() {
    const nav = $('.hl-index');
    if (!nav) return;
    const header = $('[data-header]');
    const place = () => {
      const shown = header && (!header.classList.contains('is-hidden') || header.classList.contains('is-open') || header.matches(':focus-within'));
      nav.style.setProperty('--vg-top', `${shown ? header.offsetHeight : 0}px`);
    };
    if (header) {
      new MutationObserver(place).observe(header, { attributes: true, attributeFilter: ['class'] });
      header.addEventListener('focusin', place);
      header.addEventListener('focusout', () => requestAnimationFrame(place));
      addEventListener('resize', place);
      place();
    }
    const links = $$('a', nav);
    const targets = links.map((a) => document.getElementById(a.hash.slice(1)));
    let busy = false;
    const mark = () => {
      busy = false;
      let now = -1;
      targets.forEach((t, i) => { if (t && t.getBoundingClientRect().top < innerHeight * 0.4) now = i; });
      links.forEach((a, i) => (i === now ? a.setAttribute('aria-current', 'location') : a.removeAttribute('aria-current')));
      const a = links[now];
      if (a && nav.scrollWidth > nav.clientWidth) nav.scrollLeft = a.offsetLeft - nav.clientWidth / 2 + a.offsetWidth / 2;
    };
    addEventListener('scroll', () => { if (!busy) { busy = true; requestAnimationFrame(mark); } }, { passive: true });
    mark();
  }

  /* Key numbers count up once when they come into view; the words are the real text at rest */
  function countUp() {
    if (calm || !('IntersectionObserver' in window)) return;
    const DURATION = 700;
    const io = new IntersectionObserver((list) => list.forEach(({ isIntersecting, target }) => {
      if (!isIntersecting) return;
      io.unobserve(target);
      const full = target.textContent;
      const t0 = performance.now();
      const step = (now) => {
        const k = Math.min(1, (now - t0) / DURATION);
        const ease = 1 - Math.pow(1 - k, 3);
        target.textContent = k < 1 ? full.replace(/\d+/g, (n) => Math.round(Number(n) * ease)) : full;
        if (k < 1) requestAnimationFrame(step);
      };
      requestAnimationFrame(step);
    }), { threshold: 0.8 });
    $$('[data-count]').forEach((el) => io.observe(el));
  }

  /* Copy the answer / share it on WhatsApp (the reader sends it; nothing is sent from here) */
  function share() {
    const box = $('[data-share]');
    if (!box) return;
    box.hidden = false;
    const lead = $('.gd-top .lead, .st-top .lead');
    const text = `${lead ? lead.textContent.trim() : document.title}\n${location.href.split('#')[0]}`;
    $('[data-wa]', box).href = `https://wa.me/?text=${encodeURIComponent(text)}`;
    const toast = $('[data-toast]', box);
    let timer = 0;
    $('[data-copy]', box).addEventListener('click', async () => {
      let copied = true;
      try { await navigator.clipboard.writeText(text); } catch (e) {
        const ta = make('textarea');
        ta.value = text; ta.style.cssText = 'position:fixed;opacity:0';
        document.body.append(ta); ta.select(); copied = document.execCommand('copy'); ta.remove();
      }
      if (!copied) return; /* nothing was copied, so nothing is claimed */
      toast.classList.add('is-on');
      clearTimeout(timer);
      timer = setTimeout(() => toast.classList.remove('is-on'), 1800);
    });
  }

  /* Year slider: pick an age, see the readings from that age and the table's note for it */
  function yearSlider() {
    $$('[data-years]').forEach((fig) => {
      const ui = $('[data-years-ui]', fig);
      const input = $('input', fig);
      const out = $('output', fig);
      const view = $('.hl-view', fig);
      const nodata = $('.hl-nodata', fig);
      const stages = $$('.hl-st', fig);
      const rows = $$('tr[data-from]');
      const max = Number(input.max);
      ui.hidden = false;
      view.hidden = false;
      const note = (row) => {
        const p = make('p', 'hl-rown');
        const head = row.cells[0].cloneNode(true);
        $$('.hl-span', head).forEach((x) => x.remove());
        const b = make('b');
        b.append(...head.childNodes);
        const src = make('small');
        src.append(...row.cells[2].cloneNode(true).childNodes);
        p.append(b, ' ', ...row.cells[1].cloneNode(true).childNodes, ' ', src);
        return p;
      };
      const update = () => {
        const age = Number(input.value);
        out.textContent = age;
        input.parentElement.style.setProperty('--f', String(age / max));
        const hit = stages.filter((s) => Number(s.dataset.age) === age);
        const row = rows.find((r) => age >= Number(r.dataset.from) && age <= Number(r.dataset.to));
        rows.forEach((r) => r.classList.toggle('is-on', r === row));
        const body = make('div', 'hl-vbody');
        if (hit.length) {
          const list = make('ol', 'hl-vlist');
          hit.forEach((s) => { const c = s.cloneNode(true); c.removeAttribute('data-see'); c.classList.add('hl-clone'); list.append(c); });
          body.append(list);
        } else {
          const n = nodata.cloneNode(true);
          n.hidden = false;
          body.append(n);
        }
        if (row) body.append(note(row));
        view.replaceChildren(body);
      };
      input.addEventListener('input', update);
      update();
    });
  }

  /* Chart: tap a bar to see how strong the claim is */
  function barDetails() {
    $$('[data-pops]').forEach((fig) => {
      fig.classList.add('vg-on');
      $$('[data-pops-hint]', fig).forEach((h) => { h.hidden = false; });
      const items = $$('li[data-pop]', fig);
      items.forEach((li) => {
        const pop = document.getElementById(li.dataset.pop);
        const btn = make('button', 'hl-rbtn');
        btn.type = 'button';
        btn.setAttribute('aria-expanded', 'false');
        btn.setAttribute('aria-controls', pop.id);
        li.prepend(btn);
        btn.append($('.hl-row', li));
        btn.addEventListener('click', () => {
          const open = btn.getAttribute('aria-expanded') !== 'true';
          items.forEach((o) => {
            const b = $('.hl-rbtn', o);
            const on = o === li && open;
            b.setAttribute('aria-expanded', String(on));
            document.getElementById(o.dataset.pop).classList.toggle('is-open', on);
            o.classList.toggle('is-open', on);
          });
        });
      });
    });
  }

  /* Step-through: any figure with data-steps (previous / next, or tap a step). Band taps only where the figure has bands (the core sample). */
  function stepThrough() {
    $$('[data-steps]').forEach((fig) => {
      const steps = $$('.hl-flow li', fig);
      const ctl = $('.hl-ctl', fig);
      const prev = $('[data-prev]', fig);
      const next = $('[data-next]', fig);
      const count = $('.hl-count', fig);
      let now = 0;
      const go = (k) => {
        now = Math.max(0, Math.min(steps.length - 1, k));
        fig.dataset.step = String(now + 1);
        steps.forEach((li, j) => {
          if (j === now) li.setAttribute('aria-current', 'step'); else li.removeAttribute('aria-current');
          li.classList.toggle('is-done', j < now);
        });
        count.textContent = `${now + 1} / ${steps.length}`;
        prev.setAttribute('aria-disabled', String(now === 0));
        next.setAttribute('aria-disabled', String(now === steps.length - 1));
      };
      ctl.hidden = false;
      steps.forEach((li, k) => wrapInButton(li, 'hl-sbtn').addEventListener('click', () => go(k)));
      prev.addEventListener('click', () => go(now - 1));
      next.addEventListener('click', () => go(now + 1));
      go(0);

      const keys = $$('[data-band-key]', fig);
      if (!keys.length) return;
      const pick = (band) => {
        fig.dataset.band = band;
        keys.forEach((k) => k.firstElementChild.setAttribute('aria-pressed', String(k.dataset.bandKey === band)));
      };
      keys.forEach((k) => {
        const b = wrapInButton(k, 'hl-kbtn');
        b.setAttribute('aria-pressed', 'false');
        b.addEventListener('click', () => pick(k.dataset.bandKey));
      });
      $$('.hl-bd', fig).forEach((r) => r.addEventListener('click', () => pick(r.dataset.band)));
      pick('heart');
    });
  }

  /* Switcher: a group of buttons shows one panel and hides the others (data-tabs on the figure; buttons data-tab="panel id") */
  function switcher() {
    $$('[data-tabs]').forEach((fig) => {
      const bar = $('.hl-tabs', fig);
      const btns = $$('button', bar);
      const panels = btns.map((b) => document.getElementById(b.dataset.tab));
      const show = (k) => {
        btns.forEach((b, i) => b.setAttribute('aria-pressed', String(i === k)));
        panels.forEach((pn, i) => pn.classList.toggle('is-off', i !== k));
        fig.dataset.on = panels[k].id; /* lets a drawing in the figure follow the chosen panel (CSS [data-on]) */
      };
      btns.forEach((b, k) => b.addEventListener('click', () => show(k)));
      fig.classList.add('vg-on');
      bar.hidden = false;
      $$('[data-tabs-hint]', fig).forEach((h) => { h.hidden = false; });
      show(0);
      /* a link to a panel (#step-4) opens that panel */
      const fromHash = (jump) => {
        const k = panels.findIndex((pn) => pn && location.hash === `#${pn.id}`);
        if (k < 0) return;
        show(k);
        if (jump) panels[k].scrollIntoView({ block: 'start' });
      };
      addEventListener('hashchange', () => fromHash(true));
      fromHash(false);
    });
  }

  /* Tap cards: each head becomes a button (inside its heading), its detail opens under it; any number can be open. A link to a card's id opens it. */
  function tapCards() {
    const set = (li, on) => {
      const btn = $('.hl-tbtn', li);
      if (!btn) return;
      btn.setAttribute('aria-expanded', String(on));
      $('.hl-td', li).classList.toggle('is-open', on);
      li.classList.toggle('is-open', on);
    };
    const lists = $$('[data-taps]');
    lists.forEach((list) => {
      list.classList.add('vg-on');
      $$(':scope > li', list).forEach((li) => {
        const head = $('.hl-th', li);
        const det = $('.hl-td', li);
        if (!head || !det) return;
        const btn = wrapInButton(head, 'hl-tbtn');
        btn.setAttribute('aria-expanded', 'false');
        btn.setAttribute('aria-controls', det.id);
        btn.addEventListener('click', () => set(li, btn.getAttribute('aria-expanded') !== 'true'));
      });
    });
    const open = () => {
      let id = location.hash.slice(1);
      try { id = decodeURIComponent(id); } catch (e) { /* not a name this page could hold: it is looked up as it stands */ }
      const t = id ? document.getElementById(id) : null;
      const li = t && t.closest('[data-taps] > li');
      if (li) { set(li, true); li.scrollIntoView({ block: 'start', behavior: 'auto' }); }
    };
    if (lists.length) { addEventListener('hashchange', open); open(); }
  }

  /* Answer path: one question at a time, Yes or No. A No shows that question's own note; all Yes shows the closing note. It never scores or decides. */
  function answerPath() {
    $$('[data-path]').forEach((fig) => {
      const qs = $$('.hl-pq', fig);
      const ui = $('.hl-pathui', fig);
      const yes = $('[data-yes]', ui);
      const no = $('[data-no]', ui);
      const back = $('[data-back]', ui);
      const again = $('[data-again]', ui);
      const count = $('.hl-count', ui);
      const end = $('.hl-pend', fig);
      let now = 0;
      let state = 'ask';
      const show = (focus) => {
        fig.dataset.state = state;
        qs.forEach((li, i) => { li.classList.toggle('is-cur', state !== 'end' && i === now); li.classList.toggle('is-no', state === 'no' && i === now); });
        end.hidden = state !== 'end';
        count.textContent = state === 'end' ? '' : `${now + 1} / ${qs.length}`;
        yes.hidden = no.hidden = state !== 'ask';
        back.hidden = !(state !== 'ask' || now > 0);
        again.hidden = state === 'ask';
        if (focus) (state === 'ask' ? yes : back.hidden ? again : back).focus();
      };
      fig.classList.add('vg-on');
      ui.hidden = false;
      yes.addEventListener('click', () => { if (now < qs.length - 1) now += 1; else state = 'end'; show(true); });
      no.addEventListener('click', () => { state = 'no'; show(true); });
      back.addEventListener('click', () => { if (state === 'ask') now -= 1; state = 'ask'; show(true); });
      again.addEventListener('click', () => { now = 0; state = 'ask'; show(true); });
      show(false);
    });
  }

  /* Tick list: each line becomes a checkbox; the count and the "all done" line are in the page's own words (hidden until script runs) */
  function ticks() {
    $$('[data-ticks]').forEach((list) => {
      const items = $$(':scope > li', list);
      const out = $('[data-ticks-n]', list.parentElement);
      const done = $('[data-ticks-done]', list.parentElement);
      const bar = $('[data-ticks-bar]', list.parentElement);
      list.classList.add('vg-on');
      items.forEach((li) => {
        if ($('input[type=checkbox]', li)) return; /* the line already has its own checkbox (the card to print) */
        const lab = make('label', 'hl-tickb');
        const box = make('input');
        box.type = 'checkbox';
        lab.append(box, ...li.childNodes);
        li.append(lab);
      });
      if (bar) bar.hidden = false;
      const update = () => {
        const n = $$('input:checked', list).length;
        items.forEach((li) => li.classList.toggle('is-ticked', $('input', li).checked));
        if (out) out.textContent = String(n);
        if (done) done.hidden = n !== items.length;
      };
      list.addEventListener('change', update);
      update();
    });
  }

  /* Worksheet: beside each typed figure, a marker on the guide's own range (below, inside, above) and a running total on the same scale. No words are made here. */
  function worksheet() {
    $$('[data-cp-calc]').forEach((calc) => {
      const rows = $$('[data-cp-range]', calc);
      const say = $('[data-cp-say]', calc);
      const clear = $('[data-cp-clear]', calc);
      const total = $('[data-cp-sum-all]', calc);
      const once = $$('[data-cp-once]', calc);
      let timer = 0;
      const mark = () => {
        rows.forEach((row) => {
          const input = $('input', row.closest('tr'));
          const v = parseFloat(input.value);
          const [lo, hi] = row.dataset.cpRange.split(',').map(Number);
          const ok = Number.isFinite(v) && v >= 0 && input.value !== '';
          const where = !ok ? '' : v < lo ? 'below' : v > hi ? 'above' : 'inside';
          row.dataset.where = where;
          row.classList.toggle('is-set', ok);
          const dot = $('.hl-me', row);
          if (dot) dot.style.left = `${Math.min(100, Math.max(0, (v / Number(row.dataset.cpMax)) * 100))}%`;
          $$('[data-where-is]', row.closest('tr')).forEach((n) => { n.hidden = n.dataset.whereIs !== where; });
        });
        const gauge = $('[data-cp-gauge]', calc);
        if (gauge) {
          const sums = parseFloat(String(total.textContent).replace(/[^\d]/g, ''));
          const ok = Number.isFinite(sums) && $$('input', calc).some((i) => i.value !== '');
          const dot = $('.hl-me', gauge);
          dot.hidden = !ok;
          if (ok) dot.style.left = `${Math.min(100, (sums / Number(gauge.dataset.cpMax)) * 100)}%`;
        }
      };
      const announce = () => {
        clearTimeout(timer);
        timer = setTimeout(() => {
          const head = document.getElementById(total.getAttribute('aria-labelledby'));
          if (say) say.textContent = `${head && head.firstChild ? head.firstChild.textContent : ''} ${total.textContent}`.trim();
        }, 700);
      };
      calc.addEventListener('input', announce);
      /* the mark follows the total itself, which learn.js writes a moment after the typing rests */
      new MutationObserver(mark).observe(total, { childList: true, characterData: true, subtree: true });
      calc.addEventListener('input', mark);
      calc.addEventListener('change', () => setTimeout(mark, 0));
      if (clear) {
        clear.hidden = false;
        clear.addEventListener('click', () => {
          $$('input', calc).forEach((i) => { if (i.dataset.cpYears === undefined) i.value = ''; });
          calc.dispatchEvent(new Event('change', { bubbles: true }));
          once[0]?.focus();
        });
      }
      mark();
    });
  }

  /* Row slider: pick a number (a year), see that row of a table (its own cells, with the table's own headings) and mark the matching bars */
  function rowSlider() {
    $$('[data-rowslide]').forEach((fig) => {
      const ui = $('[data-rowslide-ui]', fig);
      const input = $('input', fig);
      const out = $('output', fig);
      const view = $('.hl-view', fig);
      const table = document.getElementById(fig.dataset.rowslide);
      const rows = $$('tbody tr', table);
      const heads = $$('thead th', table).map((h) => h.textContent.trim());
      ui.hidden = false;
      view.hidden = false;
      fig.classList.add('vg-on');
      const update = () => {
        const n = Number(input.value);
        out.textContent = String(n);
        input.parentElement.style.setProperty('--f', String((n - Number(input.min)) / (Number(input.max) - Number(input.min))));
        const row = rows[n - 1];
        const grid = make('dl', 'hl-facts-grid');
        $$('th,td', row).forEach((c, i) => {
          const box = make('div');
          const dt = make('dt');
          dt.textContent = heads[i];
          const dd = make('dd');
          dd.textContent = c.textContent;
          box.append(dt, dd);
          grid.append(box);
        });
        view.replaceChildren(grid);
        $$('[data-n]', fig).forEach((e) => e.classList.toggle('is-on', Number(e.dataset.n) === n));
      };
      input.addEventListener('input', update);
      update();
    });
  }

  /* "Which describes you?": marks the card that fits and dims the others */
  function picker() {
    const box = $('.hl-pick');
    if (!box) return;
    box.hidden = false;
    const list = $('.hl-you');
    const btns = $$('button', box);
    btns.forEach((b) => b.addEventListener('click', () => {
      const on = b.getAttribute('aria-pressed') !== 'true';
      btns.forEach((o) => o.setAttribute('aria-pressed', String(o === b && on)));
      list.classList.toggle('has-pick', on);
      $$('li', list).forEach((li) => li.classList.toggle('is-pick', on && li.id === b.dataset.to));
      const target = document.getElementById(b.dataset.to);
      if (on) target.scrollIntoView({ block: 'nearest', behavior: calm ? 'auto' : 'smooth' });
    }));
  }

  /* Glossary words: the first time a term appears, tap or hover for its meaning and a link to the glossary */
  function glossaryTips() {
    const defs = $$('.hl-defs dt').map((dt) => ({ id: dt.dataset.term, text: dt.textContent.trim(), dd: dt.nextElementSibling }));
    if (!defs.length) return;
    const esc = (s) => s.replace(/[.*+?^${}()|[\]\\]/g, '\\$&');
    const terms = defs.map((d) => ({ ...d, re: new RegExp(`(?<![\\p{L}\\p{M}\\p{N}])${esc(d.text)}(?![\\p{L}\\p{M}\\p{N}])`, 'iu') }));
    const done = new Set();
    const skip = 'a,button,h1,h2,h3,h4,svg,figure,table,summary,.hl-defs,.hl-flow,.hl-tag,.hl-pick,.hl-index,.src-list,.short-ans .hl-facts b';
    $$('.gd section > div p, .gd section > div li, .short-ans p, .short-ans li').forEach((host) => {
      const walker = document.createTreeWalker(host, NodeFilter.SHOW_TEXT);
      const nodes = [];
      while (walker.nextNode()) nodes.push(walker.currentNode);
      nodes.forEach((start) => {
        if (start.parentElement.closest(skip)) return;
        let node = start;
        while (node) {
          let best = null;
          terms.forEach((t) => {
            if (done.has(t.id)) return;
            const m = t.re.exec(node.data);
            if (m && (!best || m.index < best.m.index)) best = { t, m };
          });
          if (!best) break;
          done.add(best.t.id);
          const mid = node.splitText(best.m.index);
          const after = mid.splitText(best.m[0].length);
          const btn = make('button', 'hl-term');
          btn.type = 'button';
          btn.dataset.term = best.t.id;
          btn.setAttribute('aria-expanded', 'false');
          mid.replaceWith(btn);
          btn.append(mid);
          node = after;
        }
      });
    });
    const tip = make('div', 'hl-tip');
    tip.id = 'hl-tip';
    tip.hidden = true;
    tip.tabIndex = -1;
    document.body.append(tip);
    let owner = null;
    let pinned = false;
    let timer = 0;
    const hide = () => {
      if (!owner) return;
      owner.setAttribute('aria-expanded', 'false');
      owner.removeAttribute('aria-controls');
      tip.classList.remove('is-on');
      tip.hidden = true;
      owner = null;
      pinned = false;
    };
    const show = (btn) => {
      clearTimeout(timer);
      if (owner === btn) return;
      hide();
      const def = defs.find((d) => d.id === btn.dataset.term);
      tip.replaceChildren(...def.dd.cloneNode(true).childNodes);
      tip.hidden = false;
      const r = btn.getBoundingClientRect();
      const w = tip.offsetWidth;
      tip.style.left = `${Math.max(8, Math.min(innerWidth - w - 8, r.left)) + scrollX}px`;
      tip.style.top = `${r.bottom + scrollY + 6}px`;
      btn.setAttribute('aria-expanded', 'true');
      btn.setAttribute('aria-controls', tip.id);
      owner = btn;
      requestAnimationFrame(() => tip.classList.add('is-on'));
    };
    $$('.hl-term').forEach((btn) => {
      btn.addEventListener('click', () => { if (owner === btn && pinned) hide(); else { show(btn); pinned = true; } });
      btn.addEventListener('mouseenter', () => { if (!pinned) timer = setTimeout(() => show(btn), 120); });
      btn.addEventListener('mouseleave', () => { clearTimeout(timer); if (!pinned) timer = setTimeout(hide, 250); });
      btn.addEventListener('keydown', (e) => {
        if (e.key === 'Tab' && !e.shiftKey && owner === btn) { const a = $('a', tip); if (a) { e.preventDefault(); a.focus(); } }
      });
    });
    tip.addEventListener('mouseenter', () => clearTimeout(timer));
    tip.addEventListener('mouseleave', () => { if (!pinned) timer = setTimeout(hide, 250); });
    tip.addEventListener('keydown', (e) => { if (e.key === 'Escape') { const o = owner; hide(); if (o) o.focus(); } });
    tip.addEventListener('focusout', (e) => { if (!tip.contains(e.relatedTarget) && e.relatedTarget !== owner) hide(); });
    document.addEventListener('keydown', (e) => { if (e.key === 'Escape' && owner) { const o = owner; hide(); o.focus(); } });
    document.addEventListener('click', (e) => { if (owner && !e.target.closest('.hl-term,.hl-tip')) hide(); });
  }

  /* Hotspots: labelled points on a photo. The labels are the list under the photo (always on the page); each point is a button that marks its label and dims the others. */
  function hotspots() {
    $$('[data-spots]').forEach((fig) => {
      $$('.hl-ph', fig).forEach((ph) => {
        const list = $('.hl-spots', ph.parentElement);
        if (!list) return;
        const items = $$('li', list);
        const dots = items.map((li) => {
          const b = make('button', 'hl-spot');
          b.type = 'button';
          b.style.left = `${li.dataset.x}%`;
          b.style.top = `${li.dataset.y}%`;
          b.setAttribute('aria-label', li.textContent.trim());
          b.setAttribute('aria-pressed', 'false');
          b.addEventListener('click', () => {
            const on = b.getAttribute('aria-pressed') !== 'true';
            dots.forEach((o) => o.setAttribute('aria-pressed', String(o === b && on)));
            list.classList.toggle('has-pick', on);
            items.forEach((o) => o.classList.toggle('is-pick', on && o === li));
          });
          ph.append(b);
          return b;
        });
        list.classList.add('vg-on');
      });
    });
  }

  /* Reveal cards: a button on each card shows or hides the line under it. The words are always in the page; closed, they are only folded away. */
  function reveals() {
    $$('[data-reveal]').forEach((list) => {
      const cards = $$(':scope > li', list);
      list.classList.add('vg-on');
      $$('[data-reveal-hint]', list.parentElement).forEach((h) => { h.hidden = false; });
      cards.forEach((li) => {
        const front = $('.hl-rvf', li);
        const pane = $('.hl-rvp', li);
        if (!front || !pane) return;
        const btn = wrapInButton(front, 'hl-rv');
        btn.setAttribute('aria-expanded', 'false');
        btn.setAttribute('aria-controls', pane.id);
        btn.addEventListener('click', () => {
          const open = btn.getAttribute('aria-expanded') !== 'true';
          btn.setAttribute('aria-expanded', String(open));
          li.classList.toggle('is-open', open);
        });
      });
    });
  }

  /* Groups: keys become buttons; one group of squares is marked and the rest fade (a unit chart with tap detail) */
  function groups() {
    $$('[data-groups]').forEach((fig) => {
      const keys = $$('[data-group-key]', fig);
      const squares = $$('[data-g]', fig);
      const pick = (g) => {
        fig.dataset.group = g;
        keys.forEach((k) => $('button', k).setAttribute('aria-pressed', String(k.dataset.groupKey === g)));
        $$('[data-group-info]', fig).forEach((n) => { n.hidden = n.dataset.groupInfo !== g; });
        squares.forEach((q) => q.classList.toggle('is-on', q.dataset.g === g));
      };
      fig.classList.add('vg-on');
      keys.forEach((k) => {
        const b = wrapInButton(k, 'hl-kbtn');
        b.setAttribute('aria-pressed', 'false');
        b.addEventListener('click', () => { if (fig.dataset.group === k.dataset.groupKey) { delete fig.dataset.group; squares.forEach((q) => q.classList.remove('is-on')); keys.forEach((o) => $('button', o).setAttribute('aria-pressed', 'false')); $$('[data-group-info]', fig).forEach((n) => { n.hidden = true; }); } else pick(k.dataset.groupKey); });
      });
      $$('[data-group-info]', fig).forEach((n) => { n.hidden = true; });
      const grid = $('[data-group-grid]', fig);
      if (grid) grid.addEventListener('click', (e) => { const q = e.target.closest('[data-g]'); if (q) pick(q.dataset.g); });
    });
  }

  /* Row picker: buttons choose one row of a table; the row is shown as label and value boxes (the table's own words), the matching list line and table row are marked. No words are made here. */
  function rowPick() {
    $$('[data-rowpick]').forEach((box) => {
      const table = document.getElementById(box.dataset.rowpick);
      if (!table) return;
      const rows = $$('tbody tr', table);
      const heads = $$('thead th', table).map((h) => h.textContent.trim());
      const view = $('.hl-view', box);
      const note = $('[data-pick-note]', box);
      const lines = $$('[data-pick-line]', box);
      const btns = $$('[data-pick-ui] button', box);
      $$('[data-pick-ui]', box).forEach((n) => { n.hidden = false; });
      box.classList.add('vg-on');
      const clear = () => {
        view.hidden = true;
        view.replaceChildren();
        box.classList.remove('has-pick');
        lines.forEach((li) => li.classList.remove('is-pick'));
        rows.forEach((r) => r.classList.remove('is-on'));
      };
      const show = (k) => {
        const row = rows[k];
        const head = make('p', 'hl-pickhead');
        head.append(...$('th', row).cloneNode(true).childNodes);
        const grid = make('dl', 'hl-facts-grid');
        $$('td', row).forEach((c, i) => {
          const cell = make('div');
          const dt = make('dt');
          dt.textContent = heads[i + 1];
          const dd = make('dd');
          dd.append(...c.cloneNode(true).childNodes);
          cell.append(dt, dd);
          grid.append(cell);
        });
        view.replaceChildren(head, grid);
        if (note) { const n = note.cloneNode(true); n.hidden = false; n.removeAttribute('data-pick-note'); view.append(n); }
        view.hidden = false;
        box.classList.add('has-pick');
        lines.forEach((li, j) => li.classList.toggle('is-pick', j === k));
        rows.forEach((r, j) => r.classList.toggle('is-on', j === k));
      };
      btns.forEach((b, k) => b.addEventListener('click', () => {
        const on = b.getAttribute('aria-pressed') !== 'true';
        btns.forEach((o) => o.setAttribute('aria-pressed', String(o === b && on)));
        if (on) show(k); else clear();
      }));
      clear();
    });
  }

  /* Sources print open even if the reader left them folded */
  function printOpen() {
    const closed = [];
    addEventListener('beforeprint', () => $$('details:not([open])').forEach((d) => { d.open = true; closed.push(d); }));
    addEventListener('afterprint', () => { closed.splice(0).forEach((d) => { d.open = false; }); });
  }

  const start = () => {
    if (!$('main.hl-g, main[data-vg]')) return;
    [sectionIndex, countUp, share, yearSlider, rowSlider, barDetails, stepThrough, switcher, tapCards, answerPath, ticks, worksheet, picker, rowPick, hotspots, reveals, groups, glossaryTips, printOpen].forEach((f) => {
      try { f(); } catch (e) { /* one broken part must not stop the others; the static page stays whole */ }
    });
  };
  if (document.readyState === 'loading') document.addEventListener('DOMContentLoaded', start); else start();
})();

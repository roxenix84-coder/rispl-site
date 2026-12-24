/* Learn pages, second kit: filter lists with search and chips, tap-by-part drawings, expandable cards, a "what do you want to know" picker,
   click-to-load video. Loaded only on pages whose <main> has class hl-u (build.py). No words are made here: every label is in the page's HTML
   (hidden until this script runs), so Kannada and Hindi are translated with the page. Without script, or with it broken, the page is the full static form. */
(() => {
  'use strict';
  const calm = matchMedia('(prefers-reduced-motion: reduce)').matches;
  const $ = (s, e = document) => e.querySelector(s);
  const $$ = (s, e = document) => [...e.querySelectorAll(s)];
  const make = (tag, cls) => { const n = document.createElement(tag); if (cls) n.className = cls; return n; };
  /* the page's own words for what this script says; an English page holds no list, and the English here is used */
  const WORDS = JSON.parse(document.getElementById('words')?.textContent || '{}'), say = (en) => WORDS[en] || en;
  const main = $('main.hl-u');
  if (!main) return;

  /* One way of spelling for both the typed words and the list, so variants meet: no accents, no nukta, sh = s, w = v, ee = i, oo = u, doubled letters once */
  const fold = (s) => s.normalize('NFD').toLowerCase()
    .replace(/[̀-़ͯ‌‍]/g, '')
    .replace(/sh/g, 's').replace(/w/g, 'v').replace(/ee/g, 'i').replace(/oo/g, 'u').replace(/(.)\1+/g, '$1')
    .replace(/[^\p{L}\p{M}\p{N}]+/gu, ' ').trim();

  /* ---------- filter list: a search box and chip groups narrow a list of items (data-lf-item) */
  function filterList() {
    const ui = $('[data-lf-ui]', main);
    const items = $$('[data-lf-item]', main);
    if (!ui || !items.length) return;
    const box = $('[data-lf-q]', ui);
    const count = $$('[data-lf-n]', ui);
    const none = $('[data-lf-none]', main);
    const clear = $('[data-lf-clear]', ui);
    const secs = [...new Set(items.map((i) => i.closest('[data-lf-sec],section')))].filter(Boolean);
    const hay = items.map((it) => {
      const sel = it.dataset.lfText;
      return fold(`${it.dataset.q || ''} ${(sel ? $(sel, it) || it : it).textContent}`);
    });
    const tags = items.map((it) => new Set((it.dataset.tags || '').split(' ').filter(Boolean)));
    const chips = $$('[data-f]:not(td)', main);
    const state = {};
    let query = '';
    const pairs = (v) => v.split(' ').filter(Boolean).map((t) => t.split(':'));

    const apply = (say = true) => {
      const q = fold(query);
      const qq = q.replace(/ /g, '');
      let shown = 0;
      items.forEach((it, i) => {
        const ok = Object.entries(state).every(([d, v]) => tags[i].has(`${d}:${v}`))
          && (!q || hay[i].includes(q) || hay[i].replace(/ /g, '').includes(qq));
        it.hidden = !ok;
        if (ok) shown += 1;
      });
      secs.forEach((s) => { s.hidden = !$$('[data-lf-item]', s).some((i) => !i.hidden); });
      chips.forEach((c) => {
        const ps = pairs(c.dataset.f);
        const on = ps.every(([d, v]) => (v ? state[d] === v : state[d] === undefined));
        c.setAttribute('aria-pressed', String(on));
      });
      if (say) count.forEach((n) => { n.textContent = String(shown); });
      if (none) none.hidden = shown > 0;
      if (clear) clear.hidden = !query && !Object.keys(state).length;
      main.dispatchEvent(new CustomEvent('lu-filter', { detail: { shown } }));
    };
    const reset = () => { Object.keys(state).forEach((k) => delete state[k]); query = ''; if (box) box.value = ''; apply(); };
    chips.forEach((c) => c.addEventListener('click', () => {
      const ps = pairs(c.dataset.f);
      const isOn = c.getAttribute('aria-pressed') === 'true';
      ps.forEach(([d, v]) => { if (!v || isOn) delete state[d]; else state[d] = v; });
      apply();
    }));
    if (box) box.addEventListener('input', () => { query = box.value; apply(); });
    if (clear) clear.addEventListener('click', () => { reset(); (box || chips[0])?.focus(); });
    ui.hidden = false;
    $$('.lu-nojs', main).forEach((n) => n.classList.add('lu-gone'));
    // a link to an item that a filter has hidden clears the filter first
    const reach = (id) => {
      const t = id && document.getElementById(id);
      if (t && t.closest('[data-lf-item][hidden],[data-lf-sec][hidden]')) reset();
    };
    addEventListener('hashchange', () => reach(location.hash.slice(1)));
    reach(location.hash.slice(1));
    main.addEventListener('lu-reset', reset);
    apply(false);
  }

  /* ---------- drawings you tap by part: key buttons, parts of the drawing and the numbered badges all pick the same part */
  function partDrawings() {
    $$('[data-parts]', main).forEach((fig) => {
      const keys = $$('.gl-key > li', fig);
      const reach = $$('[data-part]', fig).filter((e) => !e.matches('li'));
      const read = make('p', 'gl-read');
      read.setAttribute('role', 'status');
      $('.gl-key', fig).after(read);
      const pick = (n) => {
        fig.classList.add('has-pick');
        fig.dataset.part = n;
        keys.forEach((li) => {
          const on = li.dataset.part === n;
          li.classList.toggle('is-pick', on);
          $('button', li).setAttribute('aria-pressed', String(on));
          if (on) read.replaceChildren(...$$(':scope > b, :scope > span', li).map((x) => x.cloneNode(true)));
        });
        reach.forEach((e) => e.classList.toggle('is-pick', e.dataset.part === n));
      };
      keys.forEach((li) => {
        const b = make('button', 'gl-kb');
        b.type = 'button';
        b.setAttribute('aria-pressed', 'false');
        b.append($(':scope > b', li).cloneNode(true));
        li.prepend(b);
        b.addEventListener('click', () => pick(li.dataset.part));
      });
      reach.forEach((e) => e.addEventListener('click', () => pick(e.dataset.part)));
      fig.classList.add('lu-parts-on');
      pick(fig.dataset.start);
    });
  }

  /* ---------- research cards: the heading is a button, the rest folds away; a link to a card opens it */
  function foldCards() {
    const cards = $$('.rs-c', main);
    if (!cards.length) return;
    const setOpen = (c, on) => {
      c.classList.toggle('is-open', on);
      $('.rs-hb', c).setAttribute('aria-expanded', String(on));
      $('.rs-body', c).hidden = !on;
    };
    cards.forEach((c) => {
      const h = $('h3', c);
      const kind = $('.rs-ty', c);
      const body = make('div', 'rs-body');
      body.id = `${c.id}-b`;
      let n = kind ? kind.nextSibling : h.nextSibling;
      const cite = $('.rs-cite', c);
      const move = [];
      while (n) { move.push(n); n = n.nextSibling; }
      if (cite && cite !== kind) move.unshift(cite);
      body.append(...move);
      c.append(body);
      const b = make('button', 'rs-hb');
      b.type = 'button';
      b.setAttribute('aria-controls', body.id);
      b.append(...h.childNodes);
      h.append(b);
      b.addEventListener('click', () => setOpen(c, b.getAttribute('aria-expanded') !== 'true'));
      setOpen(c, false);
    });
    $$('[data-rs-all]', main).forEach((btn) => {
      btn.hidden = false;
      btn.addEventListener('click', () => cards.filter((c) => !c.hidden).forEach((c) => setOpen(c, btn.dataset.rsAll === 'open')));
    });
    const reveal = () => {
      const t = location.hash && document.getElementById(location.hash.slice(1));
      const c = t && t.closest('.rs-c');
      if (c) setOpen(c, true);
    };
    addEventListener('hashchange', () => setTimeout(reveal, 0));
    $$('.rs-chip', main).forEach((a) => a.addEventListener('click', () => {
      main.dispatchEvent(new Event('lu-reset'));
      const c = document.getElementById(a.hash.slice(1));
      if (c) { setOpen(c, true); }
    }));
    reveal();
    addEventListener('beforeprint', () => cards.forEach((c) => { c.dataset.was = c.classList.contains('is-open') ? '1' : ''; setOpen(c, true); }));
    addEventListener('afterprint', () => cards.forEach((c) => setOpen(c, c.dataset.was === '1')));
  }

  /* ---------- research map: each filled cell becomes a button that filters by topic and kind; a year in the timeline filters by year */
  function mapCells() {
    $$('.rs-cell.rs-on', main).forEach((td) => {
      const a = $('a', td);
      if (!a || !td.dataset.f) return;
      const b = make('button', 'rs-cb');
      b.type = 'button';
      b.id = a.id;
      b.setAttribute('aria-labelledby', a.getAttribute('aria-labelledby'));
      b.dataset.f = td.dataset.f;
      b.append(...a.childNodes);
      a.replaceWith(b);
    });
    $$('.rs-y', main).forEach((y) => {
      const b = make('button', 'rs-yb');
      b.type = 'button';
      b.dataset.f = `year:${y.textContent.trim()}`;
      b.append(...y.childNodes);
      y.append(b);
    });
  }

  /* ---------- "what do you want to know?": a need picks a short list of guides */
  function needPicker() {
    const box = $('[data-need]', main);
    if (!box) return;
    const btns = $$('[data-need-to]', box);
    const panels = btns.map((b) => document.getElementById(b.dataset.needTo));
    box.hidden = false;
    btns.forEach((b, i) => b.addEventListener('click', () => {
      const on = b.getAttribute('aria-pressed') !== 'true';
      btns.forEach((o, j) => o.setAttribute('aria-pressed', String(j === i && on)));
      panels.forEach((p, j) => { p.hidden = !(j === i && on); });
    }));
  }

  /* ---------- video: nothing loads from YouTube until the reader taps the card */
  function videoCards() {
    $$('[data-video]', main).forEach((card) => {
      const link = $('a.lu-vlink', card);
      if (!link) return;
      const play = make('button', 'lu-vlink');
      play.type = 'button';
      play.append(...link.childNodes);
      link.replaceWith(play);
      play.addEventListener('click', () => {
        const frame = make('iframe');
        frame.src = `https://www.youtube-nocookie.com/embed/${encodeURIComponent(card.dataset.video)}?autoplay=1&rel=0`;
        frame.title = ($('b', play) || play).textContent.trim();
        frame.allow = 'autoplay; encrypted-media; picture-in-picture; fullscreen';
        frame.allowFullscreen = true;
        frame.referrerPolicy = 'strict-origin-when-cross-origin';
        const cell = make('div', 'lu-frame');
        const away = make('a', 'link lu-away');
        away.href = link.href;
        away.textContent = say('Watch on YouTube');
        cell.append(frame);
        play.replaceWith(cell);
        cell.after(away);
        card.classList.add('is-playing');
        frame.focus();
      });
    });
  }

  /* Open the folded parts when printing */
  function printOpen() {
    const closed = [];
    addEventListener('beforeprint', () => $$('details:not([open])', main).forEach((d) => { d.open = true; closed.push(d); }));
    addEventListener('afterprint', () => { closed.splice(0).forEach((d) => { d.open = false; }); });
  }

  const start = () => {
    main.classList.add('lu-on');
    [mapCells, foldCards, filterList, partDrawings, needPicker, videoCards, printOpen].forEach((f) => {
      try { f(); } catch (e) { /* one broken part must not stop the others */ }
    });
  };
  if (document.readyState === 'loading') document.addEventListener('DOMContentLoaded', start); else start();
  void calm;
})();

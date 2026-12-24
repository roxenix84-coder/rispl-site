/* hand.js: what the visitor's hand can do, with or without the live scenes: bring one person into the light, open an old print large,
   say which plan is theirs. The page is complete without this file; each part marks its own element only once it is running. */
(() => {
  'use strict';
  const $ = (s, e = document) => e.querySelector(s), $$ = (s, e = document) => [...e.querySelectorAll(s)];
  /* the page's own words for what this script says; an English page holds no list, and the English here is used */
  const WORDS = JSON.parse(document.getElementById('words')?.textContent || '{}'), say = (en) => WORDS[en] || en;
  /* room for one large portrait beside the names: wide enough, and tall enough to hold it */
  const SCENE = matchMedia('(min-width:861px) and (min-height:620px)');
  const READING_LINE = .46, LET_GO_AFTER = 60;
  const perFrame = (fn) => { let waiting = false; return () => { if (waiting) return; waiting = true; requestAnimationFrame(() => { waiting = false; fn(); }); }; };

  /* One row of a few is in the light: the one the hand is on, else the one nearest the reading line. Scrolling on takes the light back. */
  const spotlight = (rows, show, live = () => true) => {
    let called = -1, calledAt = 0, on = -1;
    const nearest = () => {
      const line = innerHeight * READING_LINE; let best = 0, gap = Infinity;
      rows.forEach((row, i) => { const r = row.getBoundingClientRect(), d = Math.abs((r.top + r.bottom) / 2 - line); if (d < gap) { gap = d; best = i; } });
      return best;
    };
    const follow = perFrame(() => {
      if (!live()) return;
      if (called >= 0 && Math.abs(scrollY - calledAt) > LET_GO_AFTER) called = -1;
      const n = called >= 0 ? called : nearest();
      if (n !== on) { on = n; show(n); }
    });
    rows.forEach((row, i) => {
      const call = () => { called = i; calledAt = scrollY; follow(); };
      row.addEventListener('pointermove', (e) => { if (e.pointerType === 'mouse') call(); }, { passive: true });
      row.addEventListener('click', call); row.addEventListener('focusin', call);
    });
    addEventListener('scroll', follow, { passive: true }); addEventListener('resize', follow);
    return follow;
  };

  /* The people: their portraits are lifted into one large frame; the names choose who stands in it */
  const people = () => {
    const cast = $('[data-cast]'); if (!cast) return;
    const rows = $$('li', cast), frame = document.createElement('div');
    frame.className = 'cast-pic'; frame.setAttribute('aria-hidden', 'true');
    const faces = rows.map((row) => { const face = $('img', row).cloneNode(); face.alt = ''; frame.append(face); return face; });
    cast.prepend(frame);
    const show = (n) => { rows.forEach((row, i) => row.classList.toggle('is-on', i === n)); faces.forEach((face, i) => face.classList.toggle('is-on', i === n)); };
    const follow = spotlight(rows, show, () => cast.classList.contains('scene'));
    const fit = () => { cast.classList.toggle('scene', SCENE.matches); follow(); };
    SCENE.addEventListener('change', fit); show(0); fit();
  };

  /* The three names, and any other lined list: the light walks from one row to the next */
  const names = () => $$('[data-names],[data-spot]').forEach((list) => {
    const rows = $$(':scope>li', list); list.classList.add('spot');
    spotlight(rows, (n) => rows.forEach((row, i) => row.classList.toggle('is-on', i === n)))();
  });

  /* Old prints: they come up out of blank paper once, and each opens large. Without this script the link opens the photo itself */
  const prints = () => {
    const table = $('[data-table]'), box = $('.album-box'); if (!table || !box) return;
    const links = $$('[data-open]', table), big = $('img', box), words = $('figcaption', box), says = $('[role=status]', box); let at = 0;
    links.forEach((a, i) => a.closest('li').style.setProperty('--i', String(i)));
    if ('IntersectionObserver' in window) {
      const seen = new IntersectionObserver((es) => { if (es.some((e) => e.isIntersecting)) { table.classList.add('seen'); seen.disconnect(); } }, { rootMargin: '0px 0px -16% 0px' });
      table.classList.add('dev'); seen.observe(table);
    }
    const show = (n) => {
      at = (n + links.length) % links.length; const a = links[at], small = $('img', a);
      says.textContent = ''; big.style.setProperty('--r', (small.width / small.height).toFixed(4)); big.style.setProperty('--small', `url("${small.currentSrc || small.src}")`);
      big.alt = small.alt; big.src = a.href; words.textContent = $('figcaption', a.closest('figure')).textContent;
    };
    links.forEach((a, i) => a.addEventListener('click', (e) => {
      if (!box.showModal || e.ctrlKey || e.metaKey || e.shiftKey) return;
      e.preventDefault(); show(i); box.showModal();
    }));
    $$('[data-step]', box).forEach((b) => b.addEventListener('click', () => show(at + Number(b.dataset.step))));
    box.addEventListener('keydown', (e) => { if (e.altKey || e.ctrlKey || e.metaKey) return; if (e.key === 'ArrowRight') show(at + 1); else if (e.key === 'ArrowLeft') show(at - 1); });
    big.addEventListener('error', () => { if (big.getAttribute('src')) says.textContent = say('The large photo didn’t load. The smaller one is shown.'); });
    $('[data-shut]', box).addEventListener('click', () => box.close());
    /* a click on the dark around the photo closes it; a click on the box's own empty corners does not */
    box.addEventListener('click', (e) => { const r = box.getBoundingClientRect(); if (e.target === box && (e.clientX < r.left || e.clientX > r.right || e.clientY < r.top || e.clientY > r.bottom)) box.close(); });
    /* focus goes back to the print last shown, without moving the page if that print is already in view */
    box.addEventListener('close', () => { big.removeAttribute('src'); const r = links[at].getBoundingClientRect(); links[at].focus({ preventScroll: r.top >= 0 && r.bottom <= innerHeight }); });
  };

  /* Two ways to plant: the visitor says which they are, and that plan keeps the light */
  const plans = () => {
    const pick = $('[data-pick]'), table = $('.pt'); if (!pick || !table) return;
    const says = $('[role=status]', pick);
    pick.addEventListener('change', (e) => { table.dataset.pick = e.target.value; says.textContent = e.target.dataset.say; });
    pick.hidden = false;
  };

  /* A row that has to be swiped can also be reached and moved with the keyboard; one that fits is not a stop */
  const swipes = () => {
    const rows = $$('[data-swipe]');
    const mark = () => rows.forEach((row) => { if (row.scrollWidth > row.clientWidth + 4) row.tabIndex = 0; else row.removeAttribute('tabindex'); });
    addEventListener('resize', perFrame(mark)); addEventListener('load', mark); mark();
  };

  for (const start of [people, names, prints, plans, swipes]) {
    try { start(); } catch (e) { console.error('A part of the page could not start; the plain page stays.', e); }
  }
})();

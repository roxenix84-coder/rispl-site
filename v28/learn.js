/* Learn pages: the small jobs the older site's page frame and main script did for the contents carried over from it.
   learn-guide.js and learn-ui.js (copied unchanged) run the figures and load after this file. They look for the older
   page's <main> and its classes, which now sit on the box .lg-main inside the First light <main>, so this file first shows
   them where to look. The rest: what has been seen, the search on the Learn page, the cost sheet, tables too wide for
   their place, fold-outs on paper.
   With no script every page is its complete, composed form. Under reduced motion nothing waits to be seen. */
(() => {
  'use strict';
  const $ = (s, e = document) => e.querySelector(s);
  const $$ = (s, e = document) => [...e.querySelectorAll(s)];
  const calm = matchMedia('(prefers-reduced-motion: reduce)').matches;
  /* the page's own words for what this script says; an English page holds no list, and the English here is used */
  const WORDS = JSON.parse(document.getElementById('words')?.textContent || '{}'), say = (en) => WORDS[en] || en;
  const SEEN_AT = 0.15;      // how much of a figure must be in view
  const MAX_YEARS = 40;      // the cost sheet's longest wait
  const TYPING_REST_MS = 100;
  const FOR_SCRIPTS = ['hl-g', 'hl-u'];   // the names the two older scripts look for on <main>
  const AS_ROWS = 'lt-rows';   // a table laid out as one block for each row
  const MIN_COLUMNS = 3;       // a table of two columns never needs it

  /* Figures marked data-see are told when they are first seen */
  const seen = () => {
    const marks = $$('.lg [data-see]');
    if (calm || !('IntersectionObserver' in window)) { marks.forEach((el) => el.classList.add('is-seen')); return; }
    const io = new IntersectionObserver((list) => list.forEach(({ isIntersecting, target }) => {
      if (isIntersecting) { target.classList.add('is-seen'); io.unobserve(target); }
    }), { threshold: SEEN_AT });
    marks.forEach((el) => io.observe(el));
  };

  /* The older scripts start only on <main class="hl-g"> or <main class="hl-u">, and mark what they have done on that
     element. The frame's <main> is given those two names, and every name the scripts put on it is passed on to the box. */
  const bridge = () => {
    const frame = $('main');
    const box = $('.lg-main');
    if (!frame || !box) return;
    FOR_SCRIPTS.forEach((name) => { if (box.classList.contains(name)) frame.classList.add(name); });
    new MutationObserver(() => box.classList.add(...frame.classList)).observe(frame, { attributes: true, attributeFilter: ['class'] });
  };

  /* The Learn page: find a guide by its name. The list of names is in the page; this only shows the ones that match. */
  const find = () => {
    const form = $('[data-find]');
    if (!form) return;
    const box = $('input', form);
    const list = $('ul', form);
    const none = $('.none', form);
    const rows = $$('li', list);
    const look = () => {
      const asked = box.value.trim().toLowerCase().split(/\s+/).filter(Boolean);
      const hits = asked.length ? rows.filter((li) => asked.every((w) => li.textContent.toLowerCase().includes(w))) : [];
      rows.forEach((li) => { li.hidden = !hits.includes(li); });
      list.hidden = !hits.length;
      none.hidden = !asked.length || hits.length > 0;
      $('[role=status]', form).textContent = asked.length ? String(hits.length) : '';
    };
    const shut = () => { list.hidden = true; none.hidden = true; };
    form.hidden = false;
    box.addEventListener('input', look);
    box.addEventListener('focus', look);
    form.addEventListener('submit', (e) => { e.preventDefault(); $('li:not([hidden]) a', list)?.click(); });
    form.addEventListener('keydown', (e) => { if (e.key === 'Escape') { shut(); box.focus(); } });
    document.addEventListener('click', (e) => { if (!form.contains(e.target)) shut(); });
    form.addEventListener('focusout', (e) => { if (e.relatedTarget && !form.contains(e.relatedTarget)) shut(); });
  };

  /* Cost sheet: adds up the boxes as you type. With no script the boxes still work on paper. */
  const costSheet = (calc) => {
    const num = (el) => { const v = parseFloat(el.value); return Number.isFinite(v) && v > 0 ? v : 0; };
    const rupees = (n) => '\u20b9' + Math.round(n).toLocaleString('en-IN');
    const once = $$('[data-cp-once]', calc);
    const yearly = $('[data-cp-year]', calc);
    const years = $('[data-cp-years]', calc);
    const msg = $('[data-cp-msg]', calc);
    const sums = [$('[data-cp-sum-once]', calc), $('[data-cp-sum-care]', calc), $('[data-cp-sum-all]', calc)];
    const isBad = (el) => el.value !== '' && !(Number.isFinite(parseFloat(el.value)) && parseFloat(el.value) >= 0);
    const run = () => {
      const boxes = [...once, yearly];
      boxes.forEach((el) => el.setAttribute('aria-invalid', String(isBad(el))));
      const y = parseFloat(years.value);
      const yearsBad = years.value === '' ? yearly.value !== '' : !(Number.isInteger(y) && y >= 1 && y <= MAX_YEARS);
      years.setAttribute('aria-invalid', String(yearsBad));
      msg.textContent = [boxes.some(isBad) && say('Please use a figure of 0 or more.'), yearsBad && say('Number of years: type a number from 1 to 40.')].filter(Boolean).join(' ');
      if (!boxes.some((el) => el.value !== '')) { sums.forEach((o) => { o.textContent = say('Type a figure above'); }); return; }
      const a = once.reduce((t, el) => t + num(el), 0);
      const b = num(yearly) * (yearsBad ? 0 : y);
      [a, b, a + b].forEach((v, k) => { sums[k].textContent = rupees(v); });
    };
    let timer;
    calc.addEventListener('input', () => { clearTimeout(timer); timer = setTimeout(run, TYPING_REST_MS); });
    calc.addEventListener('change', (e) => {
      clearTimeout(timer);
      if (e.target === years && years.value !== '') years.value = String(Math.min(MAX_YEARS, Math.max(1, Math.round(num(years) || 1))));
      run();
    });
    $$('[data-cp-nojs]', calc).forEach((e) => { e.hidden = true; });
    run();
  };

  /* A table too wide for its place is read row by row: each row a block, each cell saying which column it came from.
     The cells are told what they are, so a screen reader still meets a table. With no script the table scrolls sideways. */
  const ROLES = [['table', 'table'], ['thead, tbody', 'rowgroup'], ['tr', 'row'], ['thead th', 'columnheader'], ['tbody th', 'rowheader'], ['td', 'cell']];
  const named = (table) => {
    const heads = $$('thead th', table).map((th) => th.textContent.trim());
    $$('tbody tr', table).forEach((row) => [...row.children].forEach((cell, n) => { if (n && heads[n]) cell.dataset.col = heads[n]; }));
    ROLES.forEach(([what, role]) => (what === 'table' ? [table] : $$(what, table)).forEach((el) => el.setAttribute('role', role)));
    return table;
  };
  const tables = () => {
    const wide = $$('.lg table:not([role])').filter((table) => $$('thead th', table).length >= MIN_COLUMNS).map(named);
    const fit = () => wide.forEach((table) => {
      table.classList.remove(AS_ROWS);
      table.classList.toggle(AS_ROWS, table.scrollWidth > table.parentElement.clientWidth + 1);
    });
    let waiting = 0;
    fit();
    document.fonts?.ready.then(fit);
    addEventListener('resize', () => { cancelAnimationFrame(waiting); waiting = requestAnimationFrame(fit); });
  };

  /* Printing opens every fold-out, so the source lists are on paper too */
  const paper = () => {
    const folds = [];
    addEventListener('beforeprint', () => { $$('.lg details:not([open])').forEach((d) => { d.open = true; folds.push(d); }); });
    addEventListener('afterprint', () => { while (folds.length) folds.pop().open = false; });
  };

  bridge();
  seen();
  find();
  $$('.lg [data-cp-calc]').forEach(costSheet);
  tables();
  paper();
})();

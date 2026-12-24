/* Royal Indian Sandalwood site script, copy for the Chhaap theme: header and menus moved to theme-chhaap.js; the life layer cut down to what fits Chhaap (no cursor dot, tilt, magnets, counting, word inking, wipes). No libraries. Without JavaScript the page still reads, links and submits. */
(() => {
  'use strict';
  window.__siteCore = true; /* tells forms-chhaap.js that this script handles the plain forms */
  const $ = (s, e = document) => e.querySelector(s);
  const $$ = (s, e = document) => [...e.querySelectorAll(s)];
  const root = document.documentElement;
  const calm = matchMedia('(prefers-reduced-motion: reduce)').matches;
  const isPreview = location.protocol === 'file:' || Boolean($('meta[name=robots][content*=noindex]'));
  const SEND_LIMIT_MS = 15000;
  // Other languages put their words for these messages in the page; English needs none
  const words = JSON.parse($('#words')?.textContent || '{}');
  const say = (en) => words[en] || en;

  /* Header and menus: handled by theme-chhaap.js */

  /* The logo pictures stamp themselves in as they come into view */
  const marks = $$('[data-see]');
  if ('IntersectionObserver' in window && !calm) {
    const io = new IntersectionObserver((list) => list.forEach(({ isIntersecting, target }) => {
      if (isIntersecting) { target.classList.add('is-seen'); io.unobserve(target); }
    }), { threshold: 0.15 });
    marks.forEach((el) => io.observe(el));
  } else marks.forEach((el) => el.classList.add('is-seen'));

  /* Moving strip: has a pause button, and rests while off screen */
  const strip = $('[data-strip]');
  if (strip && !calm) {
    const b = $('button', strip);
    b.hidden = false;
    b.addEventListener('click', () => { b.textContent = strip.classList.toggle('is-off') ? say('Play') : say('Pause'); });
    if ('IntersectionObserver' in window) new IntersectionObserver(([e]) => strip.classList.toggle('is-away', !e.isIntersecting)).observe(strip);
  }

  /* Photo rows that scroll sideways can also be reached by keyboard */
  const rows = $$('.phs');
  const phone = matchMedia('(max-width:800px)');
  const fitRows = () => rows.forEach((el) => { if (phone.matches) el.tabIndex = 0; else el.removeAttribute('tabindex'); });
  fitRows();
  phone.addEventListener('change', fitRows);

  /* Learn: find a guide by its name */
  const find = $('[data-find]');
  if (find) {
    const box = $('input', find);
    const list = $('ul', find);
    const none = $('.none', find);
    const rows = $$('li', list);
    const look = () => {
      const asked = box.value.trim().toLowerCase().split(/\s+/).filter(Boolean);
      const hits = asked.length ? rows.filter((li) => asked.every((w) => li.textContent.toLowerCase().includes(w))) : [];
      rows.forEach((li) => { li.hidden = !hits.includes(li); });
      list.hidden = !hits.length;
      none.hidden = !asked.length || hits.length > 0;
      $('[role=status]', find).textContent = asked.length ? String(hits.length) : '';
    };
    find.hidden = false;
    box.addEventListener('input', look);
    box.addEventListener('focus', look);
    find.addEventListener('submit', (e) => { e.preventDefault(); $('li:not([hidden]) a', list)?.click(); });
    const shut = () => { list.hidden = true; none.hidden = true; };
    find.addEventListener('keydown', (e) => { if (e.key === 'Escape') { shut(); box.focus(); } });
    document.addEventListener('click', (e) => { if (!find.contains(e.target)) shut(); });
    find.addEventListener('focusout', (e) => { if (e.relatedTarget && !find.contains(e.relatedTarget)) shut(); });
  }

  /* Show only some of a list. Without JavaScript the whole list shows. The choice stays in the address, so it can be shared. */
  const pick = $('[data-pick]');
  if (pick) {
    const list = pick.parentElement;
    const buttons = $$('button', pick);
    const items = $$('[data-kind]', list);
    const show = (kind) => {
      buttons.forEach((b) => b.setAttribute('aria-pressed', String(b.dataset.show === kind)));
      items.forEach((el) => { el.hidden = kind !== 'all' && el.dataset.kind !== kind; });
      list.parentElement.classList.toggle('is-picked', kind !== 'all');
    };
    pick.hidden = false;
    pick.addEventListener('click', (e) => {
      const b = e.target.closest('button');
      if (!b) return;
      show(b.dataset.show);
      const url = new URL(location.href);
      if (b.dataset.show === 'all') url.searchParams.delete('show'); else url.searchParams.set('show', b.dataset.show);
      history.replaceState(null, '', url);
    });
    const asked = new URLSearchParams(location.search).get('show');
    if (buttons.some((b) => b.dataset.show === asked)) show(asked);
  }

  $$('[data-print]').forEach((b) => { b.hidden = false; b.addEventListener('click', () => window.print()); });

  /* Links that jump down the page: lay out every section first, so they land in the right place */
  const layAll = () => root.classList.add('all');
  if (location.hash) layAll();
  document.addEventListener('click', (e) => { if (e.target.closest('a[href^="#"]')) layAll(); }, true);

  /* Forms */
  const post = async (form) => {
    const stop = new AbortController();
    const late = setTimeout(() => stop.abort(), SEND_LIMIT_MS);
    const answer = await fetch(form.action, { method: 'POST', body: new FormData(form), headers: { Accept: 'application/json' }, signal: stop.signal }).finally(() => clearTimeout(late));
    if (!answer.ok) throw new Error(`Form answered ${answer.status}`);
  };

  const enq = $('[data-enq]:not([data-steps])');
  if (enq) {
    const msg = $('.msg', enq);
    const send = $('[type=submit]', enq);
    const fields = $$('[required]', enq);
    const MIN_PHONE = 10;
    const MAX_PHONE = 15;
    enq.noValidate = true;
    const isGood = (el) => {
      if (el.name !== 'phone') return el.value.trim() !== '';
      const n = el.value.replace(/\D/g, '').length;
      return n >= MIN_PHONE && n <= MAX_PHONE;
    };
    const mark = (el) => {
      const ok = isGood(el);
      const id = `${el.id}-err`;
      const err = document.getElementById(id);
      if (!ok && !err) {
        el.after(Object.assign(document.createElement('p'), { className: 'err', id, textContent: el.dataset.miss }));
        el.setAttribute('aria-describedby', id);
      } else if (ok && err) { err.remove(); el.removeAttribute('aria-describedby'); }
      el.setAttribute('aria-invalid', String(!ok));
      return ok;
    };
    fields.forEach((el) => el.addEventListener(el.tagName === 'SELECT' ? 'change' : 'input', () => { if (el.getAttribute('aria-invalid') === 'true') mark(el); }));
    // If sending fails, the same answers can go by WhatsApp instead
    const byWhatsApp = () => {
      const v = (n) => enq.elements[n].value.trim();
      const text = `Hello, I’m ${v('name')} from ${v('place')}. I need help with: ${v('need')}.${v('acres') ? ` Acres: ${v('acres')}.` : ''} My number: ${v('phone')}`;
      return Object.assign(document.createElement('a'), { href: `https://wa.me/919004013140?text=${encodeURIComponent(text)}`, textContent: say('Send it on WhatsApp instead') });
    };
    enq.addEventListener('submit', async (e) => {
      e.preventDefault();
      const bad = fields.filter((el) => !mark(el));
      if (bad.length) { bad[0].focus(); return; }
      if (isPreview) { msg.textContent = say('This is a preview, so nothing was sent.'); return; }
      send.disabled = true;
      send.textContent = say('Sending…');
      try {
        await post(enq);
        enq.reset();
        msg.textContent = say('Thank you. Our team will call you.');
      } catch (error) {
        console.error(error);
        msg.replaceChildren(`${say('That didn’t send. Your answers are still here. Please try again, or')} `, byWhatsApp());
      }
      send.disabled = false;
      send.textContent = say('Send');
    });
  }

  $$('[data-news]').forEach((news) => {
    const input = $('input[type=email]', news);
    const msg = $('.msg', news);
    const send = $('button', news);
    news.noValidate = true;
    news.addEventListener('submit', async (e) => {
      e.preventDefault();
      const ok = input.value.trim() !== '' && input.checkValidity();
      input.setAttribute('aria-invalid', String(!ok));
      if (!ok) { msg.textContent = say('Please check your email address. It should look like name@example.com.'); input.focus(); return; }
      if (isPreview) { msg.textContent = say('This is a preview, so nothing was sent.'); return; }
      send.disabled = true;
      try { await post(news); news.reset(); msg.textContent = say('Check your email and tap Confirm. If you don’t, we won’t email you.'); }
      catch (error) { console.error(error); msg.textContent = say('Sorry, that didn’t go through. Please try again.'); }
      send.disabled = false;
    });
  });

  /* Cost worksheet: adds up the boxes as you type. Without JavaScript the boxes still work on paper. */
  $$('[data-cp-calc]').forEach((calc) => {
    const num = (el) => { const v = parseFloat(el.value); return Number.isFinite(v) && v > 0 ? v : 0; };
    const rupees = (n) => '\u20b9' + Math.round(n).toLocaleString('en-IN');
    const once = $$('[data-cp-once]', calc);
    const yearly = $('[data-cp-year]', calc);
    const years = $('[data-cp-years]', calc);
    const msg = $('[data-cp-msg]', calc);
    const sums = [$('[data-cp-sum-once]', calc), $('[data-cp-sum-care]', calc), $('[data-cp-sum-all]', calc)];
    const MAX_YEARS = 40;
    const NEGATIVE = say('Please use a figure of 0 or more.');
    const YEARS_HELP = say('Number of years: type a number from 1 to 40.');
    const IDLE = say('Type a figure above');
    const isBad = (el) => el.value !== '' && !(Number.isFinite(parseFloat(el.value)) && parseFloat(el.value) >= 0);
    const run = () => {
      const boxes = [...once, yearly];
      boxes.forEach((el) => el.setAttribute('aria-invalid', String(isBad(el))));
      const y = parseFloat(years.value);
      const yearsBad = years.value === '' ? yearly.value !== '' : !(Number.isInteger(y) && y >= 1 && y <= MAX_YEARS);
      years.setAttribute('aria-invalid', String(yearsBad));
      msg.textContent = [boxes.some(isBad) && NEGATIVE, yearsBad && YEARS_HELP].filter(Boolean).join(' ');
      if (!boxes.some((el) => el.value !== '')) { sums.forEach((o) => { o.textContent = IDLE; }); return; }
      const a = once.reduce((t, el) => t + num(el), 0);
      const b = num(yearly) * (yearsBad ? 0 : y);
      [a, b, a + b].forEach((v, k) => { sums[k].textContent = rupees(v); });
    };
    let timer;
    calc.addEventListener('input', () => { clearTimeout(timer); timer = setTimeout(run, 100); });
    calc.addEventListener('change', (e) => {
      clearTimeout(timer);
      if (e.target === years && years.value !== '') years.value = String(Math.min(MAX_YEARS, Math.max(1, Math.round(num(years) || 1))));
      run();
    });
    $$('[data-cp-nojs]', calc).forEach((e) => { e.hidden = true; });
    run();
  });

  /* Printing opens every fold-out, so the source tables are on paper too */
  const folds = [];
  addEventListener('beforeprint', () => { $$('details:not([open])').forEach((d) => { d.open = true; folds.push(d); }); });
  addEventListener('afterprint', () => { while (folds.length) folds.pop().open = false; });

  /* Preview only: the other pages don't exist yet */
  if (isPreview) document.addEventListener('click', (e) => { if (e.target.closest('a[href^="/"]')) e.preventDefault(); });
})();

/* Life layer, cut down for Chhaap: the photo viewer and the plan chooser only.
   No libraries and no words: every label it shows is already in the page's HTML.
   html.life switches the hidden start states on, and is only set when motion is welcome. */
(() => {
  'use strict';
  const $ = (s, e = document) => e.querySelector(s);
  const $$ = (s, e = document) => [...e.querySelectorAll(s)];
  const root = document.documentElement;
  const main = $('main');
  if (!main) return;
  const calm = matchMedia('(prefers-reduced-motion: reduce)').matches;

  const SWIPE_PX = 48;










  /* ---------- photos open large: keyboard, swipe, and a way back */
  const viewer = () => {
    const words = $('[data-lb-words]');
    const thumbs = $$('.phs .ph img, .steps-ph .ph img', main);
    if (!words || !thumbs.length || typeof HTMLDialogElement !== 'function') return;
    const label = (key) => $(`[data-k="${key}"]`, words)?.textContent || '';
    const el = (tag, cls) => Object.assign(document.createElement(tag), { className: cls });
    const control = (cls, key, glyph) => {
      const b = el('button', cls);
      b.type = 'button';
      b.textContent = glyph;
      b.setAttribute('aria-label', label(key));
      return b;
    };
    const dialog = el('dialog', 'lb');
    const figure = el('figure', '');
    const big = el('img', '');
    big.src = 'data:image/gif;base64,R0lGODlhAQABAIAAAAAAAP///yH5BAEAAAAALAAAAAABAAEAAAIBRAA7'; /* placeholder until a photo opens */
    const caption = el('figcaption', '');
    const text = el('span', '');
    const count = el('b', '');
    const close = control('lb-x', 'close', '×');
    const prev = control('lb-p', 'prev', '‹');
    const next = control('lb-n', 'next', '›');
    caption.id = 'lb-cap';
    dialog.setAttribute('aria-labelledby', 'lb-cap');
    caption.append(text, count);
    figure.append(big, caption);
    dialog.append(close, figure, prev, next);
    document.body.append(dialog);

    const largest = (img) => {
      const list = (img.getAttribute('srcset') || '').split(',').map((part) => part.trim().split(/\s+/)).filter((p) => p[0]);
      const best = list.sort((a, b) => parseInt(b[1] || '0', 10) - parseInt(a[1] || '0', 10))[0];
      return best ? best[0] : img.currentSrc || img.src;
    };
    const canMorph = false; // Chhaap: printed, not animated. No view-transition morph.
    let set = [];
    let at = 0;
    const fill = (quick) => {
      const img = set[at];
      big.alt = img.alt;
      big.width = img.naturalWidth || img.width;
      big.height = img.naturalHeight || img.height;
      big.src = quick ? (img.currentSrc || img.src) : largest(img);
      text.textContent = img.alt;
      count.textContent = set.length > 1 ? `${at + 1} / ${set.length}` : '';
      prev.hidden = next.hidden = set.length < 2;
    };
    const open = (img) => {
      set = $$('img', img.closest('.phs, .steps-ph'));
      at = set.indexOf(img);
      if (!canMorph) { fill(false); dialog.showModal(); return; }
      img.style.viewTransitionName = 'lb';
      const move = document.startViewTransition(() => {
        img.style.viewTransitionName = '';
        big.style.viewTransitionName = 'lb';
        fill(true);
        dialog.showModal();
      });
      move.finished.finally(() => { big.style.viewTransitionName = ''; fill(false); });
    };
    const shut = () => {
      const img = set[at];
      if (!canMorph || !img) { dialog.close(); return; }
      big.style.viewTransitionName = 'lb';
      const move = document.startViewTransition(() => {
        big.style.viewTransitionName = '';
        img.style.viewTransitionName = 'lb';
        dialog.close();
      });
      move.finished.finally(() => { img.style.viewTransitionName = ''; });
    };
    const go = (by) => {
      if (set.length < 2) return;
      at = (at + by + set.length) % set.length;
      fill(false);
    };

    thumbs.forEach((img) => {
      const b = el('button', 'zoom');
      b.type = 'button';
      b.setAttribute('aria-haspopup', 'dialog');
      img.replaceWith(b);
      b.append(img);
      b.addEventListener('click', () => open(img));
    });
    close.addEventListener('click', shut);
    prev.addEventListener('click', () => go(-1));
    next.addEventListener('click', () => go(1));
    dialog.addEventListener('cancel', (e) => { e.preventDefault(); shut(); });
    dialog.addEventListener('click', (e) => { if (e.target === dialog || e.target === figure) shut(); });
    dialog.addEventListener('close', () => set[at]?.closest('.zoom')?.focus());
    dialog.addEventListener('keydown', (e) => {
      if (e.key === 'ArrowLeft') go(-1);
      if (e.key === 'ArrowRight') go(1);
    });
    let downX = null;
    dialog.addEventListener('pointerdown', (e) => { downX = e.clientX; });
    dialog.addEventListener('pointerup', (e) => {
      if (downX === null) return;
      const moved = e.clientX - downX;
      downX = null;
      if (Math.abs(moved) > SWIPE_PX) go(moved < 0 ? 1 : -1);
    });
  };


  /* ---------- Planting: choose a plan, and the "who does what" table marks its column */
  const planChooser = () => {
    if (!main.classList.contains('planting')) return;
    const plans = $$('.plans li', main);
    const table = $('.side table', main);
    if (plans.length !== 2 || !table) return;
    const names = ['gold', 'premium'];
    let chosen = -1;
    const buttons = plans.map((li, i) => {
      const heading = $('h3', li);
      const b = Object.assign(document.createElement('button'), { className: 'plan-pick', type: 'button' });
      b.setAttribute('aria-pressed', 'false');
      b.append(...heading.childNodes);
      heading.append(b);
      b.addEventListener('click', () => {
        chosen = chosen === i ? -1 : i;
        buttons.forEach((other, k) => other.setAttribute('aria-pressed', String(k === chosen)));
        if (chosen < 0) delete main.dataset.plan; else main.dataset.plan = names[chosen];
      });
      return b;
    });
  };

  viewer();
  planChooser();
})();

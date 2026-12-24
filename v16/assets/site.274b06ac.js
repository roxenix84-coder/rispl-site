/* Royal Indian Sandalwood homepage. No libraries. Without JavaScript the page still reads, links and submits. */
(() => {
  'use strict';
  const $ = (s, e = document) => e.querySelector(s);
  const $$ = (s, e = document) => [...e.querySelectorAll(s)];
  const root = document.documentElement;
  const calm = matchMedia('(prefers-reduced-motion: reduce)').matches;
  const isPreview = location.protocol === 'file:' || Boolean($('meta[name=robots][content*=noindex]'));
  const SEND_LIMIT_MS = 15000;
  // Other languages put their words for these messages in the page; English needs none
  const words = JSON.parse($('#words')?.textContent || '{}');
  const say = (en) => words[en] || en;

  /* Header: solid once the page moves, hides going down, returns going up */
  const header = $('[data-header]');
  const menu = $('[data-menu]');
  const isOpen = () => header.classList.contains('is-open');
  let last = 0;
  const onScroll = () => {
    const y = scrollY;
    header.classList.toggle('is-solid', y > 40);
    if (Math.abs(y - last) > 8) {
      header.classList.toggle('is-hidden', y > last && y > 500 && !isOpen());
      last = y;
    }
  };
  addEventListener('scroll', onScroll, { passive: true });
  onScroll();

  /* Menus */
  const subs = $$('.has-sub > button');
  const closeSubs = (keep) => subs.forEach((b) => b !== keep && b.setAttribute('aria-expanded', 'false'));
  subs.forEach((b) => b.addEventListener('click', () => {
    closeSubs(b);
    b.setAttribute('aria-expanded', String(b.getAttribute('aria-expanded') !== 'true'));
  }));
  const setMenu = (open) => {
    header.classList.toggle('is-open', open);
    root.classList.toggle('menu-open', open);
    menu.setAttribute('aria-expanded', String(open));
    menu.textContent = open ? say('Close') : say('Menu');
  };
  menu.addEventListener('click', () => setMenu(!isOpen()));
  document.addEventListener('click', (e) => { if (!e.target.closest('.has-sub')) closeSubs(); });
  document.addEventListener('focusin', (e) => {
    if (!e.target.closest('.has-sub')) closeSubs();
    if (isOpen() && !header.contains(e.target)) setMenu(false);
  });
  $('nav', header).addEventListener('click', (e) => { if (e.target.closest('a')) { closeSubs(); setMenu(false); } });
  matchMedia('(min-width:1001px)').addEventListener('change', () => { closeSubs(); setMenu(false); });
  addEventListener('pageshow', (e) => { if (e.persisted) { closeSubs(); setMenu(false); } });
  document.addEventListener('keydown', (e) => {
    if (e.key !== 'Escape') return;
    const open = subs.find((b) => b.getAttribute('aria-expanded') === 'true');
    if (open) { closeSubs(); open.focus(); } else if (isOpen()) { setMenu(false); menu.focus(); }
  });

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

  const enq = $('[data-enq]');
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

/* v15: the life layer. Motion, depth and small interactions on top of a page that is already complete.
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
  const finePointer = matchMedia('(hover: hover) and (pointer: fine)').matches;
  const isGuide = main.classList.contains('hl-g'); // the Learn pages have their own kit

  const COUNT_MS = 900;
  const MAX_STAGGER = 6;
  const TILT_DEG = 3;
  const SWIPE_PX = 48;
  const CURSOR_EASE = 0.22;
  const INK_START = 0.88; // a quote starts inking when its top is this far down the screen
  const INK_END = 0.55;   // and is fully inked when its bottom is this far down
  const STRIP_GAIN = 0.06;
  const STRIP_MAX = 7;
  const MAGNET = 0.22;
  const MAGNET_MAX = 8;
  const pull = (offset) => Math.max(-MAGNET_MAX, Math.min(MAGNET_MAX, offset * MAGNET)).toFixed(1);

  /* ---------- arrivals: only things still below the screen start hidden, so nothing in view ever flashes */
  const arrivals = () => {
    // a wiped element has no visible area, which an IntersectionObserver reads as "not there", so positions are read on scroll instead
    let waiting = [];
    let queued = false;
    const check = () => {
      queued = false;
      const line = innerHeight * 0.9;
      waiting = waiting.filter((el) => {
        const box = el.getBoundingClientRect();
        if (box.top > line && box.bottom > 0) return true;
        el.classList.add('in');
        return false;
      });
    };
    const onScroll = () => { if (waiting.length && !queued) { queued = true; requestAnimationFrame(check); } };
    const isBelow = (el) => el.getBoundingClientRect().top > innerHeight * 0.92;
    const tag = (selector, cls) => {
      const order = new Map();
      $$(selector, main).filter(isBelow).forEach((el) => {
        const n = order.get(el.parentElement) || 0;
        order.set(el.parentElement, n + 1);
        el.style.setProperty('--i', String(Math.min(n, MAX_STAGGER)));
        el.classList.add(cls);
        waiting.push(el);
      });
    };
    tag('section h2', 'rv-wipe');
    tag('.who .ph, .phs .ph, .steps-ph .ph, .sand-pic, .fit .ph, .look .ph', 'rv-mask');
    tag('.ppl-grid li, .rev li + li, .steps li, .learn li, .plans li, .facts dl > div, .help dl > div', 'rv-land');
    const cloth = $('.cloth');
    if (cloth) waiting.push(cloth);
    addEventListener('scroll', onScroll, { passive: true });
    addEventListener('resize', onScroll);
    check();
  };

  /* ---------- numbers count up once. The real text is in the page and is put back at the end. */
  const countUp = () => {
    const box = $('.cloth dl');
    if (!box) return;
    const items = $$('dd', box).filter((dd) => /^[\d,]+\+?$/.test(dd.textContent.trim()));
    const run = (dd) => {
      const final = dd.textContent;
      const plus = final.trim().endsWith('+') ? '+' : '';
      const target = parseInt(final.replace(/\D/g, ''), 10);
      dd.style.minWidth = `${dd.offsetWidth}px`;
      const start = performance.now();
      const step = (now) => {
        const t = Math.min(1, (now - start) / COUNT_MS);
        const eased = 1 - (1 - t) ** 3;
        if (t < 1) {
          dd.textContent = Math.round(target * eased).toLocaleString('en-IN') + plus;
          requestAnimationFrame(step);
        } else dd.textContent = final;
      };
      requestAnimationFrame(step);
    };
    const io = new IntersectionObserver(([entry]) => {
      if (!entry.isIntersecting) return;
      io.disconnect();
      items.forEach(run);
    }, { threshold: 0.4 });
    io.observe(box);
  };

  /* ---------- big quotes ink in word by word as you read down. Words are only wrapped, never changed; a word once inked stays inked. */
  const inkWords = () => {
    const blocks = $$('.quote p, .rev li:first-child blockquote p, .say, .voice .big', main).map((block) => {
      const walker = document.createTreeWalker(block, NodeFilter.SHOW_TEXT);
      const texts = [];
      while (walker.nextNode()) texts.push(walker.currentNode);
      const words = [];
      texts.forEach((node) => {
        const parts = node.textContent.split(/(\s+)/);
        const piece = document.createDocumentFragment();
        parts.forEach((part) => {
          if (!part.trim()) { piece.append(part); return; }
          const span = Object.assign(document.createElement('span'), { className: 'sw', textContent: part });
          words.push(span);
          piece.append(span);
        });
        node.replaceWith(piece);
      });
      return { block, words, lit: 0 };
    });
    if (!blocks.length) return;
    let queued = false;
    const paint = () => {
      queued = false;
      const vh = innerHeight;
      const atEnd = scrollY + vh >= root.scrollHeight - 4;
      blocks.forEach((b) => {
        if (b.lit >= b.words.length) return;
        const box = b.block.getBoundingClientRect();
        const progress = atEnd ? 1 : (vh * INK_START - box.top) / (box.height + vh * (INK_START - INK_END));
        const lit = Math.max(b.lit, Math.min(b.words.length, Math.round(progress * b.words.length)));
        for (let i = b.lit; i < lit; i += 1) b.words[i].classList.add('on');
        b.lit = lit;
      });
    };
    addEventListener('scroll', () => { if (!queued) { queued = true; requestAnimationFrame(paint); } }, { passive: true });
    paint();
  };

  /* ---------- the moving strip runs faster while you scroll, then settles */
  const stripSpeed = () => {
    const lists = $$('[data-strip] ul');
    if (!lists.length) return;
    let lastY = scrollY;
    let rate = 1;
    let running = false;
    const tick = () => {
      const y = scrollY;
      const push = Math.min(STRIP_MAX, Math.abs(y - lastY) * STRIP_GAIN);
      lastY = y;
      rate += (1 + push - rate) * 0.12;
      lists.forEach((ul) => ul.getAnimations().forEach((a) => { a.playbackRate = rate; }));
      running = Math.abs(rate - 1) > 0.02 || push > 0;
      if (running) requestAnimationFrame(tick);
    };
    addEventListener('scroll', () => { if (!running) { running = true; requestAnimationFrame(tick); } }, { passive: true });
  };

  /* ---------- the emblem's pictures shift with the pointer, each at its own depth */
  const emblemDepth = () => {
    const hero = $('.hero');
    const art = hero && $('.emblem', hero);
    if (!art) return;
    let queued = false;
    let last = null;
    hero.addEventListener('pointermove', (e) => {
      last = e;
      if (queued) return;
      queued = true;
      requestAnimationFrame(() => {
        queued = false;
        const box = hero.getBoundingClientRect();
        art.style.setProperty('--px', (((last.clientX - box.left) / box.width) * 2 - 1).toFixed(3));
        art.style.setProperty('--py', (((last.clientY - box.top) / box.height) * 2 - 1).toFixed(3));
      });
    });
    hero.addEventListener('pointerleave', () => { art.style.removeProperty('--px'); art.style.removeProperty('--py'); });
  };

  /* ---------- buttons lean a little towards the pointer */
  const magnets = () => {
    $$('.btn').forEach((b) => {
      b.addEventListener('pointermove', (e) => {
        const box = b.getBoundingClientRect();
        b.style.setProperty('--bx', `${pull(e.clientX - box.left - box.width / 2)}px`);
        b.style.setProperty('--by', `${pull(e.clientY - box.top - box.height / 2)}px`);
      });
      b.addEventListener('pointerleave', () => { b.style.removeProperty('--bx'); b.style.removeProperty('--by'); });
    });
  };

  /* ---------- experiment: tiles lean towards the pointer */
  const tilt = () => {
    $$('.sv, .stages li, .asks li', main).forEach((el) => {
      el.classList.add('tilt');
      let queued = false;
      let last = null;
      const apply = () => {
        queued = false;
        if (!last) return;
        const box = el.getBoundingClientRect();
        const x = ((last.clientX - box.left) / box.width) * 2 - 1;
        const y = ((last.clientY - box.top) / box.height) * 2 - 1;
        el.style.setProperty('--mx', x.toFixed(3));
        el.style.setProperty('--my', y.toFixed(3));
        el.style.setProperty('--ry', `${(x * TILT_DEG).toFixed(2)}deg`);
        el.style.setProperty('--rx', `${(-y * TILT_DEG).toFixed(2)}deg`);
      };
      el.addEventListener('pointermove', (e) => {
        last = e;
        el.classList.add('is-tilting');
        if (!queued) { queued = true; requestAnimationFrame(apply); }
      });
      el.addEventListener('pointerleave', () => {
        last = null;
        el.classList.remove('is-tilting');
        ['--mx', '--my', '--rx', '--ry'].forEach((p) => el.style.removeProperty(p));
      });
    });
  };

  /* ---------- experiment: a soft dot follows the pointer */
  const cursor = () => {
    const dot = Object.assign(document.createElement('div'), { className: 'cur' });
    dot.setAttribute('aria-hidden', 'true');
    document.body.append(dot);
    let tx = 0, ty = 0, x = 0, y = 0, moving = false;
    const follow = () => {
      x += (tx - x) * CURSOR_EASE;
      y += (ty - y) * CURSOR_EASE;
      dot.style.transform = `translate3d(${x.toFixed(1)}px,${y.toFixed(1)}px,0)`;
      moving = Math.abs(tx - x) + Math.abs(ty - y) > 0.3;
      if (moving) requestAnimationFrame(follow);
    };
    addEventListener('pointermove', (e) => {
      if (e.pointerType !== 'mouse') return;
      tx = e.clientX; ty = e.clientY;
      if (!dot.classList.contains('is-on')) { x = tx; y = ty; dot.classList.add('is-on'); }
      const over = e.target instanceof Element ? e.target : null;
      const zoom = Boolean(over?.closest('.zoom'));
      dot.classList.toggle('is-zoom', zoom);
      dot.classList.toggle('is-link', !zoom && Boolean(over?.closest('a, button, summary, label, input, select, textarea')));
      if (!moving) { moving = true; requestAnimationFrame(follow); }
    }, { passive: true });
    document.addEventListener('pointerleave', () => dot.classList.remove('is-on'));
    addEventListener('blur', () => dot.classList.remove('is-on'));
  };

  /* ---------- hero emblem: name the picture, and press its tile again when you land on it */
  const emblem = () => {
    const press = $('.press');
    const links = $$('.emblem a', press || main);
    if (!press || !links.length) return;
    const chip = Object.assign(document.createElement('span'), { className: 'chip' });
    chip.setAttribute('aria-hidden', 'true');
    press.append(chip);
    const show = (a) => {
      const frame = press.getBoundingClientRect();
      const box = a.getBoundingClientRect();
      chip.textContent = a.getAttribute('aria-label');
      chip.style.left = `${box.left + box.width / 2 - frame.left}px`;
      chip.style.top = `${box.top - frame.top}px`;
      chip.classList.add('is-on');
    };
    const hide = () => chip.classList.remove('is-on');
    links.forEach((a) => {
      a.addEventListener('pointerenter', () => show(a));
      a.addEventListener('focus', () => show(a));
      a.addEventListener('pointerleave', hide);
      a.addEventListener('blur', hide);
      a.addEventListener('click', () => {
        hide();
        const target = document.getElementById((a.getAttribute('href') || '').split('#')[1] || '');
        if (!target || calm) return;
        target.classList.remove('re-press');
        requestAnimationFrame(() => target.classList.add('re-press'));
        setTimeout(() => target.classList.remove('re-press'), 1600);
      });
    });
  };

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
    const canMorph = !calm && typeof document.startViewTransition === 'function';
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

  /* ---------- the form counts what you have answered */
  const formPips = () => {
    const form = $('[data-enq]');
    const intro = form && $('h3 + p', form);
    if (!intro) return;
    const fields = ['name', 'phone', 'place', 'need', 'acres'].map((n) => form.elements[n]).filter(Boolean);
    const pips = Object.assign(document.createElement('div'), { className: 'pips' });
    pips.setAttribute('aria-hidden', 'true');
    fields.forEach(() => pips.append(document.createElement('i')));
    intro.after(pips);
    const update = () => {
      const done = fields.filter((f) => f.value.trim() !== '').length;
      [...pips.children].forEach((pip, i) => pip.classList.toggle('on', i < done));
    };
    form.addEventListener('input', update);
    form.addEventListener('change', update);
    form.addEventListener('reset', () => setTimeout(update));
    update();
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
  formPips();
  planChooser();
  emblem();
  if (calm) return;
  root.classList.add('lf-on');
  if (!isGuide) { arrivals(); inkWords(); }
  countUp();
  stripSpeed();
  if (finePointer) { tilt(); cursor(); emblemDepth(); magnets(); }
})();

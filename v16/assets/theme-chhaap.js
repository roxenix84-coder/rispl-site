/* theme-chhaap.js: the shared behaviours of the Chhaap theme, on the home page and every English inner page.
   Header and menus, the hero stamp (home only), stamped heading motifs, the moving strip with Pause, the photo viewer,
   client video cards, the auto slider, scroll boxes. Forms are in forms-chhaap.js. Every part looks for its data- hook and does nothing if it is absent. */
(() => {
  'use strict';
  const $ = (s, e = document) => e.querySelector(s);
  const $$ = (s, e = document) => [...e.querySelectorAll(s)];
  const root = document.documentElement;
  /* Inner pages carry the theme classes with a c- prefix (body.chhaap); the home page keeps the plain names. */
  const C = document.body.classList.contains('chhaap') ? 'c-' : '';
  const q = (n) => `.${C}${n}`;
  const calm = matchMedia('(prefers-reduced-motion: reduce)').matches;
  /* Words for Hindi and Kannada pages: the page's #words json maps the English phrase to its own words; English pages have none and get the phrase itself. */
  const words = JSON.parse(document.getElementById('words')?.textContent || '{}');
  const say = (en) => words[en] || en;
  const fill = (en, vars) => say(en).replace(/\{(\w+)\}/g, (_, k) => vars[k]);

  /* The press: lower, press, lift. Starts once fonts and the block are ready, then stays printed. */
  const startStamp = () => { root.classList.add('go'); };
  if (calm) {
    root.classList.remove('pre');
  } else {
    const block = $('.block');
    const ready = block && !block.complete
      ? new Promise((done) => { block.addEventListener('load', done, { once: true }); block.addEventListener('error', done, { once: true }); })
      : Promise.resolve();
    Promise.race([ready, new Promise((done) => setTimeout(done, 500))]).then(() => requestAnimationFrame(startStamp));
  }

  /* Header: hides going down, returns going up, always on focus */
  const header = $('[data-header]');
  const menu = $('[data-menu]');
  const isOpen = () => Boolean(header) && header.classList.contains('is-open');
  let last = 0;
  if (header) {
    addEventListener('scroll', () => {
      const y = scrollY;
      if (Math.abs(y - last) < 8) return;
      header.classList.toggle('is-hidden', y > last && y > 480 && !isOpen());
      if (header.classList.contains('is-hidden')) closeLang(false);
      last = y;
    }, { passive: true });
    header.addEventListener('focusin', () => header.classList.remove('is-hidden'));
  }

  /* Language control: a plain <details> (works without script). Script adds Escape, click outside, focus leaving, arrow keys. */
  const langBox = $('[data-lang-menu] details');
  const langBtn = langBox && $('summary', langBox);
  const langLinks = langBox ? $$('a', langBox) : [];
  const closeLang = (back) => { if (langBox && langBox.open) { langBox.open = false; if (back) langBtn.focus(); } };
  const openLangAt = (i) => { langBox.open = true; (langLinks[i] || langLinks[0]).focus(); };
  if (langBox) {
    document.addEventListener('click', (e) => { if (!langBox.contains(e.target)) closeLang(false); });
    langBox.addEventListener('focusout', (e) => { if (e.relatedTarget && !langBox.contains(e.relatedTarget)) closeLang(false); });
    langBtn.addEventListener('keydown', (e) => {
      if (e.key === 'ArrowDown') { e.preventDefault(); openLangAt(Math.max(0, langLinks.findIndex((a) => a.hasAttribute('aria-current')))); }
    });
    langBox.addEventListener('keydown', (e) => {
      const i = langLinks.indexOf(document.activeElement);
      if (i < 0) return;
      const to = { ArrowDown: (i + 1) % langLinks.length, ArrowUp: (i - 1 + langLinks.length) % langLinks.length, Home: 0, End: langLinks.length - 1 }[e.key];
      if (to !== undefined) { e.preventDefault(); langLinks[to].focus(); }
    });
  }

  /* Menus */
  const subs = $$('.has-sub > button');
  const closeSubs = (keep) => subs.forEach((b) => { if (b !== keep) b.setAttribute('aria-expanded', 'false'); });
  subs.forEach((b) => b.addEventListener('click', () => {
    closeSubs(b);
    closeLang(false);
    b.setAttribute('aria-expanded', String(b.getAttribute('aria-expanded') !== 'true'));
  }));
  const setMenu = (open) => {
    if (!header || !menu) return;
    header.classList.toggle('is-open', open);
    root.classList.toggle('menu-open', open);
    menu.setAttribute('aria-expanded', String(open));
    menu.textContent = open ? say('Close') : say('Menu');
    if (open) { header.classList.remove('is-hidden'); closeLang(false); }
  };
  if (menu) menu.addEventListener('click', () => setMenu(!isOpen()));
  document.addEventListener('click', (e) => { if (!e.target.closest('.has-sub')) closeSubs(); });
  document.addEventListener('focusin', (e) => {
    if (!e.target.closest('.has-sub')) closeSubs();
    if (isOpen() && !header.contains(e.target)) setMenu(false);
  });
  addEventListener('pageshow', (e) => { if (e.persisted) { closeSubs(); setMenu(false); } });
  const navEl = $('#nav');
  if (navEl) navEl.addEventListener('click', (e) => { if (e.target.closest('a')) { closeSubs(); setMenu(false); } });
  matchMedia('(min-width:1181px)').addEventListener('change', () => { closeSubs(); setMenu(false); });
  document.addEventListener('keydown', (e) => {
    if (e.key !== 'Escape') return;
    if (langBox && langBox.open) { closeLang(true); return; }
    const open = subs.find((b) => b.getAttribute('aria-expanded') === 'true');
    if (open) { closeSubs(); open.focus(); } else if (isOpen()) { setMenu(false); if (menu) menu.focus(); }
  });

  /* Each heading motif is pressed once as it arrives */
  const stamps = $$(q('stamp'));
  if ('IntersectionObserver' in window && !calm) {
    const io = new IntersectionObserver((list) => list.forEach(({ isIntersecting, target }) => {
      if (isIntersecting) { target.classList.add('is-seen'); io.unobserve(target); }
    }), { threshold: 0.6 });
    stamps.forEach((el) => io.observe(el));
  } else {
    stamps.forEach((el) => el.classList.add('is-seen'));
  }

  /* The six steps run slowly across the cloth. The real list stays for everyone; two hidden copies do the moving.
     Pause button; rests under the pointer or focus and when off screen. */
  const loop = $('[data-loop]');
  const pauseBtn = loop && $(q('pp'), loop);
  if (loop && pauseBtn && !calm) {
    const ol = $('ol', loop);
    const copy = () => { const c = ol.cloneNode(true); c.setAttribute('aria-hidden', 'true'); return c; };
    ol.after(copy(), copy());
    ol.classList.add('vh');
    loop.classList.add('run');
    pauseBtn.hidden = false;
    pauseBtn.addEventListener('click', () => {
      const off = loop.classList.toggle('off');
      pauseBtn.textContent = off ? say('Play') : say('Pause');
    });
    if ('IntersectionObserver' in window) {
      new IntersectionObserver(([entry]) => loop.classList.toggle('away', !entry.isIntersecting)).observe(loop);
    }
  }

  /* Photo viewer for the work albums */
  const triggers = $$('[data-open]');
  const dlg = document.createElement('dialog');
  if (triggers.length && typeof dlg.showModal === 'function') {
    const icon = (d) => `<svg viewBox="0 0 24 24" aria-hidden="true"><path d="${d}"/></svg>`;
    dlg.className = 'lbx';
    dlg.setAttribute('aria-label', say('Photo viewer'));
    dlg.innerHTML = '<figure><img alt="" src="data:image/gif;base64,R0lGODlhAQABAIAAAAAAAP///yH5BAEAAAAALAAAAAABAAEAAAIBRAA7"><figcaption><span class="cap"></span><b class="cnt"></b></figcaption></figure>'
      + `<button type="button" class="${C}x" aria-label="${say('Close')}">${icon('M6 6l12 12M18 6L6 18')}</button>`
      + `<button type="button" class="${C}pv" aria-label="${say('Previous photo')}">${icon('M15 5l-7 7 7 7')}</button>`
      + `<button type="button" class="${C}nx" aria-label="${say('Next photo')}">${icon('M9 5l7 7-7 7')}</button>`;
    document.body.append(dlg);
    const img = $('img', dlg), cap = $('.cap', dlg), cnt = $('.cnt', dlg);
    const ctl = [$(q('x'), dlg), $(q('pv'), dlg), $(q('nx'), dlg)];
    let at = 0, opener = null;
    const show = (n) => {
      at = (n + triggers.length) % triggers.length;
      const t = triggers[at], im = $('img', t);
      img.src = im.currentSrc || im.src;
      img.alt = im.alt;
      img.style.maxWidth = `${im.getAttribute('width')}px`;
      cap.textContent = t.dataset.cap;
      cnt.textContent = fill('{n} of {total}', { n: at + 1, total: triggers.length });
    };
    triggers.forEach((t, n) => t.addEventListener('click', () => { opener = t; show(n); dlg.showModal(); root.style.overflow = 'hidden'; }));
    ctl[0].addEventListener('click', () => dlg.close());
    ctl[1].addEventListener('click', () => show(at - 1));
    ctl[2].addEventListener('click', () => show(at + 1));
    dlg.addEventListener('keydown', (e) => {
      if (e.key === 'ArrowLeft') { e.preventDefault(); show(at - 1); }
      else if (e.key === 'ArrowRight') { e.preventDefault(); show(at + 1); }
      else if (e.key === 'Tab') {
        e.preventDefault();
        const i = ctl.indexOf(document.activeElement);
        ctl[e.shiftKey ? (i <= 0 ? ctl.length - 1 : i - 1) : (i === ctl.length - 1 ? 0 : i + 1)].focus();
      }
    });
    let sx = 0, sy = 0, live = false;
    dlg.addEventListener('touchstart', (e) => { live = e.touches.length === 1; if (live) { sx = e.touches[0].clientX; sy = e.touches[0].clientY; } }, { passive: true });
    dlg.addEventListener('touchend', (e) => {
      if (!live || !e.changedTouches.length) return;
      live = false;
      const dx = e.changedTouches[0].clientX - sx, dy = e.changedTouches[0].clientY - sy;
      if (Math.abs(dx) > 48 && Math.abs(dx) > Math.abs(dy) * 1.5) show(dx < 0 ? at + 1 : at - 1);
    }, { passive: true });
    $('figure', dlg).addEventListener('click', (e) => { if (e.target === e.currentTarget) dlg.close(); });
    dlg.addEventListener('close', () => { root.style.overflow = ''; if (opener) opener.focus(); });
  }

  /* Client videos: at rest only the poster, a name and one Play button; the native bar appears once a video plays.
     Never autoplay, only one plays at a time. Without script the video keeps its native controls. */
  const videos = $$('[data-vid] video');
  videos.forEach((v) => {
    const box = v.parentElement;
    const name = v.getAttribute('aria-label').replace(/^Video: /, '');
    const b = document.createElement('button');
    b.type = 'button';
    b.className = `${C}play`;
    b.setAttribute('aria-label', fill('Play video: {name}', { name }));
    b.innerHTML = '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M7 4.5v15l13-7.5z"/></svg>' + say('Play');
    box.append(b);
    v.controls = false;
    const rest = () => { box.classList.remove('is-playing'); v.controls = false; };
    b.addEventListener('click', () => {
      v.controls = true;
      box.classList.add('is-playing');
      v.play().then(() => v.focus()).catch(rest);
    });
    v.addEventListener('play', () => {
      v.controls = true;
      box.classList.add('is-playing');
      videos.forEach((o) => { if (o !== v && !o.paused) o.pause(); });
    });
    v.addEventListener('ended', () => { rest(); v.load(); });
  });

  /* Sandaura slideshow: one plate at a time, a printed cross-fade every 5 s. Pauses on hover, focus, hidden tab and
     off screen; Pause/Play button; no auto-advance under reduced motion; loops; swipe, arrow keys, Previous / Next. */
  $$('[data-show]').forEach((show) => {
    const row = $(q('slides'), show), slides = $$(q('slide'), row);
    const ctl = $(q('show-ctl'), show), prev = $(q('pv'), ctl), next = $(q('nx'), ctl), pos = $(q('pos'), ctl);
    const pp = $('[data-pp]', ctl), sayEl = $('[data-say]', ctl), total = slides.length;
    const EVERY = 5000;
    let at = 0, timer = 0, userPaused = false, held = false, away = document.hidden, offscreen = false, forced = false;
    show.classList.add('is-fade');
    ctl.hidden = false;
    row.setAttribute('aria-label', say('Sandaura photos, use the arrow keys'));
    const paint = () => {
      slides.forEach((s, n) => { s.classList.toggle('on', n === at); s.setAttribute('aria-hidden', String(n !== at)); });
      pos.textContent = fill('{n} of {total}', { n: at + 1, total });
    };
    const running = () => !calm && !userPaused && !away && !offscreen && (forced || !held);
    const arm = () => {
      clearTimeout(timer);
      if (running()) timer = setTimeout(() => { at = (at + 1) % total; paint(); arm(); }, EVERY);
    };
    const go = (n) => { at = ((n % total) + total) % total; paint(); sayEl.textContent = fill('{n} of {total}', { n: at + 1, total }); arm(); };
    const label = () => {
      const label = $('span', pp);
      label.textContent = userPaused ? say('Play') : say('Pause');
      pp.classList.toggle('is-paused', userPaused);
    };
    if (calm) pp.hidden = true;
    prev.addEventListener('click', () => go(at - 1));
    next.addEventListener('click', () => go(at + 1));
    pp.addEventListener('click', () => { userPaused = !userPaused; forced = !userPaused; label(); arm(); });
    show.addEventListener('keydown', (e) => {
      if (e.target !== row) return;
      if (e.key === 'ArrowLeft') { e.preventDefault(); go(at - 1); }
      if (e.key === 'ArrowRight') { e.preventDefault(); go(at + 1); }
      if (e.key === 'Home') { e.preventDefault(); go(0); }
      if (e.key === 'End') { e.preventDefault(); go(total - 1); }
    });
    let sx = 0, sy = 0;
    row.addEventListener('touchstart', (e) => { sx = e.touches[0].clientX; sy = e.touches[0].clientY; }, { passive: true });
    row.addEventListener('touchend', (e) => {
      const dx = e.changedTouches[0].clientX - sx, dy = e.changedTouches[0].clientY - sy;
      if (Math.abs(dx) > 40 && Math.abs(dx) > Math.abs(dy) * 1.4) go(dx < 0 ? at + 1 : at - 1);
    }, { passive: true });
    show.addEventListener('mouseenter', () => { held = true; arm(); });
    show.addEventListener('mouseleave', () => { held = false; forced = false; arm(); });
    show.addEventListener('focusin', () => { held = true; arm(); });
    show.addEventListener('focusout', (e) => { if (!show.contains(e.relatedTarget)) { held = false; forced = false; arm(); } });
    document.addEventListener('visibilitychange', () => { away = document.hidden; arm(); });
    if ('IntersectionObserver' in window) {
      new IntersectionObserver((en) => { offscreen = !en[0].isIntersecting; arm(); }, { threshold: 0.25 }).observe(show);
    }
    paint(); label(); arm();
  });

  /* Wide tables and other scroll boxes can be reached by keyboard */
  $$('.c-scroll').forEach((box) => { if (box.scrollWidth > box.clientWidth + 1) box.tabIndex = 0; });
})();

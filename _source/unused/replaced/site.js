/* Royal Indian Sandalwood: homepage behaviour. No dependencies. Everything is readable and usable without it. */
(() => {
  const $$ = (s, e = document) => [...e.querySelectorAll(s)];
  const calm = matchMedia('(prefers-reduced-motion: reduce)').matches;

  // Header: solid after the first screen, hides going down, returns going up
  const header = document.querySelector('[data-header]');
  const menu = document.querySelector('[data-menu]');
  let last = 0;
  let shown = '';
  const onScroll = () => {
    const y = scrollY;
    header.classList.toggle('is-solid', y > 40);
    if (Math.abs(y - last) > 8) {
      header.classList.toggle('is-hidden', y > last && y > 500 && !header.classList.contains('is-open'));
      last = y;
    }
    const depth = Math.min(y / innerHeight, 1.5).toFixed(3);
    if (!calm && depth !== shown) document.documentElement.style.setProperty('--scroll', shown = depth);
  };
  addEventListener('scroll', onScroll, { passive: true });
  onScroll();

  // Menus
  const subs = $$('.has-sub > button');
  const closeSubs = (keep) => subs.forEach((b) => b !== keep && b.setAttribute('aria-expanded', 'false'));
  subs.forEach((b) => b.addEventListener('click', () => {
    closeSubs(b);
    b.setAttribute('aria-expanded', String(b.getAttribute('aria-expanded') !== 'true'));
  }));
  const setMenu = (open) => {
    header.classList.toggle('is-open', open);
    menu.setAttribute('aria-expanded', String(open));
    menu.textContent = open ? 'Close' : 'Menu';
    document.documentElement.classList.toggle('menu-open', open);
  };
  menu.addEventListener('click', () => setMenu(menu.getAttribute('aria-expanded') !== 'true'));
  document.addEventListener('click', (e) => { if (!e.target.closest('.has-sub')) closeSubs(); });
  document.addEventListener('focusin', (e) => { if (!e.target.closest('.has-sub')) closeSubs(); });
  header.querySelector('nav').addEventListener('click', (e) => { if (e.target.closest('a')) { closeSubs(); setMenu(false); } });
  matchMedia('(min-width:1001px)').addEventListener('change', () => { closeSubs(); setMenu(false); });
  document.addEventListener('keydown', (e) => {
    if (e.key !== 'Escape') return;
    const open = subs.find((b) => b.getAttribute('aria-expanded') === 'true');
    if (open) { closeSubs(); open.focus(); } else if (header.classList.contains('is-open')) { setMenu(false); menu.focus(); }
  });

  // Tabs
  $$('[role=tablist]').forEach((list) => {
    const tabs = $$('[role=tab]', list);
    const pick = (t, focus) => {
      tabs.forEach((x) => {
        const on = x === t;
        x.setAttribute('aria-selected', String(on));
        x.tabIndex = on ? 0 : -1;
        document.getElementById(x.getAttribute('aria-controls')).hidden = !on;
      });
      if (focus) t.focus();
    };
    tabs.forEach((t, i) => {
      t.addEventListener('click', () => pick(t));
      t.addEventListener('keydown', (e) => {
        const d = { ArrowRight: 1, ArrowDown: 1, ArrowLeft: -1, ArrowUp: -1 }[e.key];
        if (d) { e.preventDefault(); pick(tabs[(i + d + tabs.length) % tabs.length], true); }
      });
    });
    pick(tabs[0]);
  });

  // Mark sections as seen, for the few pictures that uncover themselves
  if ('IntersectionObserver' in window && !calm) {
    const io = new IntersectionObserver((list) => list.forEach((e) => { if (e.isIntersecting) { e.target.classList.add('is-seen'); io.unobserve(e.target); } }), { threshold: 0.15 });
    $$('[data-see]').forEach((e) => io.observe(e));
  } else $$('[data-see]').forEach((e) => e.classList.add('is-seen'));

  // Background film: plays only if the visitor hasn't asked for less motion or data, and always has a pause button
  $$('[data-film]').forEach((box) => {
    const v = box.querySelector('video');
    const b = box.querySelector('button');
    const show = () => { if (!box.querySelector('.is-still')) b.textContent = v.paused ? 'Play film' : 'Pause film'; };
    const play = () => { if (!v.src) v.src = v.dataset.src; v.play().catch(() => {}); };
    b.hidden = false;
    b.addEventListener('click', () => (v.paused ? play() : v.pause()));
    ['play', 'pause'].forEach((e) => v.addEventListener(e, show));
    if (!calm && !(navigator.connection && navigator.connection.saveData)) play();
  });

  // Newsletter: posts to the form's address. Opened from a folder there is nothing to post to, so it only shows the message.
  $$('[data-news]').forEach((f) => f.addEventListener('submit', async (e) => {
    e.preventDefault();
    const input = f.querySelector('input');
    const msg = f.querySelector('.msg');
    const button = f.querySelector('button');
    const say = (text) => { msg.hidden = false; msg.textContent = text; };
    const ok = input.checkValidity();
    input.setAttribute('aria-invalid', String(!ok));
    if (!ok) { say('Please check your email address. It should look like name@example.com.'); input.focus(); return; }
    button.disabled = true;
    try {
      if (location.protocol !== 'file:') {
        const answer = await fetch(f.action, { method: 'POST', body: new FormData(f) });
        if (!answer.ok) throw new Error(answer.status);
      }
      say('You’ll get our next newsletter by email.');
      input.value = '';
    } catch { say('Sorry, that didn’t go through. Please try again.'); }
    button.disabled = false;
  }));

  // Preview only: opened from a folder, other pages don't exist yet
  if (location.protocol === 'file:') document.addEventListener('click', (e) => {
    const a = e.target.closest('a[href^="/"], a[href="#"]');
    if (a) e.preventDefault();
  });
})();

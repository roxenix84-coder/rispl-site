/* where.js: the bar under the header on phones and small screens names the part being read ("03  Water and fencing")
   and opens the page's map. Without this file the bar is still a plain "On this page" list that opens and closes. */
(() => {
  'use strict';
  const bar = document.querySelector('.where');
  if (!bar) return;
  const box = bar.querySelector('details'), num = bar.querySelector('.where-n'), name = bar.querySelector('.where-t');
  const links = [...bar.querySelectorAll('ol a')];
  const parts = links.map((a) => document.getElementById(a.hash.slice(1)));
  const first = name.textContent;
  const READ_AT = 0.3;   /* a part is "being read" once its top passes this share of the screen */
  let here = -2;

  const show = (n) => {
    if (n === here) return;
    here = n;
    links.forEach((a, i) => (i === n ? a.setAttribute('aria-current', 'location') : a.removeAttribute('aria-current')));
    num.textContent = n < 0 ? '' : links[n].querySelector('b').textContent;
    name.textContent = n < 0 ? first : links[n].querySelector('span').textContent;
    bar.classList.toggle('is-reading', n >= 0);
  };

  const update = () => {
    const line = innerHeight * READ_AT;
    let n = -1;
    parts.forEach((part, i) => { if (part && part.getBoundingClientRect().top <= line) n = i; });
    show(n);
  };

  let waiting = false;
  const soon = () => { if (waiting) return; waiting = true; requestAnimationFrame(() => { waiting = false; update(); }); };
  addEventListener('scroll', soon, { passive: true });
  addEventListener('resize', soon);
  links.forEach((a) => a.addEventListener('click', () => { box.open = false; }));
  document.addEventListener('click', (e) => { if (box.open && !bar.contains(e.target)) box.open = false; });
  addEventListener('keydown', (e) => { if (e.key === 'Escape' && box.open) { box.open = false; box.querySelector('summary').focus(); } });
  update();
})();

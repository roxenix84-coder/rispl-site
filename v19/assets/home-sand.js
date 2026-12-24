/* home-sand.js: the Sandaura running strip on the home page.
   One row of product photos that moves slowly to the left and loops without a seam (the row is doubled; the copy is hidden
   from assistive technology). No visible buttons.
   It stops (WCAG 2.2.2): while anything in it has keyboard focus, after a finger tap (tap again to run), and with a
   Pause/Play button that stays invisible until it takes keyboard focus.
   Under reduced motion, and without script, nothing runs: the row can be scrolled sideways by hand (css). */
(() => {
  'use strict';
  const gal = document.querySelector('[data-gal]');
  const run = gal?.querySelector('.gal-run');
  const row = run?.querySelector('ul');
  if (!row || row.children.length < 2) return;
  if (matchMedia('(prefers-reduced-motion: reduce)').matches) return;
  const words = JSON.parse(document.getElementById('words')?.textContent || '{}');
  const say = (en) => words[en] || en;
  const SPEED = 55;   /* pixels a second */
  [...row.children].forEach((li) => {
    const copy = li.cloneNode(true);
    copy.setAttribute('aria-hidden', 'true');
    copy.querySelectorAll('img').forEach((img) => { img.alt = ''; });
    copy.querySelectorAll('a').forEach((a) => { a.tabIndex = -1; });
    row.appendChild(copy);
  });
  const pace = () => run.style.setProperty('--dur', `${Math.max(20, Math.round(row.scrollWidth / 2 / SPEED))}s`);
  run.removeAttribute('tabindex');
  run.classList.add('is-run');
  pace();
  addEventListener('resize', pace);
  addEventListener('load', pace);
  const btn = gal.querySelector('.gal-pp');
  let focus = false, tapped = false, userPaused = false;
  const hold = () => gal.classList.toggle('is-held', focus || tapped || userPaused);
  const label = () => { if (btn) btn.textContent = say(userPaused ? 'Play' : 'Pause'); };
  if (btn) {
    btn.hidden = false;
    label();
    btn.addEventListener('click', () => { userPaused = !userPaused; label(); hold(); });
  }
  gal.addEventListener('focusin', () => { focus = true; hold(); });
  gal.addEventListener('focusout', (e) => { if (!gal.contains(e.relatedTarget)) { focus = false; hold(); } });
  /* A finger tap holds the strip still; the next tap lets it run again. */
  gal.addEventListener('click', (e) => {
    if ((e.pointerType === 'touch' || e.pointerType === 'pen') && !e.target.closest('button,a')) { tapped = !tapped; hold(); }
  });
})();

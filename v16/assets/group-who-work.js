/* group: who-work. Filter for the Our Work cards. Without this script every card shows and the chips stay hidden. */
(() => {
  'use strict';
  /* Hindi and Kannada pages carry their own words in the #words json (as theme-chhaap.js reads them); English pages have none. */
  const words = JSON.parse(document.getElementById('words')?.textContent || '{}');
  const say_ = (en) => words[en] || en;
  const pick = document.querySelector('[data-ww-pick]');
  if (!pick) return;
  const list = pick.parentElement;
  const buttons = [...pick.querySelectorAll('button')];
  const items = [...list.querySelectorAll('[data-kind]')];
  const say = document.createElement('p');
  say.className = 'vh';
  say.setAttribute('role', 'status');
  pick.after(say);
  const show = (kind) => {
    buttons.forEach((b) => b.setAttribute('aria-pressed', String(b.dataset.ww === kind)));
    items.forEach((el) => { el.hidden = kind !== 'all' && el.dataset.kind !== kind; });
    const n = items.filter((el) => !el.hidden).length;
    say.textContent = say_('Showing {n} of {total} projects').replace('{n}', n).replace('{total}', items.length);
  };
  pick.hidden = false;
  pick.addEventListener('click', (e) => {
    const b = e.target.closest('button');
    if (!b) return;
    show(b.dataset.ww);
    const url = new URL(location.href);
    if (b.dataset.ww === 'all') url.searchParams.delete('show'); else url.searchParams.set('show', b.dataset.ww);
    history.replaceState(null, '', url);
  });
  const asked = new URLSearchParams(location.search).get('show');
  if (buttons.some((b) => b.dataset.ww === asked)) show(asked);
})();

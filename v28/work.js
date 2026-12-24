/* work.js: the filter on Our Work, in the older page's four words: who the project was planted for.
   Without this file the buttons stay hidden and every project is listed. The choice is kept in the address (?for=). */
(() => {
  'use strict';
  const pick = document.querySelector('.ow-pick'), list = document.querySelector('.ow');
  if (!pick || !list) return;
  const KEY = 'for';
  const buttons = [...pick.querySelectorAll('button')], rows = [...list.children];
  const kinds = buttons.map((button) => button.dataset.for);
  const stateOf = (row) => row.querySelector('.ow-s');

  /* what the address asks for; anything it does not know means every project */
  const asked = () => {
    const want = new URLSearchParams(location.search).get(KEY) || '';
    return kinds.includes(want) ? want : '';
  };

  const remember = (kind) => {
    const url = new URL(location.href);
    if (kind) url.searchParams.set(KEY, kind); else url.searchParams.delete(KEY);
    /* a page opened straight from a folder may refuse a new address: the filter itself still works, only the address stays as it was */
    try { history.replaceState(history.state, '', url); } catch (refused) { pick.dataset.address = 'kept'; }
  };

  /* Hide the rows that are not asked for. A State is named on its first row still showing, so a State with no project
     left has no heading; the prints are dealt into their two columns again, so two neighbours never share one. */
  const show = (kind) => {
    let last = '', shown = 0;
    rows.forEach((row) => {
      row.hidden = kind !== '' && row.dataset.kind !== kind;
      if (row.hidden) return;
      const label = stateOf(row), first = label.textContent !== last;
      row.classList.toggle('ow-new', first);
      label.classList.toggle('vh', !first);
      row.classList.toggle('ow-b', shown % 2 === 1);
      last = label.textContent; shown += 1;
    });
    buttons.forEach((button) => button.setAttribute('aria-pressed', String(button.dataset.for === kind)));
    dispatchEvent(new Event('resize')); /* the light finds its row again (hand.js follows a resize) */
  };

  buttons.forEach((button) => button.addEventListener('click', () => { show(button.dataset.for); remember(button.dataset.for); }));
  addEventListener('popstate', () => show(asked()));
  pick.hidden = false;
  show(asked());
})();

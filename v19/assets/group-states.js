/* group-states.js: small helpers for the States pages. Everything works without it; it only adds shortcuts. */
(function () {
  'use strict';

  // Share: copy the page's short answer, or send it by WhatsApp
  document.querySelectorAll('[data-share]').forEach(function (box) {
    var lead = document.querySelector('main .lead');
    var text = (lead ? lead.textContent.trim() + ' ' : '') + location.href;
    var wa = box.querySelector('[data-wa]');
    var copy = box.querySelector('[data-copy]');
    var toast = box.querySelector('[data-toast]');
    if (wa) { wa.href = 'https://wa.me/?text=' + encodeURIComponent(text); }
    box.hidden = false;
    if (!copy) { return; }
    copy.addEventListener('click', function () {
      function done() {
        if (!toast) { return; }
        toast.setAttribute('data-on', '');
        setTimeout(function () { toast.removeAttribute('data-on'); }, 2200);
      }
      if (navigator.clipboard && window.isSecureContext) {
        navigator.clipboard.writeText(text).then(done, function () {});
        return;
      }
      var ta = document.createElement('textarea');
      ta.value = text; ta.setAttribute('readonly', ''); ta.style.position = 'fixed'; ta.style.opacity = '0';
      document.body.appendChild(ta); ta.select();
      try { if (document.execCommand('copy')) { done(); } } catch (e) { /* nothing to do */ }
      document.body.removeChild(ta);
    });
  });

  // Filter: a list of items with data-tags (and optional search on data-q)
  document.querySelectorAll('[data-lf]').forEach(function (root) {
    var ui = root.querySelector('[data-lf-ui]');
    if (!ui) { return; }
    ui.hidden = false;
    var items = Array.prototype.slice.call(root.querySelectorAll('[data-lf-item]'));
    var chips = Array.prototype.slice.call(ui.querySelectorAll('[data-f]'));
    var q = ui.querySelector('[data-lf-q]');
    var n = ui.querySelector('[data-lf-n]');
    var clear = ui.querySelector('[data-lf-clear]');
    var none = root.querySelector('[data-lf-none]');
    var state = {};
    function apply() {
      var term = q ? q.value.trim().toLowerCase() : '';
      var shown = 0;
      items.forEach(function (it) {
        var tags = (it.getAttribute('data-tags') || '').split(' ');
        var ok = Object.keys(state).every(function (g) { return !state[g] || tags.indexOf(g + ':' + state[g]) > -1; });
        if (ok && term) { ok = (it.getAttribute('data-q') || '').toLowerCase().indexOf(term) > -1; }
        it.hidden = !ok;
        if (ok) { shown += 1; }
      });
      if (n) { n.textContent = shown; }
      if (none) { none.hidden = shown !== 0; }
      if (clear) { clear.hidden = !term && !Object.keys(state).some(function (g) { return state[g]; }); }
    }
    chips.forEach(function (b) {
      b.addEventListener('click', function () {
        var f = b.getAttribute('data-f').split(':');
        state[f[0]] = f[1];
        chips.forEach(function (o) {
          if (o.getAttribute('data-f').split(':')[0] === f[0]) { o.setAttribute('aria-pressed', o === b ? 'true' : 'false'); }
        });
        apply();
      });
    });
    if (q) { q.addEventListener('input', apply); }
    if (clear) {
      clear.addEventListener('click', function () {
        state = {};
        if (q) { q.value = ''; }
        chips.forEach(function (o) { o.setAttribute('aria-pressed', /:$/.test(o.getAttribute('data-f')) ? 'true' : 'false'); });
        apply();
      });
    }
    apply();
  });

  // Picker: choose a buyer to show only its row in the table
  document.querySelectorAll('[data-rowpick]').forEach(function (box) {
    var table = document.getElementById(box.getAttribute('data-rowpick'));
    if (!table) { return; }
    box.hidden = false;
    var btns = Array.prototype.slice.call(box.querySelectorAll('button'));
    var rows = Array.prototype.slice.call(table.querySelectorAll('tbody tr'));
    btns.forEach(function (b) {
      b.addEventListener('click', function () {
        var on = b.getAttribute('aria-pressed') !== 'true';
        btns.forEach(function (o) { o.setAttribute('aria-pressed', 'false'); });
        if (on) { b.setAttribute('aria-pressed', 'true'); }
        rows.forEach(function (r) {
          var th = r.querySelector('th');
          r.hidden = on && th && th.textContent.trim() !== b.textContent.trim();
        });
      });
    });
  });

  // Ticks: tick what you have gathered; counts only
  document.querySelectorAll('[data-ticks]').forEach(function (ul) {
    var wrap = ul.parentNode;
    var bar = wrap.querySelector('[data-ticks-bar]');
    var num = wrap.querySelector('[data-ticks-n]');
    var done = wrap.querySelector('[data-ticks-done]');
    var boxes = ul.querySelectorAll('input[type=checkbox]');
    if (bar) { bar.hidden = false; }
    function update() {
      var c = ul.querySelectorAll('input:checked').length;
      if (num) { num.textContent = c; }
      if (done) { done.hidden = c !== boxes.length; }
    }
    boxes.forEach(function (b) { b.addEventListener('change', update); });
  });
  // Index filter: the group chips sit in a drawer, open by default on wide screens
  document.querySelectorAll('details[data-open-wide]').forEach(function (d) {
    if (window.matchMedia('(min-width: 901px)').matches) { d.open = true; }
  });
}());

/* probe.js — R8.18 (REQ-LB-246/247; note 48 F2, F19): the iframe harness
   and DOM probe that scripts/site/review/shoot.py serves on 127.0.0.1.
   Headless Chrome does not lay out below 500 CSS px (F2), so every page is
   rendered inside a same-origin <iframe> of the review width and measured
   through its contentDocument. Never part of the site build. */
'use strict';
var HH = {};

HH.frames = function (n) {
  return new Promise(function (r) {
    (function k(i) { if (!i) { r(); } else { requestAnimationFrame(function () { k(i - 1); }); } }(n));
  });
};

/* Load `src` in a fresh iframe `w` CSS px wide, grow it to the document
   height, then probe it. Resolves {h, probe}. */
HH.shoot = function (w, src, a2skip) {
  return new Promise(function (resolve, reject) {
    var old = document.getElementById('f');
    if (old) { old.remove(); }
    var f = document.createElement('iframe');
    f.id = 'f';
    f.style.cssText = 'display:block;border:0;margin:0;width:' + w + 'px;height:400px';
    f.onload = function () {
      var d = f.contentDocument;
      d.fonts.ready.then(function () { return HH.frames(2); }).then(function () {
        for (var i = 0, h = 0; i < 4 && h !== d.documentElement.scrollHeight; i++) {
          h = d.documentElement.scrollHeight;
          f.style.height = h + 'px';
        }
        return HH.frames(2);
      }).then(function () {
        resolve({h: d.documentElement.scrollHeight, probe: HH.probe(d, w, a2skip || [])});
      }).catch(reject);
    };
    f.src = src;
    document.body.appendChild(f);
  });
};

function rgba(s) {
  var m = /^rgba?\(([^)]*)\)$/.exec(s || '');
  if (!m) { return null; }
  var p = m[1].split(/[\s,\/]+/).filter(Boolean).map(parseFloat);
  return [p[0], p[1], p[2], p.length > 3 ? p[3] : 1];
}
function over(top, bot) {  /* source-over composite onto an opaque colour */
  return [0, 1, 2].map(function (i) { return top[i] * top[3] + bot[i] * (1 - top[3]); }).concat(1);
}
function lum(c) {
  var v = c.slice(0, 3).map(function (x) { x /= 255; return x <= 0.04045 ? x / 12.92 : Math.pow((x + 0.055) / 1.055, 2.4); });
  return 0.2126 * v[0] + 0.7152 * v[1] + 0.0722 * v[2];
}
function ratio(a, b) {
  var x = lum(a), y = lum(b);
  return (Math.max(x, y) + 0.05) / (Math.min(x, y) + 0.05);
}
function visible(el, win) {
  if (!el.getClientRects().length) { return false; }
  var r = el.getBoundingClientRect();
  return r.width * r.height > 1 && win.getComputedStyle(el).visibility === 'visible';
}
function hidden(el) { return !!el.closest('[aria-hidden="true"]'); }
function txt(el) { return (el.textContent || '').replace(/\s+/g, ' ').trim(); }
function bgOf(el, win) {  /* the composited background under el */
  var layers = [];
  for (var n = el; n && n.nodeType === 1; n = n.parentElement) {
    var c = rgba(win.getComputedStyle(n).backgroundColor);
    if (c && c[3] > 0) { layers.push(c); if (c[3] >= 1) { break; } }
  }
  var base = [255, 255, 255, 1];
  while (layers.length) { base = over(layers.pop(), base); }
  return base;
}
function opacity(el, win) {  /* the product of el's and its ancestors' opacity */
  var o = 1;
  for (var n = el; n && n.nodeType === 1; n = n.parentElement) { o *= parseFloat(win.getComputedStyle(n).opacity); }
  return o;
}
function overlap(a, b) {
  return Math.max(0, Math.min(a.right, b.right) - Math.max(a.left, b.left)) *
    Math.max(0, Math.min(a.bottom, b.bottom) - Math.max(a.top, b.top)) > 1;
}
function cols(el, win) { return win.getComputedStyle(el).gridTemplateColumns.split(' ').length; }

/* The criteria. Each returns a list of findings ([] = pass). */
HH.probe = function (d, w, a2skip) {
  var win = d.defaultView, de = d.documentElement, main = d.querySelector('main') || d.body;
  var all = Array.prototype.slice.call(d.body.querySelectorAll('*'));
  var out = {A1: [], A2: [], A3: [], A4: [], A5: [], A6: [], A7: [], A8: [], A11: [], A12: [], L: []};
  var m = {cw: de.clientWidth, theme: de.dataset.theme || '', a5: null, a7: null, ax: []};
  /* A1 no horizontal page overflow */
  if (de.scrollWidth > de.clientWidth) { out.A1.push('page scrollWidth ' + de.scrollWidth + ' > ' + de.clientWidth); }
  /* A2 no clipped text box */
  main.querySelectorAll('*').forEach(function (el) {
    if (el instanceof win.SVGElement || !visible(el, win)) { return; }
    if (el.scrollWidth > el.clientWidth + 1 && win.getComputedStyle(el).overflowX === 'visible' &&
        !a2skip.some(function (s) { return el.matches(s); })) {
      out.A2.push(el.tagName.toLowerCase() + '.' + (el.className.baseVal === undefined ? el.className : '') +
        ' ' + el.scrollWidth + '>' + el.clientWidth + ' "' + txt(el).slice(0, 40) + '"');
    }
  });
  /* A3 no escaped markup in rendered text */
  var esc = d.body.innerText.match(/<(span|b|svg|a|code)\b[^\n]{0,30}/g);
  if (esc) { out.A3 = esc.slice(0, 5); }
  /* A4 no duplicate headings within a section; no duplicate cards */
  var seen = {}, h2 = '';  /* a section: the container and, for an h3, its h2 */
  d.querySelectorAll('h1, h2, h3').forEach(function (h) {
    if (h.tagName !== 'H3') { h2 = txt(h); }
    if (!visible(h, win)) { return; }
    var sec = h.parentElement.closest('section, article, figure, details, .card, .arm-card, main, body');
    var k = all.indexOf(sec) + '|' + (h.tagName === 'H3' ? h2 : '') + '|' + txt(h);
    if (seen[k]) { out.A4.push('heading repeated: "' + txt(h).slice(0, 60) + '"'); }
    seen[k] = 1;
  });
  var cards = {};
  d.querySelectorAll('.card').forEach(function (c) {
    var t = c.querySelector('h2, h3, h4'), v = c.querySelector('.num, .display-0, .display-1');
    if (!t || !v || !visible(c, win)) { return; }
    var k = txt(t) + '|' + txt(v);
    if (cards[k]) { out.A4.push('card repeated: "' + k.slice(0, 60) + '"'); }
    cards[k] = 1;
  });
  /* A5 text contrast >= 4.5:1 against the composited background */
  all.forEach(function (el) {
    var own = Array.prototype.some.call(el.childNodes, function (n) { return n.nodeType === 3 && n.data.trim(); });
    if (!own || !visible(el, win)) { return; }
    var cs = win.getComputedStyle(el), fg = rgba(el instanceof win.SVGElement ? cs.fill : cs.color);
    if (!fg) { out.A5.push('unparsed colour ' + (cs.fill || cs.color) + ' on ' + el.tagName); return; }
    var bg = bgOf(el instanceof win.SVGElement ? el.ownerSVGElement || el : el, win);
    fg[3] *= opacity(el, win);
    var r = ratio(over(fg, bg), bg);
    if (m.a5 === null || r < m.a5) { m.a5 = Math.round(r * 100) / 100; }
    if (r < 4.5) { out.A5.push(el.tagName.toLowerCase() + ' ' + r.toFixed(2) + ' "' + txt(el).slice(0, 40) + '"'); }
  });
  /* A6 text alternatives: every visible non-hidden svg titled; charts
     titled + described, labelled by their own title and desc; every
     figure carries a table and a how-to */
  d.querySelectorAll('svg').forEach(function (s) {
    if (hidden(s) || !visible(s, win)) { return; }
    var t = s.querySelector(':scope > title'), ds = s.querySelector(':scope > desc');
    if (!t) { out.A6.push('svg without title: ' + (s.getAttribute('class') || s.parentElement.tagName)); return; }
    if (!s.classList.contains('ck')) { return; }
    var ids = (s.getAttribute('aria-labelledby') || '').split(/\s+/);
    if (!ds || s.getAttribute('role') !== 'img' || ids[0] !== t.id || ids[1] !== ds.id) {
      out.A6.push('chart not labelled by its title + desc: ' + (s.closest('figure') || {}).id);
    } else { m.ax.push(txt(t) + ' ' + txt(ds)); }
  });
  d.querySelectorAll('figure').forEach(function (f) {
    if (!visible(f, win)) { return; }
    if (!f.querySelector('table') || !f.querySelector('details.howto')) {
      out.A6.push('figure without table + how-to: ' + (f.id || txt(f).slice(0, 40)));
    }
  });
  /* A7 chart type legible (kit charts and the needle figures); wide
     renders never above 720 CSS px */
  var floor = w < 600 ? 12 : 13;
  d.querySelectorAll('svg.ck, svg.needle-fig').forEach(function (s) {
    if (!visible(s, win)) { return; }
    if (s.classList.contains('ck-wide') && s.getBoundingClientRect().width > 720.5) {
      out.A7.push('wide render ' + Math.round(s.getBoundingClientRect().width) + ' px > 720');
    }
    s.querySelectorAll('text').forEach(function (t) {
      if (!t.getClientRects().length) { return; }
      var k = t.getScreenCTM(), px = parseFloat(win.getComputedStyle(t).fontSize) * Math.hypot(k.a, k.b);
      if (m.a7 === null || px < m.a7) { m.a7 = Math.round(px * 10) / 10; }
      if (px < floor - 0.05) { out.A7.push(px.toFixed(1) + ' px < ' + floor + ': "' + txt(t).slice(0, 30) + '"'); }
      var b = t.getBoundingClientRect(), v = s.getBoundingClientRect();  /* A2 inside a chart (R8.18) */
      if (b.left < v.left - 1 || b.right > v.right + 1 || b.top < v.top - 1 || b.bottom > v.bottom + 1) { out.A2.push('chart text outside its svg: "' + txt(t).slice(0, 30) + '"'); }
    });
  });
  /* A7 legend keys draw inside their viewBox (DF-R8.13-2, rendered) */
  m.keys = 0;
  d.querySelectorAll('svg.ck-key').forEach(function (s) {
    if (!visible(s, win)) { return; }
    m.keys += 1;
    var v = s.viewBox.baseVal;
    s.querySelectorAll('path, line, rect, circle, polygon, polyline, text').forEach(function (e) {
      var b = e.getBBox();
      if (b.x < v.x - 0.01 || b.y < v.y - 0.01 || b.x + b.width > v.x + v.width + 0.01 || b.y + b.height > v.y + v.height + 0.01) {
        out.A7.push('legend key ' + ((s.querySelector('g') || {}).getAttribute ? s.querySelector('g').getAttribute('class') : '') + ' draws outside its viewBox');
      }
    });
  });
  /* A8 one render visible per pair (switch at 600); heatmap regions */
  d.querySelectorAll('.ck-pair').forEach(function (p) {
    var on = Array.prototype.filter.call(p.querySelectorAll(':scope > svg'), function (s) { return visible(s, win); });
    var want = w <= 600 || p.closest('.ck-mini') ? 'ck-compact' : 'ck-wide';  /* minis: compact always (kit.css) */
    if (on.length !== 1 || !on[0].classList.contains(want)) {
      out.A8.push((p.closest('figure') || {}).id + ': ' + on.length + ' render(s) visible, want ' + want);
    }
  });
  d.querySelectorAll('.ck-scroll').forEach(function (r) {
    var cs = win.getComputedStyle(r), lab = r.getAttribute('aria-label') || r.getAttribute('aria-labelledby');
    if (r.getAttribute('role') !== 'region' || r.tabIndex !== 0 || !lab || cs.overflowX !== 'auto') {
      out.A8.push('heatmap region not labelled, focusable and scrolling');
    }
  });
  /* A11 disclosure states */
  if (/open=all/.test(win.location.hash)) {
    d.querySelectorAll('details').forEach(function (x) { if (!x.open) { out.A11.push('details not open: ' + txt(x.querySelector('summary')).slice(0, 40)); } });
    d.querySelectorAll('details.scope ul, details.record ul').forEach(function (u) {
      var r = Array.prototype.map.call(u.querySelectorAll(':scope > li'), function (li) {
        if (!visible(li, win)) { out.A11.push('label entry not visible: "' + txt(li).slice(0, 40) + '"'); }
        return li.getBoundingClientRect();
      });
      for (var i = 0; i < r.length; i++) { for (var j = i + 1; j < r.length; j++) {
        if (overlap(r[i], r[j])) { out.A11.push('label entries overlap: ' + i + '/' + j); }
      } }
    });
  } else {
    d.querySelectorAll('details.scope').forEach(function (x) {
      var e = x.querySelector('summary [data-label-srcs*="evidence_class"]');
      if (x.open || !e || !visible(e, win) || !txt(e)) { out.A11.push('collapsed scope summary does not show the evidence class'); }
    });
  }
  /* A12 absent states designed */
  d.querySelectorAll('div.absent').forEach(function (a) {
    var kv = {}, sk = a.querySelector('.absent-skeleton');
    a.querySelectorAll('.absent-meta > .kv').forEach(function (e) {  /* label = the leading text, value = a non-empty <b> */
      var b = e.querySelector(':scope > b');
      if (e.firstChild && e.firstChild.nodeType === 3 && b && txt(b)) { kv[e.firstChild.data.trim()] = 1; }
    });
    var miss = ['reason', 'awaits schema', 'gate'].filter(function (k) { return !kv[k]; });
    if (!visible(a, win)) { return; }
    if (miss.length) { out.A12.push('absent block lacks ' + miss.join(', ')); }
    if (!sk || !visible(sk, win) || /\d/.test(txt(sk) + (sk.getAttribute('aria-label') || ''))) {
      out.A12.push('absent block without a numberless visible skeleton');
    }
    sk && sk.querySelectorAll('.bar').forEach(function (b) { if (!visible(b, win)) { out.A12.push('blank skeleton band'); } });
  });
  /* L — breakpoints (REQ-LB-241) and the <= 600 px nav row (REQ-LB-203) */
  var nav = d.querySelector('.site-nav');
  if (nav && w <= 600) {
    var tops = Array.prototype.map.call(nav.querySelectorAll('a'), function (a) { return a.offsetTop; });
    if (!nav.getAttribute('aria-label') || win.getComputedStyle(nav).overflowX !== 'auto' ||
        tops.some(function (t) { return t !== tops[0]; })) { out.L.push('nav is not one labelled scrollable row'); }
    if (d.querySelector('header [aria-expanded]')) { out.L.push('header carries a JavaScript menu'); }
  }
  d.querySelectorAll('.findings-grid').forEach(function (g) {
    if (cols(g, win) !== (w >= 1024 ? 3 : 1)) { out.L.push('findings grid ' + cols(g, win) + ' column(s) at ' + w); }
  });
  d.querySelectorAll('.pipeline').forEach(function (g) {
    if (cols(g, win) !== (w >= 768 ? 8 : 1)) { out.L.push('pipeline ' + cols(g, win) + ' column(s) at ' + w); }
  });
  d.querySelectorAll('.strip').forEach(function (g) {
    var flow = win.getComputedStyle(g).gridAutoFlow;
    if (flow.indexOf(w >= 768 ? 'column' : 'row') !== 0) { out.L.push('strip flow ' + flow + ' at ' + w); }
  });
  d.querySelectorAll('.cols > .span-6').forEach(function (c) {
    var f = c.getBoundingClientRect().width / c.parentElement.getBoundingClientRect().width;
    if (w >= 1080 ? f > 0.6 : f < 0.95) { out.L.push('12-column span-6 at ' + Math.round(f * 100) + ' % at ' + w); }
  });
  return {fail: out, m: m};
};

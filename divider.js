// ONE BAR AND ONE DIVIDER, shared by the relation-space pages (22 Dec 2026).
// Two colours by themselves are no relation: they are two lights, and more red does not mean less blue. Tom, the same day:
// "it's not a true relation space, more red does not mean less blue.  however you can simulate a relation space with a third
// thing moving the colors again.", then "a relation space is a+b=1 naturally or you can create a+b=1 with a scroll bar."
// So no page mixes the two any more. A place is drawn as a bar of one length, a in blue below and b in red above, cut where
// the divider stands there: a + b = 1, and more of one is less of the other. Here are the ways the pages draw that, each
// returning SVG text, and the scroll bar itself. x is b's share, from 0 (all a) to 1 (all b). A page has --a and --b.
var DIVIDER = (function () {
  'use strict';
  var A = 'var(--a)', B = 'var(--b)', f = function (v) { return v.toFixed(2); };
  var clamp = function (x) { return Math.max(0, Math.min(1, x)); };
  var defs = null, made = {};

  // a fill for any one shape: blue up to the divider, red above it, with a hard edge between and nothing mixed. The
  // gradients stand in one hidden drawing of their own, made as they are asked for, to a two-hundredth.
  function cut(x) {
    var i = Math.round(200 * clamp(x)); if (i === 0) return A; if (i === 200) return B;
    if (!made[i]) {
      if (!defs) { defs = document.createElementNS('http://www.w3.org/2000/svg', 'svg'); defs.setAttribute('aria-hidden', 'true');
        defs.style.cssText = 'position:absolute;width:0;height:0'; document.body.appendChild(defs); }
      var g = document.createElementNS('http://www.w3.org/2000/svg', 'linearGradient'); g.id = 'cut-' + i; g.setAttribute('x1', 0); g.setAttribute('x2', 0); g.setAttribute('y1', 0); g.setAttribute('y2', 1);
      g.innerHTML = '<stop offset="' + i / 200 + '" stop-color="' + B + '"/><stop offset="' + i / 200 + '" stop-color="' + A + '"/>';
      defs.appendChild(g); made[i] = true; }
    return 'url(#cut-' + i + ')'; }

  // the relation space laid straight, from b's share s to t (all of it when not said): every place its own divider
  function strip(x, y, w, h, s, t) { s = s == null ? 0 : s; t = t == null ? 1 : t;
    return '<rect x="' + f(x) + '" y="' + f(y) + '" width="' + f(w) + '" height="' + f(h) + '" fill="' + B + '"/>' +
      '<path d="M' + f(x) + ' ' + f(y + h) + 'V' + f(y + h * s) + 'L' + f(x + w) + ' ' + f(y + h * t) + 'V' + f(y + h) + 'Z" fill="' + A + '"/>'; }

  // the same laid along a curve: at(p, r) is the point of place p at the distance r, list the [p, share] along it, and
  // the band runs from r - w/2, a's side, to r + w/2, b's
  function band(at, list, r, w) {
    var line = function (rad) { return list.map(function (q) { var P = at(q[0], rad(q[1])); return f(P[0]) + ' ' + f(P[1]); }); };
    var lo = line(function () { return r - w / 2; }), mid = line(function (s) { return r - w / 2 + w * (1 - clamp(s)); }), hi = line(function () { return r + w / 2; });
    var shape = function (p, q, c) { return '<path d="M' + p.join('L') + 'L' + q.slice().reverse().join('L') + 'Z" fill="' + c + '"/>'; };
    return shape(mid, hi, B) + shape(lo, mid, A); }

  // THE NEXUS, where a and b are equal, marked in gold on every page (Tom, the same day: "yes, mark the nexus on the
  // demos.   the Nexus is important because it serves as a balance beam."). On a strip or an arc it is a diamond on the
  // cut itself, where the two colours are the same height; under a bar, whose middle is the only place its divider makes
  // them equal, it is a balance's pivot. It says nothing of the density, whose peak is the centre's (R1752).
  var GOLD = 'var(--nexus, #e8a500)';
  function nexus(x, y, r) { r = r || 7; return '<path class="nexus" d="M' + f(x) + ' ' + f(y - r) + 'l' + r + ' ' + r + 'l' + -r + ' ' + r + 'l' + -r + ' ' + -r + 'Z" fill="' + GOLD + '" stroke="var(--panel)" stroke-width="1.6"/>'; }
  function pivot(x, y) { return '<path class="nexus" d="M' + f(x) + ' ' + f(y) + 'l11 18h-22Z" fill="' + GOLD + '"/>'; }

  // THE SCROLL BAR: one bar, one divider, moved by hand. get() gives b's share, or null where the page has no centre;
  // set(x) takes it. Its ends are leaned on and not reached. Returns what redraws it.
  function scroll(el, get, set) {
    var W = 860, on = false;
    el.innerHTML = '<svg role="slider" tabindex="0" aria-label="The divider between a and b" aria-valuemin="0" aria-valuemax="100" style="display:block;width:100%;height:auto;touch-action:pan-y;cursor:ew-resize"></svg>';
    var svg = el.firstChild;
    var put = function (x) { set(Math.max(0.002, Math.min(0.998, x))); };
    var move = function (e) { var r = svg.getBoundingClientRect(); put(1 - ((e.clientX - r.left) / r.width * W - 12) / (W - 24)); };
    svg.addEventListener('pointerdown', function (e) { on = true; e.preventDefault(); try { svg.setPointerCapture(e.pointerId); } catch (_) {} move(e); });
    svg.addEventListener('pointermove', function (e) { if (on) move(e); });
    ['pointerup', 'pointercancel'].forEach(function (k) { svg.addEventListener(k, function () { on = false; }); });
    svg.addEventListener('keydown', function (e) { var d = e.key === 'ArrowLeft' ? 0.02 : e.key === 'ArrowRight' ? -0.02 : 0, x = get(); if (d) { put((x == null ? 0.5 : x) + d); e.preventDefault(); } });
    function draw() {
      W = el.clientWidth < 560 ? 420 : 860; var x = get(), w = W - 24, d = x == null ? 0 : 12 + w * (1 - x);
      svg.setAttribute('viewBox', '0 0 ' + W + ' 62'); svg.setAttribute('aria-valuenow', x == null ? '' : Math.round(100 * x));
      svg.innerHTML = pivot(W / 2, 43) + (x == null ? '<rect x="12" y="10" width="' + w + '" height="32" fill="none" stroke="var(--hair)" stroke-width="2"/>' :
        '<rect x="12" y="10" width="' + w + '" height="32" fill="' + B + '"/><rect x="12" y="10" width="' + f(d - 12) + '" height="32" fill="' + A + '"/>' +
        '<path d="M' + f(d) + ' 6V46" stroke="var(--fg)" stroke-width="4" stroke-linecap="round"/><circle cx="' + f(d) + '" cy="48" r="9" fill="var(--panel)" stroke="var(--fg)" stroke-width="3"/>'); }
    return draw; }

  return { cut: cut, strip: strip, band: band, nexus: nexus, pivot: pivot, scroll: scroll };
})();

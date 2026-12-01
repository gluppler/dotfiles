// Turnable 3D figures for the electronics guide. Each figure.v3d holds an SVG drawn when the page
// was built and a JSON description of the same model; this redraws the model whenever the reader
// drags it, presses an arrow key, zooms or picks a frame. It must draw exactly as solid.py does.
// No network, no storage, nothing outside the figure.
(function () {
  'use strict';
  var NS = 'http://www.w3.org/2000/svg';
  var RAD = Math.PI / 180;
  var LIGHT = unit([-0.35, 0.55, 0.75]);

  function unit(v) {
    var l = Math.sqrt(v[0] * v[0] + v[1] * v[1] + v[2] * v[2]) || 1;
    return [v[0] / l, v[1] / l, v[2] / l];
  }

  function num(v) {
    var t = v.toFixed(2).replace(/\.?0+$/, '');
    return t === '-0' || t === '' ? '0' : t;
  }

  function triples(values) {
    var out = [];
    for (var i = 0; i + 2 < values.length; i += 3) out.push([values[i], values[i + 1], values[i + 2]]);
    return out;
  }

  function newell(p) {
    var n = [0, 0, 0];
    for (var i = 0; i < p.length; i++) {
      var a = p[i], b = p[(i + 1) % p.length];
      n[0] += (a[1] - b[1]) * (a[2] + b[2]);
      n[1] += (a[2] - b[2]) * (a[0] + b[0]);
      n[2] += (a[0] - b[0]) * (a[1] + b[1]);
    }
    return n;
  }

  function boxPieces(it) {
    var m = it[1], x0 = it[2], y0 = it[3], z0 = it[4], x1 = it[5], y1 = it[6], z1 = it[7];
    var dx = x1 - x0, dy = y1 - y0, dz = z1 - z0, out = [], normals = [];
    [[[x0, y0, z1], [dx, 0, 0], [0, dy, 0]], [[x0, y0, z0], [0, dy, 0], [dx, 0, 0]],
     [[x0, y0, z0], [dx, 0, 0], [0, 0, dz]], [[x0, y1, z0], [0, 0, dz], [dx, 0, 0]],
     [[x0, y0, z0], [0, 0, dz], [0, dy, 0]], [[x1, y0, z0], [0, dy, 0], [0, 0, dz]]].forEach(function (f) {
      var o = f[0], u = f[1], v = f[2];
      var n = [u[1] * v[2] - u[2] * v[1], u[2] * v[0] - u[0] * v[2], u[0] * v[1] - u[1] * v[0]];
      normals.push(n);
      out.push({k: 'poly', p: [o, [o[0] + u[0], o[1] + u[1], o[2] + u[2]],
                               [o[0] + u[0] + v[0], o[1] + u[1] + v[1], o[2] + u[2] + v[2]],
                               [o[0] + v[0], o[1] + v[1], o[2] + v[2]]], n: n, m: m, dbl: 0, stroke: 'self'});
    });
    var t = normals[0], b = normals[1], fr = normals[2], bk = normals[3], l = normals[4], r = normals[5];
    [[[x0, y0, z1], [x1, y0, z1], t, fr], [[x0, y1, z1], [x1, y1, z1], t, bk], [[x0, y0, z1], [x0, y1, z1], t, l],
     [[x1, y0, z1], [x1, y1, z1], t, r], [[x0, y0, z0], [x1, y0, z0], b, fr], [[x0, y1, z0], [x1, y1, z0], b, bk],
     [[x0, y0, z0], [x0, y1, z0], b, l], [[x1, y0, z0], [x1, y1, z0], b, r], [[x0, y0, z0], [x0, y0, z1], fr, l],
     [[x1, y0, z0], [x1, y0, z1], fr, r], [[x0, y1, z0], [x0, y1, z1], bk, l], [[x1, y1, z0], [x1, y1, z1], bk, r]
    ].forEach(function (e) {
      out.push({k: 'edge', p: [e[0], e[1]], n: [e[2], e[3]], m: m});
    });
    return out;
  }

  function cylinderPieces(it) {
    var m = it[1], x0 = it[2], x1 = it[3], cy = it[4], cz = it[5], r = it[6], sides = it[7], ring = [], out = [], k;
    for (k = 0; k < sides; k++) {
      ring.push([cy + r * Math.cos(2 * Math.PI * k / sides), cz + r * Math.sin(2 * Math.PI * k / sides)]);
    }
    for (k = 0; k < sides; k++) {
      var a = ring[k], b = ring[(k + 1) % sides], mid = 2 * Math.PI * (k + 0.5) / sides;
      out.push({k: 'poly', p: [[x0, a[0], a[1]], [x0, b[0], b[1]], [x1, b[0], b[1]], [x1, a[0], a[1]]],
                n: [0, Math.cos(mid), Math.sin(mid)], m: m, dbl: 0, stroke: 'self'});
    }
    out.push({k: 'poly', p: ring.map(function (q) { return [x1, q[0], q[1]]; }), n: [1, 0, 0], m: m, dbl: 0,
              stroke: 'edge'});
    out.push({k: 'poly', p: ring.slice().reverse().map(function (q) { return [x0, q[0], q[1]]; }), n: [-1, 0, 0],
              m: m, dbl: 0, stroke: 'edge'});
    return out;
  }

  // One solid, face, segment, arrow or dot, with its bounding box in model space; painted whole.
  function group(pieces) {
    var lo = [Infinity, Infinity, Infinity], hi = [-Infinity, -Infinity, -Infinity];
    pieces.forEach(function (d) {
      d.p.forEach(function (q) {
        for (var k = 0; k < 3; k++) {
          lo[k] = Math.min(lo[k], q[k]);
          hi[k] = Math.max(hi[k], q[k]);
        }
      });
    });
    return {lo: lo, hi: hi, pieces: pieces};
  }

  function expand(items) {
    var out = [];
    items.forEach(function (it) {
      var kind = it[0], p, i;
      if (kind === 'f') {
        p = triples(it[3]);
        out.push(group([{k: 'poly', p: p, n: newell(p), m: it[1], dbl: it[2], stroke: 'edge'}]));
      } else if (kind === 'b') {
        out.push(group(boxPieces(it)));
      } else if (kind === 'c') {
        out.push(group(cylinderPieces(it)));
      } else if (kind === 'l') {
        p = triples(it[2]);
        for (i = 0; i + 1 < p.length; i++) out.push(group([{k: 'seg', p: [p[i], p[i + 1]], cls: it[1]}]));
      } else if (kind === 'a') {
        out.push(group([{k: 'arrow', p: triples(it[2]), cls: it[1]}]));
      } else if (kind === 'p') {
        out.push(group([{k: 'dot', p: triples(it[2]), cls: it[1], r: it[3]}]));
      } else if (kind === 't') {
        out.push({lo: null, text: {p: triples(it[2]), cls: it[1], html: it[3], dx: it[4], dy: it[5], anchor: it[6]}});
      }
    });
    return out;
  }

  // Which of two groups hides the other, from a plane between their boxes: 0 for a, 1 for b, -1 if none.
  function inFront(a, b, towards) {
    for (var k = 0; k < 3; k++) {
      if (Math.abs(towards[k]) < 1e-12) continue;
      if (a.hi[k] <= b.lo[k] + 1e-9) return towards[k] > 0 ? 1 : 0;
      if (b.hi[k] <= a.lo[k] + 1e-9) return towards[k] > 0 ? 0 : 1;
    }
    return -1;
  }

  // Painter's order: a group is painted after every group it hides; otherwise farthest first.
  function paintOrder(drawn, towards) {
    var n = drawn.length, later = [], waiting = [], done = [], order = [], i, j, k;
    for (i = 0; i < n; i++) {
      later.push([]);
      waiting.push(0);
      done.push(false);
    }
    for (i = 0; i < n; i++) {
      for (j = i + 1; j < n; j++) {
        var p = drawn[i].screen, q = drawn[j].screen;
        if (p[2] < q[0] || q[2] < p[0] || p[3] < q[1] || q[3] < p[1]) continue;
        var front = inFront(drawn[i], drawn[j], towards);
        if (front < 0) continue;
        var back = front === 1 ? i : j, ahead = front === 1 ? j : i;
        later[back].push(ahead);
        waiting[ahead] += 1;
      }
    }
    for (var step = 0; step < n; step++) {
      var best = -1;
      for (k = 0; k < n; k++) {
        if (!done[k] && waiting[k] === 0 && (best < 0 || drawn[k].depth > drawn[best].depth)) best = k;
      }
      if (best < 0) {
        for (k = 0; k < n; k++) {
          if (!done[k] && (best < 0 || drawn[k].depth > drawn[best].depth)) best = k;
        }
      }
      done[best] = true;
      order.push(best);
      later[best].forEach(function (x) { waiting[x] -= 1; });
    }
    return order;
  }

  function make(name, attrs) {
    var e = document.createElementNS(NS, name);
    for (var key in attrs) if (Object.prototype.hasOwnProperty.call(attrs, key)) e.setAttribute(key, attrs[key]);
    return e;
  }

  function polyPath(points, close) {
    return 'M ' + points.map(function (q) { return num(q[0]) + ' ' + num(q[1]); }).join(' L ') + (close ? ' Z' : '');
  }

  function Viewer(figure) {
    var svg = figure.querySelector('svg');
    var data = JSON.parse(figure.querySelector('script[type="application/json"]').textContent);
    var mats = data.mats;
    var shared = expand(data.items);
    var frames = (data.frames || []).map(function (f) { return expand(f.items); });
    var state = {az: data.az, el: data.el, s: data.s, frame: 0};
    var pending = false;

    function view() {
      var ca = Math.cos(state.az * RAD), sa = Math.sin(state.az * RAD);
      var ce = Math.cos(state.el * RAD), se = Math.sin(state.el * RAD), c = data.c, s = state.s;
      return {
        P: function (p) {
          var x = p[0] - c[0], y = p[1] - c[1], z = p[2] - c[2];
          var x1 = x * ca - y * sa, y1 = x * sa + y * ca;
          return [data.cx + s * x1, data.cy - s * (z * ce + y1 * se), y1 * ce - z * se];
        },
        camera: function (n) {
          var x1 = n[0] * ca - n[1] * sa, y1 = n[0] * sa + n[1] * ca;
          return [x1, n[2] * ce + y1 * se, -(y1 * ce - n[2] * se)];
        },
        towards: [-sa * ce, -ca * ce, se]
      };
    }

    function shade(m, normal, v, dbl) {
      var n = unit(v.camera(normal));
      if (n[2] <= 0) {
        if (!dbl) return null;
        n = [-n[0], -n[1], -n[2]];
      }
      var b = 0.18 + 0.82 * Math.max(0, n[0] * LIGHT[0] + n[1] * LIGHT[1] + n[2] * LIGHT[2]);
      b = Math.min(b, 1);
      var dark = mats[m][0], light = mats[m][1], hex = '#';
      for (var i = 0; i < 3; i++) {
        var c = Math.round(dark[i] + (light[i] - dark[i]) * b).toString(16);
        hex += c.length === 1 ? '0' + c : c;
      }
      return hex;
    }

    function draw() {
      pending = false;
      var v = view(), list = shared.concat(frames.length ? frames[state.frame] : []);
      var drawn = [], labels = [];
      list.forEach(function (g) {
        if (g.lo === null) {
          labels.push(g.text);
          return;
        }
        var elements = [];
        g.pieces.forEach(function (d) {
          var q = d.p.map(v.P);
          if (d.k === 'poly') {
            var fill = shade(d.m, d.n, v, d.dbl);
            if (fill === null) return;
            elements.push(make('path', {d: polyPath(q, true), fill: fill, stroke: d.stroke === 'self' ? fill : mats[d.m][2],
                                        'stroke-width': d.stroke === 'self' ? 0.6 : 0.8, 'stroke-linejoin': 'round'}));
          } else if (d.k === 'edge') {
            if (!(v.camera(d.n[0])[2] > 1e-9 || v.camera(d.n[1])[2] > 1e-9)) return;
            elements.push(make('path', {d: polyPath(q, false), fill: 'none', stroke: mats[d.m][2], 'stroke-width': 0.8}));
          } else if (d.k === 'seg') {
            elements.push(make('path', {'class': d.cls, d: polyPath(q, false)}));
          } else if (d.k === 'arrow') {
            var a = Math.atan2(q[1][1] - q[0][1], q[1][0] - q[0][0]);
            var tx = q[1][0] - 5.6 * Math.cos(a), ty = q[1][1] - 5.6 * Math.sin(a);
            var bx = q[1][0] - 7 * Math.cos(a), by = q[1][1] - 7 * Math.sin(a), px = -Math.sin(a) * 3.15,
                py = Math.cos(a) * 3.15;
            elements.push(make('path', {'class': d.cls, d: 'M ' + num(q[0][0]) + ' ' + num(q[0][1]) + ' L ' + num(tx) +
                                        ' ' + num(ty)}));
            elements.push(make('path', {'class': 'fill', d: 'M ' + num(q[1][0]) + ' ' + num(q[1][1]) + ' L ' +
                                        num(bx + px) + ' ' + num(by + py) + ' L ' + num(bx - px) + ' ' + num(by - py) +
                                        ' Z'}));
          } else if (d.k === 'dot') {
            elements.push(make('circle', {'class': d.cls, cx: num(q[0][0]), cy: num(q[0][1]), r: num(d.r)}));
          }
        });
        if (!elements.length) return;
        var xs = [], ys = [];
        [g.lo[0], g.hi[0]].forEach(function (x) {
          [g.lo[1], g.hi[1]].forEach(function (y) {
            [g.lo[2], g.hi[2]].forEach(function (z) {
              var r = v.P([x, y, z]);
              xs.push(r[0]);
              ys.push(r[1]);
            });
          });
        });
        drawn.push({depth: v.P([(g.lo[0] + g.hi[0]) / 2, (g.lo[1] + g.hi[1]) / 2, (g.lo[2] + g.hi[2]) / 2])[2],
                    screen: [Math.min.apply(null, xs) - 8, Math.min.apply(null, ys) - 8, Math.max.apply(null, xs) + 8,
                             Math.max.apply(null, ys) + 8],
                    lo: g.lo, hi: g.hi, elements: elements});
      });
      var scene = make('g', {'class': 'scene'}), top = make('g', {'class': 'labels'});
      paintOrder(drawn, v.towards).forEach(function (k) {
        drawn[k].elements.forEach(function (e) { scene.appendChild(e); });
      });
      labels.forEach(function (d) {
        var r = v.P(d.p[0]), shift = 0;
        if (d.dx || d.dy) {
          top.appendChild(make('path', {'class': 'w faint', d: 'M ' + num(r[0]) + ' ' + num(r[1]) + ' L ' +
                                        num(r[0] + d.dx) + ' ' + num(r[1] + d.dy)}));
          shift = d.anchor === 'start' ? 4 : d.anchor === 'end' ? -4 : 0;
        }
        var t = make('text', {'class': d.cls, x: num(r[0] + d.dx + shift), y: num(r[1] + d.dy + 4),
                              'text-anchor': d.anchor});
        t.innerHTML = d.html;
        top.appendChild(t);
      });
      Array.prototype.slice.call(svg.childNodes).forEach(function (node) {
        if (node.nodeName !== 'title') svg.removeChild(node);
      });
      svg.appendChild(scene);
      svg.appendChild(top);
    }

    function redraw() {
      if (!pending) {
        pending = true;
        window.requestAnimationFrame(draw);
      }
    }

    function turn(dAz, dEl) {
      state.az = (state.az + dAz) % 360;
      state.el = Math.max(-89, Math.min(89, state.el + dEl));
      redraw();
    }

    function reset() {
      state.az = data.az;
      state.el = data.el;
      state.s = data.s;
      redraw();
    }

    function zoom(factor) {
      state.s = Math.max(data.s / 4, Math.min(data.s * 6, state.s * factor));
      redraw();
    }

    var dragging = null;
    svg.addEventListener('pointerdown', function (event) {
      dragging = {x: event.clientX, y: event.clientY};
      svg.setPointerCapture(event.pointerId);
      event.preventDefault();
    });
    svg.addEventListener('pointermove', function (event) {
      if (!dragging) return;
      turn((event.clientX - dragging.x) * 0.5, (event.clientY - dragging.y) * 0.5);
      dragging = {x: event.clientX, y: event.clientY};
    });
    function stop() { dragging = null; }
    svg.addEventListener('pointerup', stop);
    svg.addEventListener('pointercancel', stop);
    svg.addEventListener('dblclick', reset);
    svg.addEventListener('keydown', function (event) {
      var keys = {ArrowLeft: [-6, 0], ArrowRight: [6, 0], ArrowUp: [0, -6], ArrowDown: [0, 6]};
      if (keys[event.key]) {
        turn(keys[event.key][0], keys[event.key][1]);
      } else if (event.key === '+' || event.key === '=') {
        zoom(1.2);
      } else if (event.key === '-') {
        zoom(1 / 1.2);
      } else if (event.key === '0') {
        reset();
      } else {
        return;
      }
      event.preventDefault();
    });

    var controls = document.createElement('div');
    controls.className = 'controls';
    function button(words, action, pressed) {
      var b = document.createElement('button');
      b.type = 'button';
      b.textContent = words;
      if (pressed !== undefined) b.setAttribute('aria-pressed', pressed ? 'true' : 'false');
      b.addEventListener('click', action);
      controls.appendChild(b);
      return b;
    }
    if (frames.length > 1) {
      var choices = [];
      data.frames.forEach(function (f, k) {
        choices.push(button(f.label, function () {
          state.frame = k;
          choices.forEach(function (c, n) { c.setAttribute('aria-pressed', n === k ? 'true' : 'false'); });
          redraw();
        }, k === 0));
      });
      var gap = document.createElement('span');
      gap.className = 'gap';
      controls.appendChild(gap);
    }
    button('−', function () { zoom(1 / 1.2); });
    button('+', function () { zoom(1.2); });
    button('Reset', reset);
    var hint = document.createElement('span');
    hint.className = 'hint';
    hint.textContent = 'drag to turn · arrow keys · double-click resets';
    controls.appendChild(hint);
    svg.parentNode.insertBefore(controls, svg.nextSibling);
    figure.classList.add('live');
    draw();
  }

  function start(figure) {
    try {
      Viewer(figure);
    } catch (error) {
      figure.setAttribute('data-error', String(error));
    }
  }

  Array.prototype.forEach.call(document.querySelectorAll('figure.v3d'), function (figure) {
    var details = figure.closest('details');
    if (details && !details.open) {
      details.addEventListener('toggle', function once() {
        if (!details.open) return;
        details.removeEventListener('toggle', once);
        start(figure);
      });
    } else {
      start(figure);
    }
  });
}());

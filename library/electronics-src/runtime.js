/* The electronics guide's page script. A page works without it: every figure is
 * drawn, every answer and hint is in the page. With it, calculators recompute,
 * questions are checked, figures follow their controls and progress is kept in
 * this browser's own storage. It loads nothing and sends nothing.
 * The arithmetic follows .install/electronics/expr.py operation for operation. */
(function () {
'use strict';

const TINY = 1e-12;
const PREFIXES = {f: -15, p: -12, n: -9, u: -6, 'µ': -6, 'μ': -6, m: -3, k: 3, K: 3, M: 6, G: 9, T: 12};
const SHOWN = {'-15': 'f', '-12': 'p', '-9': 'n', '-6': 'µ', '-3': 'm', '0': '', '3': 'k', '6': 'M', '9': 'G',
  '12': 'T'};
const PLAIN = ['', '%', 'dB', 'dBm', 'dBi', 'dBc', '°', '°C', 'rad', 'bit', 'bits', 'turns', 'ppm', 'V/V',
  'A/A', 'LSB', 'steps', 'kg', 'rpm', 'x'];

function Bad(message) { this.message = message; }

function real(z, what) {
  if (Math.abs(z[1]) > TINY * Math.max(1, Math.abs(z[0]))) throw new Bad(what + ' needs a real number');
  return z[0];
}
function mul(a, b) { return [a[0] * b[0] - a[1] * b[1], a[0] * b[1] + a[1] * b[0]]; }
function divide(a, b) {
  if (b[0] === 0 && b[1] === 0) throw new Bad('division by zero');
  if (a[1] === 0 && b[1] === 0) return [a[0] / b[0], 0];
  // Smith's method, as C and Python divide complex numbers.
  if (Math.abs(b[0]) >= Math.abs(b[1])) {
    const ratio = b[1] / b[0], den = b[0] + b[1] * ratio;
    return [(a[0] + a[1] * ratio) / den, (a[1] - a[0] * ratio) / den];
  }
  const ratio = b[0] / b[1], den = b[0] * ratio + b[1];
  return [(a[0] * ratio + a[1]) / den, (a[1] * ratio - a[0]) / den];
}
function log(z, what) {
  if (z[0] === 0 && z[1] === 0) throw new Bad(what + ' of zero');
  return [Math.log(Math.hypot(z[0], z[1])), Math.atan2(z[1], z[0])];
}
function exp(z) {
  const size = Math.exp(z[0]);
  return z[1] === 0 ? [size, 0] : [size * Math.cos(z[1]), size * Math.sin(z[1])];
}
function sqrt(z) {
  if (z[1] === 0) return z[0] >= 0 ? [Math.sqrt(z[0]), 0] : [0, Math.sqrt(-z[0])];
  const size = Math.hypot(z[0], z[1]);
  const re = Math.sqrt((size + z[0]) / 2), im = Math.sqrt((size - z[0]) / 2);
  return [re, z[1] < 0 ? -im : im];
}
function power(a, b) {
  if (a[0] === 0 && a[1] === 0) {
    if (b[0] > 0) return [0, 0];
    if (b[0] === 0 && b[1] === 0) return [1, 0];
    throw new Bad('zero to a negative power');
  }
  if (a[1] === 0 && b[1] === 0 && (a[0] > 0 || b[0] === Math.trunc(b[0]))) return [Math.pow(a[0], b[0]), 0];
  return exp(mul(b, log(a, 'power')));
}
function parallel(a, b) {
  if ((a[0] === 0 && a[1] === 0) || (b[0] === 0 && b[1] === 0)) return [0, 0];
  return divide(mul(a, b), [a[0] + b[0], a[1] + b[1]]);
}
function scale(z, k) { return [z[0] * k, z[1] * k]; }

const UNARY = {
  neg: (a) => [-a[0], -a[1]],
  sqrt: sqrt,
  exp: exp,
  ln: (a) => log(a, 'ln'),
  log10: (a) => scale(log(a, 'log10'), 1 / Math.log(10)),
  log2: (a) => scale(log(a, 'log2'), 1 / Math.log(2)),
  sin: (a) => [Math.sin(real(a, 'sin')), 0],
  cos: (a) => [Math.cos(real(a, 'cos')), 0],
  tan: (a) => [Math.tan(real(a, 'tan')), 0],
  asin: (a) => [Math.asin(real(a, 'asin')), 0],
  acos: (a) => [Math.acos(real(a, 'acos')), 0],
  atan: (a) => [Math.atan(real(a, 'atan')), 0],
  sinh: (a) => [Math.sinh(real(a, 'sinh')), 0],
  cosh: (a) => [Math.cosh(real(a, 'cosh')), 0],
  tanh: (a) => [Math.tanh(real(a, 'tanh')), 0],
  abs: (a) => [Math.hypot(a[0], a[1]), 0],
  arg: (a) => [Math.atan2(a[1], a[0]), 0],
  deg: (a) => [real(a, 'deg') * 180 / Math.PI, 0],
  rad: (a) => [real(a, 'rad') * Math.PI / 180, 0],
  re: (a) => [a[0], 0],
  im: (a) => [a[1], 0],
  conj: (a) => [a[0], -a[1]],
  floor: (a) => [Math.floor(real(a, 'floor')), 0],
  ceil: (a) => [Math.ceil(real(a, 'ceil')), 0],
  round: (a) => [Math.floor(real(a, 'round') + 0.5), 0],
  db: (a) => [(a[0] === 0 && a[1] === 0) ? -Infinity : 20 * Math.log10(Math.hypot(a[0], a[1])), 0],
  db10: (a) => [real(a, 'db10') > 0 ? 10 * Math.log10(a[0]) : -Infinity, 0],
  undb: (a) => [Math.pow(10, real(a, 'undb') / 20), 0],
  undb10: (a) => [Math.pow(10, real(a, 'undb10') / 10), 0]
};
const BINARY = {
  '+': (a, b) => [a[0] + b[0], a[1] + b[1]],
  '-': (a, b) => [a[0] - b[0], a[1] - b[1]],
  '*': mul,
  '/': divide,
  '^': power,
  atan2: (a, b) => [Math.atan2(real(a, 'atan2'), real(b, 'atan2')), 0],
  hypot: (a, b) => [Math.hypot(real(a, 'hypot'), real(b, 'hypot')), 0],
  min: (a, b) => [Math.min(real(a, 'min'), real(b, 'min')), 0],
  max: (a, b) => [Math.max(real(a, 'max'), real(b, 'max')), 0],
  par: parallel
};

/* A postfix program on complex values [re, im]; values maps names to such pairs. */
function evaluate(program, values) {
  const stack = [];
  for (const token of program) {
    if (typeof token === 'number') stack.push([token, 0]);
    else if (token.charAt(0) === '$') {
      const found = values[token.slice(1)];
      if (!found) throw new Bad('no value for ' + token.slice(1));
      stack.push(found);
    } else if (token === 'pi') stack.push([Math.PI, 0]);
    else if (token === 'j') stack.push([0, 1]);
    else if (UNARY[token]) stack.push(UNARY[token](stack.pop()));
    else {
      const b = stack.pop(), a = stack.pop();
      stack.push(BINARY[token](a, b));
    }
  }
  if (stack.length !== 1) throw new Bad('malformed program');
  return stack[0];
}
function isReal(z) { return Math.abs(z[1]) <= TINY * Math.max(1, Math.abs(z[0])); }

/* What the reader typed: 5, 4.7k, 100n, 2.2M, 1e-6, with or without the unit. */
function typed(text, unit) {
  let body = String(text).trim().replace(/−/g, '-').replace(',', '.');
  if (unit && body.length > unit.length && body.slice(-unit.length) === unit) body = body.slice(0, -unit.length).trim();
  let scale = 0;
  const last = body.slice(-1);
  if (body.length > 1 && Object.prototype.hasOwnProperty.call(PREFIXES, last)) {
    scale = PREFIXES[last];
    body = body.slice(0, -1).trim();
  }
  if (!/^[+-]?(\d+\.?\d*|\.\d+)([eE][+-]?\d+)?$/.test(body)) return NaN;
  return Number(body) * Number('1e' + scale);
}

function magnitude(x) {
  let e = Math.floor(Math.log10(Math.abs(x)));
  if (Math.abs(x) / Number('1e' + e) >= 10) e += 1;
  else if (Math.abs(x) / Number('1e' + e) < 1) e -= 1;
  return e;
}
function digits(x) {
  if (x === 0) return '0';
  let text = x.toFixed(Math.min(20, Math.max(0, 3 - magnitude(x))));
  if (text.indexOf('.') >= 0) text = text.replace(/0+$/, '').replace(/\.$/, '');
  if (Number(text) === 0) return '0';
  return text.replace('-', '−');
}
function plain(x) {
  if (x === 0) return '0';
  if (Math.abs(x) < 1e9 && x === Math.round(x)) return String(x).replace('-', '−');
  if (Math.abs(x) >= 1e-3 && Math.abs(x) < 1e6) return digits(x);
  let e = magnitude(x);
  let mantissa = Number(digits(x / Number('1e' + e)).replace('−', '-'));
  if (Math.abs(mantissa) >= 10) { mantissa /= 10; e += 1; }
  return (digits(mantissa) + '×10^' + e).replace(/-/g, '−');
}
function counted(unit) { return PLAIN.indexOf(unit) >= 0 || /[²³^]/.test(unit); }
function split(z, unit) {
  const whole = isReal(z);
  const parts = whole ? [z[0]] : z;
  if (parts.some((part) => !isFinite(part))) return ['—', ''];
  const size = whole ? Math.abs(z[0]) : Math.hypot(z[0], z[1]);
  const pair = (re, im) => '(' + re + ' ' + (z[1] < 0 ? '−' : '+') + ' j' + im + ')';
  if (counted(unit) || (size !== 0 && !(size >= 1e-15 && size < 1e15))) {
    return [whole ? plain(z[0]) : pair(plain(z[0]), plain(Math.abs(z[1]))), ''];
  }
  let e = 0;
  if (size !== 0) {
    e = Math.max(-15, Math.min(12, 3 * Math.floor(magnitude(size) / 3)));
    if (e < 12 && Number(digits(size / Number('1e' + e))) >= 1000) e += 3;
  }
  const factor = Number('1e' + e);
  return [whole ? digits(z[0] / factor) : pair(digits(z[0] / factor), digits(Math.abs(z[1]) / factor)), SHOWN[e]];
}
function show(z, unit) {
  const found = split(z, unit || '');
  if (found[0] === '—' || !unit) return found[0];
  return found[0] + (unit === '°' || unit === '%' ? '' : ' ') + found[1] + unit;
}

/* Is the typed answer the expected one? tol is relative unless absolute is given. */
function near(given, wanted, tol, absolute) {
  if (!isFinite(given)) return false;
  if (absolute !== undefined && absolute !== null) return Math.abs(given - wanted) <= absolute;
  if (wanted === 0) return Math.abs(given) <= (tol || 0.01);
  return Math.abs(given - wanted) <= Math.abs(wanted) * (tol || 0.01);
}

const GATES = {
  AND: (v) => v.every(Boolean), OR: (v) => v.some(Boolean), NOT: (v) => !v[0], BUF: (v) => !!v[0],
  NAND: (v) => !v.every(Boolean), NOR: (v) => !v.some(Boolean),
  XOR: (v) => v.filter(Boolean).length % 2 === 1, XNOR: (v) => v.filter(Boolean).length % 2 === 0,
  MUX: (v) => !!(v[0] ? v[2] : v[1])
};
/* One settled state of a netlist. state holds every net; DFF and constants keep their value. */
function settle(spec, state) {
  for (let pass = 0; pass < 16; pass++) {
    let changed = false;
    for (const gate of spec.gates) {
      if (gate[1] === 'DFF') continue;
      const next = GATES[gate[1]](gate[2].map((net) => !!state[net]));
      if (!!state[gate[0]] !== next) { state[gate[0]] = next; changed = true; }
    }
    if (!changed) return true;
  }
  return false;
}
/* A rising clock edge: every flip-flop takes its D at once, then the logic settles. */
function clock(spec, state) {
  const taken = spec.gates.filter((gate) => gate[1] === 'DFF').map((gate) => [gate[0], !!state[gate[2][0]]]);
  for (const pair of taken) state[pair[0]] = pair[1];
  return settle(spec, state);
}

const core = {evaluate: evaluate, typed: typed, show: show, near: near, settle: settle, clock: clock,
  isReal: isReal};
if (typeof module !== 'undefined' && module.exports) { module.exports = core; return; }

/* ---- the page ---- */
const page = document.documentElement.getAttribute('data-page') || '';
const store = {
  get: function (key, fallback) {
    try { const found = window.localStorage.getItem('guide:' + key); return found === null ? fallback : JSON.parse(found); }
    catch (error) { return fallback; }
  },
  set: function (key, value) {
    try { window.localStorage.setItem('guide:' + key, JSON.stringify(value)); } catch (error) { /* private mode */ }
  },
  clear: function () {
    try {
      Object.keys(window.localStorage).filter((key) => key.indexOf('guide:') === 0)
        .forEach((key) => window.localStorage.removeItem(key));
    } catch (error) { /* nothing kept */ }
  }
};
function spec(node, name) { return JSON.parse(node.getAttribute('data-' + name)); }
function each(root, selector, fn) { Array.prototype.forEach.call(root.querySelectorAll(selector), fn); }

/* Inputs by name, then the outputs in order; a later output may use an earlier one. */
function compute(form, data) {
  const values = {};
  let good = true;
  for (const entry of data.in) {
    const field = form.querySelector('input[data-in="' + entry[0] + '"]');
    const x = field.type === 'range' ? knob(field, entry) : typed(field.value, entry[1]);
    field.setAttribute('aria-invalid', isFinite(x) ? 'false' : 'true');
    if (!isFinite(x)) good = false;
    values[entry[0]] = [x, 0];
    const echo = form.querySelector('output[data-echo="' + entry[0] + '"]');
    if (echo) echo.textContent = show([x, 0], entry[1]);
  }
  for (const entry of data.out) {
    let result = null;
    if (good) { try { result = evaluate(entry[2], values); } catch (error) { result = null; } }
    values[entry[0]] = result || [NaN, 0];
    const field = form.querySelector('output[data-out="' + entry[0] + '"]');
    if (field) field.textContent = result ? show(result, entry[1]) : '—';
  }
  return values;
}
/* A slider runs 0..1000 over its range, evenly or by ratio. */
function knob(field, entry) {
  const range = entry[3], t = Number(field.value) / 1000;
  return range[2] ? range[0] * Math.pow(range[1] / range[0], t) : range[0] + (range[1] - range[0]) * t;
}
function number(source, values) {
  if (typeof source === 'number') return source;
  const z = evaluate(source, values);
  return isReal(z) ? z[0] : NaN;
}
function place(axis, lo, hi, v) {
  const t = axis.log ? Math.log(v / lo) / Math.log(hi / lo) : (v - lo) / (hi - lo);
  return axis.at + axis.span * t;
}
function redraw(figure, plot, values) {
  let x0, x1, y0, y1;
  try {
    x0 = number(plot.x.min, values); x1 = number(plot.x.max, values);
    y0 = number(plot.y.min, values); y1 = number(plot.y.max, values);
  } catch (error) { return; }
  if (!(isFinite(x0) && isFinite(x1) && isFinite(y0) && isFinite(y1)) || x0 === x1 || y0 === y1) return;
  const fit = (v, lo, hi) => Math.min(Math.max(v, Math.min(lo, hi)), Math.max(lo, hi));
  const X = (v) => fit(place(plot.x, x0, x1, v), plot.x.at, plot.x.at + plot.x.span);
  const Y = (v) => fit(place(plot.y, y0, y1, v), plot.y.at, plot.y.at + plot.y.span);
  const point = (x, y) => X(x).toFixed(1) + ',' + Y(y).toFixed(1);
  const scope = Object.assign({}, values);
  (plot.curves || []).forEach(function (curve) {
    const points = [];
    for (let i = 0; i <= plot.samples; i++) {
      const t = i / plot.samples;
      const x = plot.x.log ? x0 * Math.pow(x1 / x0, t) : x0 + (x1 - x0) * t;
      scope[plot.x.name] = [x, 0];
      let y = NaN;
      try { y = number(curve.rpn, scope); } catch (error) { y = NaN; }
      if (isFinite(y)) points.push(point(x, y));
    }
    const line = figure.querySelector('[data-live="' + curve.id + '"]');
    if (line) line.setAttribute('points', points.join(' '));
  });
  (plot.spots || []).forEach(function (spot) {
    const dot = figure.querySelector('[data-live="' + spot.id + '"]');
    let x = NaN, y = NaN;
    try { x = number(spot.x, values); y = number(spot.y, values); } catch (error) { x = NaN; }
    if (!dot) return;
    dot.setAttribute('visibility', isFinite(x) && isFinite(y) ? 'visible' : 'hidden');
    if (isFinite(x) && isFinite(y)) { dot.setAttribute('cx', X(x).toFixed(1)); dot.setAttribute('cy', Y(y).toFixed(1)); }
  });
  (plot.rings || []).forEach(function (ring) {
    const circle = figure.querySelector('[data-live="' + ring.id + '"]');
    let x = NaN, y = NaN, r = NaN;
    try { x = number(ring.x, values); y = number(ring.y, values); r = number(ring.r, values); } catch (error) { r = NaN; }
    if (!circle) return;
    circle.setAttribute('visibility', isFinite(x + y + r) ? 'visible' : 'hidden');
    if (isFinite(x + y + r)) {
      circle.setAttribute('cx', X(x).toFixed(1)); circle.setAttribute('cy', Y(y).toFixed(1));
      circle.setAttribute('r', Math.abs(r * plot.x.span / (x1 - x0)).toFixed(1));
    }
  });
  (plot.segments || []).forEach(function (segment) {
    const line = figure.querySelector('[data-live="' + segment.id + '"]');
    let ends = [];
    try { ends = [segment.x1, segment.y1, segment.x2, segment.y2].map((source) => number(source, values)); }
    catch (error) { ends = [NaN]; }
    if (!line) return;
    const ok = ends.every(isFinite);
    line.setAttribute('visibility', ok ? 'visible' : 'hidden');
    if (ok) {
      line.setAttribute('x1', X(ends[0]).toFixed(1)); line.setAttribute('y1', Y(ends[1]).toFixed(1));
      line.setAttribute('x2', X(ends[2]).toFixed(1)); line.setAttribute('y2', Y(ends[3]).toFixed(1));
    }
  });
  [['x', x0, x1], ['y', y0, y1]].forEach(function (axis) {
    const ticks = plot[axis[0]].ticks || 0;
    for (let i = 0; i <= ticks; i++) {
      const label = figure.querySelector('[data-tick="' + axis[0] + i + '"]');
      if (!label) continue;
      const t = i / ticks;
      const v = plot[axis[0]].log ? axis[1] * Math.pow(axis[2] / axis[1], t) : axis[1] + (axis[2] - axis[1]) * t;
      label.textContent = show([Math.abs(v) < 1e-12 * Math.abs(axis[2] - axis[1]) ? 0 : v, 0], plot[axis[0]].unit);
    }
  });
}
function calculators() {
  each(document, '[data-calc]', function (form) {
    const data = spec(form, 'calc');
    const figure = form.closest('figure') || form;
    const run = function () {
      const values = compute(form, data);
      if (data.plot) redraw(figure, data.plot, values);
    };
    form.addEventListener('input', run);
    form.addEventListener('submit', function (event) { event.preventDefault(); });
    const reset = form.querySelector('button[type="reset"]');
    if (reset) form.addEventListener('reset', function () { window.setTimeout(run, 0); });
    run();
  });
}

/* Questions. */
function mark(form, data) {
  if (data.kind === 'number') {
    const field = form.querySelector('input[name="answer"]');
    if (!field.value.trim()) return null;
    return near(typed(field.value, data.unit), data.value, data.tol, data.abs);
  }
  const picked = [];
  each(form, 'input[name="answer"]', function (box) { if (box.checked) picked.push(Number(box.value)); });
  if (!picked.length) return null;
  return picked.length === data.correct.length && picked.every((index) => data.correct.indexOf(index) >= 0);
}
function verdict(form, data, right) {
  const line = form.querySelector('.verdict');
  form.classList.toggle('right', right === true);
  form.classList.toggle('wrong', right === false);
  if (right === null) { line.textContent = 'Give an answer first.'; return; }
  if (right) { line.textContent = 'Correct.'; return; }
  let why = '';
  if (data.kind !== 'number' && data.why) {
    const first = form.querySelector('input[name="answer"]:checked');
    if (first && data.why[Number(first.value)]) why = ' ' + data.why[Number(first.value)];
  }
  const hints = form.querySelectorAll('details.hint').length;
  line.textContent = 'Not yet.' + why + (hints ? ' Open a hint and try again.' : ' Try again.');
}
function questions() {
  const done = store.get('done:' + page, {});
  each(document, 'form[data-quiz]', function (form) {
    const data = spec(form, 'quiz');
    if (done[form.id]) form.classList.add('done');
    form.addEventListener('submit', function (event) {
      event.preventDefault();
      if (form.closest('.exam.running')) return;
      const right = mark(form, data);
      verdict(form, data, right);
      if (right !== null) form.classList.add('tried');
      if (right) {
        form.classList.add('done');
        const kept = store.get('done:' + page, {});
        kept[form.id] = true;
        store.set('done:' + page, kept);
      }
    });
  });
}

/* A timed attempt: hints, solutions and verdicts stay shut until it is finished. */
function exams() {
  each(document, 'section.exam, div.exam', function (exam) {
    const data = spec(exam, 'exam');
    const button = exam.querySelector('button.attempt');
    const face = exam.querySelector('.clock');
    const score = exam.querySelector('.score');
    if (!button) return;
    let timer = null, ends = 0;
    const finish = function () {
      window.clearInterval(timer);
      timer = null;
      exam.classList.remove('running');
      exam.classList.add('marked');
      let right = 0, total = 0;
      const kept = store.get('done:' + page, {});
      each(exam, 'form[data-quiz]', function (form) {
        const item = spec(form, 'quiz');
        const result = mark(form, item);
        total += 1;
        verdict(form, item, result === null ? false : result);
        form.classList.add('tried');
        if (result) { right += 1; form.classList.add('done'); kept[form.id] = true; }
      });
      store.set('done:' + page, kept);
      store.set('exam:' + page + ':' + exam.id, {right: right, total: total});
      score.textContent = right + ' of ' + total + ' correct. Hints and solutions are open below.';
      button.textContent = 'Start another timed attempt';
      face.textContent = '';
    };
    const tick = function () {
      const left = Math.max(0, Math.round((ends - Date.now()) / 1000));
      face.textContent = Math.floor(left / 60) + ':' + ('0' + (left % 60)).slice(-2) + ' left';
      if (left <= 0) finish();
    };
    button.addEventListener('click', function () {
      if (timer) { finish(); return; }
      each(exam, 'form[data-quiz]', function (form) {
        form.reset();
        form.classList.remove('right', 'wrong', 'tried');
        form.querySelector('.verdict').textContent = '';
        each(form, 'details', function (details) { details.open = false; });
      });
      exam.classList.remove('marked');
      exam.classList.add('running');
      score.textContent = '';
      button.textContent = 'Finish and mark';
      ends = Date.now() + data.minutes * 60000;
      timer = window.setInterval(tick, 500);
      tick();
    });
    const last = store.get('exam:' + page + ':' + exam.id, null);
    if (last) score.textContent = 'Last attempt: ' + last.right + ' of ' + last.total + '.';
  });
}

/* Code in several languages: choosing one chooses it everywhere it is offered. */
function languages() {
  const choose = function (name, except) {
    each(document, '.langs input[data-lang]', function (radio) {
      if (radio !== except && radio.getAttribute('data-lang') === name) radio.checked = true;
    });
  };
  each(document, '.langs input[data-lang]', function (radio) {
    radio.addEventListener('change', function () {
      if (!radio.checked) return;
      store.set('lang', radio.getAttribute('data-lang'));
      choose(radio.getAttribute('data-lang'), radio);
    });
  });
  const kept = store.get('lang', null);
  if (kept) choose(kept, null);
}

/* Logic the reader switches: inputs, a clock where there are flip-flops, lit nets. */
function logic() {
  each(document, '[data-logic]', function (figure) {
    const data = spec(figure, 'logic');
    const state = {};
    const paint = function () {
      const stable = settle(data, state);
      each(figure, '[data-net]', function (node) {
        node.classList.toggle('hi', !!state[node.getAttribute('data-net')]);
      });
      each(figure, 'output[data-out]', function (lamp) {
        const on = !!state[lamp.getAttribute('data-out')];
        lamp.textContent = stable ? (on ? '1' : '0') : '?';
        lamp.classList.toggle('hi', on);
      });
      let row = 0;
      data.inputs.forEach(function (net) { row = row * 2 + (state[net] ? 1 : 0); });
      each(figure, 'tr[data-row]', function (line) {
        line.classList.toggle('now', Number(line.getAttribute('data-row')) === row);
      });
    };
    each(figure, 'input[data-in]', function (box) {
      state[box.getAttribute('data-in')] = box.checked;
      box.addEventListener('change', function () { state[box.getAttribute('data-in')] = box.checked; paint(); });
    });
    const step = figure.querySelector('button.clock');
    if (step) step.addEventListener('click', function () { settle(data, state); clock(data, state); paint(); });
    const clear = figure.querySelector('button.clear');
    if (clear) clear.addEventListener('click', function () {
      data.gates.forEach(function (gate) { state[gate[0]] = false; });
      paint();
    });
    paint();
  });
}

/* The contents page: questions answered in each chapter, and a way to forget them. */
function progress() {
  each(document, '[data-progress]', function (node) {
    const total = Number(node.getAttribute('data-total'));
    const done = Object.keys(store.get('done:' + node.getAttribute('data-progress'), {})).length;
    if (total) node.textContent = Math.min(done, total) + ' of ' + total + ' questions answered';
  });
  each(document, 'button.forget', function (button) {
    button.addEventListener('click', function () { store.clear(); window.location.reload(); });
  });
}

function start() {
  document.documentElement.classList.add('live');
  calculators();
  questions();
  exams();
  languages();
  logic();
  progress();
}
if (document.readyState === 'loading') document.addEventListener('DOMContentLoaded', start);
else start();
})();

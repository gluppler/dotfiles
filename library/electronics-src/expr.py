"""Arithmetic the guide shows, computes and hands to the page's script, from one source.

An expression is written once, in Python's own syntax: Vin*R2/(R1+R2). parse()
checks it, tex() sets it as an equation with symbols or with given values,
value() computes it, and rpn() is the list the page's script evaluates when the
reader changes a value. Values are complex; a result with no imaginary part is
real. The script (runtime.js) follows evaluate() operation for operation.
"""
import ast
import cmath
import math

PREFIXES = {'f': -15, 'p': -12, 'n': -9, 'u': -6, 'µ': -6, 'μ': -6, 'm': -3, 'k': 3, 'K': 3, 'M': 6, 'G': 9,
            'T': 12}
SHOWN = {-15: 'f', -12: 'p', -9: 'n', -6: 'µ', -3: 'm', 0: '', 3: 'k', 6: 'M', 9: 'G', 12: 'T'}
# Units that are counted, not scaled: 0.02 is "0.02", never "20 m".
PLAIN = ('', '%', 'dB', 'dBm', 'dBi', 'dBc', '°', '°C', 'rad', 'bit', 'bits', 'turns', 'ppm', 'V/V', 'A/A',
         'LSB', 'steps', 'kg', 'rpm', 'x')
GREEK = ('alpha', 'beta', 'gamma', 'delta', 'epsilon', 'zeta', 'eta', 'theta', 'kappa', 'lambda', 'mu', 'nu',
         'xi', 'rho', 'sigma', 'tau', 'phi', 'chi', 'psi', 'omega', 'Gamma', 'Delta', 'Theta', 'Lambda',
         'Sigma', 'Phi', 'Psi', 'Omega')
# name: number of arguments. min, max and par take two or more and fold to pairs.
FUNCTIONS = {
    'sqrt': 1, 'exp': 1, 'ln': 1, 'log10': 1, 'log2': 1, 'sin': 1, 'cos': 1, 'tan': 1, 'asin': 1, 'acos': 1,
    'atan': 1, 'sinh': 1, 'cosh': 1, 'tanh': 1, 'abs': 1, 'arg': 1, 'deg': 1, 'rad': 1, 're': 1, 'im': 1,
    'conj': 1, 'floor': 1, 'ceil': 1, 'round': 1, 'db': 1, 'db10': 1, 'undb': 1, 'undb10': 1, 'atan2': 2,
    'hypot': 2, 'min': 2, 'max': 2, 'par': 2}
FOLDED = ('min', 'max', 'par')
CONSTANTS = {'pi': math.pi, 'j': 1j}
OPERATORS = {ast.Add: '+', ast.Sub: '-', ast.Mult: '*', ast.Div: '/', ast.Pow: '^'}
TINY = 1e-12


class Bad(ValueError):
    """An expression, value or symbol the guide cannot use."""


def parse(source):
    """The expression as a nested tuple: ('num', x), ('name', s), ('neg', a), (op, a, b), ('call', f, args)."""
    try:
        tree = ast.parse(source.strip(), mode='eval').body
    except SyntaxError as error:
        raise Bad(f'not an expression: {source!r}') from error

    def walk(node):
        if isinstance(node, ast.Constant) and type(node.value) in (int, float):
            return ('num', float(node.value))
        if isinstance(node, ast.Name):
            return ('name', node.id)
        if isinstance(node, ast.UnaryOp) and isinstance(node.op, (ast.USub, ast.UAdd)):
            inner = walk(node.operand)
            return ('neg', inner) if isinstance(node.op, ast.USub) else inner
        if isinstance(node, ast.BinOp) and type(node.op) in OPERATORS:
            return (OPERATORS[type(node.op)], walk(node.left), walk(node.right))
        if isinstance(node, ast.Call) and isinstance(node.func, ast.Name) and not node.keywords:
            name, args = node.func.id, [walk(arg) for arg in node.args]
            if name not in FUNCTIONS:
                raise Bad(f'unknown function {name} in {source!r}')
            if len(args) != FUNCTIONS[name] and not (name in FOLDED and len(args) > 2):
                raise Bad(f'{name} takes {FUNCTIONS[name]} argument(s) in {source!r}')
            return ('call', name, tuple(args))
        raise Bad(f'only arithmetic, names and known functions are allowed: {source!r}')
    return walk(tree)


def names(tree):
    """Variable names in order of first use; constants are not variables."""
    found = []

    def walk(node):
        if node[0] == 'name':
            if node[1] not in CONSTANTS and node[1] not in found:
                found.append(node[1])
        elif node[0] == 'neg':
            walk(node[1])
        elif node[0] == 'call':
            for arg in node[2]:
                walk(arg)
        elif node[0] != 'num':
            walk(node[1])
            walk(node[2])
    walk(tree)
    return found


def rpn(tree):
    """The expression in postfix: numbers, '$name' for a variable, and operation names."""
    out = []

    def walk(node):
        kind = node[0]
        if kind == 'num':
            out.append(node[1])
        elif kind == 'name':
            out.append(node[1] if node[1] in CONSTANTS else '$' + node[1])
        elif kind == 'neg':
            walk(node[1])
            out.append('neg')
        elif kind == 'call':
            walk(node[2][0])
            for arg in node[2][1:]:
                walk(arg)
                if FUNCTIONS[node[1]] == 2:
                    out.append(node[1])
            if FUNCTIONS[node[1]] == 1:
                out.append(node[1])
        else:
            walk(node[1])
            walk(node[2])
            out.append(kind)
    walk(tree)
    return out


def real(z, what):
    """Functions of real numbers refuse a complex one instead of dropping its imaginary part."""
    z = complex(z)
    if abs(z.imag) > TINY * max(1.0, abs(z.real)):
        raise Bad(f'{what} needs a real number, got {z}')
    return z.real


def power(a, b):
    a, b = complex(a), complex(b)
    if a == 0:
        if b.real > 0:
            return 0j
        if b == 0:
            return 1 + 0j
        raise Bad('zero to a negative power')
    if a.imag == 0 and b.imag == 0 and (a.real > 0 or b.real == int(b.real)):
        return complex(a.real ** b.real)
    return cmath.exp(b * cmath.log(a))


def divide(a, b):
    if b == 0:
        raise Bad('division by zero')
    return complex(a) / complex(b)


def parallel(a, b):
    if a == 0 or b == 0:
        return 0j
    return divide(a * b, a + b)


def log(z, what):
    if z == 0:
        raise Bad(f'{what} of zero')
    return cmath.log(z)


UNARY = {
    'neg': lambda a: -a,
    'sqrt': cmath.sqrt,
    'exp': cmath.exp,
    'ln': lambda a: log(a, 'ln'),
    'log10': lambda a: log(a, 'log10') / math.log(10),
    'log2': lambda a: log(a, 'log2') / math.log(2),
    'sin': lambda a: math.sin(real(a, 'sin')),
    'cos': lambda a: math.cos(real(a, 'cos')),
    'tan': lambda a: math.tan(real(a, 'tan')),
    'asin': lambda a: math.asin(real(a, 'asin')),
    'acos': lambda a: math.acos(real(a, 'acos')),
    'atan': lambda a: math.atan(real(a, 'atan')),
    'sinh': lambda a: math.sinh(real(a, 'sinh')),
    'cosh': lambda a: math.cosh(real(a, 'cosh')),
    'tanh': lambda a: math.tanh(real(a, 'tanh')),
    'abs': abs,
    'arg': lambda a: math.atan2(a.imag, a.real),
    'deg': lambda a: real(a, 'deg') * 180 / math.pi,
    'rad': lambda a: real(a, 'rad') * math.pi / 180,
    're': lambda a: a.real,
    'im': lambda a: a.imag,
    'conj': lambda a: a.conjugate(),
    'floor': lambda a: math.floor(real(a, 'floor')),
    'ceil': lambda a: math.ceil(real(a, 'ceil')),
    'round': lambda a: math.floor(real(a, 'round') + 0.5),
    'db': lambda a: 20 * math.log10(abs(a)) if a != 0 else -math.inf,
    'db10': lambda a: 10 * math.log10(real(a, 'db10')) if real(a, 'db10') > 0 else -math.inf,
    'undb': lambda a: 10 ** (real(a, 'undb') / 20),
    'undb10': lambda a: 10 ** (real(a, 'undb10') / 10),
}
BINARY = {
    '+': lambda a, b: a + b,
    '-': lambda a, b: a - b,
    '*': lambda a, b: a * b,
    '/': divide,
    '^': power,
    'atan2': lambda a, b: math.atan2(real(a, 'atan2'), real(b, 'atan2')),
    'hypot': lambda a, b: math.hypot(real(a, 'hypot'), real(b, 'hypot')),
    'min': lambda a, b: min(real(a, 'min'), real(b, 'min')),
    'max': lambda a, b: max(real(a, 'max'), real(b, 'max')),
    'par': parallel,
}


def evaluate(program, values):
    """Run a postfix program on complex values; the script's evaluator is its twin."""
    stack = []
    for token in program:
        if isinstance(token, (int, float)):
            stack.append(complex(token))
        elif token.startswith('$'):
            if token[1:] not in values:
                raise Bad(f'no value for {token[1:]}')
            stack.append(complex(values[token[1:]]))
        elif token in CONSTANTS:
            stack.append(complex(CONSTANTS[token]))
        elif token in UNARY:
            stack.append(complex(UNARY[token](stack.pop())))
        else:
            b = stack.pop()
            a = stack.pop()
            stack.append(complex(BINARY[token](a, b)))
    if len(stack) != 1:
        raise Bad('malformed program')
    return tidy(stack[0])


def tidy(z):
    """A real number when the imaginary part is rounding noise."""
    z = complex(z)
    if abs(z.imag) <= TINY * max(1.0, abs(z.real)):
        return z.real
    return z


def value(source, values):
    return evaluate(rpn(parse(source)), values)


def si(text):
    """A given value: 5, 0.1, '4.7k', '100n', '2.2M', '1e-6'."""
    if isinstance(text, (int, float, complex)):
        return text
    body = text.strip()
    scale = 0
    if body and body[-1] in PREFIXES:
        scale, body = PREFIXES[body[-1]], body[:-1]
    try:
        return float(body) * 10.0 ** scale
    except ValueError as error:
        raise Bad(f'not a value: {text!r}') from error


def digits(x, places=4):
    """x to four significant digits without trailing zeros or an exponent."""
    if x == 0:
        return '0'
    text = f'{x:.{max(0, places - 1 - math.floor(math.log10(abs(x))))}f}'
    if '.' in text:
        text = text.rstrip('0').rstrip('.')
    return text.replace('-', '−')


def scaled(magnitude):
    """The power of a thousand that leaves 1 ≤ mantissa < 1000, within f … T."""
    if magnitude == 0:
        return 0
    exponent = 3 * math.floor(math.log10(magnitude) / 3)
    exponent = max(-15, min(12, exponent))
    # 999.96 would print as 1000: move up a prefix.
    if exponent < 12 and float(f'{magnitude / 10.0 ** exponent:.3g}') >= 1000:
        exponent += 3
    return exponent


def plain(x):
    """A counted quantity: four significant digits, powers of ten for the very large and small."""
    if x == 0:
        return '0'
    if abs(x) < 1e9 and x == round(x):
        return str(int(x)).replace('-', '−')
    if 1e-3 <= abs(x) < 1e6:
        return digits(x)
    exponent = math.floor(math.log10(abs(x)))
    mantissa = float(f'{x / 10.0 ** exponent:.3e}')
    if abs(mantissa) >= 10:
        mantissa, exponent = mantissa / 10, exponent + 1
    return f'{digits(mantissa)}×10^{exponent}'.replace('-', '−')


def counted(unit):
    """A unit that takes no prefix: a count, a ratio, or a power such as m², where a prefix would be wrong."""
    return unit in PLAIN or any(mark in unit for mark in '²³^')


def split(z, unit):
    """A value as (number, prefix): ('1.599', 'm'), ('(1.2 − j0.5)', 'k'), ('1.381×10^−23', '')."""
    z = tidy(z)
    parts = (z.real, z.imag) if isinstance(z, complex) else (z, 0.0)
    if any(math.isnan(part) or math.isinf(part) for part in parts):
        return '—', ''
    size = abs(z)
    if counted(unit) or (size != 0 and not 1e-15 <= size < 1e15):
        if isinstance(z, complex):
            return f'({plain(z.real)} {"−" if z.imag < 0 else "+"} j{plain(abs(z.imag))})', ''
        return plain(z), ''
    exponent = scaled(size)
    factor = 10.0 ** exponent
    if isinstance(z, complex):
        sign = '−' if z.imag < 0 else '+'
        return f'({digits(z.real / factor)} {sign} j{digits(abs(z.imag) / factor)})', SHOWN[exponent]
    return digits(z / factor), SHOWN[exponent]


def show(z, unit=''):
    """A value as the reader sees it: 1.599 mA, 0.32, 47 kΩ, (1.2 − j0.5) kΩ, 45°, —."""
    number, prefix = split(z, unit)
    if number == '—' or not unit:
        return number
    gap = '' if unit in ('°', '%') else '\u00a0'
    return f'{number}{gap}{prefix}{unit}'


def symbol(name):
    """TeX for a variable name: Vin is V_{in}, R1 is R_1, tau is \\tau, omega0 is \\omega_0.

    A Greek name is recognised alone or before a digit, an underscore or a capital.
    """
    head, rest = name[0], name[1:]
    for greek in sorted(GREEK, key=len, reverse=True):
        after = name[len(greek):]
        if name.startswith(greek) and (not after or after[0].isdigit() or after[0] == '_' or after[0].isupper()):
            head, rest = '\\' + greek, after
            break
    rest = rest.lstrip('_')
    if not rest:
        return head
    return f'{head}_{rest}' if len(rest) == 1 else f'{head}_{{{rest}}}'


def unit_tex(unit):
    return '\\mathrm{' + unit.replace('%', '\\%').replace('°', '\\degree ') + '}' if unit else ''


def number_tex(x):
    """A literal as TeX: 2, 0.5, 1.38\\times10^{-23}."""
    text = plain(x)
    if '×10^' in text:
        mantissa, exponent = text.split('×10^')
        return f'{mantissa}\\times10^{{{exponent}}}'
    return text


def quantity_tex(z, unit):
    """A given value with its unit, set upright; a negative one in brackets."""
    number, prefix = split(z, unit)
    body = number.replace('−', '-')
    if '×10^' in body:
        mantissa, exponent = body.split('×10^')
        body = f'{mantissa}\\times10^{{{exponent}}}'
    if number != '—' and unit:
        body += ('' if unit in ('°', '%') else '\\,') + unit_tex(prefix + unit)
    return f'\\left({body}\\right)' if body.startswith('-') else body


# Binding strength, loosest first.
LEVEL = {'+': 1, '-': 1, '*': 2, 'par': 2, 'neg': 3, '^': 4}
WORDS = {'sin': '\\sin', 'cos': '\\cos', 'tan': '\\tan', 'asin': '\\arcsin', 'acos': '\\arccos',
         'atan': '\\arctan', 'sinh': '\\sinh', 'cosh': '\\cosh', 'tanh': '\\tanh', 'ln': '\\ln',
         'log10': '\\log_{10}', 'log2': '\\log_{2}', 're': '\\Re', 'im': '\\Im', 'floor': None, 'ceil': None,
         'round': '\\operatorname{round}', 'atan2': '\\atan2', 'min': '\\min', 'max': '\\max',
         'undb': None, 'undb10': None}


def tex(tree, symbols=None, values=None):
    """The expression as TeX. With values, each variable is replaced by its value and unit.

    symbols maps a name to (TeX, unit) or to a unit alone; a name it lacks is set by symbol().
    """
    symbols = symbols or {}

    def entry(name):
        found = symbols.get(name, '')
        return found if isinstance(found, tuple) else (symbol(name), found)

    def level(node):
        if node[0] in ('+', '-', '*', '^', 'neg'):
            return LEVEL[node[0]]
        if node[0] == 'call' and node[1] == 'par':
            return LEVEL['par']
        if node[0] == 'num' and node[1] < 0:
            return LEVEL['neg']
        return 9

    def wrap(node, least):
        text = walk(node)
        return f'\\left({text}\\right)' if level(node) < least else text

    def numeric(node):
        """Printed as a number, so a product with it needs a cross, not a space."""
        return node[0] == 'num' or (values is not None and node[0] == 'name' and node[1] not in CONSTANTS)

    def walk(node):
        kind = node[0]
        if kind == 'num':
            return number_tex(node[1])
        if kind == 'name':
            if node[1] == 'pi':
                return '\\pi'
            if node[1] == 'j':
                return 'j'
            if values is not None:
                if node[1] not in values:
                    raise Bad(f'no value for {node[1]}')
                return quantity_tex(values[node[1]], entry(node[1])[1])
            return entry(node[1])[0]
        if kind == 'neg':
            return '-' + wrap(node[1], LEVEL['neg'])
        if kind == '+':
            return f'{walk(node[1])} + {walk(node[2])}'
        if kind == '-':
            return f'{walk(node[1])} - {wrap(node[2], 2)}'
        if kind == '*':
            left, right = wrap(node[1], 2), wrap(node[2], 2)
            last = node[1]
            while last[0] == '*':
                last = last[2]
            if values is not None and (numeric(node[2]) or numeric(last)):
                return f'{left} \\times {right}'
            if node[2][0] in ('num', 'neg'):
                return f'{left} \\cdot {right}'
            return f'{left} \\, {right}'
        if kind == '/':
            return f'\\frac{{{walk(node[1])}}}{{{walk(node[2])}}}'
        if kind == '^':
            base = walk(node[1])
            simple = node[1][0] == 'num' and node[1][1] >= 0 or (node[1][0] == 'name' and values is None) or \
                (node[1][0] == 'name' and node[1][1] in CONSTANTS)
            if not simple:
                base = f'\\left({base}\\right)'
            return f'{{{base}}}^{{{walk(node[2])}}}'
        name, args = node[1], node[2]
        inner = [walk(arg) for arg in args]
        if name == 'sqrt':
            return f'\\sqrt{{{inner[0]}}}'
        if name == 'exp':
            return f'e^{{{inner[0]}}}'
        if name == 'abs':
            return f'\\left|{inner[0]}\\right|'
        if name == 'arg':
            return f'\\angle {wrap(args[0], 3)}'
        if name in ('deg', 'rad'):
            return inner[0]
        if name == 'conj':
            return f'{{{wrap(args[0], 9)}}}^{{\\ast}}'
        if name == 'hypot':
            return f'\\sqrt{{{{{wrap(args[0], 9)}}}^{{2}} + {{{wrap(args[1], 9)}}}^{{2}}}}'
        if name == 'par':
            return ' \\parallel '.join(wrap(arg, 3) for arg in args)
        if name == 'db':
            return f'20 \\log_{{10}} \\left|{inner[0]}\\right|'
        if name == 'db10':
            return f'10 \\log_{{10}} \\left({inner[0]}\\right)'
        if name == 'undb':
            return f'{{10}}^{{{inner[0]} / 20}}'
        if name == 'undb10':
            return f'{{10}}^{{{inner[0]} / 10}}'
        if name == 'floor':
            return f'\\lfloor {inner[0]} \\rfloor'
        if name == 'ceil':
            return f'\\lceil {inner[0]} \\rceil'
        return f'{WORDS[name]}\\left({", ".join(inner)}\\right)'
    return walk(tree)

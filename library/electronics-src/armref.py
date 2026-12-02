"""Check the guide's AArch64 programs against Jon's Arm Reference, and link each instruction to its page.

Every instruction in an AArch64 program, with the program's macros expanded, must match one of the
assembler syntax templates in the reference's archive (library/arm-src/archive/latest_aarch64), such as

    FADD <Dd>, <Dn>, <Dm>
    LDR <Dt>, [<Xn|SP>{, #<pimm>}]

or the guide is not built. Immediates carry their #, as the templates write them. Where several
pages' templates match (an alias such as MOV is one instruction with several pages), the most specific
template wins: a plain register over <Xn|SP>, a shifted register over an extended one; that is the
form the assembler encodes. The matched pages are listed under the program, linked to the offline
reference in library/arm-reference. A constant named with .equ or .set is checked as its value.
"""
import re
from functools import lru_cache
from html import escape
from pathlib import Path

ARCHIVE = Path(__file__).resolve().parents[1] / 'arm-src' / 'archive' / 'latest_aarch64'
PAGES = Path(__file__).resolve().parents[1] / 'arm-reference' / 'latest_aarch64'
LINK = '../arm-reference/latest_aarch64'

NUM = r'[-+]?(?:0x[0-9a-f]+|\d+(?:\.\d*)?(?:e[-+]?\d+)?)'
IMM = rf'(?:{NUM}|:lo12:[\w.$]+)'
LABEL = r'(?:[a-z_.$][\w.$]*|\d+[fb])'
COND = r'(?:eq|ne|cs|hs|cc|lo|mi|pl|vs|vc|hi|ls|ge|lt|gt|le|al|nv)'
REG = r'(?:[0-9]|[12][0-9]|30)'
EXTEND = r'(?:uxtb|uxth|uxtw|uxtx|sxtb|sxth|sxtw|sxtx|lsl)'
ARRANGE = r'(?:8b|16b|4h|8h|2s|4s|1d|2d|1q|2h|4b|b|h|s|d)'


def placeholder(token):
    """A regular expression for one <...> field of a template; None for fields the guide never uses."""
    if token in ('<label>',):
        return LABEL
    if token == '<cond>':
        return COND
    if token == '<invcond>':                # written as the condition meant; AL and NV are not allowed
        return r'(?:eq|ne|cs|hs|cc|lo|mi|pl|vs|vc|hi|ls|ge|lt|gt|le)'
    if token == '<extend>':
        return EXTEND
    if token in ('<R><m>', '<R><n>', '<R><t>', '<R><d>'):
        return rf'(?:[wx]{REG}|[wx]zr)'
    if token in ('<V><d>', '<V><n>', '<V><m>', '<V><t>'):
        return r'[bhsdq](?:[0-9]|[12][0-9]|3[01])'
    m = re.fullmatch(r'<([XW])([a-z]+\d?)(\|W?SP)?>', token)
    if m:
        letter = m.group(1).lower()
        if m.group(3):
            return rf'(?:{letter}{REG}|{"sp" if letter == "x" else "wsp"})'
        return rf'(?:{letter}{REG}|{letter}zr)'
    m = re.fullmatch(r'<([BHSDQ])([a-z]+\d?)>', token)
    if m:
        return rf'{m.group(1).lower()}(?:[0-9]|[12][0-9]|3[01])'
    m = re.fullmatch(r'<V([a-z]+\d?)>', token)
    if m:
        return r'v(?:[0-9]|[12][0-9]|3[01])'
    if token in ('<T>', '<Ts>', '<Ta>', '<Tb>'):
        return ARRANGE
    if re.fullmatch(r'<(imm\d*|simm|pimm|uimm\d*|amount|lsb|width|fbits|shift|index\d?|immr|imms|nzcv|const|'
                    r'rotate|fpimm|bit|pos)>', token):
        return IMM
    return None


def template_regex(template):
    """The regular expression for a template, written in lower case with ', ' between operands."""
    text = template
    text = text.replace('{, <shift> #<amount>}', '\0shiftamount\0')
    text = text.replace('{, <extend> {#<amount>}}', '\0extendamount\0')
    text = text.replace('{, <extend> {<amount>}}', '\0extendamount\0')
    text = text.replace('{, <shift>}', '\0immshift\0')
    out, i = [], 0
    while i < len(text):
        c = text[i]
        if c == '\0':
            j = text.index('\0', i + 1)
            word = text[i + 1:j]
            out.append({'shiftamount': r'(?:, (?:lsl|lsr|asr|ror) #\d+)?',
                        'extendamount': rf'(?:, {EXTEND}(?: #?\d+)?)?',
                        'immshift': r'(?:, lsl #(?:0|12))?'}[word])
            i = j + 1
        elif c == '<':
            j = text.index('>', i)
            token = text[i:j + 1]
            # two fields written together, such as <R><m> or <V><d>
            if text[j + 1:j + 2] == '<' and token in ('<R>', '<V>'):
                k = text.index('>', j + 1)
                token = text[i:k + 1]
                j = k
            pattern = placeholder(token)
            if pattern is None:
                return None
            out.append(pattern)
            i = j + 1
        elif c == '{':
            out.append('(?:')
            i += 1
        elif c == '}':
            out.append(')?')
            i += 1
        elif c in '()|':
            out.append({'(': '(?:', ')': ')', '|': '|'}[c])
            i += 1
        elif c == ' ' and text[i + 1:i + 2] == '{':
            out.append('(?: ')              # an optional last operand, such as RET {<Xn>}
            i += 2
        elif c == ' ':
            out.append(' ')
            i += 1
        else:
            out.append(re.escape(c.lower()))
            i += 1
    return re.compile(''.join(out))


def specificity(template):
    """Lower is more specific: how many fields accept more than one kind of operand."""
    return template.count('|SP') + template.count('|WSP') + template.count('<R>') + template.count('<extend>')


@lru_cache(maxsize=None)
def templates():
    """{mnemonic: [(regex, specificity, page stem, page title)]} from every page of the archive."""
    table = {}
    for path in sorted(ARCHIVE.glob('*.md')):
        lines = path.read_text(encoding='utf-8').split('\n')
        title = lines[0][2:].split(' — ')[0].strip()
        inside = False
        for line in lines:
            if line.startswith('```'):
                inside = line.strip() == '```asm'
                continue
            if not inside or not line.strip():
                continue
            template = re.sub(r'\s*//.*$', '', line).strip()
            regex = template_regex(template)
            if regex is None:
                continue
            mnemonic = re.split(r'[ .<]', template.lower(), maxsplit=1)[0]
            table.setdefault(mnemonic, []).append((regex, specificity(template), path.stem, title))
    return table


def normalise(instruction):
    text = re.sub(r'\s*,\s*', ', ', instruction.strip().lower())
    return re.sub(r'\s+', ' ', text)


def instructions(source):
    """The instructions of an AArch64 program in order, with its .macro definitions expanded and each
    .equ or .set constant after a # replaced by its value, as the assembler encodes it."""
    source = re.sub(r'/\*.*?\*/', '', source, flags=re.S)
    constants = dict(re.findall(rf'^\s*\.(?:equ|set)\s+([A-Za-z_.$][\w.$]*)\s*,\s*({NUM})\s*(?://.*)?$',
                                source, re.M | re.I))
    for name, value in constants.items():
        source = re.sub(rf'#{re.escape(name)}\b', '#' + value, source)
    macros, out, defining = {}, [], None
    for raw in source.split('\n'):
        line = re.sub(r'//.*$', '', raw).strip()
        if defining is not None:
            if line == '.endm':
                defining = None
            else:
                macros[defining][1].append(line)
            continue
        m = re.match(r'\.macro\s+(\w+)\s*(.*)$', line)
        if m:
            defining = m.group(1)
            macros[defining] = ([a.strip() for a in m.group(2).split(',') if a.strip()], [])
            continue
        while True:
            m = re.match(r'([\w.$]+):\s*(.*)$', line)
            if not m:
                break
            line = m.group(2)
        if not line or line.startswith('.'):
            continue
        word, _, rest = line.partition(' ')
        if word in macros:
            names, body = macros[word]
            values = [v.strip() for v in rest.split(',')]
            for template in body:
                for name, value in zip(names, values):
                    template = template.replace('\\' + name, value)
                if template:
                    out.append(normalise(template))
        else:
            out.append(normalise(line))
    return out


def mov_immediate(instruction):
    """The page of the instruction the assembler encodes for MOV <Xd>, #<imm>: MOVZ when the value is one
    16-bit chunk, else MOVN when its complement is, else ORR with a bitmask immediate."""
    register, _, value = instruction[4:].partition(', #')
    bits = 64 if register.startswith('x') else 32
    value = int(value, 0) & ((1 << bits) - 1)
    chunks = [(value >> shift) & 0xffff for shift in range(0, bits, 16)]
    if sum(1 for c in chunks if c) <= 1:
        return 'mov_movz'
    inverted = ~value & ((1 << bits) - 1)
    if sum(1 for shift in range(0, bits, 16) if (inverted >> shift) & 0xffff) <= 1:
        return 'mov_movn'
    return 'mov_orr_log_imm'


def page_for(instruction):
    """(page stem, page title) of the reference page whose template the instruction matches."""
    mnemonic = re.split(r'[ .]', instruction, maxsplit=1)[0]
    found = [(score, stem, title) for regex, score, stem, title in templates().get(mnemonic, ())
             if regex.fullmatch(instruction)]
    if not found:
        raise ValueError(f'AArch64 instruction not in the Arm reference: {instruction!r}')
    best = min(score for score, _, _ in found)
    pages = sorted({(stem, title) for score, stem, title in found if score == best})
    if len(pages) > 1 and mnemonic == 'mov':
        pages = [page for page in pages if page[0] == mov_immediate(instruction)]
    if len(pages) != 1:
        raise ValueError(f'AArch64 instruction {instruction!r} matches several reference pages: {pages}')
    return pages[0]


def pages(source):
    """The reference pages a program uses, in order of first use, without repeats."""
    seen = []
    for instruction in instructions(source):
        page = page_for(instruction)
        if page not in seen:
            seen.append(page)
    return seen


def links(source):
    """HTML: the instructions a program uses, in alphabetical order, each linked to its page in the
    offline reference."""
    for stem, _ in pages(source):
        if not (PAGES / f'{stem}.html').exists():
            raise ValueError(f'the Arm reference page {stem}.html is missing; build library/arm-src first')
    items = ', '.join(f'<a href="{LINK}/{stem}.html">{escape(title)}</a>'
                      for stem, title in sorted(pages(source), key=lambda page: (page[1], page[0])))
    return f'<p class="label">Instructions, from Jon\'s Arm Reference</p><p class="refs">{items}</p>'


if __name__ == '__main__':
    import sys
    for name in sys.argv[1:]:
        text = Path(name).read_text(encoding='utf-8')
        for instruction in instructions(text):
            print(f'{instruction:44} {page_for(instruction)}')

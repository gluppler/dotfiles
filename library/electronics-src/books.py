"""The owner's reference books the chapters were written from, and the closing Sources section.

A chapter that draws on these books cites them by chapter, section and page (charter A11) in one
table at its end. The pages teach everything themselves: the citations say where each section
came from, not where to read on.
"""
from page import p, table, ul

AOE = '<em>The Art of Electronics</em> (Horowitz and Hill, 3rd ed.)'
BOGATIN = '<em>Signal and Power Integrity — Simplified</em> (Bogatin, 2nd ed.)'
BRYANT = "<em>Computer Systems: A Programmer's Perspective</em> (Bryant and O'Hallaron)"
JOHNSON = '<em>High-Speed Digital Design: A Handbook of Black Magic</em> (Johnson and Graham)'
KANG = '<em>CMOS Digital Integrated Circuits</em> (Kang and Leblebici, 3rd ed.)'
LUDWIG = '<em>RF Circuit Design</em> (Ludwig and Bretchko)'
MANO = '<em>Digital Design</em> (Mano and Ciletti, 6th ed.)'
OTT = '<em>Electromagnetic Compatibility Engineering</em> (Ott)'
PATTERSON = '<em>Computer Organization and Design</em> (Patterson and Hennessy, revised 4th ed.)'
POZAR = '<em>Microwave Engineering</em> (Pozar, 4th ed.)'


def sources(out, cites, books, note=None):
    """The Sources section for a chapter whose sections are out: cites is (section id, (source, ...)) for
    each section written from the books, books the full entries listed under the table."""
    titles = {key: title for key, title, _ in out}
    rows = [[f'<a href="#{key}">{titles[key]}</a>', '; '.join(found) + '.'] for key, found in cites]
    body = [p('This chapter was written for the library from the books below and needs none of them: everything '
              'it teaches is on this page. Each row names a section and the chapters, sections and pages it draws '
              'on.'),
            table(['Section', 'Written from'], *rows)]
    if note:
        body.append(p(note))
    body.append(ul(*books))
    return 'sources', 'Sources', body

"""Three-dimensional models that a reader can turn with the mouse, a finger or the arrow keys.

A Model is a list of parts in model coordinates (x along, y across and away, z up). Parts must
not overlap one another (they may touch): each is painted whole, after every part it hides. It is
drawn here once as SVG, so the page shows a picture even without its script, and handed to
viewer.js as JSON, which redraws it whenever the reader drags it. Both draw the same way: each
part is cut into flat faces, shaded by a light fixed to the viewer, and parts are painted in an
order found from the planes that separate them. Keep the two in step.
"""
import json
import math
from html import escape

from draw import head, num, poly, rich

# Each material: a dark and a light colour, mixed by how squarely a face meets the light, and an edge colour.
MATERIALS = {
    'metal': ((112, 112, 112), (250, 250, 250), '#000'),
    'board': ((22, 22, 22), (66, 66, 66), '#6a6a6a'),
    'jacket': ((30, 30, 30), (82, 82, 82), '#808080'),
    'foam': ((40, 40, 40), (115, 115, 115), '#8a8a8a'),
    'braid': ((70, 70, 70), (175, 175, 175), '#000'),
    'glass': ((20, 20, 20), (70, 70, 70), '#9a9a9a'),
}
LIGHT = (-0.35, 0.55, 0.75)
_L = math.sqrt(sum(c * c for c in LIGHT))
LIGHT = tuple(c / _L for c in LIGHT)


def rounded(value):
    return float(f'{value:.4g}') if value else 0


def flat(points):
    return [rounded(c) for p in points for c in p]


def newell(points):
    """Normal of a polygon by Newell's method: the right-hand rule round its vertices."""
    nx = ny = nz = 0.0
    for (x1, y1, z1), (x2, y2, z2) in zip(points, points[1:] + points[:1]):
        nx += (y1 - y2) * (z1 + z2)
        ny += (z1 - z2) * (x1 + x2)
        nz += (x1 - x2) * (y1 + y2)
    return nx, ny, nz


class Model:
    """Parts in model coordinates, optionally in frames that the reader chooses between."""

    def __init__(self, title, width=900, height=420, azimuth=-35, elevation=25, fit=0.86):
        self.title, self.width, self.height = title, width, height
        self.azimuth, self.elevation, self.fit = azimuth, elevation, fit
        self.items, self.frames = [], []
        self.current = self.items

    # Building.

    def frame(self, label):
        """Parts added from now on belong to a frame with this label; the reader picks one at a time."""
        self.frames.append({'label': label, 'items': []})
        self.current = self.frames[-1]['items']
        return self

    def shared(self):
        self.current = self.items
        return self

    def face(self, points, material='board', double=False):
        self.current.append(['f', material, 1 if double else 0, flat(points)])

    def box(self, x0, y0, z0, x1, y1, z1, material='board'):
        self.current.append(['b', material] + [rounded(v) for v in (x0, y0, z0, x1, y1, z1)])

    def cylinder(self, x0, x1, cy, cz, r, material='metal', sides=28):
        """A cylinder along x."""
        self.current.append(['c', material] + [rounded(v) for v in (x0, x1, cy, cz, r)] + [sides])

    def line(self, points, cls='w thin'):
        self.current.append(['l', cls, flat(points)])

    def arrow(self, a, b, cls='w thin'):
        self.current.append(['a', cls, flat([a, b])])

    def point(self, p, r=3.5, cls='fill'):
        self.current.append(['p', cls, flat([p]), r])

    def label(self, p, words, dx=0, dy=0, anchor='middle', cls='t s'):
        self.current.append(['t', cls, flat([p]), rich(words), dx, dy, anchor])

    # Geometry shared by the SVG drawing here and the script in the page.

    def bounds(self):
        points = []
        for item in self.items + [i for f in self.frames for i in f['items']]:
            points += corners(item)
        lo = [min(p[k] for p in points) for k in range(3)]
        hi = [max(p[k] for p in points) for k in range(3)]
        return lo, hi

    def camera(self):
        """Centre of rotation, scale and where the centre sits on screen, fitted to the starting view."""
        lo, hi = self.bounds()
        centre = [(a + b) / 2 for a, b in zip(lo, hi)]
        view = View(self.azimuth, self.elevation, 1, centre, 0, 0)
        # Fitted to every frame at once, so switching frames never runs off the edge.
        projected = [view.P(p) for item in self.items + [i for f in self.frames for i in f['items']]
                     for p in corners(item)]
        xs, ys = [p[0] for p in projected], [p[1] for p in projected]
        width, height = (max(xs) - min(xs)) or 1, (max(ys) - min(ys)) or 1
        scale = self.fit * min((self.width - 40) / width, (self.height - 40) / height)
        cx = self.width / 2 - scale * (max(xs) + min(xs)) / 2
        cy = self.height / 2 - scale * (max(ys) + min(ys)) / 2
        # Rounded as they are written to the page, so this drawing and the script's start from the same numbers.
        return [rounded(v) for v in centre], rounded(scale), rounded(cx), rounded(cy)

    def data(self):
        centre, scale, cx, cy = self.camera()
        out = {'w': self.width, 'h': self.height, 'az': self.azimuth, 'el': self.elevation, 's': scale,
               'cx': cx, 'cy': cy, 'c': centre,
               'mats': MATERIALS, 'items': self.items}
        if self.frames:
            out['frames'] = self.frames
        text = json.dumps(out, ensure_ascii=False, separators=(',', ':'))
        # Safe inside a script element and as XML text.
        return text.replace('&', '\\u0026').replace('<', '\\u003c').replace('>', '\\u003e')

    def svg(self, ident, static=True):
        centre, scale, cx, cy = self.camera()
        view = View(self.azimuth, self.elevation, scale, centre, cx, cy)
        body = render(view, expand(self.items) + expand(self.frames[0]['items'] if self.frames else [])) \
            if static else ('<g class="scene"></g><g class="labels"><text class="t s" x="50%" y="50%" '
                            'text-anchor="middle">This view needs the page’s own script to draw.</text></g>')
        return (f'<svg viewBox="0 0 {self.width} {self.height}" width="{self.width}" height="{self.height}" '
                f'role="img" aria-labelledby="{ident}-title" tabindex="0"><title id="{ident}-title">'
                f'{escape(self.title)}</title>{body}</svg>')


def corners(item):
    kind = item[0]
    if kind in ('f', 'l', 'a', 'p', 't'):
        values = item[3] if kind == 'f' else item[2]
        return [values[i:i + 3] for i in range(0, len(values) - 2, 3)]
    if kind == 'b':
        x0, y0, z0, x1, y1, z1 = item[2:8]
        return [(x, y, z) for x in (x0, x1) for y in (y0, y1) for z in (z0, z1)]
    if kind == 'c':
        x0, x1, cy, cz, r = item[2:7]
        return [(x, cy + dy, cz + dz) for x in (x0, x1) for dy in (-r, r) for dz in (-r, r)]
    return []


class View:
    """The projection: turn by azimuth about z, tilt by elevation, scale, and put the centre at (cx, cy)."""

    def __init__(self, azimuth, elevation, scale, centre, cx, cy):
        a, e = math.radians(azimuth), math.radians(elevation)
        self.ca, self.sa, self.ce, self.se = math.cos(a), math.sin(a), math.cos(e), math.sin(e)
        self.s, self.c, self.cx, self.cy = scale, centre, cx, cy

    def P(self, p):
        x, y, z = p[0] - self.c[0], p[1] - self.c[1], p[2] - self.c[2]
        x1, y1 = x * self.ca - y * self.sa, x * self.sa + y * self.ca
        return self.cx + self.s * x1, self.cy - self.s * (z * self.ce + y1 * self.se), y1 * self.ce - z * self.se

    def towards(self):
        """The direction from the scene towards the viewer, in model coordinates."""
        return -self.sa * self.ce, -self.ca * self.ce, self.se

    def camera(self, n):
        """A direction in viewer terms: right, up, and towards the viewer."""
        x1, y1 = n[0] * self.ca - n[1] * self.sa, n[0] * self.sa + n[1] * self.ca
        return x1, n[2] * self.ce + y1 * self.se, -(y1 * self.ce - n[2] * self.se)


def expand(items):
    """Cut parts into groups of drawable pieces. Each group is one solid, face, segment, arrow or dot, with its
    bounding box in model space, and is painted whole; labels have no box and are drawn on top."""
    groups = []
    for item in items:
        kind = item[0]
        if kind == 'f':
            points = corners(item)
            groups.append(group([('poly', points, newell(points), item[1], item[2], 'edge')]))
        elif kind == 'b':
            groups.append(group(box_pieces(item)))
        elif kind == 'c':
            groups.append(group(cylinder_pieces(item)))
        elif kind == 'l':
            points = corners(item)
            for a, b in zip(points, points[1:]):
                groups.append(group([('seg', [a, b], item[1])]))
        elif kind == 'a':
            groups.append(group([('arrow', corners(item), item[1])]))
        elif kind == 'p':
            groups.append(group([('dot', corners(item), item[1], item[3])]))
        elif kind == 't':
            groups.append((None, None, [('text', corners(item), item[1], item[3], item[4], item[5], item[6])]))
    return groups


def group(pieces):
    points = [p for piece in pieces for p in piece[1]]
    return [min(p[k] for p in points) for k in range(3)], [max(p[k] for p in points) for k in range(3)], pieces


def box_pieces(item):
    material, (x0, y0, z0, x1, y1, z1) = item[1], item[2:8]
    dx, dy, dz = x1 - x0, y1 - y0, z1 - z0
    # Each face: origin, two edge vectors whose cross product points outwards.
    faces = [((x0, y0, z1), (dx, 0, 0), (0, dy, 0)), ((x0, y0, z0), (0, dy, 0), (dx, 0, 0)),
             ((x0, y0, z0), (dx, 0, 0), (0, 0, dz)), ((x0, y1, z0), (0, 0, dz), (dx, 0, 0)),
             ((x0, y0, z0), (0, 0, dz), (0, dy, 0)), ((x1, y0, z0), (0, dy, 0), (0, 0, dz))]
    out, normals = [], []
    for o, u, v in faces:
        n = (u[1] * v[2] - u[2] * v[1], u[2] * v[0] - u[0] * v[2], u[0] * v[1] - u[1] * v[0])
        normals.append(n)
        corner = [o, tuple(o[k] + u[k] for k in range(3)), tuple(o[k] + u[k] + v[k] for k in range(3)),
                  tuple(o[k] + v[k] for k in range(3))]
        out.append(('poly', corner, n, material, 0, 'self'))
    # The twelve edges, each drawn when either face beside it is turned towards the viewer.
    top, bottom, front, back, left, right = normals
    for a, b, n1, n2 in (((x0, y0, z1), (x1, y0, z1), top, front), ((x0, y1, z1), (x1, y1, z1), top, back),
                         ((x0, y0, z1), (x0, y1, z1), top, left), ((x1, y0, z1), (x1, y1, z1), top, right),
                         ((x0, y0, z0), (x1, y0, z0), bottom, front), ((x0, y1, z0), (x1, y1, z0), bottom, back),
                         ((x0, y0, z0), (x0, y1, z0), bottom, left), ((x1, y0, z0), (x1, y1, z0), bottom, right),
                         ((x0, y0, z0), (x0, y0, z1), front, left), ((x1, y0, z0), (x1, y0, z1), front, right),
                         ((x0, y1, z0), (x0, y1, z1), back, left), ((x1, y1, z0), (x1, y1, z1), back, right)):
        out.append(('edge', [a, b], (n1, n2), material))
    return out


def cylinder_pieces(item):
    material, (x0, x1, cy, cz, r), sides = item[1], item[2:7], item[7]
    ring = [(cy + r * math.cos(2 * math.pi * k / sides), cz + r * math.sin(2 * math.pi * k / sides))
            for k in range(sides)]
    out = []
    for k in range(sides):
        (ya, za), (yb, zb) = ring[k], ring[(k + 1) % sides]
        middle = 2 * math.pi * (k + 0.5) / sides
        out.append(('poly', [(x0, ya, za), (x0, yb, zb), (x1, yb, zb), (x1, ya, za)],
                    (0, math.cos(middle), math.sin(middle)), material, 0, 'self'))
    out.append(('poly', [(x1, y, z) for y, z in ring], (1, 0, 0), material, 0, 'edge'))
    out.append(('poly', [(x0, y, z) for y, z in reversed(ring)], (-1, 0, 0), material, 0, 'edge'))
    return out


def shade(material, normal, view, double):
    """The fill of a face, or None when it is turned away and may not be seen from behind."""
    n = view.camera(normal)
    length = math.sqrt(sum(c * c for c in n)) or 1
    n = [c / length for c in n]
    if n[2] <= 0:
        if not double:
            return None
        n = [-c for c in n]
    b = 0.18 + 0.82 * max(0.0, sum(a * l for a, l in zip(n, LIGHT)))
    dark, light, _ = MATERIALS[material]
    # Halves round up, as Math.round does in the script.
    return '#' + ''.join(f'{math.floor(d + (l - d) * min(b, 1) + 0.5):02x}' for d, l in zip(dark, light))


def in_front(a, b, towards):
    """Which of two groups hides the other, from a plane between their boxes: 0 for a, 1 for b, None if no plane
    separates them. Of two convex parts on either side of a plane, only the one on the viewer's side can hide
    the other."""
    for k in range(3):
        if abs(towards[k]) < 1e-12:
            continue
        if a[3][k] <= b[2][k] + 1e-9:
            return 1 if towards[k] > 0 else 0
        if b[3][k] <= a[2][k] + 1e-9:
            return 0 if towards[k] > 0 else 1
    return None


def paint_order(drawn, towards):
    """Painter's order: a group is painted after every group it hides; otherwise farthest first."""
    n = len(drawn)
    later, waiting = [[] for _ in range(n)], [0] * n
    for i in range(n):
        for j in range(i + 1, n):
            p, q = drawn[i][1], drawn[j][1]
            if p[2] < q[0] or q[2] < p[0] or p[3] < q[1] or q[3] < p[1]:
                continue                        # apart on screen: their order does not matter
            front = in_front(drawn[i], drawn[j], towards)
            if front is not None:
                back, ahead = (i, j) if front == 1 else (j, i)
                later[back].append(ahead)
                waiting[ahead] += 1
    done, order = [False] * n, []
    for _ in range(n):
        best = -1
        for k in range(n):
            if not done[k] and waiting[k] == 0 and (best < 0 or drawn[k][0] > drawn[best][0]):
                best = k
        if best < 0:                            # a cycle: break it at the farthest group left
            for k in range(n):
                if not done[k] and (best < 0 or drawn[k][0] > drawn[best][0]):
                    best = k
        done[best] = True
        order.append(best)
        for k in later[best]:
            waiting[k] -= 1
    return order


def render(view, groups):
    drawn, labels = [], []
    for lo, hi, pieces in groups:
        if lo is None:
            _, points, cls, html, dx, dy, anchor = pieces[0]
            x, y, _ = view.P(points[0])
            leader = (f'<path class="w faint" d="M {num(x)} {num(y)} L {num(x + dx)} {num(y + dy)}"/>'
                      if dx or dy else '')
            shift = (4 if anchor == 'start' else -4 if anchor == 'end' else 0) if (dx or dy) else 0
            labels.append(f'{leader}<text class="{cls}" x="{num(x + dx + shift)}" y="{num(y + dy + 4)}" '
                          f'text-anchor="{anchor}">{html}</text>')
            continue
        svg = []
        for piece in pieces:
            kind = piece[0]
            flat2 = [view.P(p)[:2] for p in piece[1]]
            if kind == 'poly':
                _, _, normal, material, double, stroke = piece
                fill = shade(material, normal, view, double)
                if fill is None:
                    continue
                line = fill if stroke == 'self' else MATERIALS[material][2]
                width = 0.6 if stroke == 'self' else 0.8
                svg.append(f'<path d="{poly(flat2)} Z" fill="{fill}" stroke="{line}" '
                           f'stroke-width="{width}" stroke-linejoin="round"/>')
            elif kind == 'edge':
                n1, n2 = piece[2]
                if view.camera(n1)[2] > 1e-9 or view.camera(n2)[2] > 1e-9:
                    svg.append(f'<path d="{poly(flat2)}" fill="none" stroke="{MATERIALS[piece[3]][2]}" '
                               f'stroke-width="0.8"/>')
            elif kind == 'seg':
                svg.append(f'<path class="{piece[2]}" d="{poly(flat2)}"/>')
            elif kind == 'arrow':
                (ax, ay), (bx, by) = flat2
                angle = math.atan2(by - ay, bx - ax)
                tx, ty = bx - 5.6 * math.cos(angle), by - 5.6 * math.sin(angle)
                svg.append(f'<path class="{piece[2]}" d="M {num(ax)} {num(ay)} L {num(tx)} {num(ty)}"/>'
                           + head(bx, by, angle, 7))
            elif kind == 'dot':
                x, y = flat2[0]
                svg.append(f'<circle class="{piece[2]}" cx="{num(x)}" cy="{num(y)}" r="{num(piece[3])}"/>')
        if not svg:
            continue
        box = [view.P((x, y, z)) for x in (lo[0], hi[0]) for y in (lo[1], hi[1]) for z in (lo[2], hi[2])]
        depth = view.P([(a + b) / 2 for a, b in zip(lo, hi)])[2]
        # Screen box, widened for arrowheads, dots and strokes.
        screen = [min(p[0] for p in box) - 8, min(p[1] for p in box) - 8, max(p[0] for p in box) + 8,
                  max(p[1] for p in box) + 8]
        drawn.append((depth, screen, lo, hi, ''.join(svg)))
    order = paint_order(drawn, view.towards())
    return ('<g class="scene">' + ''.join(drawn[k][4] for k in order) + '</g><g class="labels">' + ''.join(labels) +
            '</g>')

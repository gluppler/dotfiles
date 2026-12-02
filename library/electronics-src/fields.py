"""Static fields of planar transmission lines, solved on a grid while the page is built.

Laplace's equation by finite differences and over-relaxation, with the permittivity
allowed to change from cell to cell. Electric field lines are traced from the signal
conductor at equal steps of flux, so their spacing shows the field strength; magnetic
field lines are equipotentials of the same structure filled with air, which for a TEM
or quasi-TEM line are the paths the magnetic field follows.
"""
import math

EPS0 = 8.8541878128e-12
C0 = 299792458.0


class Grid:
    """A rectangle of nodes cell apart, from (x0, y0); its outer edge is held at 0 V."""

    def __init__(self, x0, y0, x1, y1, cell):
        self.x0, self.y0, self.cell = x0, y0, cell
        self.nx = round((x1 - x0) / cell) + 1
        self.ny = round((y1 - y0) / cell) + 1
        n = self.nx * self.ny
        self.phi, self.fixed = [0.0] * n, [False] * n
        self.eps = [1.0] * ((self.nx - 1) * (self.ny - 1))    # one per cell, between four nodes
        for i in range(self.nx):
            self.fixed[i] = self.fixed[(self.ny - 1) * self.nx + i] = True
        for j in range(self.ny):
            self.fixed[j * self.nx] = self.fixed[j * self.nx + self.nx - 1] = True

    def nodes(self, x0, y0, x1, y1):
        h = self.cell / 2
        for j in range(self.ny):
            y = self.y0 + j * self.cell
            if y0 - h < y < y1 + h:
                for i in range(self.nx):
                    x = self.x0 + i * self.cell
                    if x0 - h < x < x1 + h:
                        yield j * self.nx + i

    def conductor(self, x0, y0, x1, y1, volts):
        for k in self.nodes(x0, y0, x1, y1):
            self.fixed[k], self.phi[k] = True, volts

    def dielectric(self, x0, y0, x1, y1, er):
        """Cells whose centres lie inside the rectangle get relative permittivity er."""
        for j in range(self.ny - 1):
            y = self.y0 + (j + 0.5) * self.cell
            for i in range(self.nx - 1):
                x = self.x0 + (i + 0.5) * self.cell
                if x0 < x < x1 and y0 < y < y1:
                    self.eps[j * (self.nx - 1) + i] = er

    def permittivity(self, x, y):
        i = min(max(int((x - self.x0) / self.cell), 0), self.nx - 2)
        j = min(max(int((y - self.y0) / self.cell), 0), self.ny - 2)
        return self.eps[j * (self.nx - 1) + i]

    def solve(self, omega=1.88, tolerance=1e-6, sweeps=3000):
        nx, phi = self.nx, self.phi
        cells = lambda i, j: self.eps[j * (nx - 1) + i]
        free = []
        for k, fixed in enumerate(self.fixed):
            if not fixed:
                j, i = divmod(k, nx)
                # Each link to a neighbour crosses the two cells beside it; it takes their mean.
                faces = [(k - 1, (cells(i - 1, j - 1) + cells(i - 1, j)) / 2),
                         (k + 1, (cells(i, j - 1) + cells(i, j)) / 2),
                         (k - nx, (cells(i - 1, j - 1) + cells(i, j - 1)) / 2),
                         (k + nx, (cells(i - 1, j) + cells(i, j)) / 2)]
                total = sum(e for _, e in faces)
                free.append((k, *[m for m, _ in faces], *[e / total for _, e in faces]))
        for _ in range(sweeps):
            change = 0.0
            for k, w, e, s, n, cw, ce, cs, cn in free:
                step = omega * (cw * phi[w] + ce * phi[e] + cs * phi[s] + cn * phi[n] - phi[k])
                phi[k] += step
                change = max(change, abs(step))
            if change < tolerance:
                break
        return self

    def sample(self, values, x, y):
        """Bilinear interpolation of a node array at (x, y)."""
        u = min(max((x - self.x0) / self.cell, 0), self.nx - 1.000001)
        v = min(max((y - self.y0) / self.cell, 0), self.ny - 1.000001)
        i, j = int(u), int(v)
        fu, fv = u - i, v - j
        k = j * self.nx + i
        return (values[k] * (1 - fu) * (1 - fv) + values[k + 1] * fu * (1 - fv) +
                values[k + self.nx] * (1 - fu) * fv + values[k + self.nx + 1] * fu * fv)

    def potential(self, x, y):
        return self.sample(self.phi, x, y)

    def field(self, x, y):
        """E = -grad phi, by central differences half a cell either side."""
        h = self.cell / 2
        return ((self.potential(x - h, y) - self.potential(x + h, y)) / (2 * h),
                (self.potential(x, y - h) - self.potential(x, y + h)) / (2 * h))

    def inside(self, x, y):
        return (self.x0 < x < self.x0 + (self.nx - 1) * self.cell and
                self.y0 < y < self.y0 + (self.ny - 1) * self.cell)

    def charge(self, rect, samples=400):
        """Charge per metre on a conductor at 1 V (so its capacitance per metre), by Gauss's law
        round a rectangle just outside it; also returns the flux density at each sample point."""
        x0, y0, x1, y1 = rect
        perimeter = 2 * (x1 - x0) + 2 * (y1 - y0)
        points, total = [], 0.0
        for k in range(samples):
            s = (k + 0.5) / samples * perimeter
            if s < x1 - x0:
                x, y, n = x0 + s, y0, (0, -1)
            elif s < x1 - x0 + y1 - y0:
                x, y, n = x1, y0 + s - (x1 - x0), (1, 0)
            elif s < 2 * (x1 - x0) + y1 - y0:
                x, y, n = x1 - (s - (x1 - x0) - (y1 - y0)), y1, (0, 1)
            else:
                x, y, n = x0, y1 - (s - 2 * (x1 - x0) - (y1 - y0)), (-1, 0)
            ex, ey = self.field(x, y)
            d = self.permittivity(x, y) * (ex * n[0] + ey * n[1])
            points.append((x, y, d))
            total += d * perimeter / samples
        return EPS0 * total * 1.0, points

    def field_lines(self, rect, count):
        """Lines of E leaving the conductor inside rect, spaced at equal steps of flux."""
        _, points = self.charge(rect)
        flux = [max(d, 0.0) for _, _, d in points]
        total = sum(flux)
        lines, running, k = [], 0.0, 0
        for x, y, d in points:
            running += max(d, 0.0)
            while k < count and running >= (k + 0.5) / count * total:
                lines.append(self.trace(x, y))
                k += 1
        return lines

    def trace(self, x, y, step=None, limit=4000):
        step = step or self.cell * 0.3
        out = [(x, y)]
        for _ in range(limit):
            ex, ey = self.field(x, y)
            size = math.hypot(ex, ey)
            if size < 1e-9:
                break
            mx, my = x + ex / size * step / 2, y + ey / size * step / 2
            ex, ey = self.field(mx, my)
            size = math.hypot(ex, ey)
            if size < 1e-9:
                break
            x, y = x + ex / size * step, y + ey / size * step
            out.append((x, y))
            if not self.inside(x, y) or self.potential(x, y) < 0.004:
                break
        return out

    def contour(self, level, start, step=None, limit=6000):
        """The equipotential at level through the point nearest start, followed round until it closes."""
        step = step or self.cell * 0.3
        x, y = self.settle(level, *start)
        first, out = (x, y), [(x, y)]
        for n in range(limit):
            ex, ey = self.field(x, y)
            size = math.hypot(ex, ey)
            if size < 1e-12:
                break
            x, y = self.settle(level, x - ey / size * step, y + ex / size * step)
            out.append((x, y))
            if n > 20 and math.hypot(x - first[0], y - first[1]) < step:
                out.append(first)
                break
            if not self.inside(x, y):
                break
        return out

    def settle(self, level, x, y):
        """Newton steps back onto the equipotential."""
        for _ in range(4):
            ex, ey = self.field(x, y)
            size2 = ex * ex + ey * ey
            if size2 < 1e-18:
                break
            error = self.potential(x, y) - level
            x, y = x + error * ex / size2, y + error * ey / size2
        return x, y


def microstrip(w, h, t, er, cell):
    """The strip on a substrate over a plane, with the strip at 1 V; dimensions in units of h."""
    span = 6 * h
    with_board = Grid(-span, -cell, span, 7 * h, cell)
    in_air = Grid(-span, -cell, span, 7 * h, cell)
    for grid, permittivity in ((with_board, er), (in_air, 1.0)):
        grid.dielectric(-span, 0, span, h, permittivity)
        grid.conductor(-span, -cell, span, 0, 0.0)
        grid.conductor(-w / 2, h, w / 2, h + t, 1.0)
        grid.solve()
    return with_board, in_air


def stripline(w, b, t, er, cell):
    """The strip centred between planes b apart (the planes are the grid's top and bottom edges)."""
    grid = Grid(-4 * b, 0, 4 * b, b, cell)
    grid.dielectric(-4 * b, 0, 4 * b, b, er)
    grid.conductor(-w / 2, b / 2 - t / 2, w / 2, b / 2 + t / 2, 1.0)
    return grid.solve()


def impedance(with_board, in_air, rect):
    """Z0 and the effective permittivity from the two capacitances per metre."""
    c, _ = with_board.charge(rect)
    c_air, _ = in_air.charge(rect)
    return 1 / (C0 * math.sqrt(c * c_air)), c / c_air

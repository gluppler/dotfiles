"""A coil on a magnetic core. The core is a magnetic circuit: a winding of N turns drives a flux
through the core's reluctance R = l / (mu0 mu_r A), and L = N^2 / R, or L = A_L N^2 with A_L the
inductance per turn squared. A small air gap adds a large reluctance, so the effective
permeability falls to mu_r / (1 + mu_r l_g / l_e), and the core takes far more current before the
flux density B = L I / (N A) reaches saturation. Core loss per volume follows Steinmetz,
P = k f^alpha B^beta."""
import math

mu0 = 4e-7 * math.pi
ae, le, mur, bsat = 40e-6, 60e-3, 2400.0, 0.35  # m^2, m, relative permeability, T: a MnZn ferrite core
target = 100e-6  # H
print("a ferrite core, 40 mm2 across, 60 mm round, mu_r 2400, saturating at 0.35 T:")
for gap in (0.0, 0.2e-3, 0.5e-3, 1.0e-3):
    mue = mur / (1 + mur * gap / le)
    al = mu0 * mue * ae / le
    turns = int(math.ceil(math.sqrt(target / al)))
    ell = al * turns * turns
    isat = bsat * turns * ae / ell
    print(f"  gap {gap * 1000:.1f} mm: mu_e {mue:7.1f}, A_L {al * 1e9:7.1f} nH, {turns:3d} turns for "
          f"{ell * 1e6:6.1f} uH, saturates at {isat:6.3f} A, stores {ell * isat * isat / 2 * 1e6:7.1f} uJ")
k, alpha, beta = 1.27e-6, 1.3, 2.6  # illustrative constants: mW/cm3 with f in kHz and B in mT
print("core loss, P = k f^alpha B^beta:")
for f, b in ((100, 100), (200, 100), (100, 200), (400, 50)):
    print(f"  {f:3d} kHz, {b:3d} mT peak: {k * f ** alpha * b ** beta:7.1f} mW/cm3, {k * f ** alpha * b ** beta * 2.4 / 1000:.3f} W in 2.4 cm3")

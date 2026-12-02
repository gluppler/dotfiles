"""An integrator fed a square wave, stepped through time, and a differentiator that undoes it."""


def tidy(x):
    """Rounding can leave a remainder such as -4e-15 where the answer is zero; show it as zero."""
    return 0.0 if abs(x) < 1e-9 else x


r, c, dt = 10e3, 100e-9, 10e-6
rc = r * c
out = 0.0
print(f"RC {rc * 1e3:.0f} ms; input +1 V for 2 ms, then -1 V for 2 ms; steps of {dt * 1e6:.0f} us")
for k in range(1, 401):
    v_in = 1.0 if k <= 200 else -1.0
    before = out
    out -= v_in * dt / rc                    # v_out = -(1/RC) * the integral of v_in
    if k % 50 == 0:
        back = -rc * (out - before) / dt     # the differentiator: v = -RC dv_in/dt
        print(f"  {k * dt * 1e3:.1f} ms: in {v_in:2.0f} V, integrator {tidy(out):7.4f} V, "
              f"differentiator of that {back:7.4f} V")

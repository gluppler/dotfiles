// A ferrite bead: a lossy inductor. Below a few megahertz it is a small inductance; higher up the
// ferrite's losses make it a resistance, which turns noise into heat. A model: L, R and C in parallel,
// in series with the resistance of the conductor, gives |Z| = sqrt(R_s^2 + X^2) as datasheets plot it.
// Between a source Zs and a load Zl it attenuates by IL = 20 log10 |Zs + Zl + Zb| / |Zs + Zl|. Direct
// current saturates the ferrite and lowers its impedance. The model's numbers are illustrative.
// Simulation only: real numbers do not synthesise. Complex numbers are pairs of reals.
`timescale 1ns / 1ps
module bead;
    real pi, rdc, ell0, rp, cp, fq, r, x, r5, x5, signal, supply, c, esr, f0, gain, extra;
    integer i;

    // Series resistance (sel 0) or reactance (sel 1) of the bead at fq with a direct current through it.
    function real zbead(input real fq, input real amps, input integer sel);
        real w, ell, g, b, mag;
        begin
            w = 2 * pi * fq;
            ell = ell0 / (1 + amps / 0.3);
            g = 1 / rp; b = w * cp - 1 / (w * ell);  // admittance of the parallel L, R and C
            mag = g * g + b * b;
            zbead = sel == 0 ? rdc + g / mag : -b / mag;
        end
    endfunction

    initial begin
        pi = 3.14159265358979323846;
        rdc = 0.15; ell0 = 1.5e-6; rp = 800.0; cp = 0.25e-12;  // ohm, H, ohm, F
        $display("    MHz        R        X      |Z|   |Z| at 0.5 A   loss in 50 ohm   on a 0.1 ohm supply");
        for (i = 0; i < 6; i = i + 1) begin
            fq = i == 0 ? 1e6 : i == 1 ? 10e6 : i == 2 ? 30e6 : i == 3 ? 100e6 : i == 4 ? 300e6 : 1e9;
            r = zbead(fq, 0.0, 0); x = zbead(fq, 0.0, 1);
            r5 = zbead(fq, 0.5, 0); x5 = zbead(fq, 0.5, 1);
            signal = 20 * $log10($hypot(100 + r, x) / 100);
            supply = 20 * $log10($hypot(0.1 + r, x) / 0.1);
            $display("%7.0f %8.1f %8.1f %8.1f %11.1f %13.1f dB %15.1f dB", fq / 1e6, r, x, $hypot(r, x), $hypot(r5, x5),
                     signal, supply);
        end
        c = 10e-6; esr = 0.010;  // the capacitor after the bead
        f0 = 1 / (2 * pi * $sqrt(ell0 * c));
        gain = $sqrt(ell0 / c) / (rdc + esr);
        $display("bead with 10 uF after it: resonates at %.1f kHz and there gains x%.2f (%.1f dB) instead of filtering",
                 f0 / 1e3, gain, 20 * $log10(gain));
        extra = 2 * $sqrt(ell0 / c) - rdc - esr;
        $display("about %.2f ohm more in series, or a lossy capacitor, brings Q down to 0.5 and the peak goes", extra);
        $finish(0);
    end
endmodule

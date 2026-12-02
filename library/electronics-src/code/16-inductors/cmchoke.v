// A common-mode choke: two windings on one core, wound so that the outgoing and returning currents of
// a signal or supply drive opposite fluxes, which cancel, while noise flowing out on both wires
// together drives the same flux in both. With inductance L per winding and mutual inductance M = k L,
// common-mode current, shared by the two windings in parallel, meets j w (L + M) / 2, while the wanted
// current, passing through both in series, meets only j w 2 (L - M), the leakage inductance. The
// capacitance across each winding limits it at high frequency. The 25 ohm load is the pair of 50 ohm
// line networks of a conducted-emission test, in parallel.
// Simulation only: real numbers do not synthesise.
`timescale 1ns / 1ps
module cmchoke;
    real pi, ell, k, cw, m, cm, dm, f0, fq, w, den, zc, zd, loss, amps;
    integer i, turns;

    initial begin
        pi = 3.14159265358979323846;
        ell = 2e-3; k = 0.998; cw = 4e-12;  // H per winding, coupling, F across each winding
        m = k * ell;
        cm = (ell + m) / 2; dm = 2 * (ell - m);
        f0 = 1 / (2 * pi * $sqrt(cm * 2 * cw));
        $display("2 mH a winding, coupling %.3f: common mode (L + M) / 2 = %.3f mH, differential 2 (L - M) = %.1f uH, resonance with 4 pF a winding at %.2f MHz",
                 k, cm * 1e3, dm * 1e6, f0 / 1e6);
        $display("     MHz   common mode |Z|   attenuation into 25 ohm   differential |Z|");
        for (i = 0; i < 6; i = i + 1) begin
            fq = i == 0 ? 0.15 : i == 1 ? 0.5 : i == 2 ? 1.0 : i == 3 ? 3.0 : i == 4 ? 10.0 : 30.0;
            w = 2 * pi * fq * 1e6;
            den = 1 - w * w * cm * 2 * cw;
            zc = w * cm / (den < 0 ? -den : den);  // both windings in parallel, with both capacitances
            zd = w * dm;
            loss = 20 * $log10($hypot(25, zc) / 25);
            $display("%8.2f %15.0f ohm %18.1f dB %17.2f ohm", fq, zc, loss, zd);
        end
        amps = 3.0; turns = 20;
        $display("%.0f A out on one wire and back on the other: the core sees %0d x (%.0f - %.0f) = 0 ampere-turns, so the load current cannot saturate it",
                 amps, turns, amps, amps);
        $display("a 10 mA common-mode current sees all %.1f ampere-turns", turns * 0.010);
        $finish(0);
    end
endmodule

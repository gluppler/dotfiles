// A coil on a magnetic core. The core is a magnetic circuit: a winding of N turns drives a flux
// through the core's reluctance R = l / (mu0 mu_r A), and L = N^2 / R, or L = A_L N^2 with A_L the
// inductance per turn squared. A small air gap adds a large reluctance, so the effective
// permeability falls to mu_r / (1 + mu_r l_g / l_e), and the core takes far more current before the
// flux density B = L I / (N A) reaches saturation. Core loss per volume follows Steinmetz,
// P = k f^alpha B^beta.
// Simulation only: real numbers do not synthesise.
`timescale 1ns / 1ps
module core;
    real pi, mu0, ae, le, mur, bsat, target, gap, mue, al, n, ell, isat, k, alpha, beta, loss;
    integer i, turns, f, b;

    initial begin
        pi = 3.14159265358979323846;
        mu0 = 4e-7 * pi;
        ae = 40e-6; le = 60e-3; mur = 2400.0; bsat = 0.35;  // m^2, m, relative permeability, T
        target = 100e-6;  // H
        $display("a ferrite core, 40 mm2 across, 60 mm round, mu_r 2400, saturating at 0.35 T:");
        for (i = 0; i < 4; i = i + 1) begin
            gap = i == 0 ? 0.0 : i == 1 ? 0.2e-3 : i == 2 ? 0.5e-3 : 1.0e-3;
            mue = mur / (1 + mur * gap / le);
            al = mu0 * mue * ae / le;
            turns = $rtoi($ceil($sqrt(target / al)));
            n = turns;
            ell = al * n * n;
            isat = bsat * n * ae / ell;
            $display("  gap %.1f mm: mu_e %7.1f, A_L %7.1f nH, %3d turns for %6.1f uH, saturates at %6.3f A, stores %7.1f uJ",
                     gap * 1000, mue, al * 1e9, turns, ell * 1e6, isat, ell * isat * isat / 2 * 1e6);
        end
        k = 1.27e-6; alpha = 1.3; beta = 2.6;  // illustrative constants: mW/cm3 with f in kHz and B in mT
        $display("core loss, P = k f^alpha B^beta:");
        for (i = 0; i < 4; i = i + 1) begin
            f = i == 1 ? 200 : i == 3 ? 400 : 100;
            b = i == 2 ? 200 : i == 3 ? 50 : 100;
            loss = k * $pow(f, alpha) * $pow(b, beta);
            $display("  %3d kHz, %3d mT peak: %7.1f mW/cm3, %.3f W in 2.4 cm3", f, b, loss, loss * 2.4 / 1000);
        end
        $finish(0);
    end
endmodule

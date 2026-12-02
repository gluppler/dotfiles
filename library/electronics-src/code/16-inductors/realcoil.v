// A real inductor: its inductance, the resistance of its wire in series, and the capacitance between
// its turns across both, Z = (R + j w L) / (1 - w^2 L C + j w R C). Below its self-resonant frequency
// f0 = 1 / (2 pi sqrt(L C)) it acts as an inductor; above, as a capacitor. Q = w L / R says how little
// it loses, with R the resistance at the working frequency, which skin effect and core loss make far
// larger than the DC resistance. Current crowds to the surface of a wire within a skin depth
// d = sqrt(rho / (pi f mu)), so only an outer ring of a thick wire carries it, and its resistance rises.
// Simulation only: real numbers do not synthesise. Complex numbers are pairs of reals.
`timescale 1ns / 1ps
module realcoil;
    real pi, ell, r, rac, fuse, c, f0, fq, w, nr, ni, dr, di, rho, mu0, radius, depth, inner, ratio;
    integer i, k;

    initial begin
        pi = 3.14159265358979323846;
        // name, L, DC resistance, resistance where it is used, that frequency, capacitance across it
        $display("part                    f0 MHz   Q where used      |Z| at 100 kHz   1 MHz      10 MHz    100 MHz");
        for (i = 0; i < 3; i = i + 1) begin
            ell = i == 0 ? 100e-9 : i == 1 ? 10e-6 : 1e-3;
            r = i == 0 ? 0.08 : i == 1 ? 0.025 : 2.5;
            rac = i == 0 ? 0.6 : i == 1 ? 1.8 : 2.5;
            fuse = i == 0 ? 1e8 : i == 1 ? 1e6 : 1e4;
            c = i == 0 ? 0.05e-12 : i == 1 ? 4e-12 : 8e-12;
            f0 = 1 / (2 * pi * $sqrt(ell * c));
            if (i == 0) $write("100 nH wirewound chip ");
            else if (i == 1) $write("10 uH shielded power  ");
            else $write("1 mH drum             ");
            $write(" %8.2f %6.1f at %5.2f MHz", f0 / 1e6, 2 * pi * fuse * ell / rac, fuse / 1e6);
            fq = 1e5;
            for (k = 0; k < 4; k = k + 1) begin
                w = 2 * pi * fq;
                nr = r; ni = w * ell; dr = 1 - w * w * ell * c; di = w * r * c;
                $write(" %10.2f", $hypot(nr, ni) / $hypot(dr, di));
                if (ni * dr - nr * di > 0) $write("L");
                else $write("C");
                fq = fq * 10;
            end
            $display("");
        end
        rho = 1.72e-8; mu0 = 4e-7 * pi;  // copper, ohm m; H/m
        radius = 0.5e-3;  // a 1 mm wire
        $display("copper skin depth, and the resistance of 1 mm wire against its DC value:");
        for (i = 0; i < 6; i = i + 1) begin
            fq = i == 0 ? 50.0 : i == 1 ? 1e4 : i == 2 ? 1e5 : i == 3 ? 1e6 : i == 4 ? 1e7 : 1e8;
            depth = $sqrt(rho / (pi * fq * mu0));
            inner = radius - depth > 0.0 ? radius - depth : 0.0;
            ratio = radius * radius / (radius * radius - inner * inner);
            $display("  %11.0f Hz: %8.2f um, x%6.2f", fq, depth * 1e6, ratio);
        end
        $finish(0);
    end
endmodule

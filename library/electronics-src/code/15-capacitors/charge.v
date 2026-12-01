// What a capacitor holds. Plates of area A a distance d apart, with a dielectric of relative
// permittivity er between them, make C = eps0 er A / d. The charge is Q = C V and the energy C V^2 / 2,
// and a current I = C dV/dt flows only while the voltage changes. In parallel capacitances add; in
// series their reciprocals add, and the smallest takes the largest share of the voltage.
// Simulation only: real numbers do not synthesise.
`timescale 1ns / 1ps
module charge;
    localparam real EPS0 = 8.854e-12;  // F/m
    real er, area, gap, c, v, a, b, total;
    integer i;

    initial begin
        $display("parallel plates:");
        for (i = 0; i < 3; i = i + 1) begin
            er = i == 0 ? 1.0 : i == 1 ? 2.2 : 4.3;
            area = i == 2 ? 100.0 : 1.0;
            gap = i == 0 ? 1.0 : i == 1 ? 0.01 : 0.1;
            c = EPS0 * er * area * 1e-4 / (gap * 1e-3);  // area in cm^2, gap in mm
            if (i == 0) $write("  1 cm2 in air, 1 mm apart");
            else if (i == 1) $write("  1 cm2 of polypropylene film, 10 um thick");
            else $write("  10 x 10 cm of board planes, 0.1 mm of FR-4");
            $display(": %.2f pF", c * 1e12);
        end
        $display("charge and energy:");
        for (i = 0; i < 4; i = i + 1) begin
            c = i == 0 ? 100e-6 : i == 1 ? 10e-6 : i == 2 ? 4700e-6 : 1.0;
            v = i == 0 ? 12.0 : i == 1 ? 400.0 : i == 2 ? 50.0 : 2.7;
            if (i == 0) $write("  100 uF ");
            else if (i == 1) $write("  10 uF  ");
            else if (i == 2) $write("  4700 uF");
            else $write("  1 F    ");
            $display(" at %5.1f V: Q %8.1f mC, E %7.4f J", v, c * v * 1e3, c * v * v / 2);
        end
        $display("1 nF swung through 3.3 V in 2 ns draws %.2f A while it swings", 1e-9 * 3.3 / 2e-9);
        $display("1 mA into 1 uF ramps it at %.1f V/ms", 1e-3 / 1e-6 / 1000);
        a = 10e-6; b = 22e-6;
        $display("10 uF and 22 uF: %.3f uF in parallel, %.3f uF in series", (a + b) * 1e6, a * b / (a + b) * 1e6);
        total = 12.0;
        $display("in series across %.0f V the 10 uF takes %.3f V and the 22 uF %.3f V", total, total * b / (a + b),
                 total * a / (a + b));
        $finish(0);
    end
endmodule

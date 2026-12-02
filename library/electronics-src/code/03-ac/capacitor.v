// Charge, current and energy in a capacitor, parallel plates, and capacitors combined.
// Simulation only: real numbers do not synthesise.
`timescale 1ns / 1ps
module capacitor;
    localparam real EPS0 = 8.854187817e-12;  // permittivity of free space, farads per metre
    real c, v;

    // C = eps0 eps_r A / d.
    function automatic real plates(input real eps_r, input real area, input real gap);
        plates = EPS0 * eps_r * area / gap;
    endfunction

    // In series capacitors combine like resistors in parallel.
    function automatic real series(input real a, input real b);
        series = 1 / (1 / a + 1 / b);
    endfunction

    initial begin
        c = 100e-9; v = 5.0;
        $display("100 nF at %.0f V: q = %.3f uC, W = %.3f uJ", v, c * v * 1e6, 0.5 * c * v * v * 1e6);
        $display("  changing at 1 V/ms takes i = C dv/dt = %.1f mA", c * 1e3 * 1e3);
        $display("  changing at 1 V/us takes i = C dv/dt = %.1f mA", c * 1e6 * 1e3);
        $display("  changing at 1 V/ns takes i = C dv/dt = %.1f mA", c * 1e9 * 1e3);
        $display("a 1 F supercapacitor at 2.7 V holds %.3f J", 0.5 * 1.0 * 2.7 * 2.7);
        $display("1 cm^2 in air, 1 mm apart: %.2f pF", plates(1.0, 1e-4, 1e-3) * 1e12);
        $display("1 cm^2 pad over 1.6 mm FR-4: %.2f pF", plates(4.5, 1e-4, 1.6e-3) * 1e12);
        $display("100 cm^2 of planes 0.1 mm apart: %.2f pF", plates(4.3, 1e-2, 0.1e-3) * 1e12);
        $display("10 uF in parallel with 100 nF: %.2f uF", (10e-6 + 100e-9) * 1e6);
        $display("1 uF in series with 1 uF: %.2f uF; 100 nF in series with 10 nF: %.2f nF", series(1e-6, 1e-6) * 1e6,
                 series(100e-9, 10e-9) * 1e9);
        $finish(0);
    end
endmodule

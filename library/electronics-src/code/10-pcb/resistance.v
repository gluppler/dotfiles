// Track resistance by counting squares: R = R_s L / w with R_s = rho / t, the voltage it drops
// and the power it wastes, and how much it rises as the copper warms.
// Simulation only: real numbers do not synthesise.
`timescale 1ns / 1ps
module resistance;
    real rho, alpha, t, sheet, w, squares, r;
    integer ounces, k, length, rise;

    initial begin
        rho = 1.72e-8; alpha = 0.00393;  // copper: ohm m, and the rise per degree
        for (ounces = 1; ounces <= 2; ounces = ounces + 1) begin
            t = 35e-6 * ounces;
            $display("%0d oz copper, %.0f um: R_s = rho / t = %.3f mohm per square", ounces, t * 1e6, rho / t * 1000);
        end
        sheet = rho / 35e-6;
        for (k = 0; k < 5; k = k + 1) begin
            w = k == 0 ? 0.15 : k == 1 ? 0.25 : k == 2 ? 0.5 : k == 3 ? 1.0 : 3.0;
            length = k == 0 ? 30 : k == 4 ? 50 : 100;
            squares = length / w;
            r = sheet * squares;
            $display("%4.2f mm by %3d mm: %4.0f squares, %6.1f mohm; at 1 A it drops %.3f V and turns %6.1f mW to heat",
                     w, length, squares, r * 1000, r, r * 1000);
        end
        r = sheet * 100 / 0.25;
        for (k = 0; k < 3; k = k + 1) begin
            rise = k == 0 ? 10 : k == 1 ? 20 : 40;
            $display("the 0.25 mm track %2d C warmer: %.1f mohm, %.1f%% more", rise, r * (1 + alpha * rise) * 1000,
                     alpha * rise * 100);
        end
        $finish(0);
    end
endmodule

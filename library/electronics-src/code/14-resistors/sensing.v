// Resistors that measure. A platinum RTD follows the Callendar-Van Dusen equation,
// R = R0 (1 + A T + B T^2), with C (T - 100) T^3 added below 0 C; above 0 C the quadratic solves back
// for T. A strain gauge changes by dR / R = GF e, so little that it sits in a Wheatstone bridge: with
// x = GF e a quarter bridge gives V x / (4 (1 + x / 2)), a half bridge V x / 2 and a full bridge V x.
// Simulation only: real numbers do not synthesise.
`timescale 1ns / 1ps
module sensing;
    localparam real R0 = 100.0, A = 3.9083e-3, B = -5.775e-7, C = -4.183e-12;  // Pt100 to IEC 60751
    real alpha, t, line, r, amps, watts, gf, ohms, volts, x, quarter;
    integer i, micro;

    // The resistance of a Pt100 at t C.
    function real pt(input real t);
        real r;
        begin
            r = 1 + A * t + B * t * t;
            if (t < 0) r = r + C * (t - 100) * t * t * t;
            pt = R0 * r;
        end
    endfunction

    // No minus sign on a value that prints as 0.00.
    function real tidy(input real x);
        tidy = (x < 0 ? -x : x) < 0.005 ? 0.0 : x;
    endfunction

    initial begin
        alpha = (pt(100) - pt(0)) / (100 * pt(0));
        $display("Pt100: alpha = (R100 - R0) / (100 R0) = %.6f per C", alpha);
        for (i = 0; i < 6; i = i + 1) begin
            t = i == 0 ? -40.0 : i == 1 ? 0.0 : i == 2 ? 25.0 : i == 3 ? 100.0 : i == 4 ? 200.0 : 400.0;
            line = R0 * (1 + alpha * t);
            $display("  %6.1f C: %8.3f ohm; the straight line through 0 and 100 C gives %8.3f ohm, %5.2f C out", t, pt(t),
                     line, tidy((line - pt(t)) / (alpha * R0)));
        end
        for (i = 0; i < 3; i = i + 1) begin
            r = i == 0 ? 110.0 : i == 1 ? 150.0 : 200.0;
            t = (-A + $sqrt(A * A - 4 * B * (1 - r / R0))) / (2 * B);
            $display("  %.1f ohm is %.2f C, and %.2f C gives back %.3f ohm", r, t, t, pt(t));
        end
        for (i = 0; i < 2; i = i + 1) begin
            amps = i == 0 ? 1e-3 : 5e-3;
            watts = amps * amps * pt(0);
            $display("  %.0f mA through it at 0 C: %.2f mW, reading %.2f C high in a mount that warms it 0.2 C per mW",
                     amps * 1e3, watts * 1e3, watts * 1e3 * 0.2);
        end
        gf = 2.0; ohms = 350.0; volts = 5.0;
        $display("strain gauge, %.0f ohm, gauge factor %.1f, bridge fed %.0f V; outputs in mV:", ohms, gf, volts);
        for (i = 0; i < 3; i = i + 1) begin
            micro = i == 0 ? 100 : i == 1 ? 500 : 1000;
            x = gf * micro * 1e-6;
            quarter = volts * x / (4 * (1 + x / 2));
            $display("  %4d microstrain: dR %.3f ohm; quarter %.4f (%.2f%% under the straight line), half %.4f, full %.4f",
                     micro, ohms * x, quarter * 1e3, (volts * x / 4 - quarter) / (volts * x / 4) * 100,
                     volts * x / 2 * 1e3, volts * x * 1e3);
        end
        $finish(0);
    end
endmodule

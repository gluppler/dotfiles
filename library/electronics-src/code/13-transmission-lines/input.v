// Impedance seen through a length of lossless line, stubs, and a quarter-wave transformer.
// Simulation only: real numbers do not synthesise. Complex numbers are pairs of reals.
`timescale 1ns / 1ps
module input_impedance;
    localparam real PI = 3.14159265358979323846;
    real z0, z1, re, im, gm, ratio;
    integer k;

    // (ar + j ai) / (br + j bi)
    task automatic cdiv(input real ar, input real ai, input real br, input real bi, output real cr, output real ci);
        real d;
        begin
            d = br * br + bi * bi;
            cr = (ar * br + ai * bi) / d;
            ci = (ai * br - ar * bi) / d;
        end
    endtask

    // Looking into a line of impedance z0 and electrical length theta (radians) ending in a resistor zl.
    task automatic z_in(input real zl, input real z0, input real theta, output real re, output real im);
        real t;
        begin
            t = $tan(theta);
            cdiv(zl, z0 * t, z0, zl * t, re, im);    // (ZL + j Z0 t) / (Z0 + j ZL t)
            re = z0 * re;
            im = z0 * im;
        end
    endtask

    // Round away the -0.0 that floating point leaves near zero.
    function automatic real tidy(input real x);
        tidy = (x < 0.005 && x > -0.005) ? 0.0 : x;
    endfunction

    task automatic show(input real re, input real im);
        $display("%.1f%s%.1fj ohm", tidy(re), tidy(im) < 0 ? "-" : "+", tidy(im) < 0 ? -tidy(im) : tidy(im));
    endtask

    initial begin
        z0 = 50.0;
        $display("100 ohm load on a 50 ohm line, seen from the other end:");
        for (k = 1; k <= 4; k = k + 1) begin
            z_in(100.0, z0, PI * k / 4, re, im);
            $write("  %0d/8 wavelength: ", k);
            show(re, im);
        end
        $write("short-circuited stub, 1/8 wavelength: ");
        show(0.0, z0 * $tan(PI / 4));
        $write("open-circuited stub, 1/8 wavelength: ");
        show(0.0, -z0 / $tan(PI / 4));

        z1 = $sqrt(z0 * 100.0);
        $display("quarter-wave transformer from 100 ohm to 50 ohm: %.2f ohm", z1);
        for (k = 6; k <= 14; k = k + 2) begin
            z_in(100.0, z1, PI / 2 * k / 10, re, im);
            $display("  at %.1f f0: |gamma| %.3f", k / 10.0,
                     $sqrt(((re - z0) * (re - z0) + im * im) / ((re + z0) * (re + z0) + im * im)));
        end
        gm = 0.1;
        ratio = gm / $sqrt(1 - gm * gm) * 2 * $sqrt(z0 * 100.0) / (100.0 - z0);
        $display("  bandwidth for |gamma| below %.1f: %.1f %%", gm, (2 - 4 / PI * $acos(ratio)) * 100);
        $finish(0);
    end
endmodule

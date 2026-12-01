// A sine wave's numbers, and RMS found by averaging the square over one period.
// Simulation only: real numbers do not synthesise.
`timescale 1ns / 1ps
module sine;
    localparam real PI = 3.14159265358979323846;
    real v_rms, f, v_p, phase, t;
    integer k;

    // One period of a wave of peak 1, at x from 0 to 1.
    function automatic real wave(input integer kind, input real x);
        if (kind == 0) wave = $sin(2 * PI * x);
        else if (kind == 1) wave = x < 0.5 ? 1.0 : -1.0;
        else wave = x < 0.5 ? 4 * x - 1 : 3 - 4 * x;
    endfunction

    // The square root of the mean of v^2, by the midpoint rule.
    function automatic real rms(input integer kind, input integer samples);
        real total, x;
        integer k;
        begin
            total = 0.0;
            for (k = 0; k < samples; k = k + 1) begin
                x = wave(kind, (k + 0.5) / samples);
                total = total + x * x;
            end
            rms = $sqrt(total / samples);
        end
    endfunction

    initial begin
        v_rms = 230.0; f = 50.0;
        v_p = v_rms * $sqrt(2);
        $display("mains, %.0f V RMS at %.0f Hz: V_p %.1f V, V_pp %.1f V, omega %.2f rad/s, T %.0f ms", v_rms, f, v_p,
                 2 * v_p, 2 * PI * f, 1 / f * 1e3);
        phase = 30.0;
        for (k = 0; k < 4; k = k + 1) begin
            t = k == 0 ? 0.0 : k == 1 ? 2.5e-3 : k == 2 ? 5e-3 : 10e-3;
            $display("  with a %.0f deg phase, at %.1f ms: %.1f V", phase, t * 1e3,
                     v_p * $sin(2 * PI * f * t + phase * PI / 180));
        end
        $display("RMS of a sine of peak 1: %.6f from 1000 samples, exactly %.6f", rms(0, 1000), 1 / $sqrt(2));
        $display("RMS of a square of peak 1: %.6f from 1000 samples, exactly %.6f", rms(1, 1000), 1.0);
        $display("RMS of a triangle of peak 1: %.6f from 1000 samples, exactly %.6f", rms(2, 1000), 1 / $sqrt(3));
        $finish(0);
    end
endmodule

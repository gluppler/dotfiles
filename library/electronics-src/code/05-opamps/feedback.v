// Open-loop gain, what negative feedback makes of it, and the limits set by bandwidth and slew rate.
// Simulation only: real numbers do not synthesise.
`timescale 1ns / 1ps
module feedback;
    localparam real PI = 3.14159265358979323846;
    real a, rail, diff, out, beta, gain, gbw, v_p;
    integer k;

    // A part's slew rate and the largest frequency at which a v_p sine keeps its shape.
    task part(input [8*8:1] name, input real slew);
        $display("%s at %4.1f V/us: a %.0f V peak sine is full size up to %6.1f kHz", name, slew / 1e6, v_p,
                 slew / (2 * PI * v_p) / 1e3);
    endtask

    initial begin
        a = 100000.0; rail = 12.0;
        for (k = 0; k < 4; k = k + 1) begin
            diff = k == 0 ? 1e-6 : k == 1 ? 10e-6 : k == 2 ? 100e-6 : 1e-3;
            out = a * diff;
            $display("open loop, inputs %4.0f uV apart: A (v+ - v-) = %5.1f V, the output reaches %4.1f V", diff * 1e6,
                     out, out < rail ? out : rail);
        end
        beta = 0.01;
        for (k = 0; k < 4; k = k + 1) begin
            a = k == 0 ? 1e3 : k == 1 ? 1e4 : k == 2 ? 1e5 : 1e6;
            gain = a / (1 + a * beta);
            $display("A %7.0f with beta %.2f: closed-loop gain %.3f, %.3f%% short of 1 / beta", a, beta, gain,
                     (1 / beta - gain) * beta * 100);
        end
        gbw = 1e6;
        for (k = 0; k < 4; k = k + 1) begin
            gain = k == 0 ? 1.0 : k == 1 ? 10.0 : k == 2 ? 100.0 : 1000.0;
            $display("GBW 1 MHz at a gain of %4.0f: bandwidth %7.1f kHz", gain, gbw / gain / 1e3);
        end
        v_p = 5.0;
        part("LM358   ", 0.3e6);
        part("MCP6002 ", 0.6e6);
        part("NE5532  ", 9e6);
        part("TL072   ", 13e6);
        $finish(0);
    end
endmodule

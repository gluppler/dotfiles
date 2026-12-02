// Potentiometers. A linear pot loaded by R_L gives x / (1 + x (1 - x) R_pot / R_L) of its input
// instead of x. An audio (A) taper follows r(x) = (81^x - 1) / 80, a tenth at half travel. A digital
// pot is a counter driving switches along a string of resistors: here an 8-bit one with an up/down
// interface, starting at mid-scale and stopping at its ends, 10 kohm end to end, 75 ohm of wiper.
// The digital pot's interface is hardware: with cs_n low, each falling edge on inc moves the wiper
// one step the way up_dn says, and it stops at 0 and 255. The testbench pulses it and works out the
// resistances; real numbers there are for simulation only.
`timescale 1ns / 1ps

module updown(input reset, input cs_n, input up_dn, input inc, output reg [7:0] code);
    always @(negedge inc or posedge reset)
        if (reset) code <= 8'd128;  // mid-scale at power-up
        else if (!cs_n) begin
            if (up_dn && code != 8'd255) code <= code + 8'd1;
            else if (!up_dn && code != 8'd0) code <= code - 8'd1;
        end
endmodule

module pot;
    reg reset = 0, cs_n = 1, up_dn = 0, inc = 1;
    wire [7:0] code;
    real rp, rl, x, out, r, ends, wiper;
    integer i, j, k, n, count, steps;

    updown chip(.reset(reset), .cs_n(cs_n), .up_dn(up_dn), .inc(inc), .code(code));

    // count falling edges on inc with cs_n low, moving up or down.
    task pulses(input up, input integer count);
        integer n;
        begin
            up_dn = up;
            cs_n = 0;
            #5;
            for (n = 0; n < count; n = n + 1) begin
                inc = 0; #5;
                inc = 1; #5;
            end
            cs_n = 1;
            #5;
        end
    endtask

    initial begin
        rp = 10e3;
        for (i = 0; i < 2; i = i + 1) begin
            rl = i == 0 ? 10e3 : 100e3;
            $display("10 kohm linear pot into %.0f kohm:", rl / 1e3);
            for (j = 0; j < 3; j = j + 1) begin
                x = j == 0 ? 0.25 : j == 1 ? 0.5 : 0.75;
                out = x / (1 + x * (1 - x) * rp / rl);
                $display("  at %.2f of its travel: %.4f of the input instead of %.4f, %.1f%%", x, out, x, (out - x) / x * 100);
            end
        end
        $display("audio taper, r(x) = (81^x - 1) / 80:");
        for (k = 0; k < 5; k = k + 1) begin
            x = k / 4.0;
            r = ($pow(81.0, x) - 1) / 80;
            if (r == 0) $display("  at %.2f of its travel: 0, off", x);
            else $display("  at %.2f of its travel: %.4f of the input, %.2f dB", x, r, 20 * $log10(r));
        end
        ends = 10e3; wiper = 75.0; steps = 256;
        #5 reset = 1;  // a power-up reset pulse
        #5 reset = 0;
        #5;
        $display("digital pot, %0d steps: from reset the code is %0d", steps, code);
        for (i = 0; i < 5; i = i + 1) begin
            count = i == 0 ? 74 : i == 1 ? 10 : i == 2 ? 250 : i == 3 ? 300 : 128;
            pulses(i == 1 || i == 2 || i == 4, count);
            if (i == 1 || i == 2 || i == 4) $write("  up  ");
            else $write("  down");
            $display(" %3d pulses: code %3d, wiper to B %8.1f ohm, wiper to A %8.1f ohm", count, code,
                     1.0 * code / steps * ends + wiper, 1.0 * (steps - code) / steps * ends + wiper);
        end
        $finish(0);
    end
endmodule

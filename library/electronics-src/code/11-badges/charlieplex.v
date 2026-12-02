// A Charlieplexing scanner in hardware: each clock it drives one pin high and one low and lets
// the rest float, stepping through every ordered pair, so n pins light n (n - 1) LEDs in turn.
// The testbench prints the pins at each step, then works out the duty and the currents.
`timescale 1ns / 1ps

module charlieplex #(parameter integer N = 3)
    (input clk, input rst, output [N-1:0] pins, output reg [3:0] high, output reg [3:0] low);
    reg [3:0] next_high, next_low;
    genvar p;
    generate
        for (p = 0; p < N; p = p + 1) begin : drive
            assign pins[p] = p == high ? 1'b1 : p == low ? 1'b0 : 1'bz;  // z: an input, floating
        end
    endgenerate
    always @(*) begin  // the next pair: the low pin steps on past the high one, then the high pin
        next_high = high;
        next_low = low + 4'd1;
        if (next_low == high) next_low = next_low + 4'd1;
        if (next_low >= N) begin
            next_high = high + 1 == N ? 4'd0 : high + 4'd1;
            next_low = next_high == 4'd0 ? 4'd1 : 4'd0;
        end
    end
    always @(posedge clk)
        if (rst) begin
            high <= 4'd0; low <= 4'd1;
        end else begin
            high <= next_high; low <= next_low;
        end
endmodule

module charlieplex_tb;
    reg clk = 0, rst = 1;
    wire [2:0] pins;
    wire [3:0] high, low;
    integer step, k, n, leds;
    real supply, vf;

    charlieplex #(.N(3)) scanner(.clk(clk), .rst(rst), .pins(pins), .high(high), .low(low));

    always #5 clk = ~clk;

    initial begin
        @(negedge clk) rst = 0;
        for (step = 0; step < 6; step = step + 1) begin
            $display("step %0d: A B C = %b %b %b, lighting the LED from %c to %c", step, pins[0], pins[1], pins[2],
                     "A" + high, "A" + low);
            @(negedge clk);
        end
        $display("pins  LEDs   each lit  peak current for 1 mA average");
        for (k = 0; k < 7; k = k + 1) begin
            n = k == 5 ? 8 : k == 6 ? 10 : k + 2;
            leds = n * (n - 1);
            if (leds > 20) $display("%4d  %4d  %7.2f%%  %3d mA, more than a pin can give", n, leds, 100.0 / leds, leds);
            else $display("%4d  %4d  %7.2f%%  %3d mA", n, leds, 100.0 / leds, leds);
        end
        for (k = 0; k < 3; k = k + 1) begin
            supply = k == 0 ? 3.3 : 5.0;
            vf = k == 2 ? 3.0 : 1.8;
            $write("%.1f V with ", supply);
            if (k == 2) $write("blue"); else $write("red ");
            $write(" LEDs at %.1f V: two in series need %.1f V, so ", vf, 2 * vf);
            if (supply < 2 * vf) $display("the floating pins' paths stay dark");
            else $display("two LEDs in series glow faintly");
        end
        $finish(0);
    end
endmodule

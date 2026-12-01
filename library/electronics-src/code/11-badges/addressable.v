// An addressable-LED transmitter in hardware: at 20 MHz, each of the 24 bits of a colour is 25
// clocks, high for 16 for a 1 and 8 for a 0. The testbench sends orange, times the pulses on
// the data line and decodes them, then works out frame times and currents.
`timescale 1ns / 1ps

module ws2812_tx #(parameter integer T0H = 8, parameter integer T1H = 16, parameter integer BIT = 25)
    (input clk, input rst, input send, input [23:0] grb, output reg data, output busy);
    reg [23:0] shift;  // green first, most significant bit first
    reg [4:0] left;    // bits still to send
    reg [4:0] count;   // clocks into this bit
    assign busy = left != 5'd0;
    always @(posedge clk)
        if (rst) begin
            data <= 1'b0; left <= 5'd0; count <= 5'd0;
        end else if (!busy) begin
            data <= 1'b0;
            if (send) begin
                shift <= grb; left <= 5'd24; count <= 5'd0;
            end
        end else begin
            data <= count < (shift[23] ? T1H : T0H);
            if (count == BIT - 1) begin
                count <= 5'd0; shift <= shift << 1; left <= left - 5'd1;
            end else count <= count + 5'd1;
        end
endmodule

module addressable_tb;
    reg clk = 0, rst = 1, send = 0;
    reg [23:0] grb = 24'd0;
    wire line, busy;
    real rise [0:23], fall [0:23];
    reg [23:0] got;
    integer k, leds, frame;

    ws2812_tx sender(.clk(clk), .rst(rst), .send(send), .grb(grb), .data(line), .busy(busy));

    always #25 clk = ~clk;  // 20 MHz

    initial begin
        @(negedge clk) rst = 0;
        @(negedge clk) begin
            grb = {8'd128, 8'd255, 8'd0};  // orange: green 128, red 255, blue 0
            send = 1;
        end
        @(negedge clk) send = 0;
        for (k = 0; k < 24; k = k + 1) begin
            @(posedge line) rise[k] = $realtime;
            @(negedge line) fall[k] = $realtime;
            got[23 - k] = fall[k] - rise[k] > 600;  // ns: a long pulse is a 1, a short one a 0
        end
        $display("orange, red %0d, green %0d, blue %0d, sent green first: %b %b %b", got[15:8], got[23:16], got[7:0],
                 got[23:16], got[15:8], got[7:0]);
        for (k = 0; k < 2; k = k + 1)
            $display("bit %0d is a %0d: high %.2f us, low %.2f us", k, got[23 - k], (fall[k] - rise[k]) / 1000,
                     (rise[k + 1] - fall[k]) / 1000);
        $display("each bit takes %.2f us, so one LED's colour takes %.2f us", (rise[1] - rise[0]) / 1000,
                 24 * (rise[1] - rise[0]) / 1000);
        $display("  LEDs  frame (us)  frames/s  white  at 25%%");
        for (k = 0; k < 4; k = k + 1) begin
            leds = k == 0 ? 8 : k == 1 ? 60 : k == 2 ? 144 : 300;
            frame = 30 * leds + 50;  // with the 50 us reset at the end
            $display("%6d  %10.1f  %8.0f  %5.2f A  %5.2f A", leds, 1.0 * frame, 1e6 / frame, leds * 0.06, leds * 0.06 / 4);
        end
        $display("a 2 A supply runs 60 LEDs at no more than %.1f%% brightness on white", 2 / (60 * 0.06) * 100);
        $display("a 5 V LED needs %.1f V for a 1 on its data input: 3.3 V logic is %.1f V short", 0.7 * 5, 0.7 * 5 - 3.3);
        $finish(0);
    end
endmodule

// A multiplexed seven-segment display. Segments a to g of every digit are wired in parallel and each digit has
// its own common pin; the driver lights one digit at a time, fast enough that the eye sees them all. Each digit is
// lit for 1/N of the time, so for the same apparent brightness its segments need N times the average current, the
// resistor is set for that peak, and a digit's common pin carries up to eight segments' peak at once. The Verilog
// modules are the hardware: a decoder from four bits to segments, and a scanner that steps through four digits.
// The modules segdec and scan4 are hardware and synthesise; seg[0] is segment a and seg[6] is g, and the common
// pins are active low. The testbench uses real numbers for the last table and does not.
`timescale 1ns / 1ps
module segdec (input [3:0] v, output reg [6:0] seg);
    always @*
        case (v)
            4'h0: seg = 7'h3F;
            4'h1: seg = 7'h06;
            4'h2: seg = 7'h5B;
            4'h3: seg = 7'h4F;
            4'h4: seg = 7'h66;
            4'h5: seg = 7'h6D;
            4'h6: seg = 7'h7D;
            4'h7: seg = 7'h07;
            4'h8: seg = 7'h7F;
            4'h9: seg = 7'h6F;
            4'hA: seg = 7'h77;
            4'hB: seg = 7'h7C;
            4'hC: seg = 7'h39;
            4'hD: seg = 7'h5E;
            4'hE: seg = 7'h79;
            default: seg = 7'h71;
        endcase
endmodule

module scan4 (input clk, input rst, input [15:0] value, output reg [1:0] digit, output [3:0] common,
              output [6:0] seg);
    wire [3:0] nibble = value >> (12 - 4 * digit);

    segdec dec (.v(nibble), .seg(seg));
    assign common = ~(4'b1000 >> digit);
    always @(posedge clk)
        digit <= rst ? 2'd0 : digit + 2'd1;
endmodule

module sevenseg_tb;
    reg [3:0] v;
    wire [6:0] s;
    reg clk = 0, rst = 1;
    wire [1:0] digit;
    wire [3:0] common;
    wire [6:0] seg;
    reg [6:0] shown [0:3];
    real peak;
    integer k, d, n;

    segdec table_ (.v(v), .seg(s));
    scan4 scanner (.clk(clk), .rst(rst), .value(16'h2026), .digit(digit), .common(common), .seg(seg));

    initial begin
        $display("  value   gfedcba   segments lit");
        for (k = 0; k < 16; k = k + 1) begin
            v = k;
            #1;
            $write("      %c   %b   ", k < 10 ? "0" + k : "A" + k - 10, s);
            for (d = 0; d < 7; d = d + 1)
                if (s[d])
                    $write("%c", "a" + d);
            $display("");
        end
        #1 clk = 1;
        #1 clk = 0;
        rst = 0;
        for (d = 0; d < 4; d = d + 1) begin
            shown[digit] = seg;
            #1 clk = 1;
            #1 clk = 0;
        end
        $display("the scanner showing %h:", 16'h2026);
        $write("  ");
        for (d = 0; d < 4; d = d + 1)
            $write(" %c  ", shown[d][0] ? "_" : " ");
        $write("\n  ");
        for (d = 0; d < 4; d = d + 1)
            $write("%c%c%c ", shown[d][5] ? "|" : " ", shown[d][6] ? "_" : " ", shown[d][1] ? "|" : " ");
        $write("\n  ");
        for (d = 0; d < 4; d = d + 1)
            $write("%c%c%c ", shown[d][4] ? "|" : " ", shown[d][3] ? "_" : " ", shown[d][2] ? "|" : " ");
        $display("");
        $display("scanned at 100 Hz, 1.5 mA average a segment, 5 V, red LEDs of 2.0 V, 0.5 V lost in the drivers");
        $display("  digits   on-time ms   peak mA   resistor ohm   common pin mA");
        for (k = 0; k < 4; k = k + 1) begin
            n = 1 << k;
            peak = 1.5 * n;
            $display("%8d%13.2f%10.1f%15.0f%16.0f", n, 10.0 / n, peak, 2.5 / (peak / 1000), 8 * peak);
        end
        $finish(0);
    end
endmodule

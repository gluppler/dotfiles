// A 2:1 multiplexer from gates, a 4:1 multiplexer from three of them, and a 2-to-4 decoder.
`timescale 1ns / 1ps

// Y = not S . D0 + S . D1
module mux2(input s, input d0, input d1, output y);
    wire ns, a, b;
    not (ns, s);
    and (a, ns, d0);
    and (b, s, d1);
    or (y, a, b);
endmodule

// Two 2:1 multiplexers pick within each pair; a third picks the pair.
module mux4(input [1:0] sel, input [3:0] d, output y);
    wire low, high;
    mux2 m0(.s(sel[0]), .d0(d[0]), .d1(d[1]), .y(low));
    mux2 m1(.s(sel[0]), .d0(d[2]), .d1(d[3]), .y(high));
    mux2 m2(.s(sel[1]), .d0(low), .d1(high), .y(y));
endmodule

// Exactly one output high.
module decoder2(input [1:0] a, output [3:0] y);
    wire n1, n0;
    not (n1, a[1]);
    not (n0, a[0]);
    and (y[0], n1, n0);
    and (y[1], n1, a[0]);
    and (y[2], a[1], n0);
    and (y[3], a[1], a[0]);
endmodule

module mux_tb;
    reg s, d0, d1;
    reg [1:0] sel, a;
    reg [3:0] d;
    wire y, y4;
    wire [3:0] lines;
    integer k;

    mux2 m(.s(s), .d0(d0), .d1(d1), .y(y));
    mux4 m4(.sel(sel), .d(d), .y(y4));
    decoder2 dec(.a(a), .y(lines));

    initial begin
        $display("S D0 D1  Y");
        for (k = 0; k < 8; k = k + 1) begin
            {s, d0, d1} = k[2:0];
            #1 $display("%b  %b  %b  %b", s, d0, d1, y);
        end
        d = 4'b1011;
        for (k = 0; k < 4; k = k + 1) begin
            sel = k[1:0];
            #1 $display("4:1 with D3..D0 = %b, select %b: Y = %b", d, sel, y4);
        end
        for (k = 0; k < 4; k = k + 1) begin
            a = k[1:0];
            #1 $display("decoder input %b: Y3..Y0 = %b", a, lines);
        end
        $finish(0);
    end
endmodule

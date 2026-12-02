// Dividing a clock by N with a 50 % duty cycle. A counter runs 0 to N - 1 on rising edges, and a flip-flop a
// is high while the counter is below (N + 1) / 2. For even N that is half the cycles and a is the output. For
// odd N, a is high half a clock too long, so a second flip-flop b copies a on falling edges and the output is
// a AND b, which trims the extra half clock. The model steps through rising and falling edges in turn, as the
// Verilog module oddiv does in hardware.
// The module is hardware and synthesises; the testbench only drives it and prints what it does.
`timescale 1ns / 1ps
module oddiv #(parameter N = 3) (input clk, input rst, output out);
    reg [7:0] count;
    reg a, b;
    wire [7:0] following = count == N - 1 ? 8'd0 : count + 8'd1;
    always @(posedge clk)
        if (rst) begin
            count <= 8'd0;
            a <= 1'b1;
        end else begin
            count <= following;
            a <= following < (N + 1) / 2;
        end
    always @(negedge clk)
        if (rst) b <= 1'b0;
        else b <= a;
    assign out = N % 2 ? a & b : a;
endmodule

module divider_tb;
    reg clk = 1'b0, rst = 1'b1;
    wire q2, q3, q5;
    reg [0:29] c, d2, d3, d5;
    integer h, high;
    oddiv #(.N(2)) div2 (.clk(clk), .rst(rst), .out(q2));
    oddiv #(.N(3)) div3 (.clk(clk), .rst(rst), .out(q3));
    oddiv #(.N(5)) div5 (.clk(clk), .rst(rst), .out(q5));
    always #5 clk = ~clk;

    initial begin
        #12 rst = 1'b0;
        #4;
        for (h = 0; h < 30; h = h + 1) begin
            c[h] = clk;
            d2[h] = q2;
            d3[h] = q3;
            d5[h] = q5;
            #5;
        end
        $write("clock      ");
        for (h = 0; h < 30; h = h + 1) $write("%s", c[h] ? "#" : ".");
        $display("");
        $write("divide 2   ");
        for (h = 0; h < 30; h = h + 1) $write("%s", d2[h] ? "#" : ".");
        high = 0;
        for (h = 26; h < 30; h = h + 1) high = high + d2[h];
        $display("  high %0d of 4 half clocks, the last period", high);
        $write("divide 3   ");
        for (h = 0; h < 30; h = h + 1) $write("%s", d3[h] ? "#" : ".");
        high = 0;
        for (h = 24; h < 30; h = h + 1) high = high + d3[h];
        $display("  high %0d of 6 half clocks, the last period", high);
        $write("divide 5   ");
        for (h = 0; h < 30; h = h + 1) $write("%s", d5[h] ? "#" : ".");
        high = 0;
        for (h = 20; h < 30; h = h + 1) high = high + d5[h];
        $display("  high %0d of 10 half clocks, the last period", high);
        $finish(0);
    end
endmodule

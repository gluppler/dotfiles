`timescale 1ns/1ps
module counter4_tb;
  reg clk = 0, rst = 1;
  wire [3:0] q;
  counter4 dut(.clk(clk), .rst(rst), .q(q));
  always #5 clk = ~clk;
  initial begin
    #12; rst = 0;
    #30; if (q !== 4'd3) $fatal(1);
    $finish;
  end
endmodule

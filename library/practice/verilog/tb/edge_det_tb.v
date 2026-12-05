`timescale 1ns/1ps
module edge_det_tb;
  reg clk = 0, sig = 0;
  wire rise;
  edge_det dut(.clk(clk), .sig(sig), .rise(rise));
  always #5 clk = ~clk;
  initial begin
    #12; sig = 1; #1; if (rise !== 1) $fatal(1);
    #10; if (rise !== 0) $fatal(1);
    $finish;
  end
endmodule

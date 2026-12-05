`timescale 1ns/1ps
module debouncer_tb;
  reg clk = 0, raw = 0;
  wire clean;
  debouncer dut(.clk(clk), .raw(raw), .clean(clean));
  always #5 clk = ~clk;
  initial begin
    #12; raw = 1;
    #35; if (clean !== 1) $fatal(1);
    $finish;
  end
endmodule

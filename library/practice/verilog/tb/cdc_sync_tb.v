`timescale 1ns/1ps
module cdc_sync_tb;
  reg clk = 0, async_in = 0;
  wire sync_out;
  cdc_sync dut(.clk(clk), .async_in(async_in), .sync_out(sync_out));
  always #5 clk = ~clk;
  initial begin
    #2; async_in = 1;
    #20; if (sync_out !== 1) $fatal(1);
    $finish;
  end
endmodule

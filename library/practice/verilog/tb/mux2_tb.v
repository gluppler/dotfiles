`timescale 1ns/1ps
module mux2_tb;
  reg a, b, sel;
  wire y;
  mux2 dut(.a(a), .b(b), .sel(sel), .y(y));
  initial begin
    a = 1; b = 0; sel = 0; #1; if (y !== 1) $fatal(1);
    sel = 1; #1; if (y !== 0) $fatal(1);
    $finish;
  end
endmodule

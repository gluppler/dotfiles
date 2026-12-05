module edge_det(input wire clk, input wire sig, output wire rise);
  reg prev = 1'b0;
  always @(posedge clk) prev <= sig;
  assign rise = sig & ~prev;
endmodule

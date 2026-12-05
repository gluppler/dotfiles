module counter4(input wire clk, input wire rst, output reg [3:0] q);
  always @(posedge clk) begin
    q <= 4'd0;
  end
endmodule

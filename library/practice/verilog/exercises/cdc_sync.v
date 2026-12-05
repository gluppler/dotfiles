module cdc_sync(input wire clk, input wire async_in, output reg sync_out);
  always @(posedge clk) sync_out <= 1'b0;
endmodule

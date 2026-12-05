module cdc_sync(input wire clk, input wire async_in, output reg sync_out);
  reg ff1 = 1'b0;
  always @(posedge clk) begin
    ff1 <= async_in;
    sync_out <= ff1;
  end
endmodule

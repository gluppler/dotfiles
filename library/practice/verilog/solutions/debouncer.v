module debouncer(input wire clk, input wire raw, output reg clean);
  reg [1:0] cnt = 2'd0;
  initial clean = 1'b0;
  always @(posedge clk) begin
    if (raw == clean) cnt <= 2'd0;
    else if (cnt == 2'd2) begin
      clean <= raw;
      cnt <= 2'd0;
    end else cnt <= cnt + 2'd1;
  end
endmodule

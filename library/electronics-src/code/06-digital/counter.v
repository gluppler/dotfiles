// A binary counter as a frequency divider, timed in simulation the way a logic analyser
// would, and a shift register taking in a byte one bit per clock.
`timescale 1ns / 1ps

module counter8(input clk, input rst, output reg [7:0] q);
    always @(posedge clk)
        if (rst) q <= 8'd0;
        else q <= q + 8'd1;
endmodule

module shift8(input clk, input din, output reg [7:0] q);
    initial q = 8'd0;
    always @(posedge clk) q <= {q[6:0], din};  // most significant bit first
endmodule

module counter_tb;
    reg clk = 0, rst = 1, din = 0;
    wire [7:0] q, shifted;
    reg [7:0] last;
    real first [0:7];
    real second [0:7];
    reg [7:0] byte_in;
    integer bit_k, k;

    counter8 count(.clk(clk), .rst(rst), .q(q));
    shift8 shift(.clk(clk), .din(din), .q(shifted));

    always #31.25 clk = ~clk;  // 16 MHz: a 62.5 ns period

    // Time the first two rising edges of every output.
    always @(q) begin
        for (bit_k = 0; bit_k < 8; bit_k = bit_k + 1)
            if (!last[bit_k] && q[bit_k]) begin
                if (first[bit_k] < 0) first[bit_k] = $realtime;
                else if (second[bit_k] < 0) second[bit_k] = $realtime;
            end
        last = q;
    end

    initial begin
        for (k = 0; k < 8; k = k + 1) begin
            first[k] = -1.0; second[k] = -1.0;
        end
        last = 8'd0;
        @(posedge clk) #1 rst = 0;  // one clock in reset
        repeat (512) @(posedge clk);
        #1;
        for (k = 0; k < 8; k = k + 1)
            $display("Q%0d: measured %8.3f kHz, f_clk / 2^%0d = %8.3f kHz", k, 1e6 / (second[k] - first[k]), k + 1,
                     16e6 / (1 << (k + 1)) / 1e3);
        byte_in = 8'b10110010;
        for (k = 0; k < 8; k = k + 1) begin
            @(negedge clk) din = byte_in[7 - k];
            @(posedge clk) #1 $display("clock %0d: in %b, outputs %b", k + 1, din, shifted);
        end
        $finish(0);
    end
endmodule

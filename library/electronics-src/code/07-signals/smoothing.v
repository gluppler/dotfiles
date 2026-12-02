// Smoothing noisy readings in hardware: an 8-sample moving average and an exponential moving
// average with alpha = 1/8, both clocked once per sample and built from adders and shifts.
`timescale 1ns / 1ps

// A running sum of the last eight samples: add the newest, drop the oldest, divide by 8 as a shift.
module moving_average8(input clk, input rst, input [15:0] x, output [15:0] mean);
    reg [15:0] ring [0:7];
    reg [18:0] total;
    reg [2:0] slot;
    integer i;
    always @(posedge clk)
        if (rst) begin
            for (i = 0; i < 8; i = i + 1) ring[i] <= 16'd1000;  // settled at the resting level, 1000
            total <= 19'd8000;
            slot <= 3'd0;
        end else begin
            total <= total + x - ring[slot];
            ring[slot] <= x;
            slot <= slot + 3'd1;
        end
    assign mean = total[18:3];
endmodule

// y += (x - y) / 8, holding eight times y so that no step is lost to rounding.
module ema8(input clk, input rst, input [15:0] x, output [15:0] y);
    reg [18:0] avg8;
    always @(posedge clk)
        if (rst) avg8 <= 19'd8000;
        else avg8 <= avg8 + x - (avg8 >> 3);
    assign y = avg8[18:3];
endmodule

module smoothing_tb;
    localparam real PI = 3.14159265358979323846;
    reg clk = 0, rst = 1;
    reg [15:0] x;
    wire [15:0] mean, ema;
    reg [63:0] seed;
    integer n, raw_i, mean_i, ema_i, e_raw, e_mean, e_ema;
    real dt;

    moving_average8 average(.clk(clk), .rst(rst), .x(x), .mean(mean));
    ema8 exponential(.clk(clk), .rst(rst), .x(x), .y(ema));

    always #500 clk = ~clk;  // one sample every microsecond

    initial begin
        seed = 64'd1; x = 16'd1000;
        e_raw = 0; e_mean = 0; e_ema = 0;
        @(posedge clk) #1 rst = 0;
        $display(" n   raw  mean8   ema8");
        for (n = 0; n < 48; n = n + 1) begin
            seed = (seed * 64'd1103515245 + 64'd12345) % 64'd2147483648;
            x = (n < 16 ? 1000 : 2000) + (seed >> 16) % 129 - 64;  // a step, plus noise of up to 64 each way
            @(posedge clk) #1;
            raw_i = x; mean_i = mean; ema_i = ema;
            if (n % 4 == 3) $display("%2d  %4d   %4d   %4d", n, raw_i, mean_i, ema_i);
            if (n >= 32) begin
                e_raw = e_raw + (raw_i - 2000) * (raw_i - 2000);
                e_mean = e_mean + (mean_i - 2000) * (mean_i - 2000);
                e_ema = e_ema + (ema_i - 2000) * (ema_i - 2000);
            end
        end
        $display("RMS error over the last 16 readings: raw %.1f, moving average %.1f, exponential %.1f",
                 $sqrt(e_raw / 16.0), $sqrt(e_mean / 16.0), $sqrt(e_ema / 16.0));
        dt = 1e-3;
        $display("alpha = dt / (RC + dt) = 1/8 is RC = 7 dt: at 1 kHz sampling, %.0f ms, a cutoff of %.1f Hz",
                 7 * dt * 1e3, 1 / (2 * PI * 7 * dt));
        $finish(0);
    end
endmodule

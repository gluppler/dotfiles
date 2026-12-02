// PWM from a timer: the counter top for a frequency, the compare value for a duty cycle,
// the average it delivers, and the RC filter that smooths it into a voltage.
`timescale 1ns / 1ps

// The timer: count from 0 to top and start again; the output is high while count < compare.
module pwm_timer(input clk, input rst, input [15:0] top, input [15:0] compare, output out);
    reg [15:0] count;
    always @(posedge clk)
        if (rst || count == top) count <= 16'd0;
        else count <= count + 16'd1;
    assign out = count < compare;
endmodule

module pwm_tb;
    localparam real PI = 3.14159265358979323846;
    reg clk = 0, rst = 1;
    reg [15:0] top, compare;
    wire out;
    integer k, high;
    real f_clk, f_pwm, supply, duty, r, c, f;

    pwm_timer timer(.clk(clk), .rst(rst), .top(top), .compare(compare), .out(out));

    always #31.25 clk = ~clk;  // 16 MHz

    initial begin
        f_clk = 16e6; f_pwm = 20e3; supply = 3.3;
        top = $rtoi(f_clk / f_pwm) - 1;
        $display("%.0f MHz clock, %.0f kHz PWM: count 0 to %0d, %0d counts a period", f_clk / 1e6, f_pwm / 1e3, top,
                 top + 1);
        for (k = 0; k < 4; k = k + 1) begin
            duty = k == 0 ? 0.10 : k == 1 ? 0.25 : k == 2 ? 0.50 : 0.90;
            compare = $rtoi(duty * (top + 1) + 0.5);
            rst = 1;
            @(posedge clk) #1 rst = 0;  // the count is now 0
            high = 0;
            repeat (top + 1) begin      // one whole period, the output sampled between clock edges
                high = high + out;
                @(posedge clk) #1;
            end
            $display("  D = %2.0f%%: compare %3d, high for %3d of %0d counts, average %.3f V", duty * 100, compare, high,
                     top + 1, supply * high / (top + 1));
        end
        $display("an 8-bit timer with a prescaler of 64: %.1f Hz", f_clk / (64 * 256));
        r = 10e3; c = 1e-6;
        for (k = 0; k < 2; k = k + 1) begin
            // Ripple of the filtered 50% PWM, valid while RC is much longer than a period.
            f = k == 0 ? 1e3 : 20e3;
            $display("RC filter 10k and 1 uF, cutoff %.1f Hz: at %2.0f kHz the ripple is about %7.3f mV",
                     1 / (2 * PI * r * c), f / 1e3, supply * 0.25 / (f * r * c) * 1e3);
        end
        $finish(0);
    end
endmodule

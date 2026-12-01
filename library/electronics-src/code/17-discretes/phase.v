// Phase control. A triac across the mains, fired some time after each zero crossing, conducts for
// the rest of that half cycle and stops when its current falls through zero. Fired at the angle a (0 at
// the crossing, pi at the end of the half cycle), a resistive load gets the fraction
// 1 - a / pi + sin(2 a) / (2 pi) of the full power, and the square root of that of the full rms voltage.
// The delay after a crossing is a / (2 pi f). The hardware counts clocks from each zero-crossing pulse
// and gives the triac's gate a short pulse when the count reaches the delay it is set to.
// The module is hardware and synthesises; the testbench's real arithmetic is simulation only.
`timescale 1ns / 1ps

// Counts clocks from each zero-crossing pulse and raises the triac's gate for WIDTH clocks once the
// count reaches the delay. The count stops at 255 so a missing crossing never fires the triac.
module triacfire #(parameter WIDTH = 3) (input clk, input rst, input zc, input [7:0] delay, output reg gatep);
    reg [7:0] count;

    always @(posedge clk)
        if (rst) begin
            count <= 8'd255;
            gatep <= 1'b0;
        end else begin
            gatep <= count >= delay && count < delay + WIDTH;
            count <= zc ? 8'd0 : count != 8'd255 ? count + 8'd1 : count;
        end
endmodule

module phase_tb;
    real pi, volts, hz, watts, a, share, want, lo, hi, mid;
    integer degrees, k, n, clock, start, last;
    reg clk = 1'b0, rst = 1'b1, zc = 1'b0;
    reg [7:0] delay = 8'd20;
    wire gatep;

    triacfire #(.WIDTH(3)) fire(.clk(clk), .rst(rst), .zc(zc), .delay(delay), .gatep(gatep));

    function real fraction(input real a);
        fraction = 1 - a / pi + $sin(2 * a) / (2 * pi);
    endfunction

    initial begin
        pi = 3.14159265358979323846;
        volts = 230.0; hz = 50.0; watts = 1000.0;
        $display("a 1000 W heater on 230 V, 50 Hz:");
        $display("  angle     delay     power    rms");
        for (degrees = 0; degrees <= 150; degrees = degrees + 30) begin
            a = degrees * pi / 180;
            share = fraction(a);
            $display("  %4d %7.2f ms %7.1f W %6.1f V", degrees, a / (2 * pi * hz) * 1000, watts * share, volts * $sqrt(share));
        end
        $display("the angle for a given power, found by halving the interval:");
        for (k = 0; k < 3; k = k + 1) begin
            want = k == 0 ? 0.25 : k == 1 ? 0.5 : 0.75;
            lo = 0.0; hi = pi;
            for (n = 0; n < 60; n = n + 1) begin
                mid = (lo + hi) / 2;
                if (fraction(mid) > want) lo = mid;
                else hi = mid;
            end
            $display("  %3.0f %%: %5.1f degrees, %4.2f ms after the crossing", want * 100, lo * 180 / pi,
                     lo / (2 * pi * hz) * 1000);
        end
        #5 clk = 1'b1;
        #5 clk = 1'b0;
        rst = 1'b0;
        last = 0;
        $display("a firing counter at 10 kHz, 100 clocks to each half cycle, the delay changed each half cycle:");
        for (clock = 0; clock < 300; clock = clock + 1) begin
            zc = clock % 100 == 0;
            delay = clock < 100 ? 8'd20 : clock < 200 ? 8'd50 : 8'd80;
            #5 clk = 1'b1;
            #1;
            if (gatep && !last) begin
                start = clock % 100;
                a = start / 100.0 * pi;
                $display("  delay %2d: gate pulse %2d clocks after the crossing, %5.1f degrees, %4.1f %% power", delay,
                         start, start / 100.0 * 180, fraction(a) * 100);
            end
            last = gatep;
            #4 clk = 1'b0;
        end
        $finish(0);
    end
endmodule

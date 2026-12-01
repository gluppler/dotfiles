// Clock error. A clock whose crystal is off by e parts per million gains or loses e microseconds every second:
// 20 ppm is 1.7 seconds a day and ten minutes a year. A 32.768 kHz tuning-fork crystal runs fastest at its
// turnover temperature, about 25 C, and slower on either side along a parabola, 0.034 ppm per degree squared. A
// real-time clock can be trimmed digitally: in a window of 64 seconds, 2^21 cycles, a calibration value n makes
// n of the seconds one cycle shorter, speeding the clock by n / 2^21, about 0.477 ppm a step. The Verilog module
// is that divider; its testbench runs a copy scaled down to 16 cycles a second and 8-second windows.
// The module rtcdiv is hardware and synthesises: a divider whose first trim seconds in each window are one
// cycle short. The testbench uses real numbers for the tables and does not.
`timescale 1ns / 1ps
module rtcdiv #(parameter DIV = 32768, parameter WIN = 64)
               (input clk, input rst, input [5:0] trim, output reg tick);
    reg [15:0] count;
    reg [5:0] sec;
    wire [15:0] last = sec < trim ? DIV - 2 : DIV - 1;

    always @(posedge clk)
        if (rst) begin
            count <= 0;
            sec <= 0;
            tick <= 0;
        end else if (count == last) begin
            count <= 0;
            sec <= sec == WIN - 1 ? 0 : sec + 1;
            tick <= 1;
        end else begin
            count <= count + 1;
            tick <= 0;
        end
endmodule

module rtc_tb;
    reg clk = 0, rst = 1;
    wire tick;
    integer i, ppm, t, n, cycles, total, seconds;
    real day, slow, step;

    rtcdiv #(.DIV(16), .WIN(8)) dut (.clk(clk), .rst(rst), .trim(6'd3), .tick(tick));

    initial begin
        $display("  error ppm   s per day   s per 30 days   min per year");
        for (i = 0; i < 6; i = i + 1) begin
            case (i)
                0: ppm = 1;
                1: ppm = 5;
                2: ppm = 10;
                3: ppm = 20;
                4: ppm = 50;
                default: ppm = 100;
            endcase
            day = ppm * 0.0864;
            $display("%11d%12.3f%16.2f%15.2f", ppm, day, day * 30, day * 365 / 60);
        end
        $display("a 32.768 kHz tuning fork, turnover 25 C, 0.034 ppm per C squared");
        $display("  temperature C   slow by ppm   s per day");
        for (i = 0; i < 8; i = i + 1) begin
            case (i)
                0: t = -20;
                1: t = -10;
                2: t = 0;
                3: t = 10;
                4: t = 25;
                5: t = 40;
                6: t = 60;
                default: t = 85;
            endcase
            slow = 0.034 * (t - 25) * (t - 25);
            $display("%15d%14.2f%12.2f", t, slow, slow * 0.0864);
        end
        step = 1e6 / 2097152;
        $display("digital trim, n of every 64 seconds one cycle short: %.4f ppm a step", step);
        $display("  slow by ppm    n   left ppm");
        for (i = 0; i < 4; i = i + 1) begin
            slow = i == 0 ? 3.0 : i == 1 ? 8.3 : i == 2 ? 21.25 : 29.0;
            n = $rtoi(slow / step + 0.5);
            $display("%13.2f%5d%11.3f", slow, n, slow - n * step);
        end
        #1 clk = 1;
        #1 clk = 0;
        rst = 0;
        cycles = 0;
        total = 0;
        seconds = 0;
        $display("scaled down: 16 cycles a second, 8-second windows, trim 3");
        $write("  second lengths:");
        for (i = 0; i < 256; i = i + 1) begin
            #1 clk = 1;
            #1 clk = 0;
            cycles = cycles + 1;
            if (tick) begin
                $write(" %0d", cycles);
                if (seconds < 8)
                    total = total + cycles;
                seconds = seconds + 1;
                cycles = 0;
            end
        end
        $display("");
        $display("  cycles per window: %0d instead of 128", total);
        $finish(0);
    end
endmodule

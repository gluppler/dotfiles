// Driving a MOSFET's gate. Switching means delivering the gate charge Qg; the drain voltage swings while
// the gate waits on its Miller plateau, for about Qgd / IG, and the driver spends Qg VDRV a cycle, so it
// draws Qg VDRV f. In a half bridge one switch must be fully off before the other turns on: the dead time
// must exceed the slowest turn-off, delay plus fall, less the quickest turn-on delay. The hardware makes
// two gate signals from one PWM signal, turning each on only once the PWM has held its new level for DEAD
// clocks, so the two are never on together.
// The module is hardware and synthesises; the testbench's real arithmetic is simulation only.
`timescale 1ns / 1ps

// A PWM counter and two gate outputs. Each output turns on only when the PWM has held its new level
// for DEAD clocks, so the high and low sides are never on together.
module halfbridge #(parameter PERIOD = 24, DUTY = 10, DEAD = 3) (input clk, input rst, output reg hi, output reg lo);
    reg [7:0] count;
    reg [DEAD-1:0] history;
    wire pwm = count < DUTY;

    always @(posedge clk)
        if (rst) begin
            count <= 8'd0;
            history <= {DEAD{1'b0}};
            hi <= 1'b0;
            lo <= 1'b0;
        end else begin
            hi <= pwm & (&history);
            lo <= ~pwm & ~(|history);
            history <= {history[DEAD-2:0], pwm};
            count <= count == PERIOD - 1 ? 8'd0 : count + 8'd1;
        end
endmodule

module gate_tb;
    real qg, qgd, vdrv, vplat, rg, f, ig, t, v, doff, tf, don, need;
    integer i, n, both, gaps;
    reg clk = 1'b0, rst = 1'b1;
    reg his [0:47];
    reg los [0:47];
    wire hi, lo;

    halfbridge #(.PERIOD(24), .DUTY(10), .DEAD(3)) bridge(.clk(clk), .rst(rst), .hi(hi), .lo(lo));

    initial begin
        qg = 40e-9; qgd = 12e-9; vdrv = 10.0; vplat = 4.5; rg = 5.0; f = 200e3;
        ig = (vdrv - vplat) / rg;
        t = qgd / ig;
        $display("Qg %.0f nC, Qgd %.0f nC, 10 V through 5 ohm: %.2f A on the plateau, the drain swings in about %.1f ns",
                 qg * 1e9, qgd * 1e9, ig, t * 1e9);
        $display("the driver draws %.0f mW at 200 kHz", qg * vdrv * f * 1000);
        for (i = 0; i < 2; i = i + 1) begin
            v = i == 0 ? 24.0 : 48.0;
            $display("  switching %.0f V at 10 A: about %.2f W in the transitions, on and off", v, v * 10.0 * t * f);
        end
        doff = 40e-9; tf = 20e-9; don = 10e-9;
        need = (doff + tf - don) * 1.3;
        $display("turn-off delay 40 ns, fall 20 ns, turn-on delay 10 ns, 30 %% margin: dead time %.0f ns, %0d clocks of 10 ns",
                 need * 1e9, $rtoi($ceil(need / 10e-9)));
        #5 clk = 1'b1;
        #5 clk = 1'b0;
        rst = 1'b0;
        both = 0; gaps = 0;
        for (n = 0; n < 48; n = n + 1) begin
            #5 clk = 1'b1;
            #1;
            his[n] = hi;
            los[n] = lo;
            both = both + (hi & lo);
            gaps = gaps + (~hi & ~lo & 1'b1);
            #4 clk = 1'b0;
        end
        $display("two periods of 24 clocks, PWM high for 10, dead time 3 clocks:");
        $write("  high side ");
        for (n = 0; n < 48; n = n + 1) if (his[n]) $write("#"); else $write(".");
        $display("");
        $write("  low side  ");
        for (n = 0; n < 48; n = n + 1) if (los[n]) $write("#"); else $write(".");
        $display("");
        $display("  clocks with both on: %0d; with both off: %0d", both, gaps);
        $finish(0);
    end
endmodule

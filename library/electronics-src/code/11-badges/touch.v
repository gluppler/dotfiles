// A touch-pad timer in hardware: it shorts the pad to ground, lets go, and counts 40 MHz clocks
// until the pad has charged through 1 Mohm past the input threshold. The testbench models the
// pad as crossing at t = R C ln(V / (V - V_th)), for the pad alone and with fingers.
`timescale 1ns / 1ps

module touch_timer(input clk, input start, input pad, output reg discharge, output reg done,
                   output reg [15:0] count);
    reg [2:0] hold;  // clocks spent discharging
    reg running;
    always @(posedge clk)
        if (start) begin
            discharge <= 1'b1; hold <= 3'd0; running <= 1'b0; done <= 1'b0; count <= 16'd0;
        end else if (discharge) begin
            hold <= hold + 3'd1;
            if (hold == 3'd7) begin
                discharge <= 1'b0;  // let go: the pad starts to charge
                running <= 1'b1;
            end
        end else if (running) begin
            if (pad) begin
                running <= 1'b0;
                done <= 1'b1;
            end else count <= count + 16'd1;
        end
endmodule

module touch_tb;
    reg clk = 0, start = 0, pad = 0;
    wire discharge, done;
    wire [15:0] count;
    real r, period, cpad, threshold, finger, t, charge_ns;
    integer j, k, alone;

    touch_timer timer(.clk(clk), .start(start), .pad(pad), .discharge(discharge), .done(done), .count(count));

    always #12.5 clk = ~clk;  // 40 MHz

    always @(posedge discharge) pad = 1'b0;               // shorted to ground
    always @(negedge discharge) #(charge_ns) pad = 1'b1;  // charging, until it crosses the threshold

    initial begin
        r = 1e6; period = 25e-9;  // ohms, and the clock
        cpad = 10e-12;            // farads, the pad alone
        for (j = 0; j < 2; j = j + 1) begin
            threshold = j == 0 ? 0.5 : 0.7;
            if (j == 0) $write("threshold half the supply");
            else $write("threshold a Schmitt input's 0.7 of the supply");
            $display(": ln(1 / (1 - %.1f)) = %.4f", threshold, $ln(1 / (1 - threshold)));
            for (k = 0; k < 4; k = k + 1) begin
                finger = k == 0 ? 0.0 : k == 1 ? 2e-12 : k == 2 ? 5e-12 : 10e-12;
                t = r * (cpad + finger) * $ln(1 / (1 - threshold));
                charge_ns = t * 1e9;
                @(negedge clk) start = 1;
                @(negedge clk) start = 0;
                @(posedge done);
                if (k == 0) alone = count;
                $display("  %2.0f pF: %6.3f us, %3d counts, %3d more than alone", (cpad + finger) * 1e12, t * 1e6, count,
                         count - alone);
            end
        end
        $finish(0);
    end
endmodule

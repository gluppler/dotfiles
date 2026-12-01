// Choosing a buck converter's inductor. The inductor current rises while the switch joins it to the
// input and falls while it joins it to ground, by dI = (Vin - Vout) D / (L f) each cycle, where
// D = Vout / Vin. A ripple of 20 to 40 % of the load current is usual. The peak, I + dI / 2, must stay
// below the saturation current, and the rms, sqrt(I^2 + dI^2 / 12), heats the winding resistance.
// The last part steps the inductor current one clock at a time, in whole units, as hardware would:
// the module is a PWM counter driving an accumulator, and synthesises; the testbench's real
// arithmetic is simulation only.
`timescale 1ns / 1ps

// 200 clocks a cycle; the switch is on while the count is below 55. The accumulator models the
// inductor current: +145 units a clock with the switch on, -55 with it off.
module buckstep(input clk, input rst, output reg [7:0] count, output reg signed [31:0] units, output on);
    assign on = count < 8'd55;
    always @(posedge clk)
        if (rst) begin
            count <= 8'd0;
            units <= 32'sd0;
        end else begin
            units <= on ? units + 32'sd145 : units - 32'sd55;
            count <= count == 8'd199 ? 8'd0 : count + 8'd1;
        end
endmodule

module buck_tb;
    real vin, iout, f, dcr, vout, d, want, ell, value, ripple, rms, unit, swing;
    integer i, k, low, high, n, step;
    integer ends [0:2];
    reg clk = 1'b0, rst = 1'b1;
    wire [7:0] count;
    wire signed [31:0] units;
    wire on;

    buckstep model(.clk(clk), .rst(rst), .count(count), .units(units), .on(on));

    initial begin
        vin = 12.0; iout = 3.0; f = 500e3; dcr = 0.020;  // V, A, Hz, ohm
        $display("12 V in, 3 A out, 500 kHz, aiming for 30 %% ripple:");
        for (i = 0; i < 3; i = i + 1) begin
            vout = i == 0 ? 5.0 : i == 1 ? 3.3 : 1.2;
            d = vout / vin;
            want = (vin - vout) * d / (f * 0.3 * iout);
            ell = 0.0;
            for (k = 0; k < 9 && ell == 0.0; k = k + 1) begin  // the E6 series, uH
                value = k == 0 ? 1.0 : k == 1 ? 1.5 : k == 2 ? 2.2 : k == 3 ? 3.3 : k == 4 ? 4.7 : k == 5 ? 6.8 :
                        k == 6 ? 10.0 : k == 7 ? 15.0 : 22.0;
                if (value * 1e-6 >= want) ell = value * 1e-6;
            end
            ripple = (vin - vout) * d / (ell * f);
            rms = $sqrt(iout * iout + ripple * ripple / 12);
            $display("  %.1f V: D %.3f, L >= %.2f uH, use %.1f uH: ripple %.3f A, peak %.3f A, rms %.3f A, %.0f mW in 20 mOhm",
                     vout, d, want * 1e6, ell * 1e6, ripple, iout + ripple / 2, rms, rms * rms * dcr * 1000);
        end
        // With 4.7 uH the current climbs (12 - 3.3) V x 10 ns / 4.7 uH a clock while on and falls
        // 3.3 V x 10 ns / 4.7 uH while off: 145 and 55 units of the same size.
        unit = (12.0 - 3.3) * 10e-9 / 4.7e-6 / 145;
        low = 0; high = 0; n = 0;
        #5 clk = 1'b1;
        #5 clk = 1'b0;
        rst = 1'b0;
        for (step = 0; step < 600; step = step + 1) begin
            #5 clk = 1'b1;
            #1;
            if (units < low) low = units;
            if (units > high) high = units;
            if (count == 8'd0) begin
                ends[n] = units;
                n = n + 1;
            end
            #4 clk = 1'b0;
        end
        $display("stepped model, 200 clocks a cycle, on for 55: +145 units a clock on, -55 off");
        $display("  at the end of each cycle: %0d %0d %0d units, so no drift", ends[0], ends[1], ends[2]);
        swing = (high - low) * unit;
        $display("  swing %0d units of %.4f mA = %.3f A, from %.3f to %.3f A about 3 A", high - low, unit * 1000, swing,
                 iout - swing / 2, iout + swing / 2);
        $finish(0);
    end
endmodule

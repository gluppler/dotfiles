// A MOSFET's drain current in its regions, its loss as a switch, and CMOS switching power.
// Simulation only: real numbers do not synthesise.
`timescale 1ns / 1ps
module mosfet;
    real k, vth, vgs, vds, i, alpha, c, amps, r_on, vdd, f;
    integer g, d, region, s;

    // The square-law model, with the region: 0 off, 1 triode, 2 saturation.
    task automatic drain_current(input real k, input real vth, input real vgs, input real vds, output real i,
                                 output integer region);
        real vov;
        begin
            vov = vgs - vth;  // the overdrive above threshold
            if (vov <= 0) begin
                i = 0.0; region = 0;
            end else if (vds < vov) begin
                i = k * (vov * vds - 0.5 * vds * vds); region = 1;
            end else begin
                i = 0.5 * k * vov * vov; region = 2;
            end
        end
    endtask

    initial begin
        k = 2.0; vth = 1.5;  // A/V^2 and V
        for (g = 0; g < 3; g = g + 1) begin
            vgs = g == 0 ? 1.0 : g == 1 ? 2.5 : 3.3;
            for (d = 0; d < 3; d = d + 1) begin
                vds = d == 0 ? 0.2 : d == 1 ? 1.0 : 3.0;
                drain_current(k, vth, vgs, vds, i, region);
                case (region)
                    0: $display("v_GS %.1f V, v_DS %.1f V: %.3f A, off", vgs, vds, i);
                    1: $display("v_GS %.1f V, v_DS %.1f V: %.3f A, triode", vgs, vds, i);
                    default: $display("v_GS %.1f V, v_DS %.1f V: %.3f A, saturation", vgs, vds, i);
                endcase
            end
            if (vgs > vth)
                $display("  near v_DS = 0 it is a resistor of 1 / (k (v_GS - V_th)) = %.3f ohm", 1 / (k * (vgs - vth)));
        end
        for (s = 0; s < 3; s = s + 1) begin
            amps = s == 0 ? 2.0 : s == 1 ? 5.0 : 10.0;
            r_on = s == 2 ? 0.025 : 0.030;
            $display("%.0f A through %.0f mohm: %.3f W", amps, r_on * 1e3, amps * amps * r_on);
        end
        alpha = 0.1; c = 1e-9;
        for (s = 0; s < 4; s = s + 1) begin
            vdd = s == 0 ? 3.3 : s == 3 ? 1.0 : 1.8;
            f = s == 2 ? 50e6 : s == 3 ? 1e9 : 100e6;
            $display("CMOS, alpha %.1f, 1 nF switched, %.1f V at %.0f MHz: %.1f mW", alpha, vdd, f / 1e6,
                     alpha * c * vdd * vdd * f * 1e3);
        end
        $finish(0);
    end
endmodule

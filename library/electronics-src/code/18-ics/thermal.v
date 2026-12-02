// How hot a chip runs. On a board in still air, T_J = T_A + theta_JA P, where theta_JA was measured on a
// standard test board and only approximates yours. Measured from the top of a running package,
// T_J = T_T + psi_JT P: psi_JT is small because most of the heat leaves through the board, not the top, so
// using theta_JC there overstates the junction temperature. With a heatsink the path is
// theta_JC + theta_CS + theta_SA.
// Simulation only: real numbers do not synthesise.
`timescale 1ns / 1ps
module thermal;
    real theta, ta, tmax, tj, watts, tt, psi, thetajc, jc, cs, sa, w, air;
    integer i, j;

    initial begin
        ta = 50.0; tmax = 125.0;
        $display("junction temperature in 50 C air; limit 125 C");
        $display("  package                       theta_JA    0.5 W    1.5 W   most power");
        for (i = 0; i < 6; i = i + 1) begin
            case (i)
                0: begin $write("  SOT-23-5                    "); theta = 200.0; end
                1: begin $write("  SOIC-8                      "); theta = 120.0; end
                2: begin $write("  TSSOP-20                    "); theta = 85.0; end
                3: begin $write("  LQFP-64                     "); theta = 50.0; end
                4: begin $write("  QFN-32, pad soldered, vias  "); theta = 30.0; end
                default: begin $write("  BGA-256                     "); theta = 22.0; end
            endcase
            $write("%6.0f C/W", theta);
            for (j = 0; j < 2; j = j + 1) begin
                watts = j == 0 ? 0.5 : 1.5;
                tj = ta + theta * watts;
                if (tj <= tmax) $write(" %6.1f C", tj);
                else $write("  too hot");
            end
            $display(" %7.2f W", (tmax - ta) / theta);
        end
        tt = 71.0; psi = 0.6; thetajc = 8.0; watts = 2.5;
        $display("top of a BGA at %.1f C losing %.1f W: junction %.1f C with psi_JT %.1f; wrongly %.1f C with theta_JC %.0f",
                 tt, watts, tt + psi * watts, psi, tt + thetajc * watts, thetajc);
        jc = 3.0; cs = 0.4; sa = 8.0; w = 6.0; air = 40.0;
        $display("6 W processor with a heatsink in 40 C air: %.1f C; with a fan making theta_SA 3 C/W: %.1f C",
                 air + w * (jc + cs + sa), air + w * (jc + cs + 3.0));
        $finish(0);
    end
endmodule

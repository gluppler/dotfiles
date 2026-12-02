// Ohm's law, the power a resistor turns into heat, and the resistance of a conductor.
// Simulation only: real numbers do not synthesise.
`timescale 1ns / 1ps
module ohm;
    localparam real PI = 3.14159265358979323846;
    localparam real RHO_COPPER = 1.68e-8;  // resistivity of copper, ohm metres
    real volts [0:2];
    real ohms [0:2];
    real rating [0:2];
    real amps, siemens, watts, v, r, radius;
    integer k;

    // Current, conductance and power for a voltage across a resistance.
    task automatic ohm_law(input real volts, input real ohms, output real amps, output real siemens,
                           output real watts);
        begin
            amps = volts / ohms;
            siemens = 1 / ohms;
            watts = volts * amps;
        end
    endtask

    // R = rho L / A.
    function automatic real conductor(input real rho, input real length, input real area);
        conductor = rho * length / area;
    endfunction

    initial begin
        volts[0] = 5.0; ohms[0] = 220.0; rating[0] = 0.25;
        volts[1] = 3.3; ohms[1] = 1000.0; rating[1] = 0.125;
        volts[2] = 12.0; ohms[2] = 4.7; rating[2] = 0.25;
        for (k = 0; k < 3; k = k + 1) begin
            ohm_law(volts[k], ohms[k], amps, siemens, watts);
            if (watts < rating[k])
                $display("%.1f V across %.1f ohm: %.2f mA, G %.3f mS, %.1f mW, fine for a %.3f W part",
                         volts[k], ohms[k], amps * 1e3, siemens * 1e3, watts * 1e3, rating[k]);
            else
                $display("%.1f V across %.1f ohm: %.2f mA, G %.3f mS, %.1f mW, too much for a %.3f W part",
                         volts[k], ohms[k], amps * 1e3, siemens * 1e3, watts * 1e3, rating[k]);
        end
        amps = 0.5; r = 10.0;
        v = amps * r;
        $display("%.1f A in %.0f ohm: V I %.3f W, I^2 R %.3f W, V^2 / R %.3f W", amps, r, v * amps,
                 amps * amps * r, v * v / r);
        radius = 0.1e-3;
        $display("1 m of 0.5 mm^2 wire: %.1f mohm", conductor(RHO_COPPER, 1.0, 0.5e-6) * 1e3);
        $display("1 m of 0.2 mm diameter wire: %.1f mohm", conductor(RHO_COPPER, 1.0, PI * radius * radius) * 1e3);
        $display("10 cm trace, 0.25 mm wide and 35 um thick: %.1f mohm",
                 conductor(RHO_COPPER, 0.1, 0.25e-3 * 35e-6) * 1e3);
        $finish(0);
    end
endmodule

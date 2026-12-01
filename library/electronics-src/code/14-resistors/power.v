// Power, derating and the voltage limit for thick-film chip resistors. Full power is allowed up to
// 70 C around the part, falling in a straight line to nothing at 155 C. Above the critical
// resistance V^2 / P the working-voltage limit is reached before the power limit. Then five loads at
// 85 C, each given the smallest size that runs it at no more than half its derated power.
// Simulation only: real numbers do not synthesise.
`timescale 1ns / 1ps
module power;
    localparam real KNEE = 70.0, ZERO = 155.0;  // C: full power up to KNEE, none at ZERO
    reg [8*4:1] names [0:4];
    real rated [0:4];
    integer vmax [0:4];
    real volts [0:5];
    real ohms [0:5];
    real watts, ambient;
    integer i, k, choice;

    // The fraction of rated power allowed at ambient temperature t.
    function real derate(input real t);
        if (t <= KNEE) derate = 1.0;
        else if (t >= ZERO) derate = 0.0;
        else derate = (ZERO - t) / (ZERO - KNEE);
    endfunction

    initial begin
        names[0] = "0402"; rated[0] = 0.0625; vmax[0] = 50;
        names[1] = "0603"; rated[1] = 0.1;    vmax[1] = 75;
        names[2] = "0805"; rated[2] = 0.125;  vmax[2] = 150;
        names[3] = "1206"; rated[3] = 0.25;   vmax[3] = 200;
        names[4] = "2512"; rated[4] = 1.0;    vmax[4] = 200;
        $display("size  rated W  max V  critical R   allowed W at 85 C, 125 C");
        for (i = 0; i < 5; i = i + 1)
            $display("%s  %7.4f  %5d  %6.2f kohm   %7.4f, %7.4f", names[i], rated[i], vmax[i],
                     1.0 * vmax[i] * vmax[i] / rated[i] / 1e3, rated[i] * derate(85), rated[i] * derate(125));
        ambient = 85.0;
        volts[0] = 3.3;   ohms[0] = 10e3;
        volts[1] = 5.0;   ohms[1] = 330.0;
        volts[2] = 12.0;  ohms[2] = 1e3;
        volts[3] = 24.0;  ohms[3] = 2.2e3;
        volts[4] = 100.0; ohms[4] = 220e3;
        volts[5] = 400.0; ohms[5] = 10e6;
        for (k = 0; k < 6; k = k + 1) begin
            watts = volts[k] * volts[k] / ohms[k];
            choice = -1;
            for (i = 0; i < 5 && choice < 0; i = i + 1)
                if (watts <= 0.5 * rated[i] * derate(ambient) && volts[k] <= vmax[i]) begin
                    choice = i;
                    $display("%5.1f V across %10.1f ohm: %.4f W -> %s, allowed %.4f W and %0d V", volts[k], ohms[k],
                             watts, names[i], rated[i] * derate(ambient), vmax[i]);
                end
            if (choice < 0)
                $display("%5.1f V across %10.1f ohm: %.4f W, but %.0f V is over every size's limit: use several in series or a high-voltage part",
                         volts[k], ohms[k], watts, volts[k]);
        end
        $finish(0);
    end
endmodule

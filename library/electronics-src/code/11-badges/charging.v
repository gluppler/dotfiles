// Charging a small LiPo cell through an MCP73831, whose PROG resistor sets the current,
// I = 1000 V / R_PROG. Then a simple cell, a voltage rising in a straight line from 3.0 V empty
// to 4.2 V full behind 1 ohm of resistance, charged a second at a time: constant current until
// the charger's 4.2 V limit, then constant voltage until the current falls to a tenth.
// Simulation only: real numbers do not synthesise.
`timescale 1ns / 1ps
module charging;
    real capacity, target, setting, resistance, soc, ocv, current;
    integer k, r_prog, t, switched, finished;

    initial begin
        for (k = 0; k < 5; k = k + 1) begin
            r_prog = k == 0 ? 2000 : k == 1 ? 4700 : k == 2 ? 6800 : k == 3 ? 10000 : 20000;
            $display("R_PROG %4.1f k: %5.1f mA", r_prog / 1000.0, 1000.0 / r_prog * 1000);
        end
        capacity = 0.150;          // Ah: a 150 mAh cell
        target = capacity * 1.0;   // 1C
        $display("for 1C on a %.0f mAh cell: R_PROG = %.0f ohms; fit 6.8k, %.1f mA", capacity * 1000, 1000 / target,
                 1000 / 6800.0 * 1000);
        setting = 1000 / 6800.0; resistance = 1.0; soc = 0.1;
        t = 0; switched = 0; finished = 0;
        while (!finished) begin
            ocv = 3.0 + 1.2 * soc;  // the cell's own voltage
            current = setting;
            if (ocv + current * resistance > 4.2) begin  // the charger holds 4.2 V at the cell
                current = (4.2 - ocv) / resistance;
                if (switched == 0) switched = t;
            end
            if (current < setting / 10) finished = 1;
            else begin
                if (t % 600 == 0) begin
                    $write("%3d min: cell %.3f V, %5.1f mA, %4.1f%% charged, ", t / 60, ocv + current * resistance,
                           current * 1000, soc * 100);
                    if (switched == 0) $display("constant current");
                    else $display("constant voltage");
                end
                soc = soc + current / (capacity * 3600);  // one second's charge
                t = t + 1;
            end
        end
        $display("constant voltage from %.1f min; the current fell to a tenth at %.1f min, %.1f%% charged", switched / 60.0,
                 t / 60.0, soc * 100);
        $finish(0);
    end
endmodule

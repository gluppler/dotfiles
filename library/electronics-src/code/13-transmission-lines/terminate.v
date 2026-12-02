// Choosing termination resistors, and what each one costs in current and power.
// Simulation only: real numbers do not synthesise.
`timescale 1ns / 1ps
module terminate;
    real vcc, z0, r_out, delay, clock, up, down;

    // Pull-up and pull-down whose parallel value is z0 and whose open voltage is vtt.
    task automatic thevenin(input real vcc, input real vtt, input real z0, output real up, output real down);
        begin
            up = z0 * vcc / vtt;
            down = z0 * vcc / (vcc - vtt);
        end
    endtask

    initial begin
        vcc = 3.3; z0 = 50.0; r_out = 15.0; delay = 2e-9; clock = 10e-9;
        $display("%.1f V driver with %.0f ohm output resistance, %.0f ohm line, %.0f ns long:",
                 vcc, r_out, z0, delay * 1e9);
        $display("  series: %.0f ohm at the driver; no current once the line settles", z0 - r_out);
        $display("  end, to ground: %.1f mA and %.1f mW while high", vcc / z0 * 1e3, vcc * vcc / z0 * 1e3);
        thevenin(vcc, vcc / 2, z0, up, down);
        $display("  Thevenin to %.2f V: %.0f ohm up, %.0f ohm down; %.1f mW while driven, %.1f mA either way",
                 vcc / 2, up, down, vcc * vcc / down * 1e3, vcc / 2 / z0 * 1e3);
        $display("  RC, DC-balanced data: %.0f ohm, %.1f mW; C at least %.1f nF (RC ten clock periods of %.0f ns)",
                 z0, vcc * vcc / (4 * z0) * 1e3, 10 * clock / z0 * 1e9, clock * 1e9);
        $display("  round trip %.0f ns: ringing is likely without termination once that exceeds the rise time",
                 2 * delay * 1e9);
        $finish(0);
    end
endmodule

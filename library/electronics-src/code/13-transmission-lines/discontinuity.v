// Small capacitors and inductors on a line: how big a dip, how much delay, and loaded impedance.
// Simulation only: real numbers do not synthesise.
`timescale 1ns / 1ps
module discontinuity;
    real z0, rise, tau, limit, z, d;

    // A capacitor partway along a line: time constant of the dip (also the delay it adds) and the limit.
    task automatic shunt_c(input real z0, input real c, input real rise, output real tau, output real limit);
        begin
            tau = z0 * c / 2;
            limit = 4e-12 * rise / 1e-9;   // C in pF below 4 x rise time in ns
        end
    endtask

    task automatic series_l(input real z0, input real l, input real rise, output real tau, output real limit);
        begin
            tau = l / (2 * z0);
            limit = 10e-9 * rise / 1e-9;   // L in nH below 10 x rise time in ns
        end
    endtask

    // Equal loads every 'spacing' metres lower the impedance and slow the line.
    task automatic loaded(input real z0, input real delay, input real c_line, input real c_load,
                          input real spacing, output real z, output real slower);
        real ratio;
        begin
            ratio = $sqrt(1 + c_load / (c_line * spacing));
            z = z0 / ratio;
            slower = delay * ratio;
        end
    endtask

    initial begin
        z0 = 50.0;
        rise = 0.5e-9;
        shunt_c(z0, 2e-12, rise, tau, limit);
        $display("2 pF partway along a %.0f ohm line, %.0f ps edge: tau %.0f ps, delay added %.0f ps, limit %.1f pF",
                 z0, rise * 1e12, tau * 1e12, tau * 1e12, limit * 1e12);
        series_l(z0, 3e-9, rise, tau, limit);
        $display("3 nH in series: tau %.0f ps, limit %.1f nH", tau * 1e12, limit * 1e9);
        loaded(z0, 6.03e-9, 120e-12, 3e-12, 0.025, z, d);
        $display("3 pF every 25 mm on a line with 120 pF/m: Z0 falls to %.1f ohm, delay rises to %.2f ns/m", z, d * 1e9);
        $finish(0);
    end
endmodule

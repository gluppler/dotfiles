// Kirchhoff's laws checked: the currents at a node, and the voltages round a loop.
// Simulation only: real numbers do not synthesise.
`timescale 1ns / 1ps
module kirchhoff;
    real node [0:2];
    real resistors [0:2];
    real total, battery, total_r, current, potential, drop;
    integer k;

    // Rounding can leave a remainder such as -4e-16 where the answer is zero; show it as zero.
    function automatic real tidy(input real x);
        tidy = (x < 1e-9 && x > -1e-9) ? 0.0 : x;
    endfunction

    initial begin
        // Currents into one node, in milliamperes: positive flows in, negative flows out.
        node[0] = 3.0; node[1] = -1.0; node[2] = -2.0;
        total = 0.0;
        for (k = 0; k < 3; k = k + 1) total = total + node[k];
        $display("node: %.1f mA in, %.1f mA and %.1f mA out, signed sum %.3f mA", node[0], -node[1], -node[2],
                 tidy(total));

        // A 9 V battery driving 1k, 2k and 3k in series: one loop, one current.
        battery = 9.0; resistors[0] = 1000.0; resistors[1] = 2000.0; resistors[2] = 3000.0;
        total_r = 0.0;
        for (k = 0; k < 3; k = k + 1) total_r = total_r + resistors[k];
        current = battery / total_r;
        $display("loop: %.3f mA through %.0fk", current * 1e3, total_r / 1000);
        potential = battery;
        $display("  the battery lifts the walk to %.3f V", potential);
        for (k = 0; k < 3; k = k + 1) begin
            drop = current * resistors[k];
            potential = potential - drop;
            $display("  R%0d, %.0fk, drops %.3f V, leaving %.3f V", k + 1, resistors[k] / 1000, drop, tidy(potential));
        end
        $display("  back at the start at %.3f V: the rises and drops sum to zero", tidy(potential));
        $finish(0);
    end
endmodule

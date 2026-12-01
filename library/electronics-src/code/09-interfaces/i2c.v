// I2C pull-ups: the smallest resistor a driver can pull low and the largest that still rises in
// time, for each mode and bus capacitance; pull-ups in parallel; and two open-drain outputs on
// one line with a pull-up, which makes a wired AND.
`timescale 1ns / 1ps

module open_drain(input pull_low, inout line);
    assign line = pull_low ? 1'b0 : 1'bz;  // pull low, or let go
endmodule

module i2c;
    tri1 line;  // a net with a pull-up: high unless something pulls it low
    reg a_low = 0, b_low = 0;
    real vdd, vol, t_r, i_ol, r_min, c_b, r_max, r;
    integer m, k, a, b;

    open_drain first(.pull_low(a_low), .line(line));
    open_drain second(.pull_low(b_low), .line(line));

    initial begin
        $display("0.8473 is ln(0.7 / 0.3) = %.4f: rising from 30%% to 70%% takes R C ln(0.7 / 0.3)", $ln(0.7 / 0.3));
        vdd = 3.3; vol = 0.4;
        for (m = 0; m < 3; m = m + 1) begin
            t_r = m == 0 ? 1000e-9 : m == 1 ? 300e-9 : 120e-9;
            i_ol = m == 2 ? 0.020 : 0.003;
            r_min = (vdd - vol) / i_ol;
            for (k = 0; k < 4; k = k + 1) begin
                c_b = k == 0 ? 50e-12 : k == 1 ? 100e-12 : k == 2 ? 200e-12 : 400e-12;
                r_max = t_r / (0.8473 * c_b);
                if (m == 0) $write("standard      ");
                else if (m == 1) $write("fast          ");
                else $write("fast-mode plus");
                $write(" %3.0f pF: R from %4.0f to %5.0f ohms, ", c_b * 1e12, r_min, r_max);
                if (r_max >= r_min) $display("works");
                else $display("too much capacitance");
            end
        end
        r_min = (vdd - vol) / 0.003;
        for (k = 0; k < 2; k = k + 1) begin
            r = 1 / (k == 0 ? 3.0 / 4700 : 3.0 / 4700 + 1.0 / 2200);
            if (k == 0) $write("three boards with 4.7k each");
            else $write("and a 2.2k on the main board");
            if (r >= r_min) $display(": %4.0f ohms in parallel, fine for fast mode", r);
            else $display(": %4.0f ohms in parallel, too strong for fast mode", r);
        end
        $display("open drain: each output pulls low or lets go, and the pull-up raises the line");
        for (a = 0; a <= 1; a = a + 1)
            for (b = 0; b <= 1; b = b + 1) begin  // 1: lets go
                a_low = !a; b_low = !b;
                #1;
                if (a) $write("  A lets go  , "); else $write("  A pulls low, ");
                if (b) $write("B lets go  "); else $write("B pulls low");
                $display(": line %b", line);
            end
        $finish(0);
    end
endmodule

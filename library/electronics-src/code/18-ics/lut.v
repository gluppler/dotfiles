// A lookup table is a tiny memory: a 4-input LUT holds 16 bits, and the inputs a3 a2 a1 a0 choose one of them,
// so it makes any function of four inputs. The 16 bits, its INIT value, are the function's truth table, bit i
// being the output for input i. A wider function needs a tree of LUTs: an n-input AND needs
// ceil((n - 1) / 3) of them, since each LUT4 merges four signals into one. The Verilog module lut4 is the
// hardware: a 16-to-1 multiplexer reading the INIT bits.
// The module is hardware and synthesises; the testbench computes the INIT bits and reads the LUTs back.
`timescale 1ns / 1ps
module lut4 (input [15:0] init, input [3:0] a, output y);
    assign y = init[a];
endmodule

module lut_tb;
    reg [15:0] inits [0:3];
    reg [15:0] init;
    reg [3:0] a;
    wire y0, y1, y2, y3;
    integer k, n, i;
    lut4 and4 (.init(inits[0]), .a(a), .y(y0));
    lut4 xor4 (.init(inits[1]), .a(a), .y(y1));
    lut4 maj3 (.init(inits[2]), .a(a), .y(y2));
    lut4 mux2 (.init(inits[3]), .a(a), .y(y3));

    function [0:0] fn(input integer f, input [3:0] x);
        case (f)
            0: fn = x == 4'd15;
            1: fn = ^x;
            2: fn = x[0] + x[1] + x[2] >= 2;
            default: fn = x[2] ? x[1] : x[0];
        endcase
    endfunction

    initial begin
        for (k = 0; k < 4; k = k + 1) begin
            init = 16'd0;
            for (i = 0; i < 16; i = i + 1) init[i] = fn(k, i[3:0]);
            inits[k] = init;
            case (k)
                0: $write("AND4");
                1: $write("XOR4");
                2: $write("MAJ3");
                default: $write("MUX2");
            endcase
            $display(": INIT 16'h%h", init);
        end
        $display("a3a2a1a0  AND4 XOR4 MAJ3 MUX2");
        for (i = 0; i < 16; i = i + 1) begin
            a = i[3:0];
            #1 $display("  %b   %5d%5d%5d%5d", a, y0, y1, y2, y3);
        end
        for (k = 0; k < 5; k = k + 1) begin
            n = 4 << k;
            $display("LUT4s for an AND of %0d inputs: %0d", n, (n - 1 + 2) / 3);
        end
        $finish(0);
    end
endmodule

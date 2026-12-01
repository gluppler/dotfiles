// Every two-input gate's truth table from Verilog's gate primitives, Boolean identities
// checked on every input, and NOT, AND, OR and XOR built from NAND gates alone.
`timescale 1ns / 1ps

module gates2(input a, input b, output y_and, output y_or, output y_xor, output y_nand, output y_nor,
              output y_xnor);
    and (y_and, a, b);
    or (y_or, a, b);
    xor (y_xor, a, b);
    nand (y_nand, a, b);
    nor (y_nor, a, b);
    xnor (y_xnor, a, b);
endmodule

// NAND alone: NOT is a NAND with its inputs joined; the rest follow.
module from_nands(input a, input b, output y_not, output y_and, output y_or, output y_xor);
    wire t, nb, u, v;
    nand (y_not, a, a);         // 1 NAND
    nand (t, a, b);
    nand (y_and, t, t);         // 2 NANDs
    nand (nb, b, b);
    nand (y_or, y_not, nb);     // 3 NANDs: not A NAND not B
    nand (u, a, t);
    nand (v, b, t);
    nand (y_xor, u, v);         // 4 NANDs, sharing t
endmodule

module gates_tb;
    reg a, b, c;
    wire y_and, y_or, y_xor, y_nand, y_nor, y_xnor, n_not, n_and, n_or, n_xor;
    integer k, n, holds;
    integer right [0:3];  // "matches" is a SystemVerilog keyword

    gates2 g(.a(a), .b(b), .y_and(y_and), .y_or(y_or), .y_xor(y_xor), .y_nand(y_nand), .y_nor(y_nor),
             .y_xnor(y_xnor));
    from_nands f(.a(a), .b(b), .y_not(n_not), .y_and(n_and), .y_or(n_or), .y_xor(n_xor));

    // Identity number n at the present inputs; 1 if it holds.
    function rule(input integer n, input a, input b, input c);
        case (n)
            0: rule = (a | 1'b0) == a;
            1: rule = (a & 1'b1) == a;
            2: rule = (a | ~a) == 1'b1;
            3: rule = (a & ~a) == 1'b0;
            4: rule = (a | a) == a;
            5: rule = (a | (a & b)) == a;
            6: rule = (a | (~a & b)) == (a | b);
            7: rule = (a & (b | c)) == ((a & b) | (a & c));
            8: rule = ~(a & b) == (~a | ~b);
            default: rule = ~(a | b) == (~a & ~b);
        endcase
    endfunction

    task identity(input integer n);
        begin
            holds = 0;
            for (k = 0; k < 8; k = k + 1) begin
                {a, b, c} = k[2:0];
                holds = holds + rule(n, a, b, c);
            end
            $write("holds for %0d of 8 inputs: ", holds);
        end
    endtask

    initial begin
        $display("A B  AND OR XOR NAND NOR XNOR");
        for (k = 0; k < 4; k = k + 1) begin
            {a, b} = k[1:0];
            #1 $display("%b %b   %b   %b   %b    %b    %b    %b", a, b, y_and, y_or, y_xor, y_nand, y_nor, y_xnor);
        end
        for (n = 0; n < 10; n = n + 1) begin
            identity(n);
            case (n)
                0: $display("A + 0 = A");
                1: $display("A . 1 = A");
                2: $display("A + not A = 1");
                3: $display("A . not A = 0");
                4: $display("A + A = A");
                5: $display("A + A B = A");
                6: $display("A + not A B = A + B");
                7: $display("A (B + C) = A B + A C");
                8: $display("not (A B) = not A + not B");
                default: $display("not (A + B) = not A . not B");
            endcase
        end
        for (n = 0; n < 4; n = n + 1) right[n] = 0;
        for (k = 0; k < 4; k = k + 1) begin
            {a, b} = k[1:0];
            #1;
            right[0] = right[0] + (n_not == ~a);
            right[1] = right[1] + (n_and == (a & b));
            right[2] = right[2] + (n_or == (a | b));
            right[3] = right[3] + (n_xor == (a ^ b));
        end
        $display("NOT from 1 NAND: right on %0d of 4 inputs", right[0]);
        $display("AND from 2 NANDs: right on %0d of 4 inputs", right[1]);
        $display("OR from 3 NANDs: right on %0d of 4 inputs", right[2]);
        $display("XOR from 4 NANDs: right on %0d of 4 inputs", right[3]);
        $finish(0);
    end
endmodule

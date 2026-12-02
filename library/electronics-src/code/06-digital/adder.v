// Four-bit two's complement: a ripple-carry adder built from full adders, negation by
// inverting and adding 1, overflow, and how far each carry ripples.
`timescale 1ns / 1ps

// S = A xor B xor C_in; C_out = A B + C_in (A xor B).
module full_adder(input a, input b, input cin, output s, output cout);
    wire p, g, t;
    xor (p, a, b);
    xor (s, p, cin);
    and (g, a, b);
    and (t, cin, p);
    or (cout, g, t);
endmodule

// Four full adders, each carry out feeding the next carry in; every carry is brought out.
module ripple4(input [3:0] x, input [3:0] y, output [3:0] s, output [3:0] carries);
    wire [4:0] c;
    assign c[0] = 1'b0;
    genvar i;
    generate
        for (i = 0; i < 4; i = i + 1) begin : bits
            full_adder fa(.a(x[i]), .b(y[i]), .cin(c[i]), .s(s[i]), .cout(c[i + 1]));
        end
    endgenerate
    assign carries = c[4:1];
endmodule

module adder_tb;
    reg [3:0] x, y;
    wire [3:0] neg, neg_carries, s, carries;
    integer k, n;

    ripple4 negate(.x(~x), .y(4'b0001), .s(neg), .carries(neg_carries));  // invert every bit, then add 1
    ripple4 add(.x(x), .y(y), .s(s), .carries(carries));

    // The top bit counts as -8.
    function integer signed4(input [3:0] v);
        signed4 = v[3] ? v - 16 : v;
    endfunction

    // The most bits in a row that pass a carry on: the adder's delay, in carry delays.
    function integer longest_run(input [3:0] c);
        integer i, run;
        begin
            longest_run = 0; run = 0;
            for (i = 0; i < 4; i = i + 1) begin
                run = c[i] ? run + 1 : 0;
                if (run > longest_run) longest_run = run;
            end
        end
    endfunction

    task pair(input [3:0] a, input [3:0] b);
        begin
            x = a; y = b;
            #1 $display("%b + %b = %b: unsigned %2d + %2d = %2d carry %b, signed %2d + %2d = %2d overflow %b, carry chain %0d",
                        x, y, s, x, y, s, carries[3], signed4(x), signed4(y), signed4(s), carries[2] ^ carries[3],
                        longest_run(carries));
        end
    endtask

    initial begin
        for (k = 0; k < 6; k = k + 1) begin
            x = k == 0 ? 0 : k == 1 ? 1 : k == 2 ? 5 : k == 3 ? 7 : k == 4 ? 8 : 15;
            #1 $display("%b: unsigned %2d, signed %2d; negated %b = %2d", x, x, signed4(x), neg, signed4(neg));
        end
        pair(3, 4); pair(5, 3); pair(15, 1); pair(9, 12); pair(6, 10); pair(7, 9);
        for (n = 4; n <= 64; n = n * 2)
            $display("%2d-bit ripple adder at 200 ps per carry: %5d ps at worst", n, n * 200);
        $finish(0);
    end
endmodule

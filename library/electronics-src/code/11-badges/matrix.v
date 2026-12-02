// A key-matrix scanner in hardware, run on two copies of the figure's 3 x 3 matrix with keys
// 0,0, 0,1 and 1,0 pressed. Each clock it drives one row low, lets the others float, and
// reads the columns, which have pull-ups. In the first copy each key has a diode, modelled as a
// one-way pull-down; in the second each key is a plain switch, a bidirectional tranif1, and the
// ghost appears by itself.
`timescale 1ns / 1ps

module key_scanner(input clk, input rst, output [2:0] rows, input [2:0] columns, output reg [8:0] keys);
    reg [1:0] row;  // the row driven low; the others float
    assign rows[0] = row == 2'd0 ? 1'b0 : 1'bz;
    assign rows[1] = row == 2'd1 ? 1'b0 : 1'bz;
    assign rows[2] = row == 2'd2 ? 1'b0 : 1'bz;
    always @(posedge clk)
        if (rst) begin
            row <= 2'd0; keys <= 9'd0;
        end else begin
            keys[row * 3 +: 3] <= ~columns;  // a low column is a pressed key in this row
            row <= row == 2'd2 ? 2'd0 : row + 2'd1;
        end
endmodule

module key_matrix;
    reg clk = 0, rst = 1;
    reg [8:0] down = 9'b000_001_011;  // bit r * 3 + c: keys 0,0, 0,1 and 1,0 pressed
    wire [2:0] rows_a;
    tri1 [2:0] cols_a;  // columns with pull-ups
    wire ra0, ra1, ra2;
    wire rb0, rb1, rb2;
    tri1 cb0, cb1, cb2;
    wire [8:0] keys_a, keys_b;
    integer k, r, c, keys, best, rows, cols, any;

    // With diodes: a pressed key pulls its column low when its row is low, never the reverse.
    genvar i, j;
    generate
        for (i = 0; i < 3; i = i + 1)
            for (j = 0; j < 3; j = j + 1) begin : diode
                assign cols_a[j] = down[i * 3 + j] && rows_a[i] === 1'b0 ? 1'b0 : 1'bz;
            end
    endgenerate

    // Without diodes: each pressed key joins its row and column both ways.
    tranif1 k00(rb0, cb0, down[0]), k01(rb0, cb1, down[1]), k02(rb0, cb2, down[2]);
    tranif1 k10(rb1, cb0, down[3]), k11(rb1, cb1, down[4]), k12(rb1, cb2, down[5]);
    tranif1 k20(rb2, cb0, down[6]), k21(rb2, cb1, down[7]), k22(rb2, cb2, down[8]);

    key_scanner with_diodes(.clk(clk), .rst(rst), .rows(rows_a), .columns(cols_a), .keys(keys_a));
    key_scanner without(.clk(clk), .rst(rst), .rows({rb2, rb1, rb0}), .columns({cb2, cb1, cb0}), .keys(keys_b));

    always #5 clk = ~clk;

    task show(input [8:0] found);
        begin
            for (r = 0; r < 3; r = r + 1) begin
                $write("  row %0d low: columns read %0d%0d%0d, keys", r, !found[r * 3], !found[r * 3 + 1],
                       !found[r * 3 + 2]);
                any = 0;
                for (c = 0; c < 3; c = c + 1)
                    if (found[r * 3 + c]) begin
                        any = 1;
                        if (down[r * 3 + c]) $write(" %0d,%0d", r, c);
                        else $write(" %0d,%0d (a ghost)", r, c);
                    end
                if (any) $display("");
                else $display(" none");
            end
        end
    endtask

    initial begin
        for (k = 0; k < 4; k = k + 1) begin
            r = k == 0 ? 3 : k == 1 ? 4 : k == 2 ? 5 : 8;
            c = k == 0 ? 3 : k == 1 ? 4 : k == 2 ? 12 : 8;
            $display("%0d x %2d: %3d keys on %2d pins", r, c, r * c, r + c);
        end
        for (k = 0; k < 3; k = k + 1) begin
            keys = k == 0 ? 16 : k == 1 ? 60 : 104;
            best = 0;
            for (r = 1; r <= keys; r = r + 1) begin
                c = (keys + r - 1) / r;
                if (best == 0 || r + c < best) begin
                    best = r + c; rows = r; cols = c;
                end
            end
            $display("%3d keys need at least %0d pins, as %0d rows of %0d", keys, best, rows, cols);
        end
        @(negedge clk) rst = 0;
        repeat (3) @(negedge clk);  // one full scan
        $display("with a diode at each key:");
        show(keys_a);
        $display("without diodes:");
        show(keys_b);
        $finish(0);
    end
endmodule

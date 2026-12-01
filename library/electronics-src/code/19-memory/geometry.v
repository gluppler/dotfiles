// A DRAM chip is banks of rows of columns, each column as wide as the chip's data pins: capacity = bank groups x
// banks x rows x columns x width. A module puts enough chips side by side to fill a 64-bit bus, a rank, and may
// add a second rank or a ninth chip per rank for ECC. The memory controller splits each physical address into
// column, bank group, bank and row bits. This mapping puts the bank-group bits just above one 64-byte burst,
// so consecutive cache lines go to different bank groups and can overlap. The Verilog module addrmap is the
// hardware: pure wiring that slices the address.
// The module is hardware and synthesises: wires only. The testbench prints the chip and module sums too.
`timescale 1ns / 1ps
module addrmap (input [32:0] a, output [15:0] row, output [1:0] bank, output [1:0] group, output [9:0] column,
                output [2:0] byte_);
    assign byte_ = a[2:0];
    assign column = {a[14:8], a[5:3]};
    assign group = a[7:6];
    assign bank = a[16:15];
    assign row = a[32:17];
endmodule

module geometry_tb;
    reg [32:0] a;
    wire [15:0] row;
    wire [1:0] bank, group;
    wire [9:0] column;
    wire [2:0] byte_;
    longint spec [0:24];
    longint bits;
    integer i, gb, width, ranks, per, ecc;
    reg [32:0] addrs [0:7];
    addrmap map (.a(a), .row(row), .bank(bank), .group(group), .column(column), .byte_(byte_));

    initial begin
        spec[0] = 4; spec[1] = 4; spec[2] = 131072; spec[3] = 1024; spec[4] = 4;
        spec[5] = 4; spec[6] = 4; spec[7] = 65536; spec[8] = 1024; spec[9] = 8;
        spec[10] = 2; spec[11] = 4; spec[12] = 65536; spec[13] = 1024; spec[14] = 16;
        spec[15] = 8; spec[16] = 4; spec[17] = 65536; spec[18] = 1024; spec[19] = 8;
        spec[20] = 1; spec[21] = 8; spec[22] = 65536; spec[23] = 1024; spec[24] = 16;
        $display("chip                  groups  banks    rows  columns  width  capacity");
        for (i = 0; i < 5; i = i + 1) begin
            case (i)
                0: $write("DDR4 8 Gb x4        ");
                1: $write("DDR4 8 Gb x8        ");
                2: $write("DDR4 8 Gb x16       ");
                3: $write("DDR5 16 Gb x8       ");
                default: $write("LPDDR4 8 Gb channel ");
            endcase
            bits = spec[5 * i] * spec[5 * i + 1] * spec[5 * i + 2] * spec[5 * i + 3] * spec[5 * i + 4];
            $display("%8d%7d%8d%9d%7d%7d Gb", spec[5 * i], spec[5 * i + 1], spec[5 * i + 2], spec[5 * i + 3],
                     spec[5 * i + 4], bits >> 30);
        end
        $display("DDR4 modules on a 64-bit bus:");
        for (i = 0; i < 5; i = i + 1) begin
            case (i)
                0: begin gb = 8; width = 8; ranks = 1; end
                1: begin gb = 8; width = 8; ranks = 2; end
                2: begin gb = 8; width = 16; ranks = 1; end
                3: begin gb = 8; width = 4; ranks = 2; end
                default: begin gb = 16; width = 8; ranks = 2; end
            endcase
            per = 64 / width;
            ecc = (64 + 8 + width - 1) / width;
            if (ranks == 1) $write("  one rank"); else $write("  two ranks");
            $display(" of %0d Gb x%0d: %0d chips per rank, %0d with ECC, %0d GB", gb, width, per, ecc,
                     ranks * per * gb / 8);
        end
        addrs[0] = 33'h0; addrs[1] = 33'h40; addrs[2] = 33'h80; addrs[3] = 33'hC0;
        addrs[4] = 33'h100; addrs[5] = 33'h8000; addrs[6] = 33'h20000; addrs[7] = 33'h123456789;
        $display("address        row  bank  group  column  byte");
        for (i = 0; i < 8; i = i + 1) begin
            a = addrs[i];
            #1 $display("0x%09h %6d%6d%7d%8d%6d", a, row, bank, group, column, byte_);
        end
        $finish(0);
    end
endmodule

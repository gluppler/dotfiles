// A SEC-DED Hamming code: single error correcting, double error detecting. Eight data bits sit at positions 3, 5,
// 6, 7, 9, 10, 11 and 12 of a codeword; the check bit at position 1, 2, 4 or 8 makes even the parity of every
// position with that bit set in its number. On reading, the XOR of the numbers of all positions holding a 1 is
// the syndrome: zero if nothing changed, otherwise the number of the flipped bit. An overall parity bit at
// position 0 tells one error (parity wrong) from two (parity right, syndrome not zero), which can be detected
// but not corrected. A k-bit word needs r check bits with 2^r >= k + r + 1, plus the parity bit. The Verilog
// modules secded_enc and secded_dec are the hardware: XOR trees.
// The modules are hardware and synthesise; the testbench drives them through every single and double error.
`timescale 1ns / 1ps
module secded_enc (input [7:0] d, output [12:0] c);
    wire p1 = d[0] ^ d[1] ^ d[3] ^ d[4] ^ d[6];
    wire p2 = d[0] ^ d[2] ^ d[3] ^ d[5] ^ d[6];
    wire p4 = d[1] ^ d[2] ^ d[3] ^ d[7];
    wire p8 = d[4] ^ d[5] ^ d[6] ^ d[7];
    wire [12:1] h = {d[7], d[6], d[5], d[4], p8, d[3], d[2], d[1], p4, d[0], p2, p1};
    assign c = {h, ^h};
endmodule

module secded_dec (input [12:0] c, output [7:0] d, output [3:0] syndrome, output parity, output single,
                   output double);
    assign parity = ^c;
    assign syndrome = {c[8] ^ c[9] ^ c[10] ^ c[11] ^ c[12], c[4] ^ c[5] ^ c[6] ^ c[7] ^ c[12],
                       c[2] ^ c[3] ^ c[6] ^ c[7] ^ c[10] ^ c[11], c[1] ^ c[3] ^ c[5] ^ c[7] ^ c[9] ^ c[11]};
    assign single = parity && syndrome <= 4'd12;
    assign double = !parity && syndrome != 4'd0;
    wire [12:0] fixed = single ? c ^ (13'd1 << syndrome) : c;
    assign d = {fixed[12], fixed[11], fixed[10], fixed[9], fixed[7], fixed[6], fixed[5], fixed[3]};
endmodule

module ecc_tb;
    reg [7:0] din;
    reg [12:0] flips, code;
    wire [12:0] c;
    wire [7:0] dout;
    wire [3:0] syndrome;
    wire parity, single, double;
    integer n, k, i, j, r, fixed, caught;
    secded_enc enc (.d(din), .c(c));
    secded_dec dec (.c(c ^ flips), .d(dout), .syndrome(syndrome), .parity(parity), .single(single), .double(double));

    task show;
        begin
            #1 $write("%b%10d%8d  ", c ^ flips, syndrome, parity);
            if (single) $write("corrected bit %0d", syndrome);
            else if (double) $write("double error");
            else if (parity) $write("uncorrectable");
            else $write("ok");
            $display(", data %h", dout);
        end
    endtask

    initial begin
        din = 8'ha5; flips = 13'd0;
        #1 code = c;
        $display("data a5 -> codeword %b (bit 12 on the left)", code);
        $display("change                 codeword       syndrome  parity  result");
        for (n = 0; n < 7; n = n + 1) begin
            case (n)
                0: begin $write("none                   "); flips = 13'd0; end
                1: begin $write("bit 0, the parity bit  "); flips = 13'd1; end
                2: begin $write("bit 3, data bit 0      "); flips = 13'd1 << 3; end
                3: begin $write("bit 8, a check bit     "); flips = 13'd1 << 8; end
                4: begin $write("bit 12, data bit 7     "); flips = 13'd1 << 12; end
                5: begin $write("bits 3 and 5           "); flips = 13'd1 << 3 | 13'd1 << 5; end
                default: begin $write("bits 1 and 2           "); flips = 13'd1 << 1 | 13'd1 << 2; end
            endcase
            show;
        end
        fixed = 0; caught = 0;
        for (k = 0; k < 256; k = k + 1) begin
            din = k;
            for (i = 0; i < 13; i = i + 1) begin
                flips = 13'd1 << i;
                #1 if (dout == din) fixed = fixed + 1;
                for (j = i + 1; j < 13; j = j + 1) begin
                    flips = 13'd1 << i | 13'd1 << j;
                    #1 if (double) caught = caught + 1;
                end
            end
        end
        $display("all 256 bytes: %0d of %0d single errors corrected, %0d of %0d double errors detected", fixed, 256 * 13,
                 caught, 256 * 78);
        $display("data bits  check bits  codeword  overhead %%");
        for (k = 8; k <= 256; k = k * 2) begin
            r = 1;
            while ((1 << r) < k + r + 1) r = r + 1;
            $display("%9d%12d%10d%12.1f", k, r + 1, k + r + 1, (r + 1) * 100.0 / k);
        end
        $finish(0);
    end
endmodule

// A Tildagon hexpansion's EEPROM header checked in hardware: as the 32 bytes are read from the
// EEPROM one a clock, a register XORs bytes 1 to 30 into 0x55 and compares the result with
// byte 31. The testbench builds the header field by field, using the same hardware to make its
// checksum, compares it with the example in the documentation, reads it back, and flips one
// bit to show the checker catching it.
`timescale 1ns / 1ps

module header_check(input clk, input start, input valid, input [7:0] data, output reg [7:0] sum,
                    output reg good, output reg done);
    reg [4:0] index;  // which byte this is
    always @(posedge clk)
        if (start) begin
            index <= 5'd0; sum <= 8'h55; good <= 1'b0; done <= 1'b0;
        end else if (valid && !done) begin
            if (index >= 5'd1 && index <= 5'd30) sum <= sum ^ data;
            if (index == 5'd31) begin
                good <= data == sum;
                done <= 1'b1;
            end
            index <= index + 5'd1;
        end
endmodule

module header_tb;
    reg clk = 0, start = 0, valid = 0;
    reg [7:0] data = 8'h00;
    wire [7:0] sum;
    wire good, done;
    reg [7:0] mem [0:31];
    reg [7:0] example [0:31];
    reg [8*8:1] magic = "THEX2024";
    reg [8*7:1] name = "EXAMPLE";
    reg [15:0] vendor, product;
    integer k, n, same;

    // "checker" is a SystemVerilog keyword, so the instance is the reader.
    header_check reader(.clk(clk), .start(start), .valid(valid), .data(data), .sum(sum), .good(good), .done(done));

    always #5 clk = ~clk;

    // `size` bytes of `value`, least significant first, from byte n on.
    task put(input integer value, input integer size);
        integer b;
        begin
            for (b = 0; b < size; b = b + 1) begin
                mem[n] = value >> (8 * b) & 255;
                n = n + 1;
            end
        end
    endtask

    function integer field(input integer at, input integer size);
        integer b;
        begin
            field = 0;
            for (b = 0; b < size; b = b + 1) field = field | mem[at + b] << (8 * b);
        end
    endfunction

    // Read all 32 bytes into the checker, one a clock.
    task stream;
        integer i;
        begin
            @(negedge clk) start = 1;
            @(negedge clk) start = 0;
            for (i = 0; i < 32; i = i + 1) begin
                data = mem[i];
                valid = 1;
                @(negedge clk);
            end
            valid = 0;
        end
    endtask

    initial begin
        example[0] = 8'h54;  example[1] = 8'h48;  example[2] = 8'h45;  example[3] = 8'h58;
        example[4] = 8'h32;  example[5] = 8'h30;  example[6] = 8'h32;  example[7] = 8'h34;
        example[8] = 8'h40;  example[9] = 8'h00;  example[10] = 8'h40; example[11] = 8'h00;
        example[12] = 8'h00; example[13] = 8'h00; example[14] = 8'h01; example[15] = 8'h00;
        example[16] = 8'h55; example[17] = 8'hf0; example[18] = 8'h01; example[19] = 8'h00;
        example[20] = 8'h02; example[21] = 8'h00; example[22] = 8'h45; example[23] = 8'h58;
        example[24] = 8'h41; example[25] = 8'h4d; example[26] = 8'h50; example[27] = 8'h4c;
        example[28] = 8'h45; example[29] = 8'h00; example[30] = 8'h00; example[31] = 8'heb;
        for (k = 0; k < 8; k = k + 1) mem[k] = magic[8 * (8 - k) -: 8];  // the magic
        n = 8;
        put(64, 2); put(64, 2); put(32'h10000, 4);  // offset, page size, EEPROM size
        put(16'hf055, 2); put(16'h0001, 2); put(2, 2);  // vendor, product, unique ID
        for (k = 0; k < 9; k = k + 1) begin  // the name, padded with zero bytes
            if (k < 7) mem[n] = name[8 * (7 - k) -: 8];
            else mem[n] = 8'h00;
            n = n + 1;
        end
        mem[31] = 8'h00;
        stream;
        mem[31] = sum;  // the reader's own sum becomes the checksum
        for (k = 0; k < 32; k = k + 1) begin
            $write("%h", mem[k]);
            if (k % 16 == 15) $write("\n"); else $write(" ");
        end
        same = 1;
        for (k = 0; k < 32; k = k + 1) same = same && mem[k] == example[k];
        if (same) $display("the same 32 bytes as the example in the documentation");
        else $display("different from the documentation");
        $write("magic ");
        for (k = 0; k < 8; k = k + 1) $write("%c", mem[k]);
        $display(": pages of %0d bytes from offset %0d, %0d bytes in all", field(10, 2), field(8, 2), field(12, 4));
        stream;
        vendor = field(16, 2);
        product = field(18, 2);
        $write("vendor 0x%h, product 0x%h, unique %0d, name ", vendor, product, field(20, 2));
        for (k = 22; k < 31 && mem[k] != 0; k = k + 1) $write("%c", mem[k]);
        if (good) $display(", checksum 0x%h: good", mem[31]);
        else $display(", checksum 0x%h: corrupt", mem[31]);
        mem[20] = mem[20] ^ 8'h01;  // one bit flipped in the unique ID
        stream;
        if (good) $display("with one bit of byte 20 flipped the checksum works out to 0x%h against 0x%h: good", sum, mem[31]);
        else $display("with one bit of byte 20 flipped the checksum works out to 0x%h against 0x%h: corrupt", sum, mem[31]);
        $finish(0);
    end
endmodule

// Reading a capacitor's markings. Three characters give the value in picofarads: two figures and a
// power of ten, so 104 is 10 x 10^4 pF, 100 nF, and 100 is only 10 pF; a 9 as the power means x 0.1,
// and R stands for the decimal point, as in 4R7. A letter after gives the tolerance, and a digit and a
// letter the rated voltage, as 1H for 50 V. The decoder is hardware: three ASCII characters in, the
// value out in tenths of a picofarad, as a whole number, with a flag for codes that make no sense.
`timescale 1ns / 1ps

module capcode(input [7:0] a, input [7:0] b, input [7:0] c, output reg [31:0] tenths, output reg ok);
    integer k;
    always @* begin
        ok = 1'b1;
        tenths = 32'd0;
        if (b == "R")
            tenths = (a - "0") * 10 + (c - "0");
        else if (a < "0" || a > "9" || b < "0" || b > "9" || c < "0" || c > "9" || c == "8")
            ok = 1'b0;
        else if (c == "9")
            tenths = (a - "0") * 10 + (b - "0");
        else begin
            tenths = ((a - "0") * 10 + (b - "0")) * 10;
            for (k = 0; k < 7; k = k + 1)
                if (k < c - "0") tenths = tenths * 10;
        end
    end
endmodule

module marking_tb;
    reg [7:0] a, b, c;
    wire [31:0] tenths;
    wire ok;
    reg [8*39:1] codes = "4R7109100101471222103473104224105226108";
    reg [8*9:1] letters = "BCDFGJKMZ";
    reg [8*22:1] vcodes = "0G0J1A1C1E1V1H2A2E2W2J";
    reg [8*18:1] marks = "104K1H475M1A220J2A";
    reg [8*6:1] mark;
    integer i;

    capcode decoder(.a(a), .b(b), .c(c), .tenths(tenths), .ok(ok));

    task show(input integer value, input integer scale);
        integer whole, part, s;
        begin
            whole = value / scale;
            part = value % scale;
            s = scale;
            $write("%0d", whole);
            if (part != 0) begin
                $write(".");
                while (part != 0) begin
                    s = s / 10;
                    $write("%0d", part / s);
                    part = part % s;
                end
            end
        end
    endtask

    task name(input integer value);
        if (value < 10000) begin
            show(value, 10); $write(" pF");
        end else if (value < 10000000) begin
            show(value, 10000); $write(" nF");
        end else begin
            show(value, 10000000); $write(" uF");
        end
    endtask

    task tolerance(input [7:0] k);
        case (k)
            "B": $write("+/-0.1 pF");
            "C": $write("+/-0.25 pF");
            "D": $write("+/-0.5 pF");
            "F": $write("+/-1%%");
            "G": $write("+/-2%%");
            "J": $write("+/-5%%");
            "K": $write("+/-10%%");
            "M": $write("+/-20%%");
            default: $write("+80/-20%%");
        endcase
    endtask

    task volts(input [15:0] k);
        case (k)
            "0G": $write("4");
            "0J": $write("6.3");
            "1A": $write("10");
            "1C": $write("16");
            "1E": $write("25");
            "1V": $write("35");
            "1H": $write("50");
            "2A": $write("100");
            "2E": $write("250");
            "2W": $write("450");
            default: $write("630");
        endcase
    endtask

    initial begin
        for (i = 0; i < 13; i = i + 1) begin
            {a, b, c} = codes[8 * 3 * (13 - i) -: 24];
            #1;
            $write("%s%s%s: ", a, b, c);
            if (ok) name(tenths); else $write("not a value code");
            $display("");
        end
        $write("tolerance letters: ");
        for (i = 0; i < 9; i = i + 1) begin
            if (i > 0) $write(", ");
            $write("%s ", letters[8 * (9 - i) -: 8]);
            tolerance(letters[8 * (9 - i) -: 8]);
        end
        $write("\nvoltage codes: ");
        for (i = 0; i < 11; i = i + 1) begin
            if (i > 0) $write(", ");
            $write("%s ", vcodes[16 * (11 - i) -: 16]);
            volts(vcodes[16 * (11 - i) -: 16]);
            $write(" V");
        end
        $display("");
        for (i = 0; i < 3; i = i + 1) begin
            mark = marks[48 * (3 - i) -: 48];
            {a, b, c} = mark[48:25];
            #1;
            $write("%s: ", mark);
            name(tenths);
            $write(", ");
            tolerance(mark[24:17]);
            $write(", ");
            volts(mark[16:1]);
            $display(" V");
        end
        $finish(0);
    end
endmodule

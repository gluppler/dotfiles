// Reading resistor markings: colour bands, four or five of them with the last for tolerance; the
// three- and four-digit codes on chip resistors, with R standing for the decimal point; and the
// EIA-96 code, two digits for an E96 value and a letter for the multiplier. Each word sits in a
// register right-aligned, with zero bytes in front, and is read a byte at a time.
// Simulation only: real numbers do not synthesise.
`timescale 1ns / 1ps
module marking;
    reg [8*6:1] band [0:24];  // five sets of up to five colour words, set s at 5 s
    integer counts [0:4];
    reg [8*4:1] codes [0:9];
    reg [8*4:1] code;
    reg [7:0] ch, last;
    integer s, i, n, e, count, len, point, index, value, start;
    real v, t;

    // The digit a colour stands for, -1 for gold, -2 for silver, -9 for none.
    function integer colour(input [8*6:1] w);
        if (w == "black") colour = 0;
        else if (w == "brown") colour = 1;
        else if (w == "red") colour = 2;
        else if (w == "orange") colour = 3;
        else if (w == "yellow") colour = 4;
        else if (w == "green") colour = 5;
        else if (w == "blue") colour = 6;
        else if (w == "violet") colour = 7;
        else if (w == "grey") colour = 8;
        else if (w == "white") colour = 9;
        else if (w == "gold") colour = -1;
        else if (w == "silver") colour = -2;
        else colour = -9;
    endfunction

    function real tolerance(input [8*6:1] w);
        if (w == "brown") tolerance = 1.0;
        else if (w == "red") tolerance = 2.0;
        else if (w == "green") tolerance = 0.5;
        else if (w == "blue") tolerance = 0.25;
        else if (w == "violet") tolerance = 0.1;
        else if (w == "grey") tolerance = 0.05;
        else if (w == "gold") tolerance = 5.0;
        else tolerance = 10.0;
    endfunction

    function integer letter(input [7:0] c);
        case (c)
            "Z": letter = -3;
            "Y", "R": letter = -2;
            "X", "S": letter = -1;
            "A": letter = 0;
            "B", "H": letter = 1;
            "C": letter = 2;
            "D": letter = 3;
            "E": letter = 4;
            default: letter = 5;
        endcase
    endfunction

    // n times 10 to the e, multiplying or dividing by an exact power of ten.
    function real scaled(input real n, input integer e);
        integer i;
        real p;
        begin
            p = 1.0;
            for (i = 0; i < e || i < -e; i = i + 1) p = p * 10;
            scaled = e >= 0 ? n * p : n / p;
        end
    endfunction

    // A resistance in ohm, kohm, Mohm or mohm to three significant figures.
    task show(input real v);
        real x;
        begin
            if (v == 0) $write("0 ohm");
            else begin
                if (v >= 1e6) x = v / 1e6;
                else if (v >= 1e3) x = v / 1e3;
                else if (v >= 1) x = v;
                else x = v * 1e3;
                if (x >= 100) $write("%.0f", x);
                else if (x >= 10) $write("%.1f", x);
                else $write("%.2f", x);
                if (v >= 1e6) $write(" Mohm");
                else if (v >= 1e3) $write(" kohm");
                else if (v >= 1) $write(" ohm");
                else $write(" mohm");
            end
        end
    endtask

    // A tolerance with no trailing zeros: 5, 0.5 or 0.25.
    task percent(input real t);
        if (t == $floor(t)) $write("%.0f", t);
        else if (t * 10 == $floor(t * 10)) $write("%.1f", t);
        else $write("%.2f", t);
    endtask

    // A word without the zero bytes in front of it.
    task word(input [8*6:1] w);
        integer i;
        for (i = 6; i >= 1; i = i - 1)
            if (w[8 * i -: 8] != 0) $write("%c", w[8 * i -: 8]);
    endtask

    initial begin
        band[0] = "brown";  band[1] = "black";  band[2] = "orange"; band[3] = "gold";   counts[0] = 4;
        band[5] = "red";    band[6] = "red";    band[7] = "gold";   band[8] = "gold";   counts[1] = 4;
        band[10] = "blue";  band[11] = "grey";  band[12] = "red";   band[13] = "silver"; counts[2] = 4;
        band[15] = "orange"; band[16] = "orange"; band[17] = "black"; band[18] = "brown"; band[19] = "brown";
        counts[3] = 5;
        band[20] = "green"; band[21] = "blue";  band[22] = "black"; band[23] = "black"; band[24] = "brown";
        counts[4] = 5;
        for (s = 0; s < 5; s = s + 1) begin
            count = counts[s];
            n = 0;
            for (i = 0; i < count - 2; i = i + 1) n = n * 10 + colour(band[5 * s + i]);
            e = colour(band[5 * s + count - 2]);
            v = scaled(n, e);
            t = tolerance(band[5 * s + count - 1]);
            for (i = 0; i < count; i = i + 1) begin
                word(band[5 * s + i]);
                if (i == count - 1) $write(": "); else $write(" ");
            end
            show(v);
            $write(" +/-");
            percent(t);
            $write("%%, so ");
            show(v * (1 - t / 100));
            $write(" to ");
            show(v * (1 + t / 100));
            $write("\n");
        end
        codes[0] = "103"; codes[1] = "472"; codes[2] = "1002"; codes[3] = "2490"; codes[4] = "4R7";
        codes[5] = "R010"; codes[6] = "000"; codes[7] = "01C"; codes[8] = "68X"; codes[9] = "44D";
        for (s = 0; s < 10; s = s + 1) begin
            code = codes[s];
            len = 0;
            for (i = 1; i <= 4; i = i + 1) if (code[8 * i -: 8] != 0) len = len + 1;
            start = len;  // byte numbers run from len (first character) down to 1 (last)
            last = code[8:1];
            point = -1;
            for (i = 0; i < len - 1; i = i + 1) if (code[8 * (start - i) -: 8] == "R") point = i;
            $write("%0s: ", code);
            if (point >= 0) begin
                n = 0;
                for (i = 0; i < len; i = i + 1) begin
                    ch = code[8 * (start - i) -: 8];
                    if (ch != "R") n = n * 10 + (ch - "0");
                end
                $write("R marks the point: ");
                show(scaled(n, -(len - 1 - point)));
                $write("\n");
            end else if (last >= "A" && last <= "Z") begin
                index = (code[8 * start -: 8] - "0") * 10 + (code[8 * (start - 1) -: 8] - "0");
                e = letter(last);
                value = $rtoi($floor(100 * $pow(10.0, (index - 1) / 96.0) + 0.5));
                $write("EIA-96, %c%c is %0d and %c is x", code[8 * start -: 8], code[8 * (start - 1) -: 8], value, last);
                if (e >= 0) $write("%.0f", scaled(1, e));
                else if (e == -1) $write("%.1f", scaled(1, e));
                else if (e == -2) $write("%.2f", scaled(1, e));
                else $write("%.3f", scaled(1, e));
                $write(": ");
                show(scaled(value, e));
                $write("\n");
            end else begin
                n = 0;
                for (i = 0; i < len - 1; i = i + 1) n = n * 10 + (code[8 * (start - i) -: 8] - "0");
                e = last - "0";
                v = scaled(n, e);
                if (v == 0) $display("zero ohms, a jumper");
                else begin
                    if (len == 3) $write("three"); else $write("four");
                    $write(" digits, %0d then %0d zeros: ", n, e);
                    show(v);
                    $write("\n");
                end
            end
        end
        $finish(0);
    end
endmodule

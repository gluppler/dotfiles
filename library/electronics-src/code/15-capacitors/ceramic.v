// Class 2 ceramic capacitors. The EIA code gives the temperature range and how far the value may
// move across it: X7R is -55 to 125 C within 15 %. They also age, losing a fixed share per decade of
// hours since they were last heated past their Curie point, C(t) = C(1 h) (1 - k log10 t); and they
// lose value under DC bias, read here from a curve like the ones datasheets print.
// Simulation only: real numbers do not synthesise.
`timescale 1ns / 1ps
module ceramic;
    real cv [0:6];
    real cp [0:6];
    reg [8*3:1] codes [0:5];
    reg [8*3:1] code;
    real k, volts, worst;
    integer i;

    // Percent of the 0 V value left at v volts, between the points of the curve.
    function real bias(input real v);
        integer i, found;
        begin
            found = 0;
            bias = cp[6];
            for (i = 0; i < 6; i = i + 1)
                if (!found && v <= cv[i + 1]) begin
                    bias = cp[i] + (cp[i + 1] - cp[i]) * (v - cv[i]) / (cv[i + 1] - cv[i]);
                    found = 1;
                end
        end
    endfunction

    function integer low(input [7:0] c);
        low = c == "X" ? -55 : c == "Y" ? -30 : 10;
    endfunction

    function integer high(input [7:0] c);
        case (c)
            "4": high = 65;
            "5": high = 85;
            "6": high = 105;
            "7": high = 125;
            "8": high = 150;
            default: high = 200;
        endcase
    endfunction

    task change(input [7:0] c);
        case (c)
            "P": $write("+/-10%%");
            "R": $write("+/-15%%");
            "S": $write("+/-22%%");
            "T": $write("+22/-33%%");
            "U": $write("+22/-56%%");
            default: $write("+22/-82%%");
        endcase
    endtask

    initial begin
        cv[0] = 0.0; cp[0] = 100.0; cv[1] = 1.0; cp[1] = 92.0; cv[2] = 2.0; cp[2] = 78.0; cv[3] = 3.0; cp[3] = 62.0;
        cv[4] = 4.0; cp[4] = 49.0;  cv[5] = 5.0; cp[5] = 39.0; cv[6] = 6.3; cp[6] = 30.0;
        codes[0] = "X7R"; codes[1] = "X5R"; codes[2] = "X6S"; codes[3] = "X8R"; codes[4] = "Y5V"; codes[5] = "Z5U";
        for (i = 0; i < 6; i = i + 1) begin
            code = codes[i];
            $write("%s: %0d C to %0d C, the value within ", code, low(code[24:17]), high(code[16:9]));
            change(code[8:1]);
            $display(" of its 25 C value");
        end
        for (i = 0; i < 3; i = i + 1) begin
            k = i == 0 ? 1.5 : i == 1 ? 2.5 : 6.0;
            $display("%s ageing %.1f%% a decade: 1000 h %.1f%%, 10 years %.1f%%", codes[i == 2 ? 4 : i], k,
                     -k * $log10(1000.0), -k * $log10(87660.0));
        end
        $display("a 10 uF 6.3 V X5R 0603 under DC bias:");
        for (i = 0; i < 3; i = i + 1) begin
            volts = i == 0 ? 1.8 : i == 1 ? 3.3 : 5.0;
            $display("  at %.1f V: %.1f%% left, %.2f uF", volts, bias(volts), 10 * bias(volts) / 100);
        end
        worst = 10 * 0.9 * bias(3.3) / 100 * (1 - 2.5 * 3 / 100) * 0.85;
        $display("at 3.3 V after 1000 h, at 85 C, and 10%% low from the factory: %.2f uF of the 10 marked", worst);
        $finish(0);
    end
endmodule

// E-series values: n values per decade, each about 10^(1/n) times the last, rounded to two
// significant figures for E3 to E24 and three for E48 to E192. The rule against the old E24 list,
// whether a series with its tolerance covers every value, and the nearest values to some targets.
// Simulation only: real numbers do not synthesise.
`timescale 1ns / 1ps
module eseries;
    integer E24 [0:23];
    integer row, j, k, i, d, n, digits, e, pass;
    real step, span, target, best, err, value, gap;
    real tols [0:5];
    integer ns [0:5];
    real targets [0:3];

    // The k-th value of series En by the rule: 10..99 for n <= 24, 100..999 above.
    function integer rule(input integer n, input integer k);
        real scale;
        begin
            scale = n <= 24 ? 10.0 : 100.0;
            rule = $rtoi($floor(scale * $pow(10.0, 1.0 * k / n) + 0.5));
        end
    endfunction

    // Value k of En as used (E24 from its list); k = n is the first value of the next decade.
    function integer mantissa(input integer n, input integer k);
        if (k == n) mantissa = n <= 24 ? 100 : 1000;
        else if (n == 24) mantissa = E24[k];
        else mantissa = rule(n, k);
    endfunction

    // 10 to the integer power e, as a double, by repeated multiplying.
    function real power(input integer e);
        integer i;
        begin
            power = 1.0;
            for (i = 0; i < e; i = i + 1) power = power * 10;
        end
    endfunction

    function real mag(input real x);
        mag = x < 0 ? -x : x;
    endfunction

    initial begin
        E24[0] = 10;  E24[1] = 11;  E24[2] = 12;  E24[3] = 13;  E24[4] = 15;  E24[5] = 16;
        E24[6] = 18;  E24[7] = 20;  E24[8] = 22;  E24[9] = 24;  E24[10] = 27; E24[11] = 30;
        E24[12] = 33; E24[13] = 36; E24[14] = 39; E24[15] = 43; E24[16] = 47; E24[17] = 51;
        E24[18] = 56; E24[19] = 62; E24[20] = 68; E24[21] = 75; E24[22] = 82; E24[23] = 91;
        $display("E96 by the rule, 100 to 976:");
        for (row = 0; row < 8; row = row + 1)
            for (j = 0; j < 12; j = j + 1)
                if (j == 11) $write("%4d\n", rule(96, 12 * row + j));
                else $write("%4d ", rule(96, 12 * row + j));
        $display("E24: the rule against the list in use:");
        for (k = 0; k < 24; k = k + 1)
            if (rule(24, k) != E24[k]) $display("  step %2d: rule %0d, in use %0d", k, rule(24, k), E24[k]);
        $write("E12 is every second E24 value:");
        for (k = 0; k < 24; k = k + 2) $write(" %0d", E24[k]);
        $write("\nE6 is every fourth:");
        for (k = 0; k < 24; k = k + 4) $write(" %0d", E24[k]);
        $write(" and E3 every eighth:");
        for (k = 0; k < 24; k = k + 8) $write(" %0d", E24[k]);
        $write("\n");
        ns[0] = 6; ns[1] = 12; ns[2] = 24; ns[3] = 48; ns[4] = 96; ns[5] = 192;
        tols[0] = 20; tols[1] = 10; tols[2] = 5; tols[3] = 2; tols[4] = 1; tols[5] = 0.5;
        for (i = 0; i < 6; i = i + 1) begin
            step = $pow(10.0, 1.0 / ns[i]);
            span = (1 + tols[i] / 100) / (1 - tols[i] / 100);
            $write("E%0d", ns[i]);
            if (ns[i] < 10) $write("  ");
            else if (ns[i] < 100) $write(" ");
            if (span >= step)
                $display(" at %4.1f%%: step x%.4f, band spans x%.4f: the tolerance bands overlap, every value is covered",
                         tols[i], step, span);
            else
                $display(" at %4.1f%%: step x%.4f, band spans x%.4f: gaps between the bands", tols[i], step, span);
        end
        targets[0] = 4900.0; targets[1] = 1234.0; targets[2] = 7000.0; targets[3] = 62.0;
        for (i = 0; i < 4; i = i + 1) begin
            target = targets[i];
            d = $rtoi($floor($log10(target)));
            for (pass = 0; pass < 2; pass = pass + 1) begin
                n = pass == 0 ? 24 : 96;
                digits = pass == 0 ? 2 : 3;
                best = 0.0; err = 1e9;
                for (k = 0; k <= n; k = k + 1) begin
                    e = d - (digits - 1);
                    if (e >= 0) value = mantissa(n, k) * power(e);
                    else value = mantissa(n, k) / power(-e);
                    gap = mag($ln(target / value));
                    if (gap < err) begin
                        best = value; err = gap;
                    end
                end
                if (n == 24) $write("wanted %.1f ohm: nearest E24 %.1f (%.2f%%)", target, best, (best - target) / target * 100);
                else $display(", nearest E96 %.1f (%.2f%%)", best, (best - target) / target * 100);
            end
        end
        $finish(0);
    end
endmodule

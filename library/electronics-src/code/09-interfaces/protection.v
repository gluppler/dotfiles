// An input series resistor: the least that keeps the clamp diode's current within 1 mA, the
// standard value above it, the power it takes, and the filter it makes with the pin.
// Simulation only: real numbers do not synthesise.
`timescale 1ns / 1ps
module protection;
    localparam real PI = 3.14159265358979323846;
    real clamp, vdd, least, current;
    integer k, vin, fit;

    function integer e12(input integer i);
        e12 = i == 0 ? 10 : i == 1 ? 12 : i == 2 ? 15 : i == 3 ? 18 : i == 4 ? 22 : i == 5 ? 27 :
              i == 6 ? 33 : i == 7 ? 39 : i == 8 ? 47 : i == 9 ? 56 : i == 10 ? 68 : 82;
    endfunction

    // The smallest E12 value, from 10 ohms up, that is at least `need`.
    function integer e12_up(input real need);
        integer decade, i, found;
        begin
            found = 0;
            for (decade = 1; found == 0; decade = decade * 10)
                for (i = 0; i < 12 && found == 0; i = i + 1)
                    if (e12(i) * decade >= need) found = e12(i) * decade;
            e12_up = found;
        end
    endfunction

    initial begin
        clamp = 0.001;  // A the clamp diode may carry
        for (k = 0; k < 4; k = k + 1) begin
            vin = k == 1 ? 24 : k == 3 ? 48 : 12;
            vdd = k < 2 ? 3.3 : 5.0;
            least = (vin - vdd - 0.3) / clamp;
            fit = e12_up(least);
            current = (vin - vdd - 0.3) / fit;
            $display("%2d V into a %.1f V pin: at least %5.0f ohms, fit %5d: %.2f mA, %5.2f mW; with 10 pF of pin, a cutoff of %.2f MHz",
                     vin, vdd, least, fit, current * 1000, current * current * fit * 1000, 1 / (2 * PI * fit * 10e-12) / 1e6);
        end
        $finish(0);
    end
endmodule

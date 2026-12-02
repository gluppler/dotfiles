// A square wave rebuilt from its odd harmonics, and how a fast clock's harmonics fall off.
// Simulation only: real numbers do not synthesise.
`timescale 1ns / 1ps
module square;
    localparam real PI = 3.14159265358979323846;
    integer j, s, terms, k;
    real peak, v;

    // 4/pi times the sum of sin(k w t) / k over the first `terms` odd k; t in periods.
    function automatic real partial(input real t, input integer terms);
        integer n;
        real total;
        begin
            total = 0.0;
            for (n = 0; n < terms; n = n + 1)
                total = total + $sin(2 * PI * (2 * n + 1) * t) / (2 * n + 1);
            partial = 4 / PI * total;
        end
    endfunction

    initial begin
        for (j = 0; j < 4; j = j + 1) begin
            terms = j == 0 ? 1 : j == 1 ? 3 : j == 2 ? 10 : 50;
            peak = 0.0;
            for (s = 1; s < 500; s = s + 1) begin  // the high half of the period
                v = partial(s / 1000.0, terms);
                if (v > peak) peak = v;
            end
            $display("%2d odd harmonics: %.4f mid-way along the high half, peak %.4f", terms, partial(0.25, terms), peak);
        end
        $display("the peak settles near 1.18, not 1: the Gibbs overshoot never goes away");
        for (j = 0; j < 7; j = j + 1) begin
            k = j == 0 ? 1 : j == 1 ? 3 : j == 2 ? 5 : j == 3 ? 7 : j == 4 ? 9 : j == 5 ? 21 : 99;
            $display("a 10 MHz clock's harmonic %2d, at %4d MHz: %6.1f dB", k, 10 * k, 20 * $log10(1.0 / k));
        end
        $finish(0);
    end
endmodule

// Aliasing: where frequencies above half the sampling rate land, and samples that cannot
// tell two sines apart. Simulation only: real numbers do not synthesise.
`timescale 1ns / 1ps
module sampling;
    localparam real PI = 3.14159265358979323846;
    integer j, n;
    real fs, f, a, b;

    // Rounding can leave a remainder such as -5e-16 where the answer is zero; show it as zero.
    function automatic real tidy(input real x);
        tidy = (x < 0 ? -x : x) < 1e-9 ? 0.0 : x;
    endfunction

    // |f - k f_s| for the nearest whole k: the frequency the samples show.
    function automatic real folded(input real f, input real fs);  // "alias" is a SystemVerilog keyword
        real k, d;
        begin
            k = $floor(f / fs + 0.5);
            d = f - k * fs;
            folded = d < 0 ? -d : d;
        end
    endfunction

    initial begin
        fs = 10e3;
        for (j = 0; j < 7; j = j + 1) begin
            f = j == 0 ? 1e3 : j == 1 ? 4e3 : j == 2 ? 6e3 : j == 3 ? 9e3 : j == 4 ? 11e3 : j == 5 ? 21e3 : 49e3;
            $display("%2.0f kHz sampled at %.0f kHz looks like %.0f kHz", f / 1e3, fs / 1e3, folded(f, fs) / 1e3);
        end
        for (n = 0; n < 6; n = n + 1) begin
            a = $sin(2 * PI * 1e3 * n / fs);
            b = $sin(2 * PI * 11e3 * n / fs);
            $display("sample %0d: 1 kHz gives %7.4f, 11 kHz gives %7.4f", n, tidy(a), tidy(b));
        end
        $display("to keep audio up to 20 kHz, sample faster than %.0f kHz; CDs use 44.1 kHz", 2 * 20e3 / 1e3);
        $finish(0);
    end
endmodule

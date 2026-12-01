// ADC steps and codes, and the quantisation noise of an ideal converter measured on a sine.
// Simulation only: real numbers do not synthesise.
`timescale 1ns / 1ps
module adc;
    localparam real PI = 3.14159265358979323846;
    integer j, bits, code, top, n;
    real vref, lsb, vin, x, error, centred, signal, noise;

    initial begin
        vref = 3.3;
        for (j = 0; j < 4; j = j + 1) begin
            bits = j == 0 ? 8 : j == 1 ? 10 : j == 2 ? 12 : 16;
            lsb = vref / (2 ** bits);
            $display("%2d bits: %5d steps, LSB %8.4f mV, ideal SNR %5.1f dB", bits, 2 ** bits, lsb * 1e3,
                     6.02 * bits + 1.76);
        end
        lsb = vref / 4096;
        for (j = 0; j < 4; j = j + 1) begin
            vin = j == 0 ? 0.0 : j == 1 ? 1.0 : j == 2 ? 1.65 : 3.2995;
            code = $rtoi($floor(vin / lsb + 0.5));
            $display("12 bits, %.4f V in: code %4d, reading back %.4f V", vin, code, code * lsb);
        end
        for (j = 0; j < 3; j = j + 1) begin
            // Quantise a full-scale sine, then compare the error's power with the signal's.
            bits = j == 0 ? 4 : j == 1 ? 8 : 12;
            top = 2 ** bits - 1;
            signal = 0.0; noise = 0.0;
            for (n = 0; n < 10000; n = n + 1) begin
                x = ($sin(2 * PI * 0.0123456789 * n) + 1) / 2 * top;
                error = $floor(x + 0.5) - x;
                centred = x - top / 2.0;
                signal = signal + centred * centred;
                noise = noise + error * error;
            end
            $display("%2d bits on a sine: measured SNR %5.1f dB, 6.02 N + 1.76 = %5.1f dB", bits,
                     10 * $log10(signal / noise), 6.02 * bits + 1.76);
        end
        $finish(0);
    end
endmodule

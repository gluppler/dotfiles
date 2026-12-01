// An NTC thermistor in a divider read by a 12-bit ADC, as in the figure: resistance, voltage and
// code at each temperature, the temperature read back through the beta equation, and the
// resolution near room temperature.
// Simulation only: real numbers do not synthesise.
`timescale 1ns / 1ps
module thermistor;
    localparam real R0 = 10e3, T0 = 298.15, BETA = 3950.0, VREF = 3.3;  // 10k at 25 C on top, 10k below
    real r, v;
    integer k, celsius, code;

    function real resistance(input real at);
        resistance = R0 * $exp(BETA * (1 / (at + 273.15) - 1 / T0));
    endfunction

    // 1/T = 1/T0 + ln(R/R0)/beta, from the middle of the ADC step.
    function real temperature(input integer reading);
        real volts, ohms;
        begin
            volts = (reading + 0.5) * VREF / 4096;
            ohms = R0 * (VREF - volts) / volts;
            temperature = 1 / (1 / T0 + $ln(ohms / R0) / BETA) - 273.15;
        end
    endfunction

    initial begin
        $display("   C       R     V_out  code  read back");
        for (k = 0; k < 6; k = k + 1) begin
            celsius = k == 0 ? -20 : k == 1 ? 0 : k == 2 ? 25 : k == 3 ? 50 : k == 4 ? 75 : 100;
            r = resistance(celsius);
            v = VREF * R0 / (R0 + r);
            code = $rtoi(v / VREF * 4096);
            $display("%4d %9.1f  %.4f  %4d  %7.2f", celsius, r, v, code, temperature(code));
        end
        code = $rtoi(VREF * R0 / (R0 + resistance(25)) / VREF * 4096);
        $display("near 25 C one count is %.4f degrees", temperature(code + 1) - temperature(code));
        r = resistance(-20);
        $display("at -20 C the ADC sees %.0f ohms of source: add the 100 nF capacitor", r * R0 / (r + R0));
        $finish(0);
    end
endmodule

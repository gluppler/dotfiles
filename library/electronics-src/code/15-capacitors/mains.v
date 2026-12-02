// Capacitors across the mains. An X2 capacitor between line and neutral keeps its charge when the
// plug is pulled, so a bleeder resistor drains it: V(t) = V0 e^(-t / R C). The older rule of IEC
// 60950-1 was a time constant RC of at most 1 s. A Y2 capacitor from line to earth passes a leakage
// current I = 2 pi f C V into the earth wire, which safety standards cap.
// Simulation only: real numbers do not synthesise.
`timescale 1ns / 1ps
module mains;
    localparam real PI = 3.14159265358979323846;
    real vrms, f, c, peak, r, tau, cy;
    integer i;

    initial begin
        vrms = 230.0; f = 50.0; c = 470e-9;
        peak = vrms * $sqrt(2.0);
        $display("230 V mains peaks at %.1f V; 470 nF of X2 carries %.2f mA while plugged in, and needs R <= %.3f Mohm for RC <= 1 s",
                 peak, 2 * PI * f * c * vrms * 1e3, 1 / c / 1e6);
        for (i = 0; i < 3; i = i + 1) begin
            r = i == 0 ? 1.0e6 : i == 1 ? 2.0e6 : 3.3e6;
            tau = r * c;
            if (tau <= 1.0)
                $display("  %.1f Mohm: RC %.3f s (meets the rule), under 60 V after %.2f s, %.2f mW wasted while plugged in",
                         r / 1e6, tau, tau * $ln(peak / 60), vrms * vrms / r * 1e3);
            else
                $display("  %.1f Mohm: RC %.3f s (fails the rule), under 60 V after %.2f s, %.2f mW wasted while plugged in",
                         r / 1e6, tau, tau * $ln(peak / 60), vrms * vrms / r * 1e3);
        end
        $display("  2.0 Mohm as two 1.0 Mohm in series: %.1f V peak across each", peak / 2);
        for (i = 0; i < 3; i = i + 1) begin
            cy = i == 0 ? 1e-9 : i == 1 ? 2.2e-9 : 4.7e-9;
            $display("Y2 of %.1f nF from line to earth: %6.1f uA into the earth wire", cy * 1e9, 2 * PI * f * cy * vrms * 1e6);
        end
        $finish(0);
    end
endmodule

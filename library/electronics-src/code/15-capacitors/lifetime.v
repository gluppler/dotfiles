// How long an electrolytic capacitor lasts. A wet aluminium part's life doubles for every 10 C
// cooler its core runs than its rating, L = L0 2^((T0 - T) / 10); a polymer part's grows tenfold for
// every 20 C. Ripple current heats the core by I^2 ESR times the can's thermal resistance. Leakage
// after a few minutes is specified as about 0.01 C V microamps, or 3 uA if that is more.
// Simulation only: real numbers do not synthesise.
`timescale 1ns / 1ps
module lifetime;
    localparam real L0 = 2000.0, T0 = 105.0;  // rated life in hours at the rated temperature, C
    localparam real YEAR = 8766.0;  // hours
    real t, wet, polymer, esr, theta, ambient, amps, rise, life, c, v, leak;
    integer i;

    initial begin
        $display("2000 h at 105 C, wet aluminium against polymer:");
        for (i = 0; i < 4; i = i + 1) begin
            t = i == 0 ? 105.0 : i == 1 ? 85.0 : i == 2 ? 65.0 : 45.0;
            wet = L0 * $pow(2.0, (T0 - t) / 10);
            polymer = L0 * $pow(10.0, (T0 - t) / 20);
            $display("  core at %5.1f C: wet %9.0f h (%5.1f years), polymer %10.0f h (%6.1f years)", t, wet, wet / YEAR,
                     polymer, polymer / YEAR);
        end
        esr = 0.1; theta = 40.0; ambient = 65.0;  // ohm, C per W from core to air, C
        for (i = 0; i < 3; i = i + 1) begin
            amps = i == 0 ? 0.5 : i == 1 ? 1.0 : 1.5;
            rise = amps * amps * esr * theta;
            life = L0 * $pow(2.0, (T0 - ambient - rise) / 10);
            $display("%.1f A rms of ripple: core %5.2f C above %.0f C air, wet life %7.0f h (%.1f years)", amps, rise,
                     ambient, life, life / YEAR);
        end
        for (i = 0; i < 3; i = i + 1) begin
            c = i == 0 ? 470.0 : i == 1 ? 100.0 : 10.0;
            v = i == 0 ? 25.0 : 16.0;
            leak = 0.01 * c * v;
            if (leak < 3.0) leak = 3.0;
            $display("%5.0f uF %2.0f V: leakage up to %6.1f uA after a few minutes at rated voltage", c, v, leak);
        end
        $finish(0);
    end
endmodule

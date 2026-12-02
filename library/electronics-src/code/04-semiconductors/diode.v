// The diode equation, an LED's series resistor, and a rectifier's ripple.
// Simulation only: real numbers do not synthesise.
`timescale 1ns / 1ps
module diode;
    localparam real BOLTZMANN = 1.380649e-23, CHARGE = 1.602176634e-19;
    integer e12 [0:11];  // standard resistor values in each decade
    real vt, i_s, n, v, i, r, std, c;
    integer k;

    // V_T = k T / q.
    function automatic real thermal_voltage(input real celsius);
        thermal_voltage = BOLTZMANN * (celsius + 273.15) / CHARGE;
    endfunction

    // I = I_S (e^(V / (n V_T)) - 1).
    function automatic real diode_current(input real v, input real i_s, input real n, input real vt);
        diode_current = i_s * ($exp(v / (n * vt)) - 1);
    endfunction

    // The diode equation solved for V.
    function automatic real diode_voltage(input real i, input real i_s, input real n, input real vt);
        diode_voltage = n * vt * $ln(i / i_s + 1);
    endfunction

    // The smallest E12 value at least r, so the current comes out no larger than asked.
    function automatic real standard_above(input real r);
        real decade;
        integer k;
        begin
            decade = 1.0;
            while (decade * 10 <= r) decade = decade * 10;
            standard_above = 10 * decade;
            for (k = 11; k >= 0; k = k - 1)
                if (e12[k] * decade / 10 >= r) standard_above = e12[k] * decade / 10;
        end
    endfunction

    task led(input real supply, input real vf, input real amps);
        begin
            r = (supply - vf) / amps;
            std = standard_above(r);
            $display("LED at %.1f V from %.1f V for %.0f mA: %.0f ohm, use %.0f ohm for %.2f mA, %.1f mW in it", vf,
                     supply, amps * 1e3, r, std, (supply - vf) / std * 1e3, (supply - vf) * (supply - vf) / std * 1e3);
        end
    endtask

    initial begin
        e12[0] = 10; e12[1] = 12; e12[2] = 15; e12[3] = 18; e12[4] = 22; e12[5] = 27;
        e12[6] = 33; e12[7] = 39; e12[8] = 47; e12[9] = 56; e12[10] = 68; e12[11] = 82;
        vt = thermal_voltage(25.0);
        $display("V_T: %.2f mV at 25 C, %.2f mV at 85 C", vt * 1e3, thermal_voltage(85.0) * 1e3);
        i_s = 2.52e-9; n = 1.752;  // a small-signal silicon diode
        for (k = 4; k <= 7; k = k + 1) begin
            v = k / 10.0;
            $display("  %.1f V forward: %9.4f mA", v, diode_current(v, i_s, n, vt) * 1e3);
        end
        for (k = 0; k < 3; k = k + 1) begin
            i = k == 0 ? 0.1e-3 : k == 1 ? 1e-3 : 10e-3;
            $display("  %4.1f mA needs %.4f V", i * 1e3, diode_voltage(i, i_s, n, vt));
        end
        $display("  each tenfold current adds n V_T ln 10 = %.1f mV", n * vt * $ln(10) * 1e3);
        led(5.0, 2.0, 10e-3);
        led(3.3, 2.0, 5e-3);
        led(3.3, 3.0, 10e-3);
        for (k = 0; k < 3; k = k + 1) begin
            c = k == 0 ? 2200e-6 : k == 1 ? 4700e-6 : 10000e-6;
            $display("full-wave at 50 Hz, 1 A load, %.0f uF: ripple %.2f V", c * 1e6, 1.0 / (2 * 50.0 * c));
        end
        $display("for 1 V of ripple at 0.5 A and 60 Hz: C = %.0f uF", 0.5 / (2 * 60.0 * 1.0) * 1e6);
        $finish(0);
    end
endmodule

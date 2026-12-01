// Thermal noise, v = sqrt(4 k T R B), the same for every resistor of one value whatever it is made
// of; and current noise, which flows only while a direct voltage is across the part and is rated as a
// noise index in dB: microvolts of noise per volt of DC, in each decade of frequency.
// Simulation only: real numbers do not synthesise.
`timescale 1ns / 1ps
module noise;
    real k, T, r, density, volts, f1, f2, decades, thermal, per, excess, total, index;
    integer i;

    initial begin
        k = 1.380649e-23; T = 300.0;  // Boltzmann's constant, J/K; and room temperature, K
        $display("thermal noise at 300 K, as a voltage in series or a current in parallel:");
        for (i = 0; i < 5; i = i + 1) begin
            r = i == 0 ? 50.0 : i == 1 ? 1e3 : i == 2 ? 10e3 : i == 3 ? 100e3 : 1e6;
            density = $sqrt(4 * k * T * r);
            $display("  %9.0f ohm: %7.3f nV/rtHz, %7.3f pA/rtHz, %7.3f uV rms over 20 kHz", r, density * 1e9,
                     $sqrt(4 * k * T / r) * 1e12, density * $sqrt(20e3) * 1e6);
        end
        volts = 10.0; r = 100e3; f1 = 10.0; f2 = 10e3;
        decades = $log10(f2 / f1);
        thermal = $sqrt(4 * k * T * r * (f2 - f1));
        $display("100 kohm with %.0f V across it, %.0f Hz to %.0f Hz, %.0f decades: thermal noise %.3f uV rms", volts,
                 f1, f2, decades, thermal * 1e6);
        for (i = 0; i < 3; i = i + 1) begin
            index = i == 0 ? -10.0 : i == 1 ? -30.0 : -40.0;
            per = $pow(10.0, index / 20);  // uV of noise per V of DC, per decade
            excess = per * 1e-6 * volts * $sqrt(decades);
            total = $sqrt(thermal * thermal + excess * excess);
            if (i == 0) $write("  thick film");
            else if (i == 1) $write("  thin film ");
            else $write("  metal foil");
            $display(", index %.0f dB = %.4f uV/V: current noise %.3f uV, total %.3f uV rms", index, per, excess * 1e6,
                     total * 1e6);
        end
        $finish(0);
    end
endmodule

// Short pulses. The die and its package store heat, so a pulse too short to warm them through raises
// the junction far less than the same power held steady. Datasheets plot this as a transient thermal
// impedance and often give it as resistances and time constants: Z(t) = sum Ri (1 - exp(-t / taui)).
// A single pulse of power P lasting t raises the junction by P Z(t). For a train of such pulses at duty
// cycle D, a common approximation is Z = D thJC + (1 - D) Z(t).
// Simulation only: real numbers do not synthesise.
`timescale 1ns / 1ps
module transient;
    real tc, tjmax, d, zz, t;
    integer i;

    // C/W and s: a part in TO-220 with thJC = 1.0 C/W
    function real z(input real t);
        z = 0.15 * (1 - $exp(-t / 1e-4)) + 0.35 * (1 - $exp(-t / 3e-3)) + 0.50 * (1 - $exp(-t / 5e-2));
    endfunction

    function real span(input integer k);
        span = k == 0 ? 1e-5 : k == 1 ? 1e-4 : k == 2 ? 1e-3 : k == 3 ? 1e-2 : k == 4 ? 1e-1 : 1.0;
    endfunction

    initial begin
        $display("transient thermal impedance, 1.0 C/W held steady:");
        for (i = 0; i < 6; i = i + 1) $display("  %8.2f ms: %.4f C/W", span(i) * 1e3, z(span(i)));
        tc = 75.0; tjmax = 175.0;
        $display("the largest single pulse with the case at 75 C:");
        for (i = 1; i < 4; i = i + 1) $display("  %6.2f ms: %7.1f W", span(i) * 1e3, (tjmax - tc) / z(span(i)));
        $display("  held steady: %7.1f W", (tjmax - tc) / 1.0);
        $display("100 W pulses of 1 ms, case at 75 C:");
        for (i = 0; i < 3; i = i + 1) begin
            d = i == 0 ? 0.0 : i == 1 ? 0.1 : 0.5;
            zz = d * 1.0 + (1 - d) * z(1e-3);
            $display("  duty %.1f: rise %5.1f C, junction %5.1f C", d, 100 * zz, tc + 100 * zz);
        end
        $finish(0);
    end
endmodule

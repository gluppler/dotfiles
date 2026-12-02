// Inverting, non-inverting, summing and difference amplifiers, with ideal op-amps.
// The DAC's bit logic is plain integer work; the analogue sums are simulation only.
`timescale 1ns / 1ps
module amplifiers;
    real r, rf, high, total, amps, v2;
    reg [3:0] code;
    integer k, b;

    // Rounding can leave a remainder such as -2e-15 where the answer is zero; show it as zero.
    function automatic real tidy(input real x);
        tidy = (x < 1e-9 && x > -1e-9) ? 0.0 : x;
    endfunction

    function automatic real inverting(input real v, input real rf, input real rin);
        inverting = -rf / rin * v;
    endfunction

    function automatic real noninverting(input real v, input real rf, input real rg);
        noninverting = (1 + rf / rg) * v;
    endfunction

    function automatic real difference(input real v1, input real v2, input real r1, input real r2);
        difference = r2 / r1 * (v2 - v1);
    endfunction

    initial begin
        $display("inverting, 100k over 10k: gain %.1f, 0.25 V in gives %.2f V, input impedance 10k",
                 inverting(1.0, 100e3, 10e3), inverting(0.25, 100e3, 10e3));
        $display("non-inverting, 90k over 10k: gain %.1f; the follower: gain %.1f", noninverting(1.0, 90e3, 10e3),
                 noninverting(1.0, 0.0, 10e3));
        // A 4-bit DAC: bit 3 through R, bit 2 through 2R, bit 1 through 4R, bit 0 through 8R, summed into R_f.
        r = 10e3; rf = 5e3; high = 3.3;
        for (k = 0; k < 6; k = k + 1) begin
            code = k == 0 ? 0 : k == 1 ? 1 : k == 2 ? 2 : k == 3 ? 3 : k == 4 ? 8 : 15;
            total = 0.0;
            for (b = 0; b < 4; b = b + 1)
                if (code[b]) total = total + high / (r * (1 << (3 - b)));
            $display("DAC code %2d (%b): %7.4f V", code, code, tidy(-rf * total));
        end
        for (k = 0; k < 3; k = k + 1) begin
            amps = k == 0 ? 0.5 : k == 1 ? 1.0 : 2.0;
            v2 = amps * 0.1;  // across a 0.1 ohm shunt to ground
            $display("%.1f A through 0.1 ohm, gain 100k / 10k: %.3f V", amps, difference(0.0, v2, 10e3, 100e3));
        end
        $display("the same shunt on a 12 V rail, inputs 12.000 and 12.100 V: %.3f V",
                 difference(12.0, 12.1, 10e3, 100e3));
        $finish(0);
    end
endmodule

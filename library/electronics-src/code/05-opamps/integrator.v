// An integrator fed a square wave, stepped through time, and a differentiator that undoes it.
// Simulation only: real numbers do not synthesise.
`timescale 1ns / 1ps
module integrator;
    real r, c, dt, rc, out, v_in, last, back;  // "before" is a SystemVerilog keyword
    integer k;

    // Rounding can leave a remainder such as -4e-15 where the answer is zero; show it as zero.
    function automatic real tidy(input real x);
        tidy = (x < 1e-9 && x > -1e-9) ? 0.0 : x;
    endfunction

    initial begin
        r = 10e3; c = 100e-9; dt = 10e-6;
        rc = r * c;
        out = 0.0;
        $display("RC %.0f ms; input +1 V for 2 ms, then -1 V for 2 ms; steps of %.0f us", rc * 1e3, dt * 1e6);
        for (k = 1; k <= 400; k = k + 1) begin
            v_in = k <= 200 ? 1.0 : -1.0;
            last = out;
            out = out - v_in * dt / rc;  // v_out = -(1/RC) * the integral of v_in
            if (k % 50 == 0) begin
                back = -rc * (out - last) / dt;  // the differentiator: v = -RC dv_in/dt
                $display("  %.1f ms: in %2.0f V, integrator %7.4f V, differentiator of that %7.4f V", k * dt * 1e3,
                         v_in, tidy(out), back);
            end
        end
        $finish(0);
    end
endmodule

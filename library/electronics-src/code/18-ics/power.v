// Where a chip's power goes. Charging and discharging the capacitance it switches costs P = a C V^2 f, where
// a C is the capacitance switched each clock; leakage costs V I_leak, and the leakage current climbs steeply with
// the supply. The fastest clock a supply allows follows the alpha-power law, f_max proportional to
// (V - VT)^k / V, so lowering the voltage slows the chip. Energy per clock cycle, P / f, falls with the voltage
// until leakage, spread over ever slower cycles, takes over: there is a voltage of least energy per operation.
// Simulation only: real numbers do not synthesise.
`timescale 1ns / 1ps
module power;
    localparam real CEFF = 0.5e-9, VT = 0.35, K = 1.3, F1 = 2.8e9;
    real volts [0:6];
    real v, f, dyn, lk, best, vbest, e, cycles, deadline, lo, hi, mid, slow, busy, fast;
    integer i;

    function real fmax(input real x);
        fmax = F1 * ($pow(x - VT, K) / x) / $pow(1 - VT, K);
    endfunction

    function real leak(input real x);
        leak = 0.08 * $exp((x - 1.0) / 0.3);
    endfunction

    initial begin
        volts[0] = 0.37; volts[1] = 0.40; volts[2] = 0.45; volts[3] = 0.60; volts[4] = 0.80; volts[5] = 1.00;
        volts[6] = 1.10;
        $display("one core: switched capacitance 0.5 nF, VT 0.35 V, 2.8 GHz at 1.0 V");
        $display("  supply    clock    dynamic   leakage    total   per cycle");
        for (i = 0; i < 7; i = i + 1) begin
            v = volts[i];
            f = fmax(v);
            dyn = CEFF * v * v * f;
            lk = v * leak(v);
            $display("  %.2f V %6.3f GHz %7.3f W %7.4f W %7.3f W %7.1f pJ", v, f / 1e9, dyn, lk, dyn + lk,
                     (dyn + lk) / f * 1e12);
        end
        best = 1.0; vbest = 0.0;
        for (i = 36; i < 111; i = i + 1) begin
            v = i / 100.0;
            e = (CEFF * v * v * fmax(v) + v * leak(v)) / fmax(v);
            if (e < best) begin
                best = e;
                vbest = v;
            end
        end
        $display("least energy per cycle: %.1f pJ at %.2f V, %.3f GHz", best * 1e12, vbest, fmax(vbest) / 1e9);
        cycles = 1.2e9; deadline = 1.0; lo = 0.36; hi = 1.10;
        for (i = 0; i < 50; i = i + 1) begin
            mid = (lo + hi) / 2;
            if (fmax(mid) < cycles / deadline) lo = mid;
            else hi = mid;
        end
        v = hi;
        slow = cycles * (CEFF * v * v + v * leak(v) / fmax(v));
        busy = cycles / fmax(1.0);
        fast = cycles * (CEFF + leak(1.0) / fmax(1.0));
        $display("1.2 billion cycles due in 1 s:");
        $display("  slowed to %.3f V and 1.2 GHz: %.3f J", v, slow);
        $display("  at 1.0 V, done in %.3f s, then power-gated at 2 mW: %.3f J", busy, fast + 0.002 * (deadline - busy));
        $display("  at 1.0 V, then idling with the clock stopped but leaking: %.3f J", fast + leak(1.0) * (deadline - busy));
        $finish(0);
    end
endmodule

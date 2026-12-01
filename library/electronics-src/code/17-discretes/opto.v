// An optocoupler: an LED shining on a phototransistor across an insulating gap. The output current is
// the LED current times the current transfer ratio, IC = CTR IF, and CTR varies widely from part to part,
// falls as the LED ages and changes with temperature, so a design must work at the lowest. The pull-up
// must be large enough that this lowest current still pulls the output low: RL >= (VCC - VOL) / (CTR IF).
// A larger pull-up makes the phototransistor slower, so the speed is set by the datasheet's times at it.
// Simulation only: real numbers do not synthesise.
`timescale 1ns / 1ps
module opto;
    real vgpio, vf, want, rled, iled, ctr, ageing, hot, worst, ic, vcc, vol, rl, ton, toff;

    function real e24(input integer k);
        e24 = k == 0 ? 1.0 : k == 1 ? 1.1 : k == 2 ? 1.2 : k == 3 ? 1.3 : k == 4 ? 1.5 : k == 5 ? 1.6 : k == 6 ? 1.8 :
              k == 7 ? 2.0 : k == 8 ? 2.2 : k == 9 ? 2.4 : k == 10 ? 2.7 : k == 11 ? 3.0 : k == 12 ? 3.3 : k == 13 ? 3.6 :
              k == 14 ? 3.9 : k == 15 ? 4.3 : k == 16 ? 4.7 : k == 17 ? 5.1 : k == 18 ? 5.6 : k == 19 ? 6.2 :
              k == 20 ? 6.8 : k == 21 ? 7.5 : k == 22 ? 8.2 : 9.1;
    endfunction

    // The smallest E24 value not below x.
    function real above(input real x);
        real d;
        integer k;
        begin
            d = 1.0;
            while (d * 10 <= x) d = d * 10;
            above = 10 * d;
            for (k = 23; k >= 0; k = k - 1)
                if (e24(k) * d >= x) above = e24(k) * d;
        end
    endfunction

    initial begin
        vgpio = 3.3; vf = 1.2; want = 0.005;
        rled = above((vgpio - vf) / want);
        iled = (vgpio - vf) / rled;
        $display("LED from a 3.3 V pin at 5 mA: %.0f ohm, giving %.2f mA", rled, iled * 1000);
        ctr = 0.5; ageing = 0.7; hot = 0.8;
        worst = ctr * ageing * hot;
        ic = worst * iled;
        $display("CTR at least %.0f %%, kept to %.0f %% by an aged LED and %.0f %% when hot: %.0f %%, %.2f mA", ctr * 100,
                 ageing * 100, hot * 100, worst * 100, ic * 1000);
        vcc = 5.0; vol = 0.4;
        rl = above((vcc - vol) / ic);
        $display("pull-up to 5 V for 0.4 V low: at least %.0f ohm, use %.0f", (vcc - vol) / ic, rl);
        ton = 10e-6; toff = 25e-6;
        $display("turning on in %.0f us and off in %.0f us at that load: about %.1f kbit/s at most", ton * 1e6, toff * 1e6,
                 1 / (ton + toff) / 1000);
        $finish(0);
    end
endmodule

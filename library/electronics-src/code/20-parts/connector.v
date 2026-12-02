// Current through cables and connectors. Copper's resistance is rho L / A, with rho = 1.72e-8 ohm m at 20 C,
// and a wire of gauge n AWG has diameter 0.127 mm x 92^((36 - n) / 39). Each contact adds tens of milliohms. A
// supply loses voltage on the way out and back, so a USB cable at 3 A drops a large part of 5 V; USB Power
// Delivery raises the voltage, not the current, for more power, and the same loss becomes a small fraction.
// Contacts in parallel share a current, but neighbours warm each other, so a connector's rating per contact
// falls when many of them carry current.
// Simulation only: real numbers do not synthesise.
`timescale 1ns / 1ps
module connector;
    real PI, rho, d, a, l, lost, v, i;
    real loops [0:3];
    integer k, n;

    initial begin
        PI = 3.14159265358979323846;
        rho = 1.72e-8;
        $display("  AWG   diameter mm   area mm2   mohm per m");
        for (k = 0; k < 4; k = k + 1) begin
            n = 20 + 4 * k;
            d = 0.127 * $pow(92, (36 - n) / 39.0);
            a = PI * d * d / 4;
            $display("%5d%14.3f%11.4f%13.1f", n, d, a, rho / (a * 1e-6) * 1000);
            loops[k] = 2 * rho / (a * 1e-6) + 4 * 0.030;
        end
        $display("a 1 m USB cable: power and ground wires, and four contacts of 30 mohm");
        $display("  AWG   loop ohm   drop in V at 0.5 A   1.5 A     3 A     5 A");
        for (k = 0; k < 3; k = k + 1) begin
            l = loops[k];
            $display("%5d%11.3f%21.2f%8.2f%8.2f%8.2f", 20 + 4 * k, l, l * 0.5, l * 1.5, l * 3.0, l * 5.0);
        end
        l = loops[1];
        $display("USB Power Delivery through the AWG 24 cable");
        $display("  contract      W   lost W   lost %%");
        for (k = 0; k < 6; k = k + 1) begin
            v = k == 0 ? 5.0 : k == 1 ? 9.0 : k == 2 ? 15.0 : k == 5 ? 48.0 : 20.0;
            i = k < 4 ? 3.0 : 5.0;
            lost = i * i * l;
            $display("  %3.0f V %.0f A%6.0f%9.2f%9.1f", v, i, v * i, lost, lost / (v * i) * 100);
        end
        $display("10 A on a 2.54 mm header rated 3 A a pin, 70 %% when every pin carries current: %.0f pins each way",
                 $ceil(10 / (3 * 0.7)));
        $finish(0);
    end
endmodule

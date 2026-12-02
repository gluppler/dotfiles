// Batteries. A cell's capacity in ampere-hours times its average voltage is its energy. At high current a cell
// delivers less: Peukert's law models this as t = H (C / (I H))^k, where the capacity C is rated over H hours and
// k is a little above 1 for lithium cells and well above 1 for lead-acid. Every cell has an internal resistance,
// so a load pulse drops its terminal voltage by I R; a coin cell of 10 to 30 ohm sags under a radio's 15 mA burst,
// and a capacitor beside it, C = I t / dV, supplies the burst instead.
// Simulation only: real numbers do not synthesise.
`timescale 1ns / 1ps
module cells;
    real v, cut, g, wh, capacity, hours, kp, amps, t, sag;
    integer i, j, mah, r;

    initial begin
        $display("  cell                   V   cutoff V    mAh       Wh   mass g   Wh/kg");
        for (i = 0; i < 6; i = i + 1) begin
            case (i)
                0: begin $write("  CR2032 lithium coin "); v = 3.0; cut = 2.0; mah = 225; g = 3.0; end
                1: begin $write("  AA alkaline         "); v = 1.5; cut = 0.9; mah = 2500; g = 23.0; end
                2: begin $write("  AA NiMH             "); v = 1.2; cut = 1.0; mah = 2000; g = 26.0; end
                3: begin $write("  18650 Li-ion        "); v = 3.6; cut = 2.5; mah = 3000; g = 47.0; end
                4: begin $write("  18650 LiFePO4       "); v = 3.2; cut = 2.5; mah = 1500; g = 41.0; end
                default: begin $write("  12 V lead-acid      "); v = 12.0; cut = 10.5; mah = 7000; g = 2100.0; end
            endcase
            wh = v * mah / 1000;
            $display("%5.1f%11.1f%7d%9.3f%9.0f%8.1f", v, cut, mah, wh, g, wh / (g / 1000));
        end
        $display("Peukert: running time and capacity actually delivered");
        for (i = 0; i < 2; i = i + 1) begin
            if (i == 0) begin
                $display("  12 V 7 Ah lead-acid, rated over 20 h, k 1.25");
                capacity = 7.0; hours = 20.0; kp = 1.25;
            end else begin
                $display("  3 Ah Li-ion, rated over 5 h, k 1.05");
                capacity = 3.0; hours = 5.0; kp = 1.05;
            end
            $display("    load A   hours   naive hours   Ah delivered");
            for (j = 0; j < 4; j = j + 1) begin
                if (i == 0)
                    amps = j == 0 ? 0.35 : j == 1 ? 1.0 : j == 2 ? 3.5 : 7.0;
                else
                    amps = j == 0 ? 0.6 : j == 1 ? 1.5 : j == 2 ? 3.0 : 6.0;
                t = hours * $pow(capacity / (amps * hours), kp);
                $display("%10.2f%8.2f%14.2f%15.2f", amps, t, capacity / amps, amps * t);
            end
        end
        $display("a CR2032 under a 15 mA radio burst");
        $display("  internal ohm   sag V   fresh, at 3.0 V   half used, at 2.8 V");
        for (r = 10; r <= 30; r = r + 10) begin
            sag = 0.015 * r;
            $display("%14d%8.2f%18.2f%22.2f", r, sag, 3.0 - sag, 2.8 - sag);
        end
        $display("a capacitor carrying the 15 mA burst for 2 ms with 0.3 V sag: %.0f uF", 0.015 * 0.002 / 0.3 * 1e6);
        $finish(0);
    end
endmodule
